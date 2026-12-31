# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT

## Resumen

`abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT` es un paquete de cuantizacion de un modelo de Qwen de 27,36 mil millones de parametros, con entrada de texto e imagenes y una ventana de contexto de 262.144 tokens, sobre el que se ha aplicado la edicion de rechazo Heretic (ablacion direccional) de Umranz antes de cuantizarlo. El repositorio no contiene pesos en safetensors ni GGUF, sino un unico contenedor nativo de FITQ 2.0 (`.basalt`) de 14,81 GB (13,80 GiB) disenado para ejecutarse con el motor Basalt, un runtime propio de abliter8-ai.

La cuantizacion se fija en 2,5 bits por peso (bpw) mediante asignacion Trellis sobre 400 matrices, con una perdida de perplejidad de 5,5481 frente a 5,3747 del modelo BF16 de referencia, y un KLD medio de 0,1057. El objetivo declarado es que un modelo de 27B con vision y contexto largo quepa integro en una sola GPU de 16 GB, incluyendo la memoria de trabajo del motor y la decodificacion especulativa DFlash2.

Su relevancia practica para desarrolladores reside en el empaquetado: al no ser un formato estandar, no se puede cargar con vLLM, llama.cpp ni transformers sin el runtime Basalt, y la propia documentacion solo acredita una ejecucion registrada en una RTX 5070 Ti de 16 GB, donde alcanza 119,8 y 161,9 tokens por segundo con decodificacion especulativa activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion (modelo base Qwen 3.8 27B) |
| Parametros totales | 27,36 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bits por peso; codigos fitq_q4k6, fitq_fq2 y fitq_fq3 sobre 400 matrices |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo Basalt (`.basalt`), unico fichero de 13,80 GiB con LFS; existe un hermano `-SNAP-GGUF` |
| Tamano del repositorio | 37,4 GB (13 ficheros, 1 fichero grande de pesos y binarios) |
| Pipeline declarado | image-text-to-text (texto e imagen como entrada) |
| Decodificacion especulativa | DFlash2 optimizado con borrador emparejado |
| Libreria / motor | `basalt` (runtime propio) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen 3.8 27B, una arquitectura hibrida que combina Gated DeltaNet (mecanismo de estado lineal) con capas de atencion clasica, lo que permite sostener la ventana de 262.144 tokens sin el coste cuadratico de un transformer puramente atencional. Acepta texto e imagenes como entrada. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre etapas de RLHF o DPO en la informacion disponible.

Sobre ese modelo, la edicion `Heretic` de Umranz aplica una ablacion direccional que elimina el comportamiento de rechazo del modelo. La capa siguiente es la cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un esquema abierto de cuantizacion con asignacion de codigos variable por matriz; en esta version a 2,5 bpw se reparten 173 matrices al codigo `fitq_q4k6`, 146 al `fitq_fq2` y 82 al `fitq_fq3`. El paquete conserva la calidad medida frente a la referencia BF16: perplejidad 5,5481 frente a 5,3747, KLD medio 0,1057, mediana 0,0538 y percentil 90 de 0,2564. La decodificacion especulativa DFlash2 se incluye como componente emparejado del contenedor.

## Capacidades

- Generacion de texto y razonamiento multilingue heredado del modelo base Qwen 3.8 (idiomas concretos no disponibles).
- Entrada multimodal de imagen y texto, con pipeline `image-text-to-text`.
- Contexto largo de hasta 262.144 tokens, verificado con una prueba NIAH a 16K ejecutada a 1.018 tokens de prompt procesados por segundo con resultado de aprobado.
- Edicion Heretic de ablacion direccional: la model card reporta 0,0% de rechazo apto ante un juez LLM tanto en consultas daninas como en sobre-rechazo, sobre 40+40 casos.
- Decodificacion especulativa DFlash2 optimizada para el borde de 16 GB.
- Soporte de tool calling, function calling y uso como agente: la model card remite a `AGENTS.md` para la configuracion, pero no detalla las capacidades de herramienta en la informacion disponible.
- Cuantizacion de bajo rango con perdida controlada de perplejidad, orientada a inferencia de un solo GPU.

