# ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF

## Resumen

Qwen4-27B-A3B-Coder-Ternary-GGUF es una cuantizacion ternaria en formato GGUF del modelo Qwen4-27B-A3B-Coder, publicada por el usuario ManniX-ITA. Se trata de un modelo MoE de 48.116.926.336 parametros totales (segun metadatos del Hub) derivado de Qwen4-35B-A3B, al que se han eliminado 64 de los 256 expertos enrutados de cada capa, resultando en 24,8B de pesos de expertos enrutados. El modelo base es un coder orientado a programacion agentica, con soporte para vision mediante proyectores `mmproj` separados.

La particularidad tecnica reside en que los pesos de los expertos enrutados son ternarios ({-1, 0, +1}, con una escala cada 128 pesos) y fueron entrenados para serlo mediante destilado con cuantizacion consciente (QAD) contra el modelo BF16. El resto de tensores mantienen tipos de mayor precision fijados durante el entrenamiento (Q6_K, Q8_0, F16). La tabla de embeddings n-grama (20,48B de pesos) se almacena en Q2_0 o IQ4_NL, y es la mayor parte de cada archivo.

La relevancia practica es que el archivo principal pesa 13,78 GB con 2,29 bits por peso totales, frente a 20,6 GB de una cuantizacion IQ2_XXS clasica, con rendimiento equivalente en tareas de respuesta directa. La limitacion critica es que los archivos usan tipos de bloque ternarios PTQ1_0 / PQ2_0 y una tabla n-grama Q2_0 que solo cargan en xOllama y opencoti, no en llama.cpp ni Ollama estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion, atencion lineal y mezcla de flujos (`hc_*`, `ssm_alpha`/`ssm_beta`) |
| Parametros totales | 48.116.926.336 (metadatos Hub); 24,8B en expertos enrutados; 2,8B congelados en tipos de exportacion |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion del modelo) |
| Longitud de contexto | 64k (mencionado en mediciones de rendimiento; no se indica limite autorizado) |
| Tipos de cuantizacion | PTQ1_0 (1,75 bpw), PQ2_0 (2,125 bpw), Q2_0, IQ4_NL, Q6_K, Q8_0, F16 |
| Idiomas soportados | en, zh (se mencionan textos multilingues en el corpus de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tipos de bloque ternarios propietarios) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B al que se han eliminado 64 de los 256 expertos enrutados por capa, y posteriormente cuantizado a ternario. Los expertos enrutados constan de 123 tensores y 24,8B de pesos, almacenados como ternarios con una escala cada 128 pesos: PTQ1_0 ocupa 28 bytes por cada 128 pesos y PQ2_0 ocupa 34 bytes. El resto de componentes mantienen precision fijada durante el entrenamiento: atencion y atencion lineal en Q6_K; expertos compartidos, proyecciones de mezcla de flujos (`hc_*`), `ssm_alpha`/`ssm_beta` y la clave/valor n-grama en Q8_0; `ple_conv1d` y el `eh_proj` de MTP en F16. La tabla de embeddings n-grama (20,48B de pesos, 5,76 GB en Q2_0 o 11,5 GB en IQ4_NL) no se entrena y se copia sin cambios de las cuantizaciones clasicas. La cabecera de borrador MTP se conserva y se entrena junto a los expertos.

El proceso de creacion tiene tres fases. Primero, un punto de partida ternario mediante redondeo K-FAC capa por capa de cada experto enrutado, partiendo del modelo BF16, que por si solo obtiene KL 0,536 y top-1 del 76,96 %. Segundo, QAD: solo se entrenan los expertos enrutados y la cabecera MTP (24,8B de parametros; 2,8B congelados en sus tipos de exportacion), con perdida KL frente a la distribucion top-k del profesor BF16 cacheada una vez. El corpus es el Razor de sesiones de programacion agentica, codigo en 8 lenguajes, chat de instrucciones, matematicas, ciencia y texto multilingue, con ventanas de 16.384 tokens, 5.318 pasos (dos epocas), tasa de aprendizaje 1e-5 con coseno hasta 1e-7, en dos RTX PRO 6000. La evaluacion held-out usa 305 ventanas y 1.202.514 posiciones puntuadas, nunca vistas en entrenamiento. Tercero, exportacion con verificacion de cada tensor frente al checkpoint (0 discrepancias) y comprobacion del layout frente al archivo del paso 0. La curva de entrenamiento en evaluacion held-out pasa de KL 0,4148 y top-1 80,24 % en el paso 0 a KL 0,2283 y top-1 85,92 % en el paso 5.318. El tokenizador `tokenizer.ggml.pre` es `qwen35`, con IDs identicos al tokenizador Qwen4 segun comprobacion sobre 142k tokens de codigo, JSON, Markdown y ocho idiomas.

