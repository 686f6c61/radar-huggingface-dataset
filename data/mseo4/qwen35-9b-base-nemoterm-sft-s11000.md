# mseo4/qwen35-9b-base-nemoterm-sft-s11000

## Resumen

`qwen35-9b-base-nemoterm-sft-s11000` es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo4. Se corresponde con el paso 11.000 de un entrenamiento planificado de 10 épocas (28.580 pasos) sobre el corpus Nemotron-Terminal-Corpus de NVIDIA, con 365.856 filas multiturno y 6,45 mil millones de tokens de longitud máxima 65.536. El objetivo declarado es especializar el modelo base en tareas de terminal y ejecución de comandos con razonamiento multi-turno.

El resultado es un checkpoint intermedio con 9.409.813.744 parámetros almacenados en `safetensors` (18,8 GB en el repositorio), licencia Apache 2.0 y pesos fusionados desde los shards FSDP en fp32 a bf16, salvo 48 tensores que se mantienen en F32. Es relevante porque documenta una receta reproducible de SFT a gran contexto (65.536 tokens) sobre un modelo Qwen3.5 con capas híbridas Gated DeltaNet, y porque el checkpoint está disponible públicamente para experimentación.

No incluye la cabeza MTP (`text_config.mtp_num_hidden_layers = 0`) ni define `attn_implementation` en la configuración. No se han publicado benchmarks ni descripción del contenido del overlay de plantilla de tokenizer utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas Gated DeltaNet (atención lineal) y resto de capas de atención estándar; no se detalla el número total de capas |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bf16, con 48 tensores en F32) |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 48 tensores en F32) |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye sobre Qwen/Qwen3.5-9B-Base (@68c46c4b) con un overlay de tokenizer y plantilla (`mseo3/qwen35-9b-base-opd-overlay` @76383896). La arquitectura base de Qwen3.5 incluye capas lineales de tipo Gated DeltaNet (24 en total), cuyos tensores `linear_attn.A_log` y `linear_attn.norm.weight` se conservan en F32 tras la fusión. El entrenamiento SFT se realizó sobre `nvidia/Nemotron-Terminal-Corpus` (CC-BY-4.0), procesado como `mseo3/nemotron-terminal-sft-qwen35-le64k` @ac877ee2: 365.856 filas multiturno, 6,45 B de tokens, secuencias de hasta 65.536 tokens, con etiquetas think conservadas en cada turno del asistente y un tokenizer SFT denominado `sfttok-preserve`.

La receta utilizada es `verl sft_trainer_ray` (mopdRL nemoterm-q35 @cb5ee536): 10 épocas, 28.580 pasos, batch 128, learning rate 2e-5 con decaimiento coseno hasta un ratio mínimo de 0,1, warmup de 100 pasos, weight decay 0,01, clipping 1,0, batch dinámico de 65.536 tokens por GPU y checkpointing de gradientes. Los pasos 1-5.000 se ejecutaron sobre 4 GPUs H200 con FSDP (DP4), Liger RMSNorm/SwiGLU, FlashAttention-3 y cross-entropy fusionada en Triton; a partir del paso 5.001 se cambió a 4 GPUs B200 con FlashAttention-2, Liger RMSNorm/SwiGLU y cross-entropy estándar, reanudando con optimizador, scheduler y orden de datos desde el paso 5.000. Los pesos finales se fusionaron de los shards FSDP en fp32 a bf16.

## Capacidades

