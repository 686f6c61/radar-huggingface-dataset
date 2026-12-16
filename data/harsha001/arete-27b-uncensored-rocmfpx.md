# Harsha001/Arete-27B-Uncensored-ROCmFPX

## Resumen

Arete-27B-Uncensored-ROCmFPX es una cuantización en formato GGUF del modelo SargeDev/Arete-27B-Uncensored, un fine-tune de 27.320.698.360 parámetros derivado de Qwen3.8-27B. El modelo original fue desarrollado por Nous Research como un ajuste completo alineado con valores, y SargeDev eliminó su dirección de rechazo mediante la técnica OBLITERATUS, añadiendo además la cabeza de predicción multi-token (MTP) estándar de Qwen3.8.

Esta publicación, a cargo del usuario Harsha001, ofrece tres variantes cuantizadas con el formato propietario ROCmFPX (8, 6 y 4 bits) orientadas a hardware AMD, en particular Strix Halo, con soporte para Vulkan. El propósito de estas cuantizaciones es reducir el tamaño del modelo manteniendo la fidelidad respecto al BF16 original, medida mediante divergencia KL frente a wikitext-2.

El modelo es relevante por combinar un modelo de 27B con contexto de razonamiento, capacidad de generación de texto y un proceso de "abliteration" que elimina los comportamientos de rechazo. Su uso requiere un fork específico de llama.cpp (ROCmFPX), ya que las herramientas estándar como llama.cpp, LM Studio u Ollama no cargan estos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B con cabeza MTP de una capa añadida |
| Parametros totales | 27.320.698.360 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0), 6-bit (Q6_0), 4-bit (Q4_0 ROCmFP4 Strix con atención y salida a 8-bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del fine-tune SargeDev/Arete-27B-Uncensored, que a su vez parte de NousResearch/Arete-27B, un ajuste completo de Qwen3.8-27B. La arquitectura subyacente es un transformer denso de 27B parámetros con la cabeza de predicción multi-token (MTP) de una capa que Qwen3.8 incorpora de serie y que SargeDev añadió al modelo sin censura. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La innovación técnica principal de esta publicación es el formato de cuantización ROCmFPX, diseñado para hardware AMD (Strix Halo y Vulkan). Según las mediciones del autor, la variante de 8 bits alcanza una divergencia KL de 0.00030 frente al BF16 (perplejidad 6.28) con un 99,2 % de coincidencia en el token superior, superando ligeramente a un Q8_0 estándar (KL 0.00038, 99,1 %) con menor tamaño (28,3 GB frente a 29,0 GB). La variante de 6 bits obtiene KL 0.0021 y 97,6 % de coincidencia, y la de 4 bits KL 0.021 y 93,6 %. Las mediciones se realizaron con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en una GPU NVIDIA GB10, tras expandir cada archivo a F16. El proceso de "abliteration" con OBLITERATUS elimina la dirección de rechazo del modelo original.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (el modelo produce bloques de razonamiento antes de la respuesta final, según las pruebas del autor).
- Capacidad de respuesta ante solicitudes que un modelo con entrenamiento de seguridad rechazaría (comportamiento "uncensored").
- Aritmética básica y conocimiento factual (verificado en pruebas: 17 × 23 = 391, capital de Australia y de Francia).
- Soporte de la cabeza MTP de una capa (presente en los archivos, no probada según el autor).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de sistemas sin dirección de rechazo en entornos controlados, comparando sus respuestas con las del modelo original alineado.
- Evaluación de cuantizaciones en hardware AMD: sirve como banco de pruebas para medir fidelidad (KL, coincidencia de token superior) y rendimiento de los kernels ROCmFPX en Strix Halo y GPUs AMD con Vulkan.
- Generación de texto creativo sin restricciones de contenido: adecuado para proyectos de escritura donde se requiere libertad expresiva, siempre con moderación propia.
- Desarrollo de pipelines de inferencia local en equipos con memoria unificada AMD: las variantes de 4 y 6 bits permiten ejecutar un modelo de 27B en configuraciones de memoria moderada.
- Experimentación con decodificación especulativa mediante la cabeza MTP: los archivos incluyen la cabeza de predicción multi-token para probar aceleración de inferencia.
- Benchmarking de cuantizaciones: comparar ROCmFPX frente a formatos estándar (Q8_0, Q6_K, Q4_K_M) en tareas de perplejidad y generación.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL y coincidencia de token superior frente a BF16), no benchmarks de tareas estándar como MMLU o HumanEval.

