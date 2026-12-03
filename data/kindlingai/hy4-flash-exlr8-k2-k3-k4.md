# kindlingai/Hy4-flash-exlr8-k2-k3-k4

## Resumen

Hy4-flash EXLR8 (K2 / K3 / K4) es una receta de cuantizacion del modelo multimodal tencent/Hy4-flash, publicada por KindlingAI (Matt Mastracci, Chuck, Steve y Bertholomus AI) y servida mediante su motor de inferencia propio, gr8. No se trata de un modelo nuevo entrenado desde cero, sino de una recompresion agresiva de los pesos del modelo base de Tencent usando una tecnica propietaria de cuantizacion por codebook en trellis denominada EXLR8 v2, con anchos multiples (k2, k3, k4 y perfiles intermedios bit375, bit350, bit325, bit275, bit250).

El objetivo declarado es ejecutar el modelo completo con una ventana de contexto de 1.048.576 tokens en hardware de una sola maquina: una RTX PRO 6000 (96 GB, sm_120a), una NVIDIA DGX Spark / GB10 (128 GB, sm_121a) o dos DGX Spark en tensor parallel 2. Para ello se combinan shards MoE cuantizados a 2, 3 o 4 bits por peso, lineales densos convertidos a MXFP8 de Blackwell en tiempo de carga, KV cache en FP8 o INT4, una torre de vision BF16 nativa y un drafter DFly2 integrado para decodificacion especulativa.

