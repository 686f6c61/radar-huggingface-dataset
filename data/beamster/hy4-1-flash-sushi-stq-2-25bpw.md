# beamster/Hy4.1-Flash-Sushi-STQ-2.25bpw

## Resumen

Hy4.1-Flash-Sushi-STQ-2.25bpw es una cuantizacion del modelo multimodal tencent/Hy4.1-flash preparada por el usuario beamster para ejecutarse en Apple Silicon mediante el motor de inferencia nativo sushi. El modelo base es un transformer MoE multimodal con torre de vision, disenado para tareas image-text-to-text y conversacion.

La cuantizacion aplica el esquema STQ (de beamivalice) a los expertos enrutados (48 capas x 512, top-16) a 2,25 bits por peso de media, mientras que el tronco y el `lm_head` se mantienen a 5 bits. Las tablas Engram se almacenan en formato FAST8 (60,24 GiB) y se transmiten desde SSD con cache de filas en RAM, de modo que el modelo cabe completamente en la memoria unificada de un Mac de 64 GB (huella Metal residente de 51,2 GB).

El repositorio ocupa 112,6 GB en disco (44,65 GiB de pesos + 60,24 GiB de tablas Engram) e incluye un drafter DFly2.1 para decodificacion especulativa en streaming, asi como la torre de vision en FAST8. La relevancia actual radica en que permite ejecutar un MoE multimodal de contexto muy largo (hasta 1.048.576 tokens) en equipos de consumo Apple con una perdida medida de calidad de 0,07210 de KLD global frente al profesor BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hy_v4_flash) con torre de vision y tablas Engram |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (top-16 sobre 512 expertos enrutados en 48 capas) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | STQ pair1 2,25 bpw (expertos), STQ spec1 5 bits (tronco y lm_head), affine 8 bits g=64 (embedding), FAST8 (tablas Engram y torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors, con componentes en formatos propios de sushi (STQ, FAST8) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE multimodal de la familia Hunyuan (tag hy_v4_flash) con 48 capas, 512 expertos enrutados con top-16 y torre de vision integrada, orientado al pipeline image-text-to-text. La informacion disponible en esta ficha corresponde a la cuantizacion, no al proceso de entrenamiento del modelo original: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta version reside en el esquema de compresion y ejecucion. Los expertos enrutados se cuantizan a 2,25 bpw en formato STQ pair1-w16-v1, el tronco y el `lm_head` a 5 bits (spec1-w15) y el embedding a 8 bits affine con grupo 64. Las tablas Engram de 60,24 GiB se codifican en FAST8 y se leen por streaming desde SSD con cache de filas, permitiendo residencia completa en 51,2 GB de memoria Metal. Se incluye un drafter DFly2.1 para decodificacion especulativa en streaming, y la torre de vision se mantiene en FAST8.

## Capacidades

- Generacion de texto y conversacion multiturno con ventana de hasta 1.048.576 tokens.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento y matemáticas: evaluados especificamente en la matriz de calidad (categorias math y reasoning).
- Generacion de codigo: categorias code y stem evaluadas en el conjunto de calibracion KLD.
- Capacidad multilingue: el conjunto de evaluacion incluye una categoria multilingual de 813 posiciones.
- Decodificacion especulativa en streaming mediante el drafter DFly2.1 incluido.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible como dato explicito en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 64 GB: el modelo cabe completo en memoria unificada (51,2 GB de huella Metal), lo que permite conversaciones privadas sin conexion en Apple Silicon.
- Analisis de documentos largos con imagenes: la ventana de 1.048.576 tokens permite procesar libros, informes y contratos con figuras en una sola pasada, manteniendo el contexto completo sin fragmentacion.
- Revision de codigo y generacion en entornos locales: la categorizacion code (KLD 0,02006, top-1 97,66%) y stem (KLD 0,03965) indica una degradacion baja en tareas tecnicas, adecuada para asistencia de desarrollo en maquina local.
- Investigacion y prototipado sin GPU: al requerir solo macOS 26.2 y Apple Silicon, sirve para equipos de investigacion con portatiles o estaciones Mac, sin depender de aceleradores CUDA.
- Vision por computacion en pipelines documentales: la torre de vision en FAST8 permite extraer y describir informacion de imagenes dentro de flujos conversacionales de un solo dispositivo.
- Evaluacion de cuantizaciones extremas: con 2,25 bpw en expertos y metricas KLD publicadas por categoria, es un punto de referencia para estudiar el compromiso entre compresion y calidad en MoE multimodales.
- Generacion asistida con contexto largo en aplicaciones de escritorio: la decodificacion especulativa con DFly2.1 reduce la latencia en respuestas largas sobre contextos extensos.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion publicadas por el autor (KLD a primer EOS, 16x512 vs profesor BF16, KV en BF16):

| Categoria | KLD a primer EOS | Top-1 | Posiciones |
|---|---:|---:|---:|
| code | 0,02006 | 97,66 % | 1.024 |
| math | 0,02898 | 95,02 % | 1.024 |
| reasoning | 0,07491 | 89,84 % | 1.024 |
| design | 0,06949 | 92,48 % | 1.024 |
| wikitext | 0,03165 | 99,12 % | 1.024 |
| multilingual | 0,09094 | 91,88 % | 813 |
| story | 0,22502 | 84,77 % | 1.024 |
| stem | 0,03965 | 93,55 % | 1.024 |
| all | 0,07210 | 93,07 % | 7.981 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor no proporciona metricas de velocidad o throughput.

## Requisitos de hardware

- Memoria: huella Metal residente de 51,2 GB; disenado para un Mac con 64 GB de memoria unificada.
- Almacenamiento: 112,6 GB de repositorio (104,89 GiB en disco: 44,65 GiB de pesos + 60,24 GiB de tablas Engram); se recomienda SSD rapido por el streaming de las tablas Engram.
- Plataforma: exclusivamente Apple Silicon con macOS 26.2 o posterior; no es compatible con CUDA ni con GPUs NVIDIA.
- Motor de inferencia: solo sushi (motor nativo de Apple Silicon). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos en la informacion disponible.
- GPUs recomendadas: ninguna GPU dedicada; se ejecuta en el chip Apple (memoria unificada). Modelos concretos de chip no disponibles.
- Aceleracion: decodificacion especulativa en streaming con el drafter DFly2.1 incluido; latencia y throughput estimados no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Hy4.1-Flash-Sushi-STQ-2.25bpw (esta ficha) | cuantizacion de tencent/Hy4.1-flash | STQ 2,25 bpw (expertos), 5 bits (tronco) | 1.048.576 | tencent-hy-license | Apple Silicon, motor sushi |
| tencent/Hy4.1-flash (base) | MoE multimodal original | BF16 (presumible, no disponible) | no disponible | tencent-hy-license | GPU generica |
| tencent/Hy4.1-flash (otras cuantizaciones GGUF/MLX) | cuantizacion del mismo base | no disponible | heredado del base | tencent-hy-license | llama.cpp / MLX |

No se dispone de datos de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del ecosistema sushi: solo funciona en Apple Silicon con macOS 26.2 o posterior; no hay ruta de despliegue en CUDA.
- La cuantizacion a 2,25 bpw degrada especialmente la categoria story (KLD 0,22502, top-1 84,77 %) y multilingual (KLD 0,09094); usar con cautela en generacion narrativa y textos no ingleses.
- Las tablas Engram (60,24 GiB) se transmiten desde SSD: la latencia dependera de la velocidad de disco y del acierto de la cache de filas.
- Licencia tencent-hy-license (other): hay que revisar los terminos completos antes de cualquier uso comercial o redistribucion.
- Idiomas soportados no declarados en la ficha; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- El recuento de parametros no esta verificado en el Hub; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de ese dato.
- Requiere 112,6 GB de disco libre, lo que excluye equipos con almacenamiento reducido.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/beamster/Hy4.1-Flash-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor sushi (beamivalice): https://github.com/beamivalice/sushi
- Guia de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (ddalcu): https://github.com/ddalcu/mlx-serve
