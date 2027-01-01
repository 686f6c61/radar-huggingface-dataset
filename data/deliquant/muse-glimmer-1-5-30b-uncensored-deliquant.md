# DELIQuant/Muse-Glimmer-1.5-30B-Uncensored-DELIQuant

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-DELIQuant es una versión cuantizada a precisión mixta estática del modelo multimodal de visión y lenguaje Muse-Glimmer-1.5-30B-Uncensored, un transformer denso de 29.6B parámetros con decodificador de texto de 52 capas y un codificador visual ViT de 1.92B parámetros y 50 capas. El checkpoint lo publica DELIQuant, que aplica su método propietario DELIQuant (análisis estático del espacio de pesos sin datos de calibración ni entrenamiento) sobre la variante agresiva sin censura de HauhauCS, a su vez derivada de la familia meta-models/Muse-Glimmer-1.5-30B.

El modelo resuelve el problema práctico de ejecutar un VLM denso de casi 30B parámetros en una sola GPU de 16 GB de VRAM con la totalidad del codificador visual incluida, sin offloading a CPU. El repositorio ocupa 13.84 GiB frente a los 55.46 GiB del BF16 original (una reducción del 75.04%), con una media de 3.99 bits por peso en el conjunto del modelo y 3.91 bits por peso en el decodificador de texto.

