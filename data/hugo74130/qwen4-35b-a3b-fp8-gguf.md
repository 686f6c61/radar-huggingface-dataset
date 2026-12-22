# hugo74130/Qwen4-35B-A3B-FP8-GGUF

## Resumen

Qwen4-35B-A3B-FP8-GGUF es una conversión comunitaria a formato GGUF del modelo Qwen4-35B-A3B en su variante FP8 oficial, publicada por el usuario hugo74130. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 56.408.934.273 parámetros totales en pesos y 35B de parámetros nominales, orientado a generación de texto conversacional. El repositorio no es un modelo entrenado desde cero, sino una referencia de cuantización que incluye el propio modelo en FP8, una importance matrix (imatrix) y estadísticas de segundo orden para GPTQ.

Su relevancia radica en que facilita la re-cuantización del modelo base a formatos más ligeros (Q2, Q3, miFP4) sin pasar por un intermedio de 16 bits, partiendo directamente del release FP8 oficial de Qwen. El repositorio ocupa 71,3 GB e incluye el modelo dividido en dos partes de 65,2 GB, la imatrix de 0,4 GB y el directorio de momentos de 5,7 GB. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; incluye capa MTP |
| Parametros totales | 56.408.934.273 (pesos completos segun metadatos del Hub); 35B nominales en la denominacion |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en expertos enrutados y tabla N-gram; F32 en el resto; imatrix para calibracion; estadisticas para GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos partes) + imatrix GGUF + directorio `moments/` en formato propio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parámetros nominales y 3B activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso equivalente. La conversión mantiene la capa MTP (multi-token prediction) y excluye la torre de visión, por lo que el resultado es exclusivamente texto.

En cuanto a la cuantización, los expertos enrutados se almacenan en FP8 (E4M3) con una escala por fila. El release oficial de Qwen utiliza una escala por bloque de 128×128, que GGUF no puede representar, por lo que los pesos se re-codificaron; este segundo redondeo FP8 introduce un error relativo aproximado del 2,6% sobre esos pesos. La tabla N-gram también está en FP8 y el resto de tensores en F32, convertidos desde los pesos BF16 del release. La imatrix se calibró con 150 fragmentos de 2.048 tokens sobre datos de chat, código y llamadas a herramientas. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en formato de chat.
- Razonamiento y generación de código, según la calibración de la imatrix (chat, código y tool calls).
- Soporte de tool calling / function calling, inferido del conjunto de calibración.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Capa MTP incluida en la conversión.
- Sin capacidades de visión: el repositorio es solo texto.
- No se documentan capacidades de agentes, modo thinking ni audio en la información disponible.

## Casos de uso

- Re-cuantización a formatos ligeros: el repositorio sirve como entrada directa para `llama-quantize` con `--allow-requantize`, permitiendo generar variantes Q2/Q3/miFP4 sin pasar por un intermedio de 16 bits y reduciendo el error acumulado de conversión.
- Despliegue en servidores con VRAM amplia: el modelo FP8 en dos partes (65,2 GB) puede servirse con llama.cpp o vLLM en GPUs de 80 GB (A100/H100) para inferencia de texto con calidad cercana al release oficial.
- Calibración de cuantizaciones propias: la imatrix incluida (150 fragmentos de 2.048 tokens sobre chat, código y tool calls) permite reproducir el proceso de cuantización con el mismo conjunto de calibración y comparar KLD frente a esta referencia.
- Investigación en cuantización GPTQ: el directorio `moments/` (5,7 GB) contiene los segundos momentos de las entradas de los expertos, utilizables con la herramienta GPTQ del autor para estudiar el redondeo de pesos.
- Evaluación de degradación por cuantización: al ser la referencia frente a la que se miden los KLD de las cuantizaciones del autor, permite comparar la pérdida de calidad de distintas precisiones sobre un mismo baseline.
- Integración en pipelines de generación de texto con endpoints compatibles: el tag `endpoints_compatible` indica que el formato GGUF puede servirse en infraestructuras compatibles con endpoints de inferencia de texto.
- Generación de código y llamadas a herramientas: el modelo base y la calibración están orientados a código y tool calls, adecuado para asistentes de programación en entornos con recursos de GPU suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo FP8 ocupa 65,2 GB, por lo que se requiere al menos ~70 GB de VRAM para cargarlo completo; las cuantizaciones derivadas (Q2/Q3/miFP4) reducen sustancialmente este requisito, aunque no se publican cifras exactas en la información disponible.
- GPU recomendadas: A100 80 GB o H100 80 GB para el FP8 completo; GPUs consumer (RTX 4090 de 24 GB) solo serían viables con cuantizaciones agresivas (Q2/Q3) mediante offload, sin datos confirmados.
- Cabe en consumer GPU: no disponible con certeza; el FP8 completo no cabe en una RTX 4090.
- Opciones de despliegue: llama.cpp (con `--allow-requantize` para re-cuantizar), y servidores compatibles con GGUF/endpoints; el directorio `moments/` solo lo lee la herramienta GPTQ propia del autor, no llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B nominales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8 (oficial) | 35B nominales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8-GGUF (este) | 56.408.934.273 en pesos | no disponible | Apache 2.0 | Hugging Face (hugo74130) |

El modelo base y su release FP8 oficial son las alternativas directas; este repositorio se diferencia por ofrecer el formato GGUF con imatrix y estadísticas para GPTQ, a costa de un segundo redondeo FP8 con ~2,6% de error relativo en los expertos. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La re-codificación de escalas FP8 (de bloques 128×128 a una escala por fila) introduce un error relativo aproximado del 2,6% en los pesos de los expertos enrutados.
- El directorio `moments/` usa un formato propio que solo lee la herramienta GPTQ del autor; llama.cpp no lo utiliza.
- El modelo es solo texto: no incluye la torre de visión del modelo base.
- Es una conversión comunitaria no afiliada ni respaldada por Qwen; la fiabilidad depende del proceso del autor.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Para uso en producción se recomienda validar la calidad frente al release oficial, ya que los KLD publicados se miden contra este archivo y no contra el original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugo74130/Qwen4-35B-A3B-FP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantización miFP4 v2: https://huggingface.co/hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF
- Cuantizaciones Q3/Q2 GPTQ-GGUF: https://huggingface.co/hugo74130/Qwen4-35B-A3B-GPTQ-GGUF
