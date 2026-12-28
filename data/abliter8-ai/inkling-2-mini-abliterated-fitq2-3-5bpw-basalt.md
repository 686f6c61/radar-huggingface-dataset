# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT es un pack cuantizado del modelo multimodal Inkling 2 Mini de Thinking Machines, que distribuye abliter8-ai en formato nativo para el motor de inferencia Basalt. El modelo original es un mixture-of-experts (MoE) de 26,39 mil millones de parametros con 128 expertos enrutados por capa (8 seleccionados por token), entrada de texto e imagen y una ventana de contexto configurada de 1.048.576 tokens.

Esta version aplica cuantizacion FITQ 2.0 a 3,5 bits por peso sobre la build abliterated (reducida en rechazos) de 3MPER0RR, comprimiendo el modelo en un unico archivo `.basalt` de 12,70 GiB (13,64 GB). La relevancia practica esta en que permite ejecutar un MoE de 26,7 B con contexto de 1 M en GPUs consumer de 16 GB, con decodificacion especulativa DFlash2 y rendimiento medido de hasta 199,1 tok/s de generacion en una RTX 5070 Ti.

Es relevante ahora porque demuestra que la cuantizacion agresiva a 3,5 bpw puede mantener la fidelidad frente a BF16 (PPL 5,4853 frente a 5,5891 de referencia) mientras reduce el requisito de memoria de decenas de gigabytes a 13,64 GB, abriendo el despliegue local de modelos MoE multimodales de gran contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con "looped-MoE"; 128 expertos enrutados por capa, 8 seleccionados por token; entrada texto e imagen |
| Parametros totales | 26,39 mil millones (modelo base; citado tambien como 26,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurado; ejecuciones registradas a 16.384 y 16K) |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (trellis allocation, 9.360 matrices; codigos fitq_t4, fitq_fq2, fitq_fq3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor nativo FITQ 2.0, archivo unico de 12,70 GiB); libreria `basalt` |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de mezcla de expertos de Thinking Machines con 128 expertos enrutados por cada capa de expertos, de los cuales se activan 8 por token, y una arquitectura descrita como "looped-MoE". Acepta texto e imagenes como entrada (pipeline `image-text-to-text`) y trabaja con una ventana de contexto configurada de 1.048.576 tokens. El numero de parametros del modelo base es de 26,39 mil millones (26,7 B segun la model card).

El entrenamiento original del modelo no se detalla en la informacion disponible (no hay datos de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO). Sobre esta base, 3MPER0RR aplico una modificacion de abliteration (reduccion de rechazos) sobre la build BF16, y abliter8-ai ha realizado la cuantizacion con FITQ 2.0 a 3,5 bpw usando asignacion trellis sobre 9.360 matrices. La innovacion de esta release es triple: la cuantizacion FITQ 2.0 con PPL y KLD medidos frente a BF16, el contenedor nativo `.basalt` de archivo unico, y la inclusion de un borrador de decodificacion especulativa DFlash2 emparejado con el modelo.

## Capacidades

- Generacion de texto y razonamiento general en un MoE de 26,39 mil millones de parametros.
- Entrada multimodal de texto e imagen (`image-text-to-text`).
- Contexto largo de hasta 1.048.576 tokens configurados (probado con NIAH de 16K a 1.998 pp/s).
- Razonamiento de codigo y matematicas (evaluado con LiveCodeBench, MATH y MMLU en el pack de evaluacion del autor).
- Seguimiento de instrucciones (evaluado con IFEval).
- Decodificacion especulativa mediante borrador DFlash2 para aumentar el throughput.
- Build abliterated con reduccion de rechazos (0,0% de rechazo parcial segun el evaluador LLM-judge del autor).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- **Analisis de documentos e imagenes en local**: el modelo acepta entradas de texto e imagen con hasta 1 M de tokens de contexto, lo que permite resumir y consultar documentos extensos con figuras, capturas o paginas escaneadas en una sola GPU de 16 GB.
- **RAG de larga memoria**: la ventana de 1.048.576 tokens permite ingectar repositorios de documentacion completos; el test NIAH registrado a 16K con 1.998 pp/s de prefill confirma que el proceso de recuperacion dentro del contexto es viable a velocidad de produccion.
- **Asistentes de escritorio sin rechazos**: al tratarse de una build abliterated (0,0% de rechazo segun el LLM-judge), encaja en aplicaciones donde un comportamiento de rechazo excesivo bloquea la tarea (por ejemplo, analisis de contenido sensible o redaccion tecnica).
- **Inferencia de codigo asistida por contexto**: las pruebas registradas en LCB (6/10) y MATH (10/10) indican utilidad en tareas de codigo y matematicas; el modelo puede integrarse en pipelines locales de revision y generacion de codigo.
- **Procesamiento por lotes en tabletas de 16 GB**: con throughput medido de 199,1/215,7 tok/s en RTX 5070 Ti y 128,2/134,6 tok/s en RTX 5060 Ti, admite procesado de lotes (B=8 a 344,1 tok/s en 5070 Ti) en despliegues compactos.
- **Despliegue en estaciones de trabajo Grace Blackwell**: la ejecucion registrada en NVIDIA GB10 (201,8 C12, 61,2/79,8 tok/s) lo hace apto para portatiles o mini-servidores con memoria unificada de 128 GB.
- **Investigacion sobre cuantizacion MoE**: el pack es un caso de estudio reproducible de FITQ 2.0 a 3,5 bpw con metricas de KLD, permitiendo a investigadores evaluar la degradacion de un MoE multimodal cuantizado agresivamente.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia / contexto |
|---|---|---|
| PPL (FITQ 2.0 3,5 bpw) | 5,4853 | BF16 ref: 5,5891 |
| Mean KLD | 0,0394 | mediana 0,0173; p90 0,0898 |
| Uniform 4K | 87,5% (35/40) | M1 Max Metal FA: 85,0%; MLX control: 77,5% |
| LCB | 6/10 | — |
| MATH | 10/10 | — |
| MMLU | 10/10 | — |
| IFEval | 9/10 | — |
| LLM-judge refusal | 0,00% | MLX control: 10,8% |
| Throughput (RTX 5070 Ti, s8) | 199,1 / 215,7 tok/s | B=8 344,1; 16K NIAH 1.998 pp/s |
| Throughput (RTX 5060 Ti, s8) | 128,2 / 134,6 tok/s | B=8 198,3 |
| Throughput (GB10) | 61,2 / 79,8 tok/s | C12 201,8 |
| Tasa de rechazo | 0,0% | 0 stalls |