Su relevancia radica en que demuestra que una cuantización estática de precisión mixta, sin QAT ni destilación, puede igualar o superar en HumanEval+ a checkpoints cuantizados de referencia entrenados con QAD, manteniendo el pipeline image-text-to-text y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + codificador ViT de 50 capas con proyector multimodal); `model_type: muse_glimmer` |
| Parametros totales | 29.6B (denso); 14.676.746.904 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | No aplica: es un modelo denso, no MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta estática de 4 bits (DELIQuant, 3.99 bpw global / 3.91 bpw en el decodificador); el autor lo etiqueta como 4-bit y mentiona hasta 8-bit en los tags |
| Idiomas soportados | No disponibles (los benchmarks incluyen ingles, codigo, matematicas y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Muse-Glimmer-1.5-30B es un modelo denso de visión y lenguaje con arquitectura de transformer convencional: un decodificador de texto de 52 capas acoplado a un codificador ViT de 50 capas y 1.92B parámetros, más un proyector multimodal que conecta ambos espacios. El repositorio cuantizado conserva íntegro el codificador visual, algo poco habitual en cuantizaciones agresivas de este tamaño.

La cuantización DELIQuant es completamente estática y libre de datos: no emplea muestras de calibración, ni QAT, ni destilación, ni pasos de fine-tuning. El autor analiza el espacio de pesos y asigna precisión mixta por capa o bloque, logrando 3.99 bits por peso en el total y 3.91 bpw en el decodificador. El checkpoint base es HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16, un fine-tune sobre meta-models/Muse-Glimmer-1.5-30B; no se proporciona información sobre el dataset de entrenamiento, el número de tokens o el proceso de alineamiento (RLHF/DPO) de la familia original.

Para la inferencia se recomienda una build reciente de `transformers` con soporte de `MuseGlimmerForConditionalGeneration`, además de `torch`, `safetensors` y `triton`, que habilita kernels fusionados de dequant-GEMV en Linux.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta entradas de texto, imagen o combinadas.
- Razonamiento con modo thinking configurable (`reasoning_effort`, por ejemplo `low`); también funciona en modo think-off, que es el protocolo usado en los benchmarks.
- Generación de código: evalúa en HumanEval y HumanEval+ con resultados superiores al 90% en la variante estricta.
- Matemáticas y razonamiento científico, medidos en el conjunto de perplejidad por dominios (Code, Math, EN Science, coreano).
- Seguimiento de instrucciones evaluado con IFEval (541 prompts, 834 instrucciones).
- Capacidad multilingüe parcial: se citan dominios en inglés y coreano en las pruebas del autor.
- Modelo sin censura (uncensored): el fine-tune de origen elimina restricciones conversacionales, lo que no constituye una capacidad adicional sino una variación de comportamiento.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Asistente multimodal en local sobre una GPU de 16 GB: el modelo completo, incluido el ViT, cabe en 13.84 GiB de disco y unos 14.18 GiB residentes de VRAM, lo que permite desplegar un 30B vision-language en una RTX 5060 Ti o 4060 Ti 16GB sin offloading.
- Generación de código asistida en entornos con recursos limitados: los resultados de HumanEval (93.9%) y HumanEval+ (90.2%) permiten usar el modelo en tareas de autocompletado y corrección de código con un coste de memoria muy inferior al BF16.
- Análisis de documentos e imágenes con salida textual: el pipeline image-text-to-text permite extraer descripción, resumen o respuesta razonada sobre capturas, diagramas y figuras en herramientas internas.
- Investigación sobre cuantización sin datos: por su protocolo reproducible (0 muestras de calibración, 0 destilación) resulta útil como referencia para estudiar técnicas de precisión mixta estática.
- Evaluación comparativa de cuantizaciones: los puntajes publicados con protocolo think-off y greedy permiten compararlo frente a checkpoints QAD (LiteRT-LM INT4, GGUF Q4_K) en igualdad de condiciones.
- Prototipado de conversaciones sin restricciones de alineamiento estricto: la variante sin censura se utiliza en contextos creativos o de red-teaming donde se requiere menor rechazo de solicitudes, siempre dentro de la normativa aplicable.
- Despliegue de pruebas de extremo a extremo en investigación de agentes: aunque no se documenta tool calling, el modo thinking configurable y el contexto multilingüe facilitan experimentos de razonamiento multi-paso.

## Benchmarks y rendimiento

| Modelo | Cuantización | Tamaño | HumanEval | HumanEval+ |
|---|---|---:|---:|---:|
| LiteRT-LM INT4 (Google blog) | QAD oficial (destilación) | 16.50 GB | 94.5% (155/164) | 90.2% (148/164) |
| Official GGUF Q4_K (Google blog) | QAD oficial (destilación) | 15.69 GB | 93.3% (153/164) | 88.4% (145/164) |
| Muse-Glimmer-1.5-30B-Uncensored-DELIQuant | DELIQuant estático (0 datos, 0 entrenamiento) | 13.84 GiB (incluye ViT) | 93.9% (154/164) | 90.2% (148/164) |

IFEval (541/541 prompts, 834 instrucciones, think-off y greedy):

| Modelo | Cuantización | Tamaño | Instruction Strict / Loose | Prompt Strict / Loose |
|---|---|---:|---:|---:|
| LiteRT-LM INT4 | QAD oficial | 16.50 GB | 84.7% / 87.5% | 78.0% / 82.3% |
| Muse-Glimmer-1.5-30B-Uncensored-DELIQuant | DELIQuant estático | 13.84 GiB | 79.62% / 82.61% (94.4% retención) | 70.61% / 75.05% |

Perplejidad en 4 dominios (3.920 tokens: EN Science, código de sistemas, matemáticas, razonamiento en coreano):

| Modelo | BPW decodificador | Tamaño | PPL global | ΔPPL vs BF16 | Code | Math | EN Sci | KO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Original Uncensored BF16 | 16.00 | 55.46 GiB | 2.9969 | 0.0000 | 1.4230 | 2.5912 | 6.0488 | 6.8497 |
| DELIQuant mixto (este modelo) | 3.91 | 13.84 GiB | 3.2482 | +0.2513 | 1.4882 | 2.7340 | 6.7555 | 7.9432 |
| Uniform Linear INT4 (g128) | 4.13 | 15.66 GiB | 3.7324 | +0.7355 | 1.6047 | 3.0173 | 8.7525 | 9.6360 |
| Uniform Q3_K_M | 3.44 | 13.09 GiB | 3.8176 | +0.8207 | — | — | — | — |
| Uniform Linear INT4 (g256) | 4.06 | 15.47 GiB | 4.1987 | +1.2018 | — | — | — | — |

El autor señala una reducción del 65.8% en la degradación de perplejidad (ΔPPL) frente a INT4 uniforme con grupo 128, usando 1.82 GiB menos de memoria.

## Requisitos de hardware

- Almacenamiento en disco: 13.84 GiB para el repositorio completo (14.9 GB según tamaño del repo en el Hub).
- VRAM residente: 14.18 GiB; pico activo estimado entre 14.45 y 14.81 GiB.
- Cabe en GPU de consumo de 16 GB con toda la carga en VRAM y sin offloading a CPU; el autor cita RTX 5060 Ti 16GB, RTX 4060 Ti 16GB y RTX 4080 16GB; los benchmarks se ejecutaron en una RTX 5060 Ti.
- GPUs de mayor VRAM (A100, H100, RTX 4090) pueden ejecutar el checkpoint con mayor margen, aunque no se reportan pruebas en esos modelos.
- Opciones de despliegue: carga mediante `transformers` con `MuseGlimmerForConditionalGeneration` y el script incluido `deliquant_loader.py` (CLI interactiva y API de Python); con `triton` en Linux se activan kernels fusionados de dequant-GEMV. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado con kernels Triton: aproximadamente 11 tokens/s con batch 1 y aproximadamente 32 tokens/s con batch 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato/cuantización | Tamaño | HumanEval | HumanEval+ | Licencia |
|---|---|---:|---:|---:|---:|---|
| Este modelo (DELIQuant) | 29.6B denso + ViT 1.92B | DELIQuant estático mixto | 13.84 GiB | 93.9% | 90.2% | Apache 2.0 |
| LiteRT-LM INT4 | 29.6B denso (misma familia) | QAD oficial | 16.50 GB | 94.5% | 90.2% | No disponible |
| Official GGUF Q4_K | 29.6B denso (misma familia) | QAD oficial | 15.69 GB | 93.3% | 88.4% | No disponible |
| Original Uncensored BF16 | 29.6B denso + ViT 1.92B | BF16 sin cuantizar | 55.46 GiB | No reportado | No reportado | Apache 2.0 |

En IFEval, el checkpoint DELIQuant obtiene 79.62% strict frente al 84.7% de LiteRT-LM INT4, es decir, una retención del 94.4%. En perplejidad global, este modelo registra 3.2482 frente a 2.9969 del BF16 original y 3.7324 de INT4 uniforme (g128).

## Limitaciones y advertencias

- El modelo es un fine-tune etiquetado como "uncensored", lo que implica menor rechazo de solicitudes; en producción hay que prever filtros de salida y políticas de uso.
- La cuantización introduce degradación medible: ΔPPL de +0.2513 respecto al BF16, con caída especialmente visible en el dominio coreano (PPL 7.9432 frente a 6.8497).
- IFEval cae aproximadamente 5 puntos porcentuales en estricción frente al checkpoint QAD de referencia.
- No se proporciona información sobre sesgos, idiomas soportados ni longitud de contexto; cualquier planificación de despliegue debe validar estos datos empíricamente.
- Requiere una versión reciente de `transformers` desde el repositorio de GitHub, no la versión estable: sin ella, el `model_type: muse_glimmer` no funciona.
- El rendimiento del punto 1 (11 tok/s con batch 1) es bajo para servicios de alta concurrencia; el throughput con batch 8 es de aproximadamente 32 tok/s y no se documentan pruebas en GPUs de datacenter.
- La licencia Apache 2.0 aplica al artefacto cuantizado, pero la cadena de modelos base (HauhauCS y meta-models) conviene revisarla antes de uso comercial.
- No se han documentado soporte de tool calling, función de agentes ni integración con vLLM o llama.cpp; el despliegue en producción depende del cargador propio `deliquant_loader.py`.
- El checkpoint tiene cero descargas y cero likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DELIQuant/Muse-Glimmer-1.5-30B-Uncensored-DELIQuant
- Modelo base (fine-tune q4): https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de transformers (build recomendada): https://github.com/huggingface/transformers
- Script de carga mencionado: `deliquant_loader.py` incluido en el repositorio del modelo
