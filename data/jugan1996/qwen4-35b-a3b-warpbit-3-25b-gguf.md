# Jugan1996/Qwen4-35B-A3B-WarpBit-3.25b-GGUF

## Resumen

Qwen4-35B-A3B-WarpBit-3.25b-GGUF es una cuantización de 3,25 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Jugan1996 en Hugging Face. La cuantización la produce la tecnología WarpBit de Lishu Technologies y reduce un checkpoint BF16 de aproximadamente 105,6 GiB a 25,20 GiB en disco, con un pico de VRAM en GPU de 15,74 GiB. El modelo es un transformer MoE (Mixture of Experts) con 35B de parámetros totales y 3B activos por token, que acepta entradas de texto e imagen (pipeline `image-text-to-text`).

El atractivo principal es que permite ejecutar un modelo multimodal MoE de 35B en una GPU de consumo de 16–24 GB, manteniendo una fidelidad alta respecto al BF16 original: 98,0 % de acuerdo Top-1 en código, 92,5 % en GSM8K y 84,15 % en HumanEval. El repositorio incluye la torre de visión (`mmproj`) de 480 MiB y el backbone de lenguaje/MoE en un único GGUF, por lo que el modelo puede procesar imágenes (OCR, gráficos, conteo, relaciones espaciales) además de texto.

