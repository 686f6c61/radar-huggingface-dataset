# Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF

## Resumen

Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Kami574/Qwen3-4B-abliterated, que a su vez deriva de la familia Qwen3 de Alibaba. Se trata de un modelo de lenguaje de 4.022.468.096 parámetros (aproximadamente 4 000 millones) en el que se ha aplicado la técnica de *abliteration*, un procedimiento de modificación de pesos que busca eliminar el comportamiento de rechazo (refusal) aprendido durante el alineamiento, dando lugar a un modelo marcado como "uncensored".

La relevancia de esta ficha radica en que combina tres elementos prácticos: un tamaño contenido que permite ejecución en hardware de consumo, un formato GGUF cuantizado en Q4_K_M que reduce el peso del repositorio a unos 2,5 GB, y una licencia Apache 2.0 que facilita su uso comercial. El modelo está pensado para generación de texto y tareas de programación, según las etiquetas del autor.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los detalles del proceso de entrenamiento original en la información proporcionada; la model card se limita a documentar el procedimiento de conversión a GGUF mediante el espacio GGUF-my-repo de ggml.ai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3; detalles no especificados en la información) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia Qwen3 y de su naturaleza de transformer para generación de texto. El modelo base declarado es Kami574/Qwen3-4B-abliterated, del cual esta versión es una conversión a GGUF realizada con llama.cpp a través del espacio GGUF-my-repo de ggml.ai. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original.

El elemento técnico diferencial es la *abliteration*, una modificación de pesos orientada a suprimir las respuestas de rechazo del modelo alineado. No se documentan en la información proporcionada los detalles del método (por ejemplo, si se empleó dirección de rechazo por capa, proyección ortogonal u otra variante), ni el impacto cuantificado de dicha modificación sobre capacidades como el razonamiento o la seguridad. La cuantización Q4_K_M aplicada reduce la precisión de los pesos a 4 bits con escalas de bloque, un compromiso habitual entre tamaño y calidad de inferencia.

## Capacidades

- Generación de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y compatible con endpoints.
- Tareas de programación: el autor etiqueta el modelo con "coding", lo que sugiere uso previsto para generación y asistencia de código.
- Comportamiento "uncensored": la abliteración elimina total o parcialmente los mecanismos de rechazo, de modo que el modelo responde a peticiones que un modelo alineado estándar declinaría.
- Compatibilidad con llama.cpp tanto en modo CLI (llama-cli) como en modo servidor (llama-server).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Experimentación con modelos sin alineamiento: investigadores que estudian el efecto de la abliteración sobre el comportamiento del modelo pueden desplegar esta versión cuantizada en local para comparar respuestas frente al Qwen3-4B original.
- Generación de código en entornos locales: con 4 000 millones de parámetros y un peso de 2,5 GB, el modelo puede ejecutarse en un portátil para autocompletar funciones, generar tests o explicar fragmentos de código sin depender de servicios en la nube.
- Prototipado rápido de asistentes conversacionales: la integración con llama-server permite levantar una API compatible con OpenAI en minutos sobre hardware modesto, útil para validar flujos conversacionales antes de escalar a modelos mayores.
- Procesamiento de texto creativo sin restricciones de contenido: escritura de ficción, guiones o material editorial donde los filtros de seguridad de los modelos alineados resultan un obstáculo para el flujo de trabajo.
- Evaluación de robustez y seguridad: equipos de seguridad pueden usar el modelo como caso de prueba para medir la eficacia de sus propios filtros y guardarraíles de entrada y salida.
- Inferencia en dispositivos con recursos limitados: al caber en GPU de consumo con 6-8 GB de VRAM o incluso en CPU, sirve para demostraciones offline, entornos embebidos o estaciones de trabajo sin aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización Q4_K_M (peso del archivo de unos 2,5 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM, como RTX 3060, RTX 4060, RTX 2070 o superiores; también funciona en A100, H100 y GPUs de datacenter, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también puede ejecutarse en CPU con llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque no se documentan explícitamente en la model card. vLLM y TGI no se mencionan y su compatibilidad con este GGUF no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF | 4.022.468.096 | no disponible | GGUF Q4_K_M | apache-2.0 | Versión cuantizada y abliterada; 452 descargas |
| Kami574/Qwen3-4B-abliterated (modelo base) | 4.022.468.096 | no disponible | safetensors | apache-2.0 | Sin cuantizar; mismo origen abliterado |
| Qwen3-4B (original de Alibaba) | ~4 000 millones | no disponible en esta ficha | safetensors, GGUF | apache-2.0 | Modelo alineado de referencia de la familia Qwen3 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina o debilita los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ofensivo o ilegal sin filtros; su uso en producción requiere guardarraíles externos.
- Riesgo de alucinación inherente a un modelo de 4 000 millones de parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La cuantización Q4_K_M introduce una pérdida de calidad respecto al modelo en precisión completa; no se han publicado evaluaciones del delta de rendimiento.
- No se documentan los idiomas soportados; no debe asumirse un rendimiento multilingüe equivalente al de Qwen3 sin verificación empírica.
- La longitud de contexto no está especificada; el ejemplo de la model card usa `-c 2048`, lo que sugiere un uso conservador, pero no confirma el máximo real del modelo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la modificación abliterada puede plantear problemas de cumplimiento en sectores regulados o en plataformas con políticas de contenido estrictas.
- El modelo tiene muy poca tracción (1 like, 452 descargas) y fue creado y actualizado el mismo día; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF
- Modelo base abliterado: https://huggingface.co/Kami574/Qwen3-4B-abliterated
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
