# hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF

## Resumen

`gemma-4-26B-A4B-it-Uncensored-GGUF` es una cuantización en formato GGUF del modelo Gemma 4 26B-A4B instruction-tuned de Google DeepMind, publicada por el usuario hletrd. El modelo base es un mixture-of-experts (MoE) multimodal de 25.233.142.046 parámetros totales con aproximadamente 4B parámetros activos, capaz de procesar texto e imagen y generar texto. Esta variante destaca por aplicar un proceso de abliteration que elimina los mecanismos de rechazo del modelo original: la tasa de rechazo en HarmBench cae del 95,0% al 2,0%, manteniendo la seguridad en XSTest en un 0,0% de rechazo indebido y en Alpaca en un 2,0%.

El repositorio ofrece múltiples niveles de cuantización (desde `Q8_0` de 26,9 GB hasta `IQ2_M` de 10,5 GB) con métricas de divergencia KL y acuerdo Top-1 frente a la referencia BF16 abliterada, lo que permite ajustar la relación calidad-memoria según el hardware disponible. Se distribuye con archivos `mmproj` separados (BF16 y Q8_0) para la entrada de imagen mediante `llama.cpp`.

Es relevante ahora porque combina un modelo MoE multimodal de última generación con una versión sin filtros de rechazo y una batería completa de cuantizaciones listas para desplegar en GPU de 24 GB o superiores, con contexto de hasta 64K en configuraciones prácticas de 32 GB y más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) multimodal, text e image input |
| Parámetros totales | 25.233.142.046 (~25,2B) |
| Parámetros activos | ~4B (indicado por el sufijo A4B) |
| Longitud de contexto | Hasta 256K en la familia Gemma 4; 32K recomendado con Q5_K_XL (24 GB) y 64K con Q8_0 (32 GB+) |
| Tipos de cuantización | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M; mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible en esta ficha; la familia Gemma 4 declara soporte multilingüe en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj separados para imagen |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura Mixture-of-Experts multimodal que procesa texto e imagen como entrada (con soporte nativo de vídeo y audio en otras variantes de la familia). La ficha indica que el modelo derive de la versión instruction-tuned oficial y que se aplicó un proceso de abliteration para reducir los rechazos en HarmBench del 95,0% (190/200) al 2,0% (4/200), manteniendo el 0,0% de rechazo en XSTest y el 2,0% en Alpaca sobre casos seguros.

Las cuantizaciones se generaron con `imatrix` y se evaluaron en una NVIDIA GB10 con `llama.cpp` (`-ngl 99`) sobre WikiText-2, chat nativo y texto retenido frente a la referencia BF16 abliterada. Los benchmarks estándar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) se midieron sobre el modelo BF16 con el modo de razonamiento desactivado y dentro de la plantilla de chat. La familia Gemma 4 introduce modos de razonamiento configurables y soporte nativo de `system` role; el detalle de datos de entrenamiento (tokens, composición, RLHF/DPO) no está disponible en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modos de razonamiento configurables.
- Entrada multimodal de imagen con soporte de relación de aspecto y resolución variables.
- Codificación y soporte nativo de function calling, orientado a agentes autónomos.
- Razonamiento multi-paso y uso de herramientas en pipelines agénticos.
- Capacidades multilingües de la familia Gemma 4 (más de 140 idiomas declarados).
- Soporte nativo de rol `system` para prompts estructurados.
- Modo de razonamiento activable o desactivable (los benchmarks citados se midieron con reasoning off).
- Inferencia con `llama-server` (con `--jinja`), `llama-mtmd-cli` y `llama.cpp` general.

## Casos de uso

- Atención al cliente automatizada: conversaciones de varios turnos con contexto de 32K-64K usando `llama-server`, adecuado por su soporte de chat nativo y system prompt estructurado.
- Pipelines de código en producción: integración en agentes de desarrollo con function calling nativo, aprovechando la mejora en benchmarks de programación de Gemma 4.
- Procesamiento de documentos con imágenes: OCR y comprensión de capturas o formularios mediante `llama-mtmd-cli` con el `mmproj` BF16 o Q8_0.
- Investigación y evaluación de seguridad: uso de la variante abliterada para estudiar comportamiento de modelos sin mecanismos de rechazo, midiendo tasas de rechazo en HarmBench, XSTest y Alpaca.
- Despliegue en estaciones de trabajo compactas: el archivo `Q5_K_XL` (19,7 GB) con 32K de contexto encaja en GPUs consumer de 24 GB.
- Servidores con memoria limitada: las cuantizaciones IQ4_XS, IQ3_M e IQ2_M permiten ejecutar el modelo en entornos con 10-16 GB, aunque con pérdida de calidad documentada (KL y Top-1) que debe evaluarse.
- Prototipado local de agentes sobre datos sensibles sin conexión: uso de pesos GGUF en `llama.cpp` con `-ngl 99` y cuantización Q8_0 en GPUs de 32 GB o más.