Es relevante ahora porque demuestra que la cuantización extrema (~3,25 bpw) sobre arquitecturas MoE multimodales es viable en hardware de consumo sin sacrificar demasiado rendimiento, gracias a técnicas como el offload de la tabla PLE por mmap en RAM de host y kernels nativos de GPU. El modelo está licenciado bajo Apache 2.0 y se distribuye en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Multimodal: torre de visión + backbone de lenguaje/MoE) |
| Parametros totales | 35B (backbone lenguaje/MoE); ~56B contando tabla PLE (20,5B), vocabulario (1,0B) y visión (0,45B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (validación de PPL realizada a 2048 tokens) |
| Tipos de cuantizacion | WarpBit 3,25 bpw (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone `~25,20 GiB` + `mmproj` `~480 MiB`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE que activa 3B parámetros por token de un total de 35B. Incluye una torre de visión compañera (`mmproj`) de 480 MiB que permite procesar imagen y texto conjuntamente. La cuantización WarpBit opera a 3,25 bits por peso, reduciendo el peso en disco de ~105,6 GiB a 25,20 GiB (-76,1 %). Una particularidad técnica es que el contador automático de parámetros de Hugging Face reporta 56B porque suma todos los tensores del repositorio, incluida la tabla PLE N-gram de la capa 1 (20,5B), que se mapea en memoria (mmap) en RAM de host con coste cero de VRAM.

El autor no proporciona datos detallados sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), pero sí publica métricas de fidelidad frente al BF16 original: acuerdo Top-1 de 98,0 % en código, 91,6 % en matemáticas, 86,3 % en ciencia y 84,9 % en WikiText-2, con una media de 90,22 %. La perplejidad en validación a 2048 de contexto fue 7,55 (BF16) frente a 7,82 (WarpBit, +3,48 %). El runtime WarpBit está diseñado para ejecutar kernels nativos de GPU sin fallbacks de slow-path (`fallback_launches = 0`, `hot_path_mallocs = 0`).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático (GSM8K 92,5 %) y generación de código (HumanEval 84,15 %).
- Capacidades multimodales: lectura de texto en imágenes (OCR), interpretación de gráficos de barras, conteo de objetos y razonamiento sobre relaciones espaciales.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`).
- Soporte multimodal mediante torre de visión incluida (`mmproj`), con coincidencia de siguiente token del 100 % frente a BF16 en las cuatro tareas visuales verificadas.
- Ejecución en GPU de consumo (16–24 GB) con decodificación a 27,07 tok/s en NVIDIA L4.
- Compatibilidad con runtimes GGUF (llama.cpp y derivados) y endpoints compatibles según los tags del Hub.
- No se indica explícitamente soporte de tool calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- **Asistente multimodal local en GPU de consumo**: ejecutar el modelo en una RTX 4090 o L4 (24 GB) con pico de VRAM de 15,74 GiB para responder preguntas sobre imágenes (capturas, diagramas, gráficos) sin depender de la nube.
- **OCR y extracción de datos de documentos**: el modelo lee texto dentro de imágenes (verificado con coincidencia del 100 % en extracción de código de una imagen) y puede extraer campos estructurados de facturas, tickets o formularios.
- **Análisis de gráficos e informes**: interpretación de gráficos de barras y lectura de valores pico (verificado: lectura del pico `B / 78`) para resumir informes visuales.
- **Generación de código asistida**: con HumanEval de 84,15 % y acuerdo del 98 % con BF16 en tareas de código, es adecuado para autocompletado y generación de funciones en entornos de desarrollo offline.
- **Tutoring matemático**: con GSM8K de 92,5 % (4-shot, N=200), sirve para resolver y explicar problemas aritméticos paso a paso en aplicaciones educativas.
- **Percepción espacial para robótica o automatización ligera**: el modelo distingue relaciones espaciales (izquierda/derecha) y cuenta objetos (3 círculos rojos, 2 cuadrados azules), útil para verificación visual en pipelines de inspección.
- **Despliegue en portátiles o estaciones con GPU AMD/NVIDIA**: el runtime WarpBit soporta Windows/Linux con RTX 20/30/40/50 y AMD RX 7000/9000, lo que permite inferencia local con ~10,1 GiB de RAM de host adicional por mmap.

## Benchmarks y rendimiento

Evaluaciones ejecutadas en NVIDIA L4 (24 GB) con `lm-evaluation-harness`:

| Benchmark | Configuracion / tamano | Resultado | Stderr |
|---|---|---|---|
| GSM8K | 4-shot, subconjunto fijo (N=200) | 92,50 % | ±1,87 % |
| HumanEval | 0-shot, conjunto completo (N=164) | 84,15 % | ±2,86 % |
| ARC-Challenge | 0-shot, conjunto completo (N=1.172) | 59,98 % (acc_norm) | ±1,43 % |
| GPQA-Diamond | 0-shot, conjunto completo (N=198) | 41,41 % | ±3,51 % |
| MMLU-Pro | 5-shot, subconjunto fijo (N=420) | 46,90 % | ±2,44 % |
| WikiText-2 PPL | Conjunto completo no solapado (297.047 tokens) | 7,70 (8×2048: 6,27) | — |

Fidelidad directa frente a BF16 (Top-1 en 4 dominios): Código 98,0 %, Matemáticas 91,6 %, Ciencia 86,3 %, WikiText-2 84,9 %; media 90,22 %. Perplejidad en validación a 2048 de contexto: 7,55 (BF16) frente a 7,82 (WarpBit, +3,48 %).

Rendimiento medido en NVIDIA L4 (24 GB):

| Metrica | Valor |
|---|---|
| Pico de VRAM en GPU | 15,74 GiB (15,35 GiB modelo/runtime + 0,39 GiB workspace estático) |
| Residencia en RAM de host | ~10,08 GiB (mmap de la tabla PLE) |
| Decodificación single-stream (M=1, CUDA Graph) | 27,07 tok/s (36,94 ms/tok); grafo puro 28,90 tok/s |
| Prefill (512 / 2048 tokens) | 903,3 tok/s (0,57 s) · 1.493,3 tok/s (1,37 s) |

## Requisitos de hardware

- **VRAM estimada**: 15,74 GiB de pico en GPU (modelo/runtime + workspace) más ~10,08 GiB de RAM de host por el mmap de la tabla PLE.
- **GPU recomendadas**: NVIDIA L4 (24 GB, medida), GPUs de 16–24 GB en general. El runtime WarpBit soporta RTX 20/30/40/50 y AMD RX 7000/9000 en Windows (`.dll`) y Linux (`.so`).
- **Cabe en GPU de consumo**: sí, en tarjetas de 16 GB o superiores (el propio autor lo etiqueta como `consumer-gpu`).
- **Opciones de despliegue**: GGUF con runtimes compatibles (llama.cpp y derivados); el repositorio incluye el `mmproj` para la parte de visión. Tags de endpoints compatibles.
- **Latencia y throughput**: 27,07 tok/s de decodificación single-stream en L4; prefill de 903,3 tok/s (512 tokens) y 1.493,3 tok/s (2048 tokens).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los datos de fidelidad del propio autor comparan la cuantización WarpBit 3,25 bpw con el modelo original Qwen4-35B-A3B en BF16 (98,0 % código, 91,6 % matemáticas, 86,3 % ciencia, 84,9 % WikiText-2; media 90,22 %), pero no con otros modelos de la misma categoría.

| Aspecto | Qwen4-35B-A3B WarpBit 3,25b | Qwen4-35B-A3B BF16 |
|---|---|---|
| Parametros (backbone) | 35B totales / 3B activos | 35B totales / 3B activos |
| Formato | GGUF (3,25 bpw) | BF16 |
| Tamano en disco | 25,20 GiB (+480 MiB mmproj) | ~105,6 GiB |
| VRAM pico | 15,74 GiB | no disponible |
| Fidelidad vs BF16 | 90,22 % media Top-1 4 dominios | referencia |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos en la información disponible; deben considerarse los del modelo base Qwen4-35B-A3B.
- **Alucinación**: no se aportan evaluaciones de tasa de alucinación; al ser una cuantización a 3,25 bpw, existe degradación de perplejidad del +3,48 % frente a BF16.
- **Contexto**: la longitud máxima de contexto no está documentada; las pruebas de perplejidad se hicieron a 2048 tokens.
- **Idiomas**: la lista de idiomas soportados figura como no disponible; no se garantiza comportamiento multilingüe más allá de lo que herede del modelo base.
- **Métricas de subconjunto**: GSM8K (N=200) y MMLU-Pro (N=420) son evaluaciones sobre subconjuntos fijos, no sobre el conjunto completo, lo que introduce mayor incertidumbre.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la tecnología WarpBit por separado.
- **Requisitos de memoria adicional**: además de la VRAM, el despliegue necesita ~10,08 GiB de RAM de host para el mmap de la tabla PLE; entornos con poca RAM pueden degradar el rendimiento.
- **Repositorio con cero descargas y cero likes**: el modelo es de reciente publicación (creado el 2027-01-01), lo que implica poca validación comunitaria.
- **Confusión de parámetros en el Hub**: el contador automático muestra 56B parámetros, cuando el backbone activo es de 35B; debe tenerse en cuenta al estimar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-3.25b-GGUF
- Repositorio WarpBit de Lishu Technologies: https://github.com/Lishu-Technologies/WarpBit
- Matriz de soporte de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE_SUPPORT.md
- Licencia del repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/LICENSE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