La relevancia actual reside en que demuestra que un modelo MoE multimodal de gran tamano, originalmente de unos 220 GiB en BF16, puede servirse con calidad cercana al original (perplejidad 27,21 frente a 27,69 del oraculo BF16 en el conjunto de evaluacion de 64 documentos) ocupando 77,39 GiB de VRAM, lo que lo situa al alcance de estaciones de trabajo con GPU unica de 96 GB. El repo completo pesa 269,7 GB, aunque gr8 solo descarga los shards del ancho y del TP seleccionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, capas densas y torre de vision; cuantizacion trellis-codebook EXLR8 v2 |
| Parametros totales | no disponible (modelo base tencent/Hy4-flash; repo de 269,7 GB) |
| Parametros activos | no disponible (41 capas MoE con 512 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | k4 (4,00 bpw), bit375 (3,75), bit350-v2 (3,50), bit325-v2 (3,25), k3 (3,00), bit275, bit250, k2; densos en MXFP8 o BF16; KV en FP8, INT4 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors (shards pmcgx trellis), FP8-E4M3FN + escalas BF16 para Engram, BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer de mezcla de expertos (MoE) con 41 capas MoE, cada una con 512 expertos enrutados mas un experto compartido, atencion MLA y una torre de vision nativa HYV4Flash de 27 capas en BF16 con merger/projector (890,0 MiB). KindlingAI no reentrena el modelo: aplica una cuantizacion multi-ancho EXLR8 v2 basada en codebooks trellis sobre los pesos del modelo base en el commit 9176bbc78c63892caa2ffc4d580c860f7f93c615.

La receta incluye una capa Engram de 4 niveles almacenada como rowstores en NVMe en FP8-E4M3FN con escalas BF16 (78,68 GiB), lo que permite descargar parte del estado fuera de la VRAM. Los lineales densos se convierten a MXFP8 de Blackwell en el momento de la carga (GR8_HY4_MX8_DENSE=1), ahorrando unos 5,05 GiB de VRAM. Se anade ademas un drafter DFly2 de 0,85B parametros y 5 capas para decodificacion especulativa, y el motor gr8 incorpora grafos CUDA para TP=2, prefill optimizado para Blackwell, dialecto de chat Hy4 con tool calls estructurados y KV cache INT4 en runtime. La calibracion uso 2.000.896 tokens sin solapamiento con el conjunto de evaluacion de 64 documentos retenidos (131.008 tokens).

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento y comprension multimodal imagen-texto mediante la torre de vision nativa HYV4Flash (paridad coseno 0,999857–0,999883 frente a la referencia PyTorch).
- Tool calling estructurado mediante el dialecto de chat Hy4 integrado en gr8.
- Decodificacion especulativa con el drafter DFly2 de 0,85B parametros y 5 capas.
- Servicio con tensor parallel (TP=1 y TP=2) y multiples perfiles de concurrencia a 1M de contexto.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto se puede cargar un arbol de codigo entero y hacer preguntas transversales sobre arquitectura, dependencias o deuda tecnica sin trocear el contenido.
- Procesamiento de documentos largos y contratos: ingestión de expedientes completos (PDFs, actas, normativa) en una sola pasada, aprovechando la ventana de 1M para responder con referencias cruzadas entre secciones.
- Atencion al cliente con historial extenso: conversaciones multi-turno que acumulan semanas de interacciones caben en contexto, reduciendo la perdida de informacion frente a estrategias de resumen.
- Analisis de imagenes en pipelines documentales: la torre de vision nativa permite extraer informacion de capturas, diagramas y formularios escaneados junto al texto asociado.
- Despliegue en estacion de trabajo unica: el perfil k4 con MXFP8 y KV FP8 ocupa 77,39 GiB y permite 1x1M en una RTX PRO 6000, habilitando prototipos de agentes de contexto largo sin cluster.
- Inferencia en el borde con DGX Spark: los perfiles k3 y k4 con KV INT4 permiten entre 3 y 6 instancias de 1M en un solo Spark de 128 GB, util para laboratorios con hardware limitado.
- Agentes multi-paso con herramientas: el soporte de tool calls estructurados y el contexto largo facilitan bucles de razonamiento que consultan APIs y acumulan resultados sin truncar.

## Benchmarks y rendimiento

Evaluacion sobre 64 documentos completos retenidos (131.008 tokens), metrica NLL media y perplejidad:

| Perfil | BPW enrutado / compartido | Densos / KV | VRAM pesos (TP=1) | NLL media | Perplejidad |
|---|---|---|---:|---:|---:|
| k4 (MXFP8 + FP8-KV) | 4,00 / K4 | MXFP8 / FP8 | 77,39 GiB (+0,87 vision) | 3,3035 | 27,21 |
| k4 (MXFP8 + INT4-KV) | 4,00 / K4 | MXFP8 / INT4 | 77,39 GiB (+0,87 vision) | 3,3165 | 27,56 |
| bit350-v2 (MXFP8 + FP8-KV) | 3,50 / K4 | MXFP8 / FP8 | 68,74 GiB (+0,87 vision) | 3,3197 | 27,65 |
| bit375 (MXFP8 + FP8-KV) | 3,75 / K4 | MXFP8 / FP8 | 73,06 GiB (+0,87 vision) | 3,3303 | 27,95 |
| bit325-v2 (MXFP8 + FP8-KV) | 3,25 / K4 | MXFP8 / FP8 | 64,42 GiB (+0,87 vision) | 3,3315 | 27,98 |
| k4 (BF16 + BF16-KV) | 4,00 / K4 | BF16 / BF16 | 81,63 GiB | 3,3430 | 28,30 |
| k3 (BF16 + BF16-KV) | 3,00 / K4 | BF16 / BF16 | 64,34 GiB | 3,3976 | 29,89 |
| HF BF16 referencia | BF16 | BF16 / BF16 | ~220 GiB | 3,3209 | 27,69 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta NLL y perplejidad, ademas de una divergencia KL de 0,3164 del perfil k4 BF16 frente al modelo HF BF16.

## Requisitos de hardware

- VRAM de pesos: entre 64,34 GiB (k3 BF16) y 81,63 GiB (k4 BF16); el perfil principal k4 con MXFP8 y KV FP8 ocupa 77,39 GiB mas 0,87 GiB de vision.
- GPU objetivo declaradas: RTX PRO 6000 (96 GB, sm_120a), NVIDIA DGX Spark / GB10 (128 GB, sm_121a) y configuracion de 2x DGX Spark con TP=2.
- Cabe en GPU de consumo: no disponible; los perfiles mas ligeros (64,42 GiB en bit325-v2) superan la VRAM de una RTX 4090 (24 GB) y quedan por encima de una RTX 5090 (32 GB).
- Opciones de despliegue: exclusivamente el motor gr8 (fork bertholomus/gr8, rama feat/hy4-vision en 8c78640c, imagen ghcr.io/bertholomus/gr8:beta-hy4-vision-8c78640c); gr8 v1.5.0 stock solo sirve texto. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Receta turnkey: Docker Compose con fetch y smoke test en bertholomus/hy4-flash-exlr8-gr8.
- Concurrencia a 1M: 1x1M en un Pro 6000 con k4 FP8-KV; 2x1M con k4 INT4-KV; 3–4x1M en un Spark; 8x1M en 2x Spark con k4 FP8-KV; 12x1M en 2x Spark con INT4-KV.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Hy4-flash EXLR8 (esta ficha) | no disponible (MoE, 41 capas, 512 expertos) | 1.048.576 | safetensors trellis EXLR8 v2, MXFP8, FP8/INT4-KV | tencent-hy-1.0 | 1x RTX PRO 6000 96 GB o DGX Spark |
| tencent/Hy4-flash (base) | no disponible | no disponible en la informacion | BF16 safetensors, ~220 GiB | tencent-hy-1.0 | Multi-GPU de alta capacidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparaciones con otros modelos de la competencia; solo contrasta contra el oraculo BF16 del propio modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: el perfil k4 FP8-KV sube la perplejidad de 27,69 (BF16) a 27,21 en la metrica reportada, pero perfiles mas agresivos como k3 llegan a 29,89, con impacto esperable en tareas sensibles.
- El modelo solo es servible con el motor gr8 y una imagen concreta (beta-hy4-vision-8c78640c); gr8 v1.5.0 stock no soporta vision. Esto limita la portabilidad y obliga a fijar la version del contenedor.
- La licencia tencent-hy-1.0 condiciona el uso comercial; es necesario revisar el archivo LICENSE del repo antes de desplegar en produccion.
- El repo completo ocupa 269,7 GB; aunque gr8 descarga solo los shards necesarios, el almacenamiento y el ancho de banda de descarga son considerables.
- Los requisitos de hardware (96 GB o 128 GB de VRAM/unificada) excluyen GPUs de consumo; no hay ruta documentada para cuantizaciones tipo GGUF en hardware menor.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; deben asumirse los del modelo base tencent/Hy4-flash, no evaluados aqui.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue sin validacion propia.
- La paridad de la torre de vision se reporta solo como similitud coseno frente a PyTorch, sin benchmarks de tareas visuales.
- No hay datos publicados de latencia, throughput ni benchmarks estandar, lo que dificulta estimar coste por token en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Hy4-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Organizacion KindlingAI en GitHub: https://github.com/kindlingai
- Motor gr8: https://github.com/kindlingai/gr8
- Fork de gr8 con soporte Hy4 vision: https://github.com/bertholomus/gr8
- Receta turnkey (Docker Compose + fetch + smoke test): https://github.com/bertholomus/hy4-flash-exlr8-gr8
- Imagen de contenedor: ghcr.io/bertholomus/gr8:beta-hy4-vision-8c78640c
- Perfiles de Matt Mastracci: https://x.com/mmastrac
- Perfiles de Chuck: https://x.com/ck2084
- Perfiles de Steve: https://x.com/coffeedev
- Perfiles de Bertholomus AI: https://x.com/bertholomusai