## Capacidades

- Generacion de texto y codigo en tareas de programacion directa (MBPP+, MultiPL-E).
- Seguimiento de instrucciones evaluado con IFEval.
- Razonamiento matematico y cientifico (AIME, MATH), aunque mas debil que el modelo BF16 en razonamiento largo.
- Razonamiento de multiples pasos y programacion agentica (LiveCodeBench), con menor rendimiento que el modelo base.
- Ciberseguridad (tarea "cyber" evaluada en la model card).
- Soporte de entrada de imagen mediante archivos `mmproj` Q8_0 (0,61 GB) o BF16 (0,90 GB); la torre de vision no fue entrenada, los proyectores son los mismos del repositorio clasico.
- Decodificacion especulativa mediante cabecera MTP integrada en todos los archivos de modelo, con incrementos de rendimiento medidos.
- Capacidades multilingues limitadas a en y zh en los metadatos, aunque el corpus de entrenamiento incluye texto multilingue.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de codigo en el editor: el modelo rinde a nivel de IQ2_XXS en MBPP+ y MultiPL-E con dos tercios del tamano (13,78 GB frente a 20,6 GB), lo que permite ejecutarlo en GPU de consumo de 16-24 GB.
- Asistente de programacion en local con privacidad de codigo: al ocupar 13,78 GB en PTQ1_0, cabe en una RTX 3090 o 4090 completa y permite 76-124 tok/s.
- Evaluacion rapida de seguimiento de instrucciones en pipelines internos: el rendimiento en IFEval es equivalente al de cuantizaciones mas grandes, util para tareas de respuesta directa sin razonamiento largo.
- Despliegue en entornos con VRAM muy limitada (GTX 1070 de 8 GB): con 64k de contexto alcanza 20-21 tok/s, o 30-38 tok/s usando la cabecera MTP, para prototipos y demos locale.
- Tareas de ciberseguridad y analisis de codigo con requisitos de baja latencia: el modelo mantiene rendimiento en la tarea "cyber" de la model card.
- Inferencia multimodal ligera: cargando el `mmproj` Q8_0 (0,61 GB) se anade entrada de imagen al modelo de codigo, aunque la torre de vision no fue entrenada.
- Despliegue en investigacion sobre cuantizacion: el repositorio incluye el imatrix y las recetas QAD, util para reproducir o adaptar el proceso a otros modelos MoE.

## Benchmarks y rendimiento

La model card no incluye tabla numerica de benchmarks por tarea; solo indica cualitativamente que el modelo esta "a nivel del IQ2_XXS de 20,6 GB en tareas de respuesta directa (MBPP+, MultiPL-E, IFEval, cyber) con dos tercios del tamano" y "claramente mas debil en razonamiento largo (LiveCodeBench, AIME, MATH)". No se publican cifras concretas para esas tareas en la informacion disponible.

Datos de entrenamiento y rendimiento si estan disponibles:

| Metrica | Valor |
|---|---|
| KL frente al profesor BF16 (inicial, redondeo K-FAC) | 0,536 |
| Top-1 frente al profesor BF16 (inicial) | 76,96 % |
| KL final (paso 5.318, held-out) | 0,2283 |
| Top-1 final (paso 5.318, held-out) | 85,92 % |
| Throughput GTX 1070 8 GB, 64k, PTQ1_0, CUDA 12 | 20-21 tok/s |
| Throughput GTX 1070 8 GB con cabecera MTP | 30-38 tok/s |
| Throughput RTX 3090, modelo completo en GPU | 76 tok/s |
| Throughput RTX 3090 con cabecera MTP | 104-124 tok/s |
| Throughput RTX 3090 limitada a 7,25 GB, opencoti r35 | 56-62 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 13,78 GB (PTQ1_0 con tabla Q2_0), 14,94 GB (PQ2_0 con Q2_0), 19,54 GB (PTQ1_0 con IQ4_NL) y 20,70 GB (PQ2_0 con IQ4_NL), mas los proyectores de vision opcionales (0,61-0,90 GB). Con contexto de 64k hay que sumar la cache KV.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas de 24 GB para las versiones de 13,78-14,94 GB; las variantes IQ4NL (19,54-20,70 GB) requieren 24 GB o mas. En GTX 1070 de 8 GB solo con offload parcial de expertos.
- GPU recomendadas: RTX 3090 (rendimiento medido: 76 tok/s completo en tarjeta, 104-124 con MTP; 56-62 con 7,25 GB de VRAM), GTX 1070 8 GB (20-21 tok/s, 30-38 con MTP), y en entrenamiento dos RTX PRO 6000. No hay datos publicados para A100 ni H100.
- Motores de despliegue: solo opencoti (recomendado c14 r35 o superior) y xOllama (0,40.25 o superior). llama.cpp y Ollama estandar no pueden cargar estos archivos; segun el autor, tampoco el fork PrismML de llama.cpp. Para runtimes estandar hay que usar los cuants clasicos del repositorio Qwen4-27B-A3B-Coder-GGUF.
- Latencia y throughput: ver tabla de benchmarks; con opencoti anterior a r35 el rendimiento cae a 8-10 tok/s cuando los expertos no caben en GPU y hay abortos en NVIDIA sobre Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano archivo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Coder-Ternary-GGUF (PTQ1_0) | 48,12B totales / A3B | 13,78 GB (2,29 bpw) | 64k | apache-2.0 | Hugging Face, solo xOllama y opencoti |
| Qwen4-27B-A3B-Coder-GGUF (cuants clasicos) | 48,12B totales / A3B | no disponible | no disponible | apache-2.0 | Hugging Face, runtimes estandar |
| IQ2_XXS del modelo base | 48,12B totales / A3B | 20,6 GB | no disponible | apache-2.0 | trasladado de la model card |
| Qwen4-27B-A3B-Coder (BF16, modelo base) | 48,12B totales / A3B | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo ternario ocupa dos tercios del tamano del IQ2_XXS y se declara a su nivel en tareas de respuesta directa, pero claramente inferior en razonamiento largo.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos no cargan en llama.cpp ni en Ollama estandar, y segun el autor tampoco en el fork PrismML de llama.cpp. Hay que usar xOllama 0.40.25+ u opencoti c14 r35+.
- opencoti anterior a r35 sufre caida de rendimiento (8-10 tok/s frente a 56-62) cuando los expertos no caben en GPU y aborta en NVIDIA sobre Vulkan.
- Rendimiento inferior en razonamiento largo (LiveCodeBench, AIME, MATH) frente al IQ2_XXS del modelo base, pese al menor tamano.
- Idiomas soportados limitados a en y zh en metadatos; la calidad en castellano no esta documentada.
- La torre de vision no ha sido entrenada en este proyecto: los proyectores son los del repositorio clasico y la entrada de imagen puede degradar la calidad.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo base es de programacion, por lo que conviene validar salidas de codigo en produccion.
- La licencia apache-2.0 permite uso comercial, pero la dependencia de runtimes especificos (xOllama, opencoti) puede condicionar el despliegue en infraestructura cerrada.
- Sesgos conocidos no documentados en la informacion disponible.
- Cabeza MTP integrada: el borrador especulativo acelera la generacion, pero su calidad no esta medida de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Cuants clasicos comparables: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- xOllama: https://github.com/mann1x/xollama
- Receta QAD: https://github.com/mann1x/omk-model-optimizer/tree/omk-main/omk_qad/recipes/qwen4_27b_ternary_qad
- Corpus Razor: https://github.com/mann1x/omnimergekit/tree/main/recipes/qwen4_35b_a3b_prune/qad_corpus_27b_razor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
