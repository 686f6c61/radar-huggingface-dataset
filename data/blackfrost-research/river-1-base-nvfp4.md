# Blackfrost-Research/River-1-Base-NVFP4

## Resumen

River-1-Base-NVFP4 es una distribucion cuantizada en NVFP4 del modelo base riverai-org/River-1-Base, publicada por Blackfrost-Research. Se trata de un modelo de lenguaje de arquitectura MoE latente ("latent MoE"): 2,66 billones de parametros totales con 52,8 mil millones activos, 62 capas, 1.536 expertos enrutados y una ventana de contexto nativa de 1M tokens. La cuantizacion comprime el checkpoint BF16 original de aproximadamente 5,3 TB hasta 1.749,14 GiB, reduciendo la huella de memoria un 67 % sin modificar los pesos densos ni el contrato numerico de los expertos.

El modelo esta pensado para despliegue en hardware Blackwell (B200 y B300) mediante un kit de inferencia propio incluido en el repositorio, con cuantizacion w4a16 en FlashInfer CuTe-DSL, kernels Triton v3 y un servidor HTTP compatible con OpenAI. Su relevancia actual reside en que hace viable ejecutar un modelo de escala de billones de parametros en un unico nodo de 8 GPU, con tablas de memoria condicional Engram de 437,1 GiB descargadas a RAM por `mmap` de CPU sin consumir VRAM.

Es importante senalar que se trata de un modelo base preentrenado, no ajustado para instrucciones (sin SFT ni RLHF), por lo que no responde a prompts conversacionales convencionales sin plantilla de completion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE latente (latent MoE) con MLA proyectada global e hibrido de atencion local SWA + atencion global proyectada MLA; DS-mHC de 4 flujos; memoria condicional Engram; 62 capas |
| Parametros totales | 2,66 T (aprox. 2.660.000 millones) |
| Parametros activos | 52,8 B |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | NVFP4 en expertos MoE enrutados (block size 16, escalas E4M3FN + escala global FP32); BF16/FP32 sin perdida en pesos densos, embeddings, LM head, routers, expertos compartidos y tablas Engram |
| Idiomas soportados | Ingles (`en`) |
| Licencia | river-1-open-model-license (`license: other`, con enlace a `LICENSE` en el repositorio) |
| Formato de pesos | safetensors, 254 shards (`model-*.safetensors` y `model-*.nvfp4.safetensors`); indice adicional `model.nvfp4.index.json` |

Detalles adicionales: el repositorio ocupa 1.878,1 GB; el checkpoint cuantizado son 1.749,14 GiB (178,0 GiB/GPU de asignacion de tensores y 187,4 GiB/GPU de VRAM total en 8x B300 con 65.536 tokens de contexto KV). Las tablas Engram ocupan 437,1 GiB y se ubican en memoria de CPU.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con expertos latentes: cada capa tiene 1.536 expertos enrutados (`w_gate`, `w_up`, `w_down`) mas expertos compartidos, con enrutador TopK. La atencion combina mecanismos: ventana deslizante local (SWA) y atencion global implementada como MLA (Multi-Head Latent Attention) proyectada. El control residual DS-mHC opera con 4 flujos paralelos, y las capas L1 y L30 incorporan tablas de memoria condicional Engram de tipo embedding, separadas del proceso de weights y descargables a CPU. Ademas hay convoluciones cortas (ShortConv4) fusionadas en el post-procesado.

La cuantizacion no altera los pesos densos: 66 shards permanecen en BF16/FP32 y son SHA-256 identicos al modelo original. Los 186 shards de expertos enrutados usan NVFP4 con dos variantes de escala: "six-max" en `w_gate` y `w_up`, y "Four-Over-Six" en `w_down`. El packing es de dos valores E2M1 por byte (nibble bajo para indice par, nibble alto para impar), con `weight_scale` en formato float8_e4m3fn y `weight_global_scale` en float32. Segun la model card, el error maximo frente a la funcion de cuantizacion de referencia del proyecto original es 0,000e+00. No consta informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset, RLHF, DPO o tecnicas de alineacion; la card indica explicitamente que se trata de pesos stock sin edicion de alineacion, seguridad o comportamiento ("0 DWM").

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo completion, sobre una ventana nativa de 1M tokens.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas de codigo o matematicas para este modelo base.
- No hay datos de soporte de tool calling ni function calling en la informacion disponible.
- No hay datos de soporte de agentes o razonamiento multi-paso en la informacion disponible.
- Multilingue: no; la lista de idiomas del repositorio es unicamente `en`.
- Capacidad diferencial: memoria condicional Engram de 437,1 GiB en CPU accesible por `mmap` de baja latencia (0,021 ms/token declarados), que amplia la memoria factual efectiva sin consumir VRAM de GPU.
- Capacidad diferencial: decodificacion con CUDA Graph de un solo grafo de 62 capas para batch 1, con `SymmMem` multimem_all_reduce_ sobre NVSwitch en Blackwell (4,2x mas rapido que NCCL segun la card).
- No se documentan capacidades de vision, audio, modo thinking ni generacion multimodal.

## Casos de uso