## Requisitos de hardware

- **VRAM estimada en inferencia**: 12,70 GiB (13,64 GB) de payload en el archivo unico `.basalt`; encaja en GPUs de 16 GB con margen para contexto (la ejecucion en 5070 Ti uso 16.384 tokens de contexto).
- **GPUs recomendadas**: NVIDIA GeForce RTX 5070 Ti (16 GB GDDR7) y RTX 5060 Ti (16 GB GDDR7), ambas con ejecuciones registradas; NVIDIA GB10 Grace Blackwell Superchip (128 GB de memoria unificada) tambien registrada.
- **Consumer GPU**: si, cabe en GPUs de 16 GB como las citadas. Hardware distinta esta no probado, no soportado.
- **Opciones de despliegue**: el pack es nativo para el motor Basalt (`basalt-fitq2-7096f58500` o `basalt-fitq2-29120ad`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. Existe ademas una ruta de control en MLX para Apple Silicon (M1 Max).
- **Latencia y throughput estimados**: 199,1/215,7 tok/s en 5070 Ti; 128,2/134,6 tok/s en 5060 Ti; 61,2/79,8 tok/s en GB10; 0 stalls registrados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT | 26,39 B (MoE, 128 exp., 8 activos) | 1.048.576 | Apache 2.0 | `.basalt` (12,70 GiB), motor Basalt | PPL 5,4853, KLD 0,0394, 0% rechazo |
| 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,7 B (MoE) | 1.048.576 | Apache 2.0 (mismo base) | BF16, safetensors (no disponible) | Base del pack; PPL de referencia 5,5891 |
| Control MLX (Apple M1 Max) | no disponible | no disponible | no disponible | MLX | 77,5% en uniform 4K, 10,8% rechazo |
| Apple M1 Max Metal FA | no disponible | no disponible | no disponible | Metal FA | 85,0% en uniform 4K |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; las unicas referencias son la build BF16 base y las comparaciones internas del autor con MLX y Metal FA en Apple M1 Max.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el proceso de abliteration reduce rechazos, lo que puede incrementar la probabilidad de respuestas no deseadas en contenido sensible y debe evaluarse antes de su uso.
- Riesgo de alucinacion: no hay una metrica directa de alucinacion en la informacion; el autor reporta MMLU y MATH perfectos en la muestra (10/10) pero el conjunto evaluado es pequeno (40 preguntas uniformes 4K), por lo que la precision general no puede extrapolarse de forma fiable.
- Limitaciones de contexto: el modelo esta configurado a 1.048.576 tokens, pero las ejecuciones registradas en 16 GB usaron 16.384 tokens de contexto; la longitud maxima real en hardware de 16 GB puede estar limitada por la memoria.
- Idiomas: no disponibles en la model card; no se confirma soporte multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero la build abliterated y la cuantizacion son modificaciones de terceros por lo que conviene revisar los terminos del modelo base (Thinking Machines) y de 3MPER0RR antes de produccion.
- Caveat de produccion: el formato `.basalt` solo se ejecuta en el motor Basalt (no portable a otros motores como vLLM o llama.cpp segun la informacion disponible); 15 archivos en el repo, con 1 archivo de pesos de 12,70 GiB en Git LFS.
- El modelo requiere leer AGENTS.md antes de la configuracion segun la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT
- Modelo base (3MPER0RR): https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Revision citada del modelo base: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/tree/2ec62abb06
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Coleccion FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Archivo de pesos: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT/blob/06cd816f362d107894029de71b95ea3a06c60cd0/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT.basalt