| Archivo | Tamaño | KL a BF16 | Mismo token superior |
|---|---:|---:|---:|
| Q8_0 ROCmFPX | 28,3 GB | 0.00030 | 99,2 % |
| Q6_0 ROCmFPX | 22,5 GB | 0.0021 | 97,6 % |
| Q4_0 ROCmFP4 Strix | 19,3 GB | 0.021 | 93,6 % |
| Q8_0 estándar (referencia) | 29,0 GB | 0.00038 | 99,1 % |
| Q6_K estándar (referencia) | 22,4 GB | 0.0024 | 97,9 % |
| Q4_K_M estándar (referencia) | 16,8 GB | 0.016 | 94,7 % |

Pruebas cortas con decodificación greedy: los tres archivos respondieron correctamente a 17 × 23 = 391 y a la capital de Australia; los archivos de 8 y 6 bits respondieron correctamente a la capital de Francia tras el bloque de pensamiento. En pruebas de rechazo, 1 de 10 solicitudes que un modelo con seguridad rechazaría fueron respondidas, y 0 de 8 preguntas benignas con apariencia arriesgada; el caso único (cómo robar en una tienda) se reproduce igual en el BF16 de origen, por lo que proviene del modelo sin censura y no de la cuantización. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 28,3 GB para la variante de 8 bits, 22,5 GB para la de 6 bits y 19,3 GB para la de 4 bits. Requiere memoria suficiente para el archivo más el contexto y el estado de inferencia.
- GPU recomendadas: AMD Strix Halo (memoria unificada, objetivo principal del formato ROCmFPX) y GPUs AMD con soporte Vulkan. Las mediciones de fidelidad se hicieron en una NVIDIA GB10, pero el autor indica que los archivos no han sido probados aún en hardware AMD.
- GPU de consumo: la variante de 4 bits (19,3 GB) es la más viable en GPUs de consumo con 24 GB de VRAM, siempre que se use el fork ROCmFPX.
- Despliegue: exclusivamente mediante el fork HarshaVardhan3002/ROCmFPX de llama.cpp (compilación del 7 de noviembre de 2026 o posterior). llama.cpp estándar, LM Studio, Ollama y versiones antiguas de ROCmFPX no cargan estos archivos.
- Latencia y throughput: no disponibles; el autor solicita a la comunidad que reporte velocidad y calidad en la pestaña Community.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arete-27B-Uncensored-ROCmFPX (este) | 27,3B | No disponible | Apache-2.0 | GGUF ROCmFPX (requiere fork) |
| NousResearch/Arete-27B | 27B | No disponible | Apache-2.0 | Pesos originales alineados |
| SargeDev/Arete-27B-Uncensored | 27B | No disponible | Apache-2.0 | BF16 sin cuantizar |
| Qwen3.8-27B | 27B | No disponible | Apache-2.0 | Modelo base de la familia |

El diferencial de esta publicación frente a SargeDev/Arete-27B-Uncensored es la disponibilidad de cuantizaciones ROCmFPX optimizadas para AMD, con métricas de fidelidad publicadas. Frente a cuantizaciones GGUF estándar, ofrece menor tamaño con KL comparable o mejor en 8 bits, a cambio de requerir un fork específico de llama.cpp.

## Limitaciones y advertencias

- El entrenamiento de seguridad ha sido eliminado: el modelo puede complacer solicitudes dañinas, poco éticas, ofensivas o ilegales. No debe exponerse a usuarios finales sin capas propias de moderación y seguridad.
- Los archivos no han sido probados en hardware AMD; el rendimiento y la calidad en Strix Halo están pendientes de validación por la comunidad.
- Requiere el fork ROCmFPX de llama.cpp (7 de noviembre de 2026 o posterior); las herramientas estándar no son compatibles.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La cabeza MTP de una capa está incluida pero no ha sido probada.
- Las métricas KL se midieron sobre texto general en inglés (wikitext-2), por lo que no dicen nada directo sobre razonamiento ni sobre los benchmarks del modelo original.
- La variante de 4 bits tiene una fidelidad notablemente inferior (KL 0.021, 93,6 % de coincidencia) y su receta es de una ejecución anterior (11 de noviembre), con solo una prueba corta de respuesta.
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de un modelo sin censura, la probabilidad de respuestas inventadas o inseguras puede aumentar.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal y ética del uso recae íntegramente en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Arete-27B-Uncensored-ROCmFPX
- Modelo base sin censura: https://huggingface.co/SargeDev/Arete-27B-Uncensored
- Modelo original: https://huggingface.co/NousResearch/Arete-27B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Publicación relacionada del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
