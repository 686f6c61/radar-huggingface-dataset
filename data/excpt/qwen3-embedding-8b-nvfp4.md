# excpt/Qwen3-Embedding-8B-NVFP4

## Resumen

excpt/Qwen3-Embedding-8B-NVFP4 es una versión cuantizada a 4 bits (W4A4) del modelo de embeddings Qwen3-Embedding-8B de Qwen, publicada por el usuario excpt. La cuantización emplea el formato NVFP4 (coma flotante de 4 bits nativo de las GPU NVIDIA Blackwell) mediante GPTQ con la herramienta llm-compressor 0.15, reduciendo los pesos en memoria de 14,11 GiB (FP16) a 4,81 GiB y el tamaño del repositorio a 5,2 GB.

El modelo mantiene la funcionalidad del original: generación de embeddings de texto para tareas de recuperación y búsqueda semántica, con el mismo tokenizador, prompts y formato de instrucciones. Su relevancia radica en que permite desplegar un modelo de embeddings de 8B parámetros en una GPU consumer Blackwell (RTX PRO 4000, 24 GB) con un throughput medido de 20.160 tokens/s, más del triple que la versión de 16 bits.

La ficha se centra en la versión cuantizada; los detalles arquitectónicos del modelo base no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-Embedding-8B, transformer) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones a 4 bits, grupos de 16 con escala FP8, ~4,5 bits por peso) mediante GPTQ |
| Idiomas soportados | no disponibles (el modelo base es multilingüe según Qwen; pruebas de la cuantización solo en alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `nvfp4-pack-quantized`, librería compressed-tensors) |

## Arquitectura y entrenamiento

La cuantización se realizó con llm-compressor 0.15 aplicando `GPTQModifier(targets="Linear", scheme="NVFP4")` sobre el modelo base Qwen/Qwen3-Embedding-8B. Se calibró con 726 muestras de texto público (Wikipedia en diez idiomas, listas y consultas de búsqueda), sin datos privados. No se aplicó fine-tuning ni se modificaron el tokenizador ni la configuración del modelo original.

El formato NVFP4 agrupa los valores en bloques de 16 con una escala FP8 por grupo, lo que da aproximadamente 4,5 bits por peso. La inferencia requiere un runtime que soporte `nvfp4-pack-quantized`, como vLLM; la ganancia de velocidad solo se materializa en chips con soporte nativo NVFP4 (Blackwell). El pipeline declarado es `feature-extraction`, orientado a generar embeddings de texto.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información (pipeline feature-extraction).
- Compatible con text-embeddings-inference y endpoints_compatible.
- Se usa exactamente igual que el modelo original: mismos prompts, mismo formato de instrucciones y misma salida.
- Soporte de despliegue en vLLM con `--runner pooling` (probado con vLLM 0.24.0 y 0.35).
- Capacidades multilingües heredadas del modelo base (no verificadas en la cuantización; las pruebas se hicieron solo con alemán).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Búsqueda semántica en producción: el modelo genera embeddings para indexar y recuperar pasajes; en la prueba con GermanQuAD (2.204 preguntas sobre 474 pasajes de Wikipedia) el pasaje correcto quedó primero en el 92,2 % de los casos, igual que la versión de 16 bits.
- Despliegue en GPU consumer: con 4,81 GiB de pesos en memoria cabe en una RTX PRO 4000 Blackwell de 24 GB, permitiendo servir un modelo de embeddings de 8B en hardware de gama media.
- Sistemas RAG de alto rendimiento: el throughput medido de 20.160 tokens/s frente a 6.620 tokens/s del original reduce el coste de indexación de grandes corpus.
- Recuperación multilingüe: al heredar el multilingüismo del modelo base, puede usarse para búsqueda entre idiomas, aunque la cuantización solo se validó con texto alemán.
- Re-ranking y búsqueda por similitud: la similitud coseno de los vectores cuantizados respecto a los de 16 bits es de 0,980, suficiente para mantener la precisión de recuperación (99,4 % en top 10).
- Integración en pipelines con vLLM: el modelo se sirve con `vllm serve excpt/Qwen3-Embedding-8B-NVFP4 --runner pooling` y es compatible con endpoints estándar de text-embeddings-inference.

## Benchmarks y rendimiento

Prueba: 2.204 preguntas en alemán sobre 474 pasajes de Wikipedia (GermanQuAD), consultas sin instrucción, primeras 1.024 dimensiones. Hardware: una RTX PRO 4000 Blackwell (24 GB), vLLM 0.24.0.

| Version | Similitud con vectores de 16 bits | Pasaje correcto primero | En top 10 | Tokens/s | Pesos en memoria |
|---|---|---|---|---|---|
| Original, 16 bits | 1 | 92,1 % | 99,2 % | 6.620 | 14,11 GiB |
| FP8 (convertido por vLLM al cargar) | 0,996 | 91,8 % | 99,3 % | 12.510 | 7,93 GiB |
| Esta versión (NVFP4) | 0,980 | 92,2 % | 99,4 % | 20.160 | 4,81 GiB |

La dispersión de la prueba es de aproximadamente 0,6 puntos, por lo que las tres versiones son equivalentes en precisión de búsqueda.

## Requisitos de hardware

- VRAM estimada: 4,81 GiB de pesos en memoria; el repositorio ocupa 5,2 GB.
- GPU recomendadas: NVIDIA Blackwell con soporte nativo NVFP4 (probado en RTX PRO 4000 Blackwell de 24 GB). En GPU sin soporte NVFP4 el modelo funciona, pero más lento.
- Cabe en GPU consumer Blackwell; no se documenta compatibilidad con GPU consumer no Blackwell.
- Opciones de despliegue: vLLM (`--runner pooling`, probado con 0.24.0 y 0.35) y text-embeddings-inference (tag `text-embeddings-inference`).
- Latencia y throughput: 20.160 tokens/s medidos en RTX PRO 4000 Blackwell con vLLM 0.24.0, frente a 6.620 tokens/s del original de 16 bits.

## Comparativa con modelos similares

| Modelo | Cuantización | Pesos en memoria | Tokens/s | Pasaje correcto primero | Licencia |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B original | 16 bits | 14,11 GiB | 6.620 | 92,1 % | Apache 2.0 |
| Qwen3-Embedding-8B FP8 | FP8 | 7,93 GiB | 12.510 | 91,8 % | Apache 2.0 |
| excpt/Qwen3-Embedding-8B-NVFP4 | NVFP4 W4A4 | 4,81 GiB | 20.160 | 92,2 % | Apache 2.0 |

No se dispone de datos de otros modelos de embeddings comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runtime que lea el formato `nvfp4-pack-quantized`, como vLLM; no es compatible con runtimes que no soporten compressed-tensors NVFP4.
- La ganancia de velocidad solo se obtiene en chips con soporte nativo NVFP4 (Blackwell); en otras GPU funciona pero más lento.
- Todas las pruebas usaron textos de unos cientos de tokens; las entradas largas no se han probado.
- Las pruebas se realizaron solo con texto alemán; el rendimiento en otros idiomas no está verificado.
- La similitud con los vectores de 16 bits es de 0,980, no idéntica; puede haber diferencias menores en aplicaciones sensibles a la precisión numérica.
- Licencia Apache 2.0, igual que el modelo original, sin restricciones adicionales conocidas para uso comercial.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/excpt/Qwen3-Embedding-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
