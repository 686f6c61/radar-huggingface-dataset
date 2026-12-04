# Kalarislabs/Bujji-FP8

## Resumen

Bujji-FP8 es una exportación de pesos en formato MXFP8 (block-scaled, `e4m3fn`, bloques de 32 elementos) del modelo Kalarislabs/Bujji-26B-A4B-BF16, desarrollado por KalarisLabs. Se trata de un modelo de decisión ("system-1") orientado a generación de texto y conversación, con arquitectura de mezcla de expertos (el sufijo A4B indica 4 mil millones de parámetros activos sobre un total de aproximadamente 25.800 millones). La cuantización está pensada específicamente para hardware Blackwell con soporte de FP8 block-scaled.

La relevancia de esta ficha radica en que es una exportación de pesos únicamente (weights-only), verificada con la herramienta Halo v1.3.0, que reduce el peso del repositorio a 26,98 GiB frente a los 29 GB del repo completo. El modelo base es de tipo image-text-to-text según los tags de Hugging Face, aunque la model card se centra en el pipeline de text-generation y en el proceso de cuantización.

La información pública disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni composición del dataset. La model card se limita a documentar el proceso de cuantización, el chequeo de paridad y la huella de los pesos. Todo lo que no figure en la información proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según nomenclatura A4B; detalles internos no disponibles |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | ~4 mil millones (deducido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 block-scaled (`e4m3fn`, bloques de 32); 150 pesos cuantizados, 863 tensores mantenidos en BF16 (router y norms) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (license: gemma) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del checkpoint BF16 Kalarislabs/Bujji-26B-A4B-BF16. La arquitectura es de mezcla de expertos, con aproximadamente 25,8 mil millones de parámetros totales y unos 4 mil millones activos por token, según la convención de nombres A4B. La cuantización MXFP8 aplica escalado por bloques de 32 elementos en formato `e4m3fn`, característico del hardware Blackwell, y mantiene en BF16 los tensores sensibles: el router de la mezcla de expertos y las capas de normalización (863 tensores en BF16). Se cuantizaron 150 pesos sin omitir ninguno.

El proceso se generó y verificó con Halo v1.3.0 mediante el script `quantize_to_lowp.py --verify`. El chequeo de paridad reporta un error relativo máximo de dequantización de 0,0277 frente a una tolerancia de 0,08, con una precisión de referencia BF16 del 98,75% sobre una evaluación en vivo de 80 ítems. También se documenta una temperatura calibrada (T*) de 0,981511 y una huella SHA256 de los pesos. No hay información sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Modelo de decisión ("system-1" según los tags), orientado a toma de decisiones rápidas más que a razonamiento extendido.
- Procesamiento image-text-to-text según los tags de Hugging Face, aunque la model card no detalla la modalidad de visión.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, visión o audio: no confirmado en la model card.

## Casos de uso

- Despliegue en infraestructura Blackwell: el formato MXFP8 block-scaled está diseñado para aprovechar las unidades FP8 de las GPU Blackwell, lo que permite servir el modelo con menor huella de memoria que la versión BF16 y mayor throughput en inferencia.
- Clasificación y enrutamiento de decisiones: al ser un modelo "system-1" de decisión, encaja en pipelines que requieren respuestas rápidas y deterministas, como triaje de tickets o selección de acciones en un flujo automatizado.
- Asistentes conversacionales en inglés: su naturaleza conversacional permite integrarlo en chatbots de atención al cliente en inglés, siempre que se valide la calidad frente al modelo base BF16.
- Evaluación de cuantización en producción: sirve como referencia para equipos que quieran medir el impacto de MXFP8 frente a BF16 usando el chequeo de paridad documentado (98,75% de precisión de referencia).
- Prototipado con transformers: al ser compatible con la librería transformers y safetensors, se puede cargar directamente en scripts de Python para experimentación.
- Integración en endpoints gestionados: el tag endpoints_compatible facilita su despliegue en Hugging Face Inference Endpoints para pruebas controladas.
- Investigación sobre cuantización de MoE: el detalle de qué tensores se mantienen en BF16 (router y norms) es útil para estudiar el impacto de la cuantización en modelos de mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso de cuantización:

| Metrica | Valor |
|---|---|
| Error relativo máximo de dequantización | 0,0277 (tolerancia 0,08) |
| Precisión de referencia BF16 (eval de 80 ítems) | 98,75% |
| Temperatura calibrada (T*) | 0,981511 |
| Pesos cuantizados | 150 |
| Tensores en BF16 | 863 |
| Tensores omitidos | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 29,0 GB y los pesos cuantizados ocupan 26,98 GiB; se necesita al menos esa cantidad de VRAM para cargar el modelo completo en FP8, más overhead de activaciones y KV cache.
- GPU recomendadas: hardware Blackwell con soporte nativo de FP8 block-scaled (por ejemplo, B200); el formato MXFP8 block-scaled no está soportado de forma nativa en generaciones anteriores.
- ¿Cabe en GPU de consumo? No disponible; por tamaño (26,98 GiB) excede la VRAM de las GPU de consumo habituales (24 GB en RTX 4090), salvo con estrategias de offloading no documentadas.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Bujji-FP8 | ~25,8 mil millones | ~4 mil millones (deducido) | no disponible | Gemma | safetensors MXFP8 |
| Bujji-26B-A4B-BF16 (modelo base) | ~25,8 mil millones | ~4 mil millones (deducido) | no disponible | Gemma | safetensors BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores con la que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La información pública es mínima: no hay datos de entrenamiento, benchmarks ni evaluación de sesgos.
- El modelo solo declara soporte de inglés; su uso en otros idiomas no está validado.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el riesgo habitual en modelos generativos.
- La licencia Gemma impone restricciones de uso comercial; es necesario revisar los términos de la licencia Gemma antes de un despliegue en producción.
- El formato MXFP8 block-scaled requiere hardware Blackwell; en GPU sin soporte nativo puede no funcionar o degradar el rendimiento.
- La evaluación de paridad se realizó sobre solo 80 ítems, una muestra pequeña que no garantiza el comportamiento en dominios diversos.
- Es una exportación weights-only: no incluye cambios en el entrenamiento, por lo que hereda las limitaciones del modelo base BF16.
- No se confirma soporte de tool calling, agentes ni multimodalidad real pese al tag image-text-to-text.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Bujji-FP8
- Modelo base BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Hub insignia de KalarisLabs: https://huggingface.co/Kalarislabs/Bujji
- Herramienta Halo v1.3.0 (script `quantize_to_lowp.py`): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
