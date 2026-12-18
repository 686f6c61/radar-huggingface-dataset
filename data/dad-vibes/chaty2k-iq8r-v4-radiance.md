# dad-vibes/ChatY2K-IQ8R-V4-Radiance

## Resumen

ChatY2K-IQ8R-V4-Radiance es una conversión cuantizada del modelo Relic-Y2K-20B-Chat de General Reasoning, publicada por el usuario dad-vibes. Se trata de una versión en formato Radiance (contenedor único `.rad`) generada mediante GPTQ calibrado con códigos int8 con signo, grupos de 128 y escalas BF16. El modelo base está entrenado con una perspectiva histórica y un corte de conocimiento fijado el 31 de diciembre de 1999, lo que condiciona su comportamiento y sus respuestas.

El modelo tiene 20.000 millones de parámetros nominales (según el nombre del base model) y una arquitectura híbrida de atención con 40 capas de atención deslizante de 1.024 tokens y 10 capas de atención global. Requiere un plugin de arquitectura específico llamado `relicy2k`, disponible para Radiance (Linux) y Brilliance (Windows), y no es cargable con loaders genéricos tipo Qwen3. Su relevancia es limitada: se trata de una conversión independiente, con cero descargas y cero likes en el momento de la consulta, orientada a ejecución local en GPU AMD Radeon AI PRO R9700 de 32 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 40 capas de atención deslizante (ventana de 1.024 tokens) y 10 capas de atención global; plugin `relicy2k` |
| Parametros totales | 20B (según el nombre del modelo base; no se detalla en la información disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens configurados; ventana deslizante de 1.024 tokens en 40 capas |
| Tipos de cuantizacion | IQ8R-V4: GPTQ calibrado con códigos int8 con signo, grupos de 128, escalas BF16, FWHT128 en 200 matrices de bloques del transformer, cabeza de salida int8 sin rotar, embeddings en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (19,80 GiB); repo de 21,3 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido que combina 40 capas con atención deslizante de ventana 1.024 tokens y 10 capas de atención global. Esta mezcla implica que el modelo no puede procesar de forma fiable contextos largos más allá de la ventana local en las capas deslizantes, aunque la configuración de servidor permita 32.768 tokens. El autor advierte explícitamente que un loader genérico de Qwen3 fallaría porque no reconocería esta combinación de atención deslizante y global.

La conversión a IQ8R-V4 se realizó con GPTQ calibrado, usando códigos int8 con signo, grupos de 128 y escalas BF16. Se aplicó la transformada FWHT128 a 200 matrices de bloques del transformer, mientras que la cabeza de salida usa int8 sin rotar y los embeddings permanecen en BF16. La revisión fuente es `cbaa70b4916569483293b65ea74b383b87b7364f`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con perspectiva histórica de corte a 31 de diciembre de 1999.
- Razonamiento y aritmética básica, según las comprobaciones cortas del autor (por ejemplo, "2 + 2").
- Recuperación de información dentro de la ventana deslizante de 1.024 tokens.
- Conversación multi-turno en sesiones configuradas hasta 32.768 tokens, con la salvedad de que la precisión en contexto largo no está establecida.
- Compatibilidad con plantilla de chat y tokenizer incluidos en el contenedor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Experimentación con modelos de perspectiva histórica: útil para investigar cómo responde un modelo entrenado con corte de conocimiento en 1999 a preguntas sobre tecnología, cultura o eventos anteriores a esa fecha, siempre que el usuario asuma las limitaciones de exactitud.
- Evaluación de cuantización IQ8R-V4: el contenedor permite comparar la fidelidad del esquema de cuantización frente a la referencia BF16 en tareas de next-token prediction (el autor reportó coincidencia en 12 de 12 elecciones en un pasaje de 13 tokens).
- Pruebas de arquitectura híbrida de atención: sirve para validar implementaciones de plugins `relicy2k` en Radiance o Brilliance y verificar el comportamiento de la mezcla de atención deslizante y global.
- Despliegue local en una sola GPU AMD: el modelo cabe en una Radeon AI PRO R9700 de 32 GiB con 20,32 GiB asignados en Radiance, lo que lo hace adecuado para entornos de laboratorio con hardware AMD.
- Chat de corta duración con contexto acotado: sesiones de una sola petición o conversaciones breves donde la ventana de 1.024 tokens de las capas deslizantes sea suficiente.
- Validación de pipelines de conversión de checkpoints: el repositorio incluye parche, receta de conversión y pruebas que pueden servir de referencia para otros desarrolladores que conviertan modelos con arquitecturas híbridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas comprobaciones reportadas por el autor son cualitativas y de alcance muy limitado: coincidencia en 12 de 12 elecciones de siguiente token en un pasaje de 13 tokens frente a la referencia BF16, recuperación de seis dígitos al inicio de una conversación de 1.656 tokens, y pruebas cortas de aritmética, recall dentro de la ventana deslizante y seguimiento en streaming. El propio autor indica que estas pruebas no establecen precisión en contexto completo, uso de herramientas ni estabilidad en ejecuciones largas.

## Requisitos de hardware

- VRAM estimada: 20,32 GiB asignados en Radiance sobre una Radeon AI PRO R9700 de 32 GiB, con `gpu-headroom-mib: 1536`, KV cache en BF16 y sin decodificación especulativa. El archivo `.rad` pesa 19,80 GiB.
- GPU recomendadas: Radeon AI PRO R9700 de 32 GiB (configuración probada, `gfx1201`). No se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en GPUs consumer de 24 GiB o menos sin reducir contexto o cuantización adicional, según el tamaño del contenedor.
- El autor indica explícitamente usar una sola GPU: cada proyección down del feed-forward tiene 175 grupos de escala, por lo que un reparto equitativo entre dos tarjetas partiría un grupo por la mitad.
- Opciones de despliegue: Radiance 2.10.1 con plugin `relicy2k` compilado contra ABI 51 (Linux) o Brilliance Desktop con el perfil `relic-y2k-20b-iq8r-v4-1card` (Windows). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa `max-num-seqs: 1`, `max-num-batched-tokens: 512` y `num-speculative-tokens: 0`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de información suficiente para establecer comparativas cuantitativas con alternativas de la misma categoría. La siguiente tabla recoge únicamente los datos disponibles del modelo base y de la conversión:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ChatY2K-IQ8R-V4-Radiance | 20B (nominal) | 32.768 configurados; ventana deslizante de 1.024 | Apache-2.0 | `.rad` (Radiance) | Hugging Face, 0 descargas |
| Relic-Y2K-20B-Chat (base) | 20B (nominal) | No disponible en la información proporcionada | Apache-2.0 | No disponible | Hugging Face (GeneralReasoning) |
| Alternativas de 20B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Corte de conocimiento fijado el 31 de diciembre de 1999: el modelo no conoce eventos, tecnologías ni entidades posteriores a esa fecha, lo que limita su utilidad en tareas actuales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores factuales.
- Precisión en contexto largo no establecida: el límite de 32.768 tokens es una configuración del servidor, no un resultado de precisión; el autor advierte que las pruebas realizadas no la demuestran.
- Ventana deslizante de 1.024 tokens en 40 de las 50 capas: la recuperación fiable de información más allá de esa ventana depende de las 10 capas globales y no está garantizada.
- Requiere plugin de arquitectura `relicy2k`: no funciona con loaders genéricos; Radiance 2.10.1 necesita el plugin adicional `relicy2k.so` compilado contra ABI 51, y un DLL de Windows no sirve en Linux.
- Sin soporte multilingüe: solo inglés.
- Uso de una sola GPU: el reparto entre dos tarjetas partiría grupos de escala del feed-forward.
- Consumo de tokens de razonamiento: el autor advierte que en una prueba de recall 512 tokens se agotaron antes de la respuesta visible; hay que dejar margen en `max_tokens`.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es copyright 2026 de General Reasoning y se recomienda revisar la model card original para condiciones adicionales.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, sin evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/dad-vibes/ChatY2K-IQ8R-V4-Radiance
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Revisión fuente del modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat/tree/cbaa70b4916569483293b65ea74b383b87b7364f
- Radiance (código): https://codeberg.org/StillDeadcode/radiance
- Radiance v2.10.1: https://codeberg.org/StillDeadcode/radiance/src/tag/v2.10.1
- PR de soporte upstream en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1405
- Brilliance (Windows): https://github.com/adamczhang/Brilliance
