# Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF es una recuantizacion GGUF v3 del modelo Mistral NemoChonk Nano 95B-A7B Preview, publicada por el usuario Beer-Gut-Boomer bajo el sello "Pascal Factory". El modelo base es un Mixture of Experts (MoE) de aproximadamente 95,2 mil millones de parametros totales con unos 7 mil millones activos por token, orientado a tareas de imagen y texto a texto (image-text-to-text). El objetivo de esta publicacion es ofrecer una version ejecutable en GPUs NVIDIA Pascal (compute capability 6.1, sm_61) con instrucciones dp4a, sin cuantizaciones exoticas incompatibles con esa arquitectura.

La ficha tecnica documenta un pipeline de optimizacion en tres niveles (imatrix FP64, DoRA y requantizacion Pascal), con dos shards principales de cuantizacion Q4_K_M (54,91 GiB sin DoRA y 54,88 GiB con DoRA) y un proyector visual mmproj en Q8_0 de 1,70 GiB. El repositorio ocupa 120,3 GB en total. La model card advierte de que no se ha ejecutado aun la bateria de evaluacion Z420 (GSM8K, ARC-C, MMLU-Pro, HumanEval), por lo que este lanzamiento es una version preliminar sin benchmarks publicados.

La relevancia de este modelo radica en su enfoque especial: permitir despliegue local de un MoE grande en hardware legacy como Tesla P40 o Quadro P6000, donde las cuantizaciones IQ* o los tensores BF16/F16 resultan problemáticos. La licencia es la Mistral 5 Ecosystem Open-Weight License (con restricciones de atribucion condicional), no una licencia permisiva como Apache 2.0, lo que exige revision legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la designacion "A7B" del nombre |
| Parametros totales | 98.492.739.727 (metadatos Hub); la model card cita 95,2B sin MTP y vision, 100,2B incluyendolos |
| Parametros activos | ~7B (indicado por "A7B" en el nombre del modelo) |
| Longitud de contexto | 65.536 tokens (contexto); 32.768 tokens de presupuesto de razonamiento (etiquetas think) segun la cabecera de la model card |
| Tipos de cuantizacion | Q4_K_M (tronco), Q8_0 (mmproj); sin BF16/F16/IQ*/Q3_K/Q5_K en el tronco; normas, routers y SSM en F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otra) |
| Formato de pesos | GGUF v3 (shards); mmproj en GGUF |

## Arquitectura y entrenamiento

El modelo base es Mistral NemoChonk Nano 95B-A7B Preview, un Mixture of Experts con 512 expertos por capa en la version sin podar. La recuantizacion publicada aplica un pipeline documentado en tres niveles: imatrix acumulada en FP64, adaptadores DoRA/LoRA/QLoRA fusionados en FP64 y una pasada final de requantizacion especifica para Pascal (sm_61). La model card distingue explicitamente entre ejes de optimizacion (Tier-1 a Tier-4) y detalla en la tabla de archivos que los dos shards principales corresponden a Tier-2 (imatrix FP64, sin DoRA) y Tier-3 (imatrix FP64 + DoRA completo, 160 pasos con fusion en FP64 CUDA).