- Procesado de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir libros completos, bases de codigo o expedientes extensos en una sola pasada sin necesidad de estrategias de troceado. Es el escenario donde su ventana de contexto marca la mayor diferencia.
- Investigacion de mecanismos de memoria largo plazo: la memoria condicional Engram descargada a RAM permite estudiar recuperacion factual en contextos muy largos con latencia baja (0,021 ms/token), interesante para equipos de investigacion en memoria en LLM.
- Wildcard packing del modelo: sirve como punto de partida para labores de cuantizacion y experimentacion en NVFP4 sobre Blackwell, ya que incluye el indice de packing (`model.nvfp4.index.json`) y el contrato numerico verificado.
- Desarrollo de wrappers de servicio: el kit incluido (`serving-kit/`) incorpora un servidor HTTP streaming compatible con OpenAI, lo que permite integrar el modelo en prototipos de aplicaciones sin escribir el bucle de inferencia.
- Evaluacion comparativa de arquitecturas MoE con MLA y atencion hibrida SWA/global: al ser un modelo base preentrenado en pesos stock, resulta adecuado como referencia de arquitectura y numerica en benchmarks academicos.
- Fine-tuning posterior en tareas de dominio: al ser un base model sin alineacion, se puede usar como base para ajuste supervisado propio; la ausencia de DWM asegura que no hereda sesgos de una capa de alineacion concreta.
- Prototipos de alto throughput en batch 1: las cifras publicadas (90,1 tok/s de decodificacion pura en 8x B300) permiten servicios interactivos de un solo usuario o baja concurrencia con un nodo dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta metricas de inferencia en hardware Blackwell: 90,1 tok/s en decodificacion pura y 86,4 tok/s con SSE local en batch 1 sobre 8x B300, con 187,4 GiB/GPU de VRAM usada y 86,7 GiB/GPU libres en contexto de 65.536 tokens. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni comparativas de calidad con modelos similares.

## Requisitos de hardware

- VRAM estimada: el checkpoint NVFP4 ocupa 1.749,14 GiB (178,0 GiB/GPU de tensor alloc en 8 GPU); con 65.536 tokens de contexto KV el uso total es de 187,4 GiB/GPU, dejando 86,7 GiB/GPU libres en 8x B300. Las tablas Engram de 437,1 GiB residen en CPU (`mmap`, 0 GiB de VRAM).
- GPU recomendadas: 8x NVIDIA B300 como configuracion verificada; la card indica compatibilidad con 8x B200 ajustando la longitud de contexto KV.
- GPU consumer: no cabe en GPU de consumo. Incluso con cuantizacion, el peso de 1,75 TB excede ampliamente cualquier solucion consumer; se requiere un nodo de 8 acceleradores con al menos aprox. 90 GiB libres por GPU mas el margen de KV.
- Opciones de despliegue: kit propio de "Blackwell Turbo v3" con Pure TP=8, FlashInfer CuTe-DSL para MoE w4a16, kernels Triton v3, CUDA Graph de un grafo y servidor HTTP compatible con OpenAI; la libreria declarada es `transformers` con `custom_code`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 90,1 tok/s en decodificacion pura BS=1; 86,4 tok/s con servidor SSE BS=1; 0,021 ms/token en acceso a tablas Engram sobre CPU con memoria caliente.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (MoE de escala de billones de parametros, contexto de 1M y cuantizacion NVFP4 para Blackwell) en los datos proporcionados. No se puede aportar tabla comparativa fiable sin inventar cifras; se indica por tanto "no disponible".

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no responde a formatos de chat; requiere `[BOS]` (id 128000) y framing de completion o "User: ... / Assistant:". Usado como chat sin ajuste, el resultado sera deficiente.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas degradara la calidad y no esta evaluado.
- Riesgo de alucinacion: al ser un modelo base sin alineacion ni dato de evaluacion de facticidad, no hay garantias de veracidad; el uso en tareas sensibles exige capas de verificacion externas.
- Sesgos conocidos: la card declara explicitamente "zero alignment, safety, or behavioral edits (0 DWM)", por lo que no hay filtro de seguridad y los sesgos del corpus de preentrenamiento (no publicado) estan intactos.
- Licencia: river-1-open-model-license (`license: other`); no se detallan aqui sus terminos, hay que revisar `LICENSE` en el repositorio antes de cualquier uso comercial.
- Requisito de hardware extremo: el kit de inferencia solo se describe para Blackwell (B200/B300), lo que limita su despliegue a centros de datos con esa generacion de GPU.
- No hay soporte documentado para backends estandar (vLLM, llama.cpp, Ollama, TGI), lo que complica su integracion en pilas de produccion ya existentes.
- El repositorio pesa 1,88 TB y el checkpoint 1,75 TB; el almacenamiento y la distribucion del modelo son un cuello de botella practico relevante.
- La cuantizacion NVFP4 solo se aplica a expertos MoE; los pesos densos permanecen en BF16, por lo que la huella no baja de ese minimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Blackfrost-Research/River-1-Base-NVFP4
- Modelo base: https://huggingface.co/riverai-org/River-1-Base
- Revision de pesos base citada en la card: `ddbd2d063c14c2d8f905eba3088f02e3214776cc`
- Documentacion de licencia: `LICENSE` (en el repositorio)
- Kit de despliegue: `serving-kit/` (en el repositorio)
- No se proporcionan otros enlaces (papers, blogs o demos) en la informacion disponible.