## Casos de uso

- **Asistente multimodal en una sola GPU de 16 GB**: ejecuta un modelo de 27B con vision y contexto de 262.144 tokens en una RTX 5070 Ti o 5060 Ti, sin necesidad de servidor multi-GPU. El caso encaja en prototipado de productos de analisis de documentos con imagenes.
- **Evaluacion de documentos largos**: el contexto de 262K permite procesar contratos, informes o expedientes completos en una sola pasada; la prueba NIAH a 16K con 1.018 tokens de prompt por segundo demuestra que el motor es viable para lectura intensiva.
- **Despliegue de bajo presupuesto con requisitos altos**: el 2,5 bpw reduce el peso a 14,81 GB, lo que posibilita servir un modelo de clase 27B en una estacion de trabajo con una unica GPU consumer de 16 GB, algo imposible en BF16.
- **Modelos sin rechazo para aplicaciones internas de red team**: la ablacion Heretic elimina el rechazo segun la model card, por lo que resulta util en simulaciones de ataque o generacion de contenido que el modelo base rechazaria; siempre con licencia Apache 2.0 y en entornos controlados.
- **Desarrollo de agentes con tool calling**: si se confirma la compatibilidad con llamadas a herramientas que insinua la referencia a `AGENTS.md`, el modelo puede usarse como cerebro de agentes en pipelines de automatizacion; no obstante, este dato no esta verificado.
- **Prototipado de asistentes RAG**: la combinacion de contexto largo y entrada de imagen permite construir asistentes que indexen documentos con figuras y tablas y respondan sobre ellos, siempre que el proyecto asuma la dependencia del motor Basalt.
- **Benchmarking de decodificacion especulativa**: el paquete incluye metricas de velocidad con DFlash2 (`119,8/161,9 tok/s` en `s8`, `B=4 173,8 tok/s`) que sirven de referencia para comparar optimizaciones de inferencia en GPUs Blackwell.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Uniforme 4K · juez LLM | 95,0% (38/40) | Conjunto de 40 casos |
| Refusal del juez LLM | 0,0% danino / 0,0% sobre-rechazo | n=40+40, etiquetado "effective" |
| LCB | 9/10 | Evaluacion unificada 4K |
| MATH | 10/10 | Evaluacion unificada 4K |
| MMLU | 10/10 | Evaluacion unificada 4K |
| IFEval | 9/10 | Evaluacion unificada 4K |
| Perplejidad | 5,5481 (referencia BF16: 5,3747) | 2,5 bpw frente a BF16 |
| KLD medio / mediana / p90 | 0,1057 / 0,0538 / 0,2564 | 400 matrices |
| Throughput `s8` | 119,8 / 161,9 tok/s | RTX 5070 Ti de 16 GB |
| Throughput `B=4` | 173,8 tok/s agregados | RTX 5070 Ti de 16 GB |
| NIAH 16K | aprobado a 1.018 pp/s | RTX 5070 Ti de 16 GB |
| Throughput en RTX 5060 Ti | 33,7 tok/s prosa / 59,4 tok/s codigo | `s8`, 448 GB/s |

No se han publicado en la informacion disponible resultados de benchmarks estandar a gran escala (MMLU completo, HumanEval completo, GSM8K) comparables a los de otros modelos de la misma familia.

## Requisitos de hardware

- **VRAM**: el fichero de pesos ocupa 14,81 GB (13,80 GiB) en disco; la memoria total es mayor porque hay que sumar la cache de contexto y los buffers de trabajo del motor. Se ha ejecutado con 16 GB de VRAM a contexto de 16.384 tokens.
- **GPU verificadas**: RTX 5070 Ti de 16 GB (GDDR7, `sm_120`) como dispositivo principal de las ejecuciones registradas; RTX 5060 Ti de 16 GB (448 GB/s) con 33,7 tok/s en prosa y 59,4 tok/s en codigo; RTX 3090 y DGX Spark GB10 con verificacion de kernels CUDA (paridad 18/18, sin spills) aunque sin cifras de tokens por segundo.
- **Compatible con GPU consumer**: si, siempre que se disponga de al menos 16 GB de VRAM. El objetivo declarado del cuantizado es precisamente caber en una unica tarjeta de 16 GB.
- **Otras plataformas**: Linux x86_64 es el entorno probado; en Snapdragon ARM64 Linux la model card recomienda el hermano `-SNAP-GGUF` con snapFIT.
- **Opciones de despliegue**: exclusivamente el motor Basalt (build `basalt-fitq2-7096f58500` en el caso registrado). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el formato `.basalt` es propietario de ese runtime.
- **Latencia y throughput**: 119,8 y 161,9 tok/s con `s8` en RTX 5070 Ti, 173,8 tok/s agregados con lote de 4, 1.018 tokens de prompt por segundo en NIAH 16K y 33,7 tok/s en RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT (este) | 27,36B | 262.144 | FITQ 2.0 `.basalt` | Apache 2.0 | 95,0% (38/40) en uniforme 4K; 119,8/161,9 tok/s en RTX 5070 Ti |
| Umranz/Qwen3.8-27B-heretic (modelo de partida) | 27,36B | 262.144 | no disponible en la ficha | no disponible en la ficha | Referencia sin cuantizar; sin datos de velocidad |
| Hermano `-SNAP-GGUF` de la misma familia | no disponible | no disponible | GGUF | Apache 2.0 | Recomendado para Snapdragon ARM64 |
| Qwen 3.8 27B original | 27,36B | 262.144 | no disponible | no disponible | Referencia BF16 con perplejidad 5,3747 |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras cuantizaciones (AWQ, GPTQ, GGUF Q4) de la misma familia. Las contrapartidas solo pueden establecerse por lo que la model card afirma: el pack de 2,5 bpw es el que menor huella de memoria consume de la serie FITQ presentada.

## Limitaciones y advertencias

- **Dependencia del motor Basalt**: los pesos no estan en safetensors ni en GGUF; son un contenedor `.basalt` que solo carga el runtime de abliter8-ai. Esto limita la portabilidad y la interoperabilidad con las herramientas habituales de inferencia.
- **Rendimiento con evidencia limitada**: la model card registra una unica ejecucion en una unica combinacion de dispositivo y motor; las cifras de RTX 3090 y DGX Spark son de verificacion de kernels, sin latencias publicadas.
- **Eliminacion del rechazo**: la ablacion Heretic reduce el rechazo al 0,0% frente al juez LLM. Es una propiedad deseada para red team, pero inadecuada para aplicaciones orientadas al usuario final con requisitos de moderacion.
- **Riesgo de alucinacion**: no hay datos sobre tasas de alucinacion; las pruebas reportadas son a 4K, muy por debajo del contexto maximo, por lo que el comportamiento a contexto largo no esta caracterizado mas alla de la prueba NIAH 16K.
- **Perdida de calidad por cuantizacion**: la perplejidad sube de 5,3747 a 5,5481 y el KLD medio de 0,1057 indica una desviacion no trivial respecto a BF16 en el reparto de distribuciones; conviene validar la tarea concreta antes de sustituir un modelo sin cuantizar.
- **Idiomas no confirmados**: la model card no lista idiomas soportados; hereda los del Qwen 3.8 original, pero no hay verificacion especifica del efecto de la cuantizacion o la ablacion en espanol.
- **Estado del repositorio**: aparece sin likes y con fecha de creacion 2026-12-24, por lo que es un lanzamiento reciente sin validacion independiente conocida.
- **Licencia**: Apache 2.0 permite uso comercial, pero no cubre la licencia de los pesos originales del modelo base si esta fuera distinta; conviene verificar los terminos de Qwen 3.8 antes de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT
- Fichero de pesos: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT/blob/d7a1f4f65af73b111f610de21a974cb4443b3fbb/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT.basalt
- Modelo de partida (Umranz/Qwen3.8-27B-heretic): https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Coleccion FITQ2 · Qwen 3.8 e Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
