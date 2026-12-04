# mseo3/qwen35-9b-base-nemoterm-sft-s3500

## Resumen

qwen35-9b-base-nemoterm-sft-s3500 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. Se trata del checkpoint correspondiente al paso 3.500 de un entrenamiento planificado a 10 epocas (28.580 pasos), realizado sobre el corpus nvidia/Nemotron-Terminal-Corpus, un conjunto de datos orientado a interacciones de terminal y entornos de linea de comandos. El resultado es un modelo de 9.409.813.744 parametros especializado en tareas de agente de terminal.

El modelo parte de la arquitectura hibrida de Qwen3.5, que combina capas de atencion completa con capas Gated DeltaNet (atencion lineal), e incorpora un entrenamiento con ventana de contexto de hasta 65.536 tokens y modo de razonamiento (etiquetas think) conservado en cada turno del asistente. El dataset de SFT contiene 365.856 filas multi-turno y 6,45 mil millones de tokens.

Su relevancia es acotada pero especifica: es un checkpoint intermedio de un experimento de investigacion sobre SFT de modelos para tareas de terminal, con receta reproducible (verl, FSDP sobre 4x H200) y licencia Apache 2.0. No es un modelo de proposito general pulido, sino una pieza de un pipeline de entrenamiento documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: capas de atencion completa (FlashAttention-3) y capas Gated DeltaNet (atencion lineal) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B-Base: un transformer hibrido con 24 capas Gated DeltaNet (atencion lineal con estado recurrente) combinadas con capas de atencion completa. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo 48 tensores que el modelo base tambien almacena en F32 (linear_attn.A_log y linear_attn.norm.weight de las 24 capas Gated DeltaNet), que se mantienen en F32. La cabeza MTP (multi-token prediction) no esta incluida: text_config.mtp_num_hidden_layers = 0. El config no fija attn_implementation; el entrenamiento uso flash_attention_3.

El entrenamiento es un SFT completo (no LoRA) sobre nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0), empaquetado como mseo3/nemotron-terminal-sft-qwen35-le64k: 365.856 filas multi-turno, 6,45 mil millones de tokens, secuencias de hasta 65.536 tokens y etiquetas think conservadas en cada turno del asistente. La receta usa verl sft_trainer_ray con 10 epocas planificadas (28.580 pasos), batch 128, learning rate 2e-5 con decaimiento coseno (ratio minimo 0,1), warmup 100, weight decay 0,01, gradient clipping 1,0, batch dinamico de 65.536 tokens por GPU, 4x H200 con FSDP (DP4), gradient checkpointing, Liger RMSNorm/SwiGLU y linear-CE fusionado en Triton. El presente checkpoint corresponde al paso 3.500. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) conservado en cada turno del asistente.
- Interaccion multi-turno con contexto largo de hasta 65.536 tokens.
- Tareas de terminal y linea de comandos: el entrenamiento se realizo sobre Nemotron-Terminal-Corpus, orientado a comandos, sesiones de shell y resolucion de tareas en terminal.
- Razonamiento de multiples pasos dentro de una sesion de terminal (multi-step reasoning), derivado de la naturaleza multi-turno del dataset.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agente de terminal para automatizacion de tareas de sistema: el modelo puede generar secuencias de comandos de shell y encadenar pasos correctivos a partir de la salida de comandos anteriores, gracias a su entrenamiento sobre sesiones de terminal multi-turno y su ventana de 65.536 tokens.
- Asistente de administracion de sistemas en entornos controlados: interpretar el estado de un servidor a partir de la salida de comandos (logs, `ps`, `df`) y proponer el siguiente comando, usando el modo think para razonar antes de actuar.
- Generacion de scripts de automatizacion (bash, pipelines de CI): el modelo ha visto corpus de terminal y puede producir comandos con contexto de errores previos dentro de la misma conversacion.
- Depuracion interactiva de fallos de build o despliegue: encadenar lecturas de logs y comandos de diagnostico en una sola sesion larga, aprovechando el contexto extendido.
- Investigacion sobre SFT y recetas de entrenamiento: el checkpoint es un punto intermedio reproducible (paso 3.500 de 28.580) util para estudiar la evolucion del aprendizaje en tareas de terminal con la receta verl/FSDP documentada.
- Evaluacion comparativa de checkpoints intermedios: al estar publicado con metadatos completos de entrenamiento, sirve para medir el efecto del numero de pasos sobre el rendimiento en tareas de terminal frente a otros checkpoints del mismo run.
- Base para ajustes posteriores (DPO, RL) en dominios de agentes de terminal: al estar licenciado Apache 2.0 y en safetensors, puede reutilizarse como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,41 mil millones de parametros), mas memoria para KV cache y activaciones; con contexto de 65.536 tokens el consumo adicional es significativo.
- En cuantizacion de 8 bits: alrededor de 10 GB de pesos; en 4 bits: alrededor de 5-6 GB de pesos, mas overhead.
- GPU recomendadas para bf16 con contexto largo: H100, H200, A100 80 GB; el entrenamiento se realizo en 4x H200.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB o menos solo mediante cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: al ser un modelo de la familia Qwen3.5 con arquitectura hibrida (Gated DeltaNet), la compatibilidad con vLLM, llama.cpp, Ollama o TGI depende del soporte de dicha arquitectura en cada herramienta; no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s3500 | 9,41 B | 65.536 | Apache 2.0 | Hugging Face (21 descargas) |
| Qwen/Qwen3.5-9B-Base | 9 B (aproximado) | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de 9B para agentes de terminal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 28.580 planificados), por lo que su calidad es inferior a la de un modelo con el entrenamiento completado.
- El ajuste esta muy especializado en tareas de terminal; su rendimiento en conversacion general, codigo convencional o dominios ajenos al terminal puede degradarse respecto al modelo base.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del corpus Nemotron-Terminal y del modelo base Qwen3.5-9B-Base.
- Riesgo de alucinacion: no evaluado; en tareas de terminal, la generacion de comandos incorrectos puede tener consecuencias destructivas, por lo que requiere supervision humana.
- Idiomas soportados no documentados; el corpus de entrenamiento es en ingles presumiblemente, pero no se confirma.
- El modo think conservado en todos los turnos implica mayor consumo de tokens en inferencia.
- No incluye la cabeza MTP, lo que puede afectar a tecnicas de decodificacion especulativa que la requieran.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento es CC-BY-4.0 y debe respetarse la atribucion correspondiente.
- El config no fija attn_implementation; es necesario configurar explicitamente el backend de atencion al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s3500
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset de SFT: https://huggingface.co/mseo3/nemotron-terminal-sft-qwen35-le64k
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Corpus original: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