- Generación de texto y razonamiento multiturno, heredados del modelo base Qwen3.5-9B-Base.
- Especialización declarada en tareas de terminal y uso de líneas de comandos, conforme al corpus Nemotron-Terminal-Corpus.
- Preservación de etiquetas think en turnos del asistente durante el entrenamiento (modo de razonamiento explícito).
- Capacidad de manejar entradas de hasta 65.536 tokens.
- Generación de código y matemáticas: heredadas del modelo base; el ajuste puede haber alterado ligeramente su comportamiento.
- Tool calling / function calling, agentes y capacidades multilingües: no documentadas específicamente en la model card; dependen del modelo base.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de operaciones en terminal: el modelo puede resolver tareas multiturno de shell con contexto de hasta 65.536 tokens, útil para sesiones largas de diagnóstico de sistemas.
- Agentes de automatización de DevOps: dado que se entrenó con trazas de terminal, puede generar comandos y secuencias de acciones encadenadas en entornos de CI/CD o gestión de servidores.
- Depuración interactiva de logs extensos: la ventana de 65.536 tokens permite cargar ficheros de log grandes y razonar sobre ellos sin truncar.
- Generación asistida de scripts y one-liners: puede producir comandos y scripts de shell a partir de descripciones, apoyándose en el conocimiento del modelo base.
- Investigación de recetas SFT: el checkpoint documenta una receta reproducible (verl, FSDP, B200/H200) con hyperparámetros detallados, útil como referencia para reproducir entrenamientos a gran contexto.
- Evaluación de impacto del ajuste con Nemotron-Terminal: sirve para medir cuánto cambia el modelo base tras 11.000 pasos de SFT sobre un corpus específico, comparando resultados contra Qwen/Qwen3.5-9B-Base.
- Punto de partida para continuar entrenamiento: al publicarse en el paso 11.000 de 28.580, puede utilizarse como checkpoint intermedio para comparar cosenos con el SFT final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~19 GB de pesos, más activaciones, caché KV para 65.536 tokens y overhead de runtime; con cuantización a 8 bits se reduce a ~10 GB de pesos y a 4 bits a ~5 GB (no se han publicado cuantizaciones oficiales).
- GPU recomendadas: A100 80 GB, H100 80 GB, B200 180 GB, RTX 4090 24 GB para cuantización en bf16 con contexto reducido o mediante cuantización a 4/8 bits.
- Compatibilidad con GPU de consumo: sí con RTX 4090 24 GB en bf16 (requiere contexto reducido o técnicas de offload) y sí con cuantización 4/8 bits en GPUs de 16 GB o superiores (estimación, no publicado).
- Opciones de despliegue: vLLM, TGI, llama.cpp/GGUF (necesita conversión desde safetensors), Ollama (requiere conversión); no se ha publicado ninguna integración oficial.
- Latencia y throughput: no disponibles; el modelo incluye 24 capas Gated DeltaNet que reducen el coste lineal frente a atención completa en secuencias largas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s11000 | 9.409.813.744 | 65.536 (entrenamiento) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B-Base | 9B aprox. | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) |
| mseo3/nemotron-terminal-sft-qwen35-le64k | No disponible | 65.536 (según la receta) | No disponible | Apache 2.0 (hereda) | Hugging Face (dataset/artefacto de entrenamiento) |
| Otros SFT de Nemotron-Terminal sobre Qwen | No disponible | Hasta 65.536 (receta referenciada) | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- Checkpoint intermedio (paso 11.000 de 28.580 planificados): no es el SFT final, por lo que el rendimiento puede ser inferior al de un entrenamiento completado.
- Sesgos: hereda los sesgos del corpus Nemotron-Terminal-Corpus y del modelo base Qwen3.5-9B-Base; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado; los modelos ajustados para terminal pueden generar comandos plausibles pero incorrectos o peligrosos, por lo que conviene supervisar la ejecución.
- Idiomas: no se declaran idiomas soportados; el SFT sobre un corpus en inglés puede degradar capacidades multilingües del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento de NVIDIA se distribuyen bajo CC-BY-4.0, lo que exige atribución y puede introducir condiciones adicionales según el uso.
- Configuración: no se define `attn_implementation`, y la cabeza MTP está desactivada (`mtp_num_hidden_layers = 0`); algunas implementaciones de decodificación especulativa no funcionarán.
- Overlay de tokenizer/plantilla: el modelo usa `mseo3/qwen35-9b-base-opd-overlay`, distinto del tokenizer del modelo base; hay que cargar el tokenizer correcto para evitar problemas de formato.
- Sin benchmarks ni评测 publicados: no es posible verificar la mejora frente al modelo base sin evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s11000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Dataset de entrenamiento (Nemotron-Terminal-Corpus): https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Dataset procesado: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Receta de entrenamiento (referencia verl): no disponible como URL directa en la información proporcionada
- Repositorio verl: https://github.com/volcengine/verl
