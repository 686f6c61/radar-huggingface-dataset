# asf0/Agent-Venus-125BA6B-Strix-Mix-H128

## Resumen

Agent-Venus-125BA6B-Strix-Mix-H128 es una cuantizacion especializada del modelo base inclusionAI/Agent-Venus-125BA6B, publicada por el usuario asf0 el 28 de diciembre de 2026. El modelo base es un transformer MoE de tipo agente con capacidades de imagen-a-texto, y esta version comprimida se disena especificamente para ejecutarse en hardware AMD Strix Halo (arquitectura gfx1151) mediante el stack libstrix, que incluye un fork propio de vLLM con kernels personalizados para Hadamard-128 y LUT16.

La relevancia de esta publicacion es practica: reduce un modelo de aproximadamente 125.000 millones de parametros a 131,9 GiB en disco (141,6 GB de repositorio) mediante una combinacion de cuantizacion LUT16-g32 con rotacion de Hadamard-128 en los expertos enrutados, capas MoE en W8 y PLE en FP8, manteniendo un modo de pensamiento nativo (MTP-1) y capacidades de funcionamiento como agente. El objetivo declarado es ofrecer alternativas de despliegue local en hardware AMD con aceleracion ROCm sin depender de GPUs NVIDIA.

La licencia Apache 2.0 del modelo base se mantiene heredada, y los resultados reportados por el autor incluyen un val_kl de 0,03149, una tasa de acierto top-1 del 94,23 % y un resultado en GSM8K emparejado de 245/250 (98,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion estandar, PLE (Positional Language Embedding) en FP8 y cabeza MTP-1 nativa |
| Parametros totales | 80.909.549.459 (pesos en el Hub; el modelo base se denomina 125BA6B, no se detalla el desglose exacto) |
| Parametros activos | 6B segun el nombre del modelo (A6B); no se detalla el numero exacto en la tarjeta |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LUT16-g32, W8-g32, W8-MoE, FP8 (PLE), Hadamard-128 (H128), W5 (soporte de kernels), GSQ-RCO |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con overlay strix_overlay.safetensors (2,88 GiB) y compresion compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de tipo agente derivado de inclusionAI/Agent-Venus-125BA6B. La cuantizacion realizada por asf0 aplica rotacion de Hadamard-128 con ponderacion Hessiana sobre 512 expertos enrutados distribuidos en 48 capas, usando el metodo LUT16-g32, mientras que 3 capas MoE con valores atipicos se mantienen en W8. Las unidades densas se almacenan en un overlay precalculado (strix_overlay.safetensors de 2,88 GiB con 192 unidades W8-g32+H128), el PLE se guarda en FP8 (47,7 GiB, descargado del disco en Strix Halo) y la cabeza MTP-1 nativa permanece intacta con 31 tensores mtp.*. El proceso de cuantizacion mediante KL-QAD se realizo en 160 pasos, alcanzando un val_kl de 0,03149 y un 94,23 % de top-1.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se uso RLHF o DPO. El modelo se etiqueta con pipeline image-text-to-text, por lo que se infiere soporte multimodal de entrada de imagen y texto, aunque no se detallan las capas de vision ni el codificador visual.

## Capacidades

- Generacion de texto y razonamiento conversacional.
- Capacidades de imagen-a-texto (entrada multimodal), segun el pipeline_tag declarado.
- Funcionamiento como agente con soporte de mode de pensamiento nativo (MTP-1, modo "thinking on/off").
- Razonamiento matematico (evaluado en GSM8K con un 98 % de acierto en modo emparejado).
- No se documenta explicitamente tool calling ni function calling, aunque la naturaleza "Agent" del modelo base sugiere soporte.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el modelo esta disenado para ejecutarse con el stack libstrix y la imagen Docker strix-vllm, permitiendo desplegar un MoE de 6B activos en un equipo con arquitectura gfx1151 sin GPU NVIDIA.
- Atencion al cliente automatizada en conversaciones multi-turno: el modelo mantiene razonamiento con modo de pensamiento flexible y puede atender dialogos conversacionales con latencias de 39,8 a 85,0 tok/s segun el tamano de lote.
- Razonamiento matematico asistido: con un 98 % en GSM8K emparejado, es adecuado para tutores o asistentes de resolucion de problemas que requieran capacidades de pensamiento activables.
- Agentes automatizados con planificacion multi-paso: el sufijo "Agent" del modelo base y su cabeza MTP-1 nativa lo orientan a flujos de agente con generacion especulativa.
- Procesamiento de imagenes y texto en entornos de borde: al soportar image-text-to-text, puede emplearse en tareas de describir graficos, extraer informacion de imagenes o responder preguntas sobre capturas.
- Evaluacion de tecnicas de cuantizacion en investigacion: el modelo publica metricas de KL, top-1 y GSM8K emparejado con McNemar, lo que facilita reproducir experimentos con LUT16-g32, Hadamard-128 y KL-QAD.

## Benchmarks y rendimiento

| Benchmark | Valor |
|---|---|
| Validacion etapa 3 (512 secuencias) | val_kl = 0,03149 (mejor), val_top1 = 94,23 % |
| Paridad NPU vs GPU @ 2k | 0,02279 (p95 = 0,1073), top-1 = 95,47 % |
| GSM8K emparejado (n=250, thinking off) | 245/250 (98,0 %) frente a GSQ (242/250), McNemar p = 0,2500 |
| Velocidad (n=1/4/8, nospec → MTP-1) | 29,1 / 58,6 / 71,3 → 39,8 / 71,3 / 85,0 tok/s (1,864 tok/step, +24–41 % frente a GSQ) |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 141,6 GB en disco; el propio autor indica 131,9 GiB en disco y 47,7 GiB de PLE que se descargan del disco en Strix Halo. No se proporciona una cifra exacta de VRAM minima.
- Hardware objetivo: AMD Strix Halo (gfx1151) exclusivamente, mediante el stack libstrix con la imagen Docker strix-vllm. No es compatible con GPUs NVIDIA ni con vLLM upstream estandar.
- Opciones de despliegue: docker compose con la receta agent-venus-125b-strix-mix.yaml del repositorio asf0/libstrix. Soporta kernels Hadamard-128 fusionados, LUT16 y W5, y requiere el formato de carga strix_overlay_v1.
- Rendimiento: 39,8 tok/s con lote 1, 71,3 tok/s con lote 4 y 85,0 tok/s con lote 8, usando MTP-1 (generacion especulativa nativa), lo que supone entre un 24 % y un 41 % de aceleracion frente a la cuantizacion GSQ de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-Strix-Mix-H128 | 80,9 mil M en disco (6B activos) | No disponible | GSM8K 98 %, top-1 94,23 %, val_kl 0,03149 | apache-2.0 | Hugging Face (asf0) |
| inclusionAI/Agent-Venus-125BA6B (base) | 125 mil M (6B activos) | No disponible | No disponible | apache-2.0 (presumible) | Hugging Face (inclusionAI) |
| GSQ-RCO Universal W4A16 (vLLM) | Mismo modelo base | No disponible | 242/250 en GSM8K (referencia del autor) | apache-2.0 | Coleccion en Hugging Face (asf0) |

No se dispone de comparativas con modelos de la misma categoria fuera de las referencias que el propio autor incluye.

## Limitaciones y advertencias

- Compatibilidad exclusiva con AMD Strix Halo (gfx1151) y el stack libstrix: no es cargable en vLLM upstream, llama.cpp ni Ollama estandar, ni en GPUs NVIDIA directamente.
- Dependencia de un repositorio y una imagen Docker mantenidos por un unico autor; riesgo de abandono o incompatibilidades con actualizaciones de vLLM.
- Modelo cuantizado: aunque las metricas KL y top-1 son buenas, la cuantizacion introduce degradacion acumulada, y la fidelidad frente al modelo base original no se reporta con detalle en la tarjeta.
- El modelo base tiene aproximadamente 125 mil millones de parametros (6B activos) y ocupa 141,6 GB en disco, lo que exige hardware de gran capacidad de almacenamiento y memoria.
- Sesgos y alucinacion: no se documentan analisis especificos de sesgo ni evaluaciones de seguridad para este modelo.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Uso comercial permitido por la licencia apache-2.0 heredada, pero se recomienda verificar las restricciones del modelo base inclusionAI/Agent-Venus-125BA6B.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- Modelo muy reciente (creado el 28 de diciembre de 2026) con 6 descargas y 0 likes: no existe validacion independiente de su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Agent-Venus-125BA6B-Strix-Mix-H128
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Repositorio libstrix: https://github.com/asf0/libstrix
- Receta de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/agent-venus-125b-strix-mix.yaml
- Coleccion GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
