# karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw

## Resumen

VX-Hy4.1-flash-VTQ-5.1bpw es una cuantizacion GGUF v3 del modelo tencent/Hy4.1-flash realizada con VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantizacion vectorial sin calibracion. El modelo base es un transformer MoE de 220,26B parametros totales con 12B activos, 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos y 1 compartido), atencion MLA, iHC y una ventana de contexto de 1M tokens.

La conversion ocupa 96,43 GiB (103,54 GB) repartidos en 6 shards, con 5,324 bits por peso efectivos sobre el nucleo de 155,58B parametros, y esta disenada especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor VoltaXceed. Emplea tipos de tensor GGUF nativos propios (VTQ_T3..VTQ_T5, tipos 66, 68 y 69) que el llama.cpp estandar no puede decodificar.

Su relevancia radica en hacer viable un MoE de 155,58B parametros en hardware Volta de segunda mano con precision controlada (SQNR medido de 28,367 dB en los expertos enrutados y 45,30 dB en proyecciones densas), un nicho que habitualmente queda fuera de los formatos de cuantizacion mainstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), iHC y modulo Engram; arquitectura GGUF `hy_v4_flash` |
| Parametros totales | 220,26B (modelo base); 155,58B en el nucleo cuantizado |
| Parametros activos | 12B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ_T5 (tipo GGUF 69, superbloques de 128 elementos) para expertos MoE enrutados; Q8_0 para proyecciones densas; BF16 para embeddings y LM head; F32 para control, routing, indexing e iHC |
| Idiomas soportados | Ingles, chino, coreano, japones, multilingue |
| Licencia | tencent-hy-license (licencia "other") |
| Formato de pesos | GGUF v3, 6 shards, 103,54 GB (96,43 GiB), 1.379 tensores core |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE: 42 capas, de las cuales 41 son capas MoE con 512 expertos enrutados, 16 activos por token y 1 experto compartido. Incorpora Multi-head Latent Attention (MLA) para comprimir el KV cache, iHC (inhibitory Head Control) y un modulo Engram con tablas de busqueda de 120.832 entradas y 64,52 GiB de sidecars compartidos. El contexto nominal es de 1M tokens.

La cuantizacion VTQ 1.0 es un esquema de cuantizacion vectorial en retícula (lattice) sin calibracion, orientado a los Tensor Cores de Volta. Los expertos enrutados (41 capas x 512 expertos, 123 tensores, 148,579B parametros) se cuantizan a VTQ_T5 con SQNR medido frente a BF16 de 28,367 dB (minimo por capa 28,366 dB). Las proyecciones densas (530 tensores, 6,182B parametros), que incluyen MLA q/k/v/o, FFN denso, expertos compartidos y Engram KV fusionado, usan Q8_0 con SQNR medio de 45,30 dB (minimo 43,67 dB). Embeddings y LM head (2 tensores, 0,742B parametros) se mantienen en BF16 sin perdida, y los 724 tensores de control, routing, indexing e iHC (0,075B parametros) en F32. El tag `speculative-decoding` indica soporte de decodificacion especulativa en el ecosistema de inferencia.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y capacidades multilingues en ingles, chino, coreano y japones.
- Soporte de arquitectura MoE con enrutamiento de 512 expertos y 16 activos por token.
- Contexto de 1M tokens, apto para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa (segun los tags del repositorio).
- Modulo Engram con tablas de busqueda para memoria externa de conocimiento.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo gestiona conversaciones multi-turno en ingles, chino, coreano y japones con hasta 1M tokens de contexto, lo que permite mantener el historial completo de una sesion sin truncar.
- Analisis de documentos extensos: con 1M tokens de ventana puede procesar informes, contratos o bases de codigo completas en una sola pasada, util para resumen y extraccion de datos.
- Despliegue en infraestructura Volta existente: parques de servidores con Tesla V100 (7-8 unidades de 16 GB o 4 de 32 GB) pueden servir un MoE de 155,58B parametros gracias a la cuantizacion VTQ orientada a sm_70, sin necesidad de migrar a Ampere o superior.
- Asistente multimodal imagen-texto: el pipeline `image-text-to-text` permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas tecnicos.
- Generacion de codigo y asistencia tecnica: el modelo base de 220,26B con 12B activos ofrece capacidad de razonamiento y codigo con coste de computo reducido por token, adecuado para integracion en IDE o pipelines de revision.
- Investigacion sobre cuantizacion vectorial: el repositorio sirve como caso de estudio reproducible de VTQ 1.0 con metricas SQNR publicadas por bloque de tensores, util para evaluar el impacto de la cuantizacion en modelos MoE grandes.
- Prototipado de agentes con memoria Engram: las tablas de busqueda de 120.832 entradas permiten experimentar con recuperacion de conocimiento externo integrada en el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento de la cuantizacion es el SQNR medido frente a la fuente BF16:

| Componente | Tipo | Parametros | SQNR medio | SQNR minimo |
|---|---|---|---|---|
| Expertos MoE enrutados (41L x 512E) | VTQ_T5 (GGUF 69) | 148,579B | 28,367 dB | 28,366 dB |
| Proyecciones densas | Q8_0 | 6,182B | 45,30 dB | 43,67 dB |
| Embeddings y LM head | BF16 | 0,742B | sin perdida | sin perdida |
| Control, routing, indexing, iHC | F32 | 0,075B | sin perdida | sin perdida |

## Requisitos de hardware

- VRAM recomendada: 112-128 GiB (7-8 x V100-16GB o 4 x V100-32GB) para la maxima fidelidad.
- RAM del host: 64+ GiB para el modulo Engram.
- GPU objetivo principal: NVIDIA Volta (sm_70), es decir, Tesla V100 y Titan V.
- GPUs compatibles segun el ecosistema Xceed: Turing (sm_75: T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (sm_80/86: A100, RTX 30), Ada Lovelace (sm_89: RTX 40, L40S, RTX 6000 Ada) y Blackwell (sm_100a/120a/121a: B200, RTX 50, DGX Spark).
- No cabe en GPUs consumer de gama media: el peso total de 103,54 GB exige al menos 112 GiB de VRAM agregada.
- Motores de despliegue: CUDAXceed (hub unificado) y los forks por arquitectura VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. El llama.cpp estandar no decodifica los tipos VTQ.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-VTQ-5.1bpw | 155,58B nucleo (220,26B base, 12B activos) | 1M | VTQ_T5 + Q8_0 + BF16 + F32, 5,324 bpw | tencent-hy-license | Volta sm_70 y superiores via CUDAXceed |
| tencent/Hy4.1-flash (base) | 220,26B (12B activos) | 1M | BF16 original | tencent-hy-license | GPUs de gran memoria (no disponible el detalle) |
| Cuantizaciones GGUF estandar de modelos MoE de ~150B | no disponible | no disponible | Q4_K_M / Q8_0 tipicos de llama.cpp | depende del modelo | Ampere/Ada/Blackwell via llama.cpp |

La ventaja diferencial frente al modelo base es la reduccion de 220,26B en BF16 a 103,54 GB, con la perdida acotada a 28,367 dB de SQNR en los expertos. Frente a cuantizaciones GGUF estandar, el punto fuerte es la compatibilidad nativa con Volta sm_70, que los formatos mainstream no cubren de forma optimizada.

## Limitaciones y advertencias

- Requiere motores de inferencia especificos (CUDAXceed o los forks Xceed); llama.cpp estandar no puede cargar los tipos VTQ_T3..VTQ_T5.
- La licencia tencent-hy-license es de tipo "other": es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Los sidecars compartidos (64,52 GiB) se alojan en karwin7664/VX-Hy4.1-flash-Shared y son obligatorios para ejecutar el modelo; hay que descargarlos aparte.
- La cuantizacion introduce perdida medible: 28,367 dB de SQNR en los expertos enrutados frente a 45,30 dB en las proyecciones densas, lo que puede afectar a tareas sensibles a la precision numerica.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas: aunque el tag incluye "multilingual", los idiomas declarados explicitamente son ingles, chino, coreano y japones; el rendimiento en castellano no esta documentado.
- El repositorio tiene 561 descargas y 0 likes, sin resultados de benchmarks publicados, por lo que la validacion en tareas reales queda pendiente.
- El consumo de VRAM (112-128 GiB) impide su ejecucion en una unica GPU consumer.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Sidecars compartidos: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