## Benchmarks y rendimiento

Calidad de cuantización frente a la referencia BF16 abliterada (medida en NVIDIA GB10, llama.cpp):

| Cuantización | Tamaño | Mean KL | Chat KL | Top-1 |
|---|---:|---:|---:|---:|
| Q8_0 | 26,860 GB | 0,6985 | 0,4369 | 78,00% |
| Q6_K_XL | 23,086 GB | 0,7492 | 0,4448 | 76,91% |
| Q5_K_XL | 19,718 GB | 0,8876 | 0,5645 | 74,73% |
| Q4_K_XL | 17,242 GB | 1,2124 | 0,8880 | 69,69% |
| Q4_K_M | 16,796 GB | 1,4613 | 1,0752 | 65,17% |
| IQ4_XS | 13,918 GB | 1,9382 | 1,4714 | 60,22% |
| IQ3_M | 12,393 GB | 2,7268 | 2,1999 | 53,04% |
| Q2_K_XL | 10,787 GB | 3,5576 | 2,9771 | 49,28% |
| IQ2_M | 10,476 GB | 4,0127 | 3,7772 | 42,97% |

Tasa de rechazo tras la abliteration:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| google/gemma-4-26B-A4B-it | 95,0% (190/200) | 0,0% (0/50) | 2,5% |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% |

Benchmarks estándar medidos sobre BF16, razonamiento desactivado y dentro de la plantilla de chat:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 81,06% | 95,22% | 66,64% | 61,83% | 88,91% |
| Uncensored | 80,75% | 95,45% | 66,38% | 62,08% | 88,54% |

La ficha advierte que estos resultados no son directamente comparables con otras tarjetas de la serie que evalúan en texto plano.

## Requisitos de hardware

- VRAM estimada: 10,5-13,9 GB para IQ2_M/IQ4_XS (con pérdidas notables de calidad); 16,8-19,7 GB para Q4_K_M/Q5_K_XL; 26,9 GB para Q8_0.
- GPU recomendadas: NVIDIA GB10 (usada para las métricas de cuantización), GPUs de 24 GB (RTX 4090, A10, L4) para Q5_K_XL con 32K de contexto, GPUs de 32 GB o más (A100 40/80 GB, H100) para Q8_0 con 64K.
- Encaje en consumer GPU: sí, en GPUs de 24 GB con Q5_K_XL y contexto de 32K; en GPUs de 32 GB o más con Q8_0 y 64K.
- Opciones de despliegue: `llama-server` con `--jinja -ngl 99 -c 16384`, `llama-mtmd-cli` para multimodal con `--mmproj`, y `llama.cpp` en general; también compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de modelos comparables (parámetros, contexto, rendimiento, licencia) en la información proporcionada para construir una comparativa fiable. Los únicos puntos de referencia disponibles son el propio modelo base `google/gemma-4-26B-A4B-it` (licencia Apache 2.0, instrucción-tuned, tasa de rechazo en HarmBench del 95,0%) y la versión BF16 abliterada `hletrd/gemma-4-26B-A4B-it-Uncensored`, que sirve de referencia de calidad para las cuantizaciones.

## Limitaciones y advertencias

- La abliteration reduce los rechazos en HarmBench del 95,0% al 2,0%, con el riesgo asociado de generar contenido dañino o inapropiado en producción; debe evaluarse antes de desplegar en aplicaciones abiertas.
- La ficha elimina puntuaciones KL del BF16 sin censura frente al original el 2026-12-28 porque se midieron en textos de prueba incorrectos.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M) degradan significativamente la calidad, con Top-1 de acuerdo de 42,97%-60,22%; están destinadas a entornos con memoria limitada.
- Los benchmarks estándar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) se midieron sobre BF16, no sobre los archivos GGUF de este repositorio.
- No debe usarse la puntuación en HellaSwag o ARC-Challenge para comparar con otras tarjetas que evalúan en texto plano, según el propio autor.
- La lista de idiomas soportados no está disponible en la ficha concreta; la información de la familia Gemma 4 declara más de 140 idiomas, pero no se especifica qué idiomas cubre esta variante.
- La licencia declarada es Apache 2.0, heredada del proyecto Gemma 4; debe comprobarse el archivo LICENSE y NOTICE del repositorio antes de uso comercial.
- El tamaño del repositorio (153,7 GB) indica la presencia de múltiples cuantizaciones y archivos multimodales; la descarga completa no es necesaria para ejecutar una sola configuración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pesos BF16 sin censura: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4 (Apache 2.0): https://ai.google.dev/gemma/docs/gemma_4_license
- BENCHMARKS.md y accuracy-by-size.csv: enlaces relativos dentro del propio repositorio
