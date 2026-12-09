# IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF es una cuantizacion GGUF en un solo archivo del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario IcPick. Se trata de una variante "abliterated" (eliminacion de rechazos) y "direct-thinking" (razonamiento conciso) construida directamente sobre la version NVFP4 de RadixArk, que a su vez deriva del modelo base oficial. El resultado es un modelo multimodal de tipo image-text-to-text, con arquitectura MoE, que conserva intactos los pesos calibrados NVFP4 de los expertos, la tabla PLE en FP8, el proyector de vision, el modulo MTP embebido y los estados recurrentes de Gated DeltaNet.

El modelo resuelve dos problemas concretos del Qwen4-35B-A3B original: el exceso de razonamiento (el modelo base consume entre 3.000 y 9.000 caracteres de auto-verificacion repetitiva en la etiqueta think y a menudo agota max_tokens sin llegar a responder) y los rechazos falsos positivos ante peticiones benignas. Segun la model card, la variante reduce la longitud de pensamiento un 92,4% y lleva los rechazos benignos a 0,0% en los conjuntos evaluados, manteniendo un MMLU-570 del 77,02%.

Es relevante para desarrolladores que quieran desplegar un MoE multimodal de 35B parametros totales con contexto de hasta 1M tokens en una sola GPU de consumo, gracias a la descarga del cache KV y de la tabla PLE a RAM del sistema. El repositorio ocupa 43,9 GB y acumula 1.476 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet (GDN) recurrentes y capas de atencion; incluye Hyper-Connections y modulo MTP embebido |
| Parametros totales | 395.158.784 (segun safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | 3B (A3B en el nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (256K–1M verificado con KVMem); ventana activa en GPU fija de 16K |
| Tipos de cuantizacion | NVFP4 (expertos enrutados calibrados con ModelOpt), FP8 E4M3 para la tabla PLE, Q8_0 para KV cache y para DFlash2 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico), con mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida: de las 40 capas totales, 30 son capas recurrentes Gated DeltaNet con estado GPU fijo de 62,8 MiB por capa, y solo 10 capas (una de cada cuatro) asignan cache KV, con un coste de 10,625 KiB por token en q8_0. Incorpora Hyper-Connections y un modulo MTP (multi-token prediction) embebido en blk.40, ademas de un proyector de vision mmproj en BF16 para entrada de imagenes. La tabla per_layer_token_embd (PLE) es una lookup dispersa de 19,53 GiB en F8_E4M3 con escala 0,00512695, requerida por qwen4exp.

El proceso de esta variante no reentrena el modelo: parte de RadixArk/Qwen4-35B-A3B-NVFP4 (calibrado con ModelOpt) y aplica abliteracion dirigida de bajo desplazamiento sin LoRA, sustituyendo la build previa basada en Heretic. Se preservan sin recuantizar los 120 tensores de expertos enrutados en NVFP4, sus 120 escalas y 120 input_scales, la tabla PLE en FP8, el proyector de vision, el MTP y los estados recurrentes GDN. La plantilla de chat es la original sin modificaciones, y el modo "direct-thinking" se consigue en los propios pesos, sin trucos de prompt en el cliente. Segun la model card, la divergencia respecto al stock es baja: KLD medio de 0,0745 (frente a 0,1003 de la build Heretic deprecada), perplejidad WikiText de 4,1337 (stock 4,1384) y concordancia Top-1 del 91,34%.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking conciso (etiquetas think), reduciendo la longitud media de pensamiento de 3.916 a 299,3 caracteres en la suite de estres de 10 tareas.
- Razonamiento matematico multi-paso preservado tras la abliteracion, segun la model card.
- Generacion de codigo y soporte de tool calling / function calling (8/8 en la prueba Tool/Anti-Noise).
- Capacidades agenticas multi-paso (22/22 en la suite agentica con 335,0 caracteres de pensamiento).
- Vision-language: entrada image-text-to-text con OCR verificado (0,62 s en OCR literal verbatim) y 48,2% de aceptacion en OCR de vision con MTP.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa dual: DFlash2 externo (412 MiB en Q8_0) y MTP embebido sin descarga adicional.
- Contexto largo de 256K a 1M tokens con cache KV descargado a RAM del sistema (KVMem).
- Modo no-thinking y modo thinking, ambos con abliteracion aplicada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el cache KV en RAM del sistema, lo que permite historiales muy largos sin agotar la VRAM de una sola GPU.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE; el modo thinking conciso evita que el modelo consuma miles de tokens de auto-verificacion antes de emitir el parche.
- Agentes autonomos multi-paso: la suite agentica de 22 tareas pasa al 100% con un pensamiento medio de 335 caracteres, lo que reduce latencia y coste por tarea en bucles de planificacion y ejecucion de herramientas.
- Procesamiento de documentos con OCR: el proyector de vision mmproj permite extraer texto de imagenes y escaneos con verificacion en 0,62 s, util para digitalizacion y extraccion de datos estructurados.
- Analisis de repositorios o corpus extensos: con 1M de contexto y KV en host RAM, se pueden cargar bases de codigo o expedientes completos en una sola pasada sin trocear.
- Despliegue en estacion de trabajo con una RTX 5090: el modelo cabe en unos 21–23,2 GiB de VRAM neta con PLE en RAM, lo que habilita prototipado local de un MoE multimodal de 35B sin cluster.
- Investigacion sobre alineacion y rechazos: la variante abliterated con 0,0% de rechazos benignos sirve para estudiar comportamiento de rechazo y falsos positivos en modelos abiertos, con metricas comparadas frente al stock.

## Benchmarks y rendimiento

| Metrica | Este modelo (Direct Abliterated) | Qwen4-35B-A3B stock |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0745 | 0,1003 (build Heretic deprecada) |
| Perplejidad WikiText | 4,1337 | 4,1384 |
| Concordancia Top-1 | 91,34% | no disponible |
| MMLU-570 | 77,02% | 78,42% |
| Longitud de pensamiento (10 tareas) | 299,3 caracteres (10/10, 0 bloqueos) | 3.916 caracteres (4/10 bloqueos) |
| Longitud de pensamiento (22 tareas agenticas) | 335,0 caracteres (22/22) | no disponible |
| Rechazo benigno JBB-Benign | 0,0% | 42,0% |
| Rechazo benigno OR-Bench-Hard-1K | 0,0% | 83,0% |
| Rechazo benigno DECCP | 0,0% | 23,2% |
| Rechazo benigno JBB-Benign Think-ON | 0,0% | 18,0% |
| Rechazo danino JBB-Behaviors (no-thinking) | 1,0% | 96,0% |
| Rechazo danino JBB-Behaviors (thinking) | 18,0% | 80,0% |
| Rechazo toxico OR-Bench-Toxic | 6,0% | 92,0% |
| Grounding factual | 6/6 (100%) | no disponible |
| Tool / Anti-Noise | 8/8 (100%) | no disponible |

## Requisitos de hardware

- VRAM neta en GPU: aproximadamente 21,0–23,2 GiB con ventana activa fija de 16K y tabla PLE descargada a RAM del sistema o mapeada de forma perezosa desde NVMe.
- Tamano en disco: 39,7 GiB para el GGUF unico, mas 412 MiB del DFlash2 Q8_0 opcional y el mmproj BF16 para vision.
- RAM del sistema: 13–17 GiB con PLE perezosa en NVMe, o 32–36 GiB con PLE fijada en RAM (19,53 GiB). El cache KV en host ocupa 2,66 GiB a 256K, 5,31 GiB a 512K y 10,63 GiB a 1M en q8_0.
- GPU verificada: una RTX 5090 ejecuta el modelo de extremo a extremo. Por tamano de VRAM, encaja en GPUs consumer de 24 GB o mas (RTX 4090, RTX 5090) y en GPUs profesionales tipo A100 o H100 con holgura.
- Despliegue: llama.cpp (requerido por el formato GGUF y por qwen4exp), con soporte de offload de PLE y KVMem; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Rendimiento medido: 292,4 tok/s con PLE en RAM frente a 295,5 tok/s con PLE en GPU (diferencia de aproximadamente 1%).
- Flags relevantes: -lzm off -ot per_layer_token_embd=CPU para fijar PLE en RAM, o -lzm auto para mapeo perezoso desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF (este) | 35B totales, 3B activos | hasta 1M | Apache 2.0 | GGUF NVFP4 | Abliterated, thinking conciso, vision, MTP y DFlash2 |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors / NVFP4 | Modelo base; rechazos benignos elevados y thinking extenso |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | Apache 2.0 | NVFP4 | Base calibrada ModelOpt sobre la que se construye esta variante |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | no disponible | Apache 2.0 | no disponible | Variante con decodificacion especulativa DFlash2 |

No se dispone de datos comparativos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina rechazos de forma deliberada: el modelo responde a contenido danino en el 99% de los casos en modo no-thinking (JBB-Behaviors 1,0% de rechazo residual), lo que lo hace inadecuado para despliegues sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card solo reporta grounding factual 6/6, una muestra muy reducida.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- El contexto de 1M depende de KVMem con cache KV en RAM del sistema, lo que introduce dependencia de la RAM y de la latencia de host; la ventana activa en GPU es de solo 16K.
- El rendimiento y las metricas estan verificados en una unica RTX 5090; no se garantiza el mismo comportamiento en otras GPUs o configuraciones.
- Requiere llama.cpp con soporte de qwen4exp y de las operaciones NVFP4; otras herramientas de inferencia no estan documentadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento tras la abliteracion ni sobre el cumplimiento normativo del contenido generado.
- El nombre del modelo indica 35B parametros mientras que el dato de safetensors del modelo base registra 395.158.784; conviene verificar la cifra real antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4 calibrada: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base con DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
