# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con arquitectura híbrida que combina atención lineal Gated DeltaNet con módulos QSA (atención con indexado disperso) y mecanismos de hiper-conexiones. El autor ha aplicado una "abliteración" (eliminación de la dirección de rechazo en las activaciones) para reducir las negativas de seguridad del modelo original, dando lugar a una variante "uncensored".

La contribución principal de esta ficha no es el modelo base, sino la receta de cuantización denominada Speed-D3, diseñada para minimizar el ancho de banda de memoria en Apple Silicon manteniendo una perplejidad cercana a la referencia. El resultado es un checkpoint de 26,73 GB que cabe en un Mac con 32 GB de memoria unificada y que, según las mediciones del autor, alcanza 47 tok/s de decodificación en un M4 Pro. El modelo está pensado exclusivamente para inferencia en el stack MLX de Apple y se distribuye bajo licencia Apache-2.0.

La relevancia actual radica en que demuestra una estrategia de cuantización selectiva por módulo (4, 6 y 8 bits según la sensibilidad de cada capa, más una tabla n-gram PLE a 2 bits) aplicada a un MoE de gran tamaño, un enfoque cada vez más común para llevar modelos de decenas de miles de millones de parámetros a hardware de consumo. No obstante, se trata de un artefacto derivado de un modelo base cuya existencia y datos de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + QSA, hiper-conexiones, tabla n-gram PLE) |
| Parametros totales | 55.518.002.048 (55,5 B) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3 B activos, sin confirmar) |
| Longitud de contexto | No disponible (el autor verifica decodificación con presupuesto QSA >2048 tokens) |
| Tipos de cuantizacion | MLX mixta: 4 bits (expertos enrutados, proyecciones DeltaNet/QSA, expertos compartidos), 6 bits (lm_head), 8 bits (hiper-conexiones, in_proj_a/b, embed_tokens), 2 bits (tabla n-gram PLE), BF16/F32 (routers, norms, conv1d, indexador QSA); group_size=64, mode=affine |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 26,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: módulos Gated DeltaNet (atención lineal con estado recurrente) combinados con QSA (atención con indexado disperso para contexto largo), además de hiper-conexiones que conectan capas de forma alternativa. Incluye una tabla n-gram PLE (probablemente un mecanismo de embedding posicional o de predicción léxica) de 20 B de entradas, que en esta cuantización se comprime a 2 bits (6,40 GB frente a 11,52 GB a 4 bits). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta ficha es la receta de cuantización Speed-D3: asignación de precisión por tipo de módulo según su sensibilidad, verificada empíricamente contra una referencia GGUF Q8_0. El autor reporta una perplejidad de 7,7882 frente a 7,2751 de la referencia, una divergencia KL media de 0,176 y un 83,35% de coincidencia en top-1. La abliteración se aplicó con una capa L20 y alpha=1,5 sobre los pesos BF16 originales, reduciendo las negativas de seguridad a 1 de 32 prompts en una prueba puntual con decodificación greedy y modo thinking desactivado.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y decodificación con modo thinking (según la referencia del autor a "thinking off" en sus pruebas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible.
- Capacidades multilingües limitadas a en y zh según los metadatos.
- Visión: no en esta variante (el autor ofrece una versión VL separada con encoder BF16 de 0,89 GB).
- Modo "uncensored": reducción de rechazos de seguridad mediante abliteración, no un modo separado.
- Inferencia optimizada para Apple Silicon vía MLX, incluida decodificación de contexto largo con presupuesto QSA.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 32 GB de memoria unificada y ofrece 47 tok/s de decodificación en M4 Pro, lo que permite mantener conversaciones fluidas sin conexión a servicios en la nube.
- Procesamiento de documentos largos en chino e inglés: la atención QSA con presupuesto verificada para más de 2048 tokens permite resumir y extraer información de textos extensos en ambos idiomas.
- Investigación sobre alineación y seguridad: la variante abliterada sirve como contraste para estudiar el comportamiento de rechazo frente al modelo original, con una tasa medida del 3,1% en la prueba del autor.
- Generación de contenido creativo sin filtros: útil en entornos de escritura asistida donde las negativas del modelo base resultan obstructivas, siempre bajo revisión humana.
- Prototipado de pipelines de razonamiento en local: el checkpoint MLX se integra con mlx-lm y permite iterar sobre prompts y cadenas de razonamiento sin coste de API.
- Evaluación comparativa de cuantizaciones: la familia Speed-D3 incluye variantes GGUF, MLX y de 12 GB, lo que facilita estudios de degradación perplejidad-tamaño sobre el mismo modelo base.
- Despliegue en estaciones de trabajo Apple para tareas internas de análisis de texto: el formato MLX aprovecha la memoria unificada y evita la copia de pesos a VRAM dedicada.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 Pro con mlx-lm estándar, sobre WikiText-2 (chunks 0-19, c=512, 5100 tokens evaluados) frente a referencia GGUF Q8_0 abliterada (ppl_ref=7,2751):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Memoria MLX pico | 27,73 GB |
| Tiempo de primera carga | 7,83 s |
| Perplejidad (PPL) | 7,7882 |
| KL media vs referencia | 0,176094 |
| Coincidencia top-1 | 83,35% |
| Prefill (512 tokens) | 657,31 tok/s |
| Decodificacion (128 tokens) | 47,02 tok/s |
| Prueba de contexto largo | Superada (decodificacion con presupuesto QSA >2048) |
| Tasa de rechazo (32 prompts, greedy) | 1/32 (3,1%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,73 GB de pico según el autor; se recomienda un equipo con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M-series con 32 GB o más (M4 Pro medido). No es compatible con CUDA ni con GPUs NVIDIA/AMD convencionales por el formato MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 32 GB o superior; no en GPUs dedicadas de 24 GB.
- Opciones de despliegue: mlx-lm (stock), mlx (librería), y variantes GGUF del mismo autor para llama.cpp si se prefiere ese stack.
- Latencia y throughput: 657 tok/s de prefill y 47 tok/s de decodificación en M4 Pro; primera carga en 7,83 s.
- Almacenamiento: 26,7 GB para el checkpoint safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Decodificacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (SpeedD3-Fast-MLX) | 55,5 B totales | No disponible | 7,7882 | 47,0 tok/s (M4 Pro) | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | 55,5 B totales | No disponible | 7,52 | 43,8 tok/s (M4 Pro) | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 55,5 B totales | No disponible | 7,79 | 55,6 tok/s (llama.cpp) | Apache-2.0 | GGUF |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 55,5 B (192 expertos) | No disponible | 9,89 (EN) / 12,76 (ZH) | 53,2 tok/s | Apache-2.0 | GGUF |

La comparativa se limita a variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado de un base no verificado en la información disponible: no hay documentación sobre el entrenamiento, los datos ni la evaluación estándar de Qwen4-35B-A3B.
- La abliteración reduce los rechazos de seguridad, lo que puede producir contenido dañino, sesgado o inexacto; el autor lo etiqueta explícitamente como "research use only".
- La tasa de rechazo del 3,1% se midió sobre solo 32 prompts con decodificación greedy, una muestra insuficiente para caracterizar el comportamiento de seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica publicada.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada; la verificación del autor solo cubre más de 2048 tokens.
- La cuantización mixta introduce una divergencia medible (KL 0,176, top-1 83,35%) respecto a la referencia Q8_0; no es un modelo lossless.
- Exclusivo para Apple Silicon vía MLX; no se puede ejecutar en CUDA sin recurrir a las variantes GGUF.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante abliterada puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- El repositorio tiene 0 likes y 629 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Variante VL (visión): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante Balanced VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante 12 GB IQ2XXS: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Referencia GGUF Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