El repositorio declara auditoria de "cero IQ*/Q3_K/Q5_K/BF16/F16 en el tronco" y "cero tensores F64 en disco", de modo que el conjunto de pesos resultante sea homogeneo con las combinaciones de instrucciones del chip GP104/GP102 de Pascal. La model card menciona que los pesos del modelo base no han sido abliterados (100% unmodified base weights). No hay informacion detallada sobre el dataset de entrenamiento original, numero de tokens, composicion ni uso de RLHF/DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal de entrada: imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj` en Q8_0.
- Razonamiento explicito con etiquetas think, con un presupuesto de 32.768 tokens configurado.
- Contexto largo de 65.536 tokens.
- Soporte de tool calling y function calling: no documentado especificamente en la model card.
- Capacidades de agente y multi-step reasoning: no documentadas explicitamente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales adicionales: la cabecera menciona "MTP+Vision" en el recuento de parametros, lo que sugiere soporte de Multi-Token Prediction junto con el modulo de vision.

## Casos de uso

- Analisis de imagenes on-premise en hardware legacy: el proyector `mmproj` en Q8_0 permite alimentar imagenes a un pipeline de descripcion o extraccion de informacion sobre estaciones GP104/GP102, sin requerir GPUs Ampere o posteriores.
- Atencion al cliente automatizada con contexto extenso: el contexto de 65.536 tokens admite conversaciones multi-turno largas con historial extenso, sin recortar el hilo.
- Razonamiento en dos fases: el presupuesto think de 32.768 tokens permite al modelo producir un borrador de razonamiento antes de la respuesta final, lo que resulta util en tareas de planificacion y clasificacion compleja.
- Migracion de cargas MoE a granjas de GPUs P40/P6000: el repositorio ofrece cuantizacion Q4_K_M compatible con dp4a, permitiendo servir un MoE de ~95B totales y ~7B activos en dos tarjetas de 24 GB sin conversion adicional.
- Investigacion comparativa de recuantizacion para sm_61: los shards Tier-2 (sin DoRA) y Tier-3 (con DoRA) sirven como tasas A/B para medir el impacto de DoRA tras la requantizacion.
- Integracion con runtimes locales que soportan GGUF v3 y `mmproj` (por ejemplo llama.cpp), mediante la GPU seleccionada y el mecanismo de reparto por capas documentado en la model card ("single 24 GB + Host RAM PF-Strata").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado la suite `N=200 Z420` (GSM8K, ARC-C, MMLU-Pro, HumanEval) sobre esta publicacion y que las puntuaciones se anadiran cuando finalicen las evaluaciones en `sm_61`.

## Requisitos de hardware

- VRAM estimada para inferencia (Q4_K_M, shards de 54,91 GiB y 54,88 GiB): no cabe en una GPU consumer de 24 GB completa; la model card sugiere configuraciones "Dual P6000/P40 (48 GB) or Single 24 GB + Host RAM (PF-Strata)".
- GPUs recomendadas: NVIDIA Pascal GP104/GP102, en particular Tesla P40 (24 GB) y Quadro P6000 (24 GB), configuradas en doble tarjeta (48 GB) o con offload a RAM del host.
- ¿Cabe en consumer GPU?: no en una sola tarjeta de 24 GB por el tamano del shard Q4_K_M; con una tarjeta de 24 GB y RAM del host, si es posible segun la propia model card.
- Controladores y stack: Driver 580 LTS o superior, CUDA 12.6-12.9 (menor que 13.0), GGUF v3 estandar. El repositorio tambien menciona soporte `sFNX`, `BAR1_P2P` y `PF-Strata`.
- Opciones de despliegue: llama.cpp con backend GGUF v3 y `mmproj`; no se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF (este) | 98,5B totales, ~7B activos | 65.536 | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF) | Requantizacion Pascal sm_61 con imatrix FP64 y DoRA opcional |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face | Modelo original del que derivan estas cuantizaciones |
| NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF | ~72,7B totales (384/512 expertos) | no disponible | no disponible | Hugging Face | Variante esta publicada por el mismo autor, 42,22 GiB, orientada a 48 GB en VRAM |
| NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF | ~50B (256/512 expertos) | no disponible | no disponible | Hugging Face | Variante esta publicada, en desarrollo segun la model card |

## Limitaciones y advertencias

- No se han ejecutado todavia las evaluaciones Z420 (`GSM8K`, `ARC-C`, `MMLU-Pro`, `HumanEval`), por lo que no existen datos publicados de calidad para esta cuantizacion; los resultados podrian diferir de los del modelo base.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales; el impacto de DoRA tras la requantizacion esta documentado (Tier-3) pero no medido en benchmarks.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` es una licencia condicional con obligaciones de atribucion ("AMBER Conditional Attribution"), lo que exige revision legal y cumplimiento del aviso de atribucion antes de uso comercial.
- El pipeline `Pascal Factory` y las herramientas empleadas estan bajo GNU AGPL-3.0-or-later, separadamente de la licencia de los pesos.
- Requisitos de driver y CUDA estrictos: Driver 580 LTS y CUDA 12.6-12.9 (no 13.0). Plataformas fuera de esta ventana no estan soportadas segun la model card.
- El repositorio incluye un proyector `mmproj` separado (1,70 GiB en Q8_0); sin el, las capacidades de vision no estan disponibles.
- No hay idiomas declarados en los metadatos del Hub, por lo que el soporte multilingue no puede verificarse a priori.
- La etiqueta `license:other` con `license_name` distinto del id del Hub implica que la informacion de licencia en el catalogo puede no reflejar la version vigente del texto en `LICENSE.md`.
- El modelo base pertenece a una version "Preview"; pueden existir diferencias entre esta version y futuras versiones estables del modelo.
- El tamanio por shard Q4_K_M (54,9 GiB) imposibilita despliegues en una unica GPU de 24 GB sin offload a RAM del host, lo que degrada la latencia.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF
- Modelo base (upstream): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia de arquitectura sm_61 (Hub GPU Finder): https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Coleccion Tier (REAP y PolyStrata): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Documentacion del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Variante REAP384 (73B): https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF
- Variante REAP256 (50B): https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF
