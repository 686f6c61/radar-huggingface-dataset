# mseo3/qwen35-9b-base-nemoterm-sft-s4000

## Resumen

qwen35-9b-base-nemoterm-sft-s4000 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. El modelo se ha entrenado sobre Nemotron-Terminal-Corpus (CC-BY-4.0), un corpus orientado a interacciones de terminal y entornos de linea de comandos, lo que lo especializa en tareas de agente de terminal, ejecucion de comandos y resolucion de problemas en shell. El checkpoint publicado corresponde al paso 4000 de un entrenamiento planificado de 28.580 pasos (10 epocas).

El modelo conserva la arquitectura hibrida del Qwen3.5-9B-Base, que combina capas de atencion completa con capas Gated DeltaNet (atencion lineal), y mantiene el modo de razonamiento con etiquetas think en cada turno del asistente. Con 9.409.813.744 parametros y una ventana de contexto de hasta 65.536 tokens, esta pensado para desarrolladores que necesitan un modelo de ~9B especializado en flujos de trabajo de terminal, con licencia Apache 2.0 y pesos en safetensors.

Su relevancia radica en que es un ejemplo de especializacion vertical sobre un modelo base reciente: en lugar de un modelo generalista, ofrece un comportamiento afinado para tareas de agente en terminal, con el modo de razonamiento preservado durante el SFT. El repo ocupa 18,8 GB y tiene un uso muy limitado (21 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: capas de atencion completa (FlashAttention-3 en entrenamiento) y 24 capas Gated DeltaNet (atencion lineal) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con 48 tensores en F32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) con un overlay de tokenizer y plantilla (mseo3/qwen35-9b-base-opd-overlay @76383896). La arquitectura es un transformer hibrido: combina capas de atencion completa con 24 capas Gated DeltaNet (atencion lineal), cuyos tensores linear_attn.A_log y linear_attn.norm.weight se mantienen en F32. El cabezal MTP (multi-token prediction) no esta incluido: text_config.mtp_num_hidden_layers = 0. La configuracion no fija attn_implementation, aunque el entrenamiento uso flash_attention_3.

El entrenamiento es un SFT completo sobre el dataset mseo3/nemotron-terminal-sft-qwen35-le64k (@ac877ee2), construido a partir de nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0): 365.856 filas multi-turno, 6.450 millones de tokens, con secuencias de hasta 65.536 tokens y el razonamiento (etiquetas think) conservado en cada turno del asistente. La receta usa verl sft_trainer_ray (mopdRL nemoterm-q35 @cb5ee536), 10 epocas (28.580 pasos planificados), batch 128, learning rate 2e-5 con decaimiento coseno (ratio minimo 0,1), warmup 100, weight decay 0,01, gradient clipping 1,0, batch dinamico de 65.536 tokens por GPU, 4x H200 con FSDP (DP4), gradient checkpointing, Liger RMSNorm/SwiGLU, FlashAttention-3 en las capas de atencion completa y linear-CE fusionado de verl (Triton). Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo los 48 tensores que el modelo base tambien almacena en F32.

## Capacidades

- Generacion de texto y razonamiento con modo thinking: el SFT preserva las etiquetas think en cada turno del asistente, por lo que el modelo mantiene el razonamiento explicito antes de responder.
- Tareas de terminal y linea de comandos: especializado en el corpus Nemotron-Terminal, orientado a interacciones multi-turno con shell, ejecucion de comandos y resolucion de errores en terminal.
- Razonamiento multi-paso: el formato multi-turno del dataset y la ventana de 65.536 tokens permiten cadenas largas de acciones y observaciones.
- Contexto largo: hasta 65.536 tokens, adecuado para sesiones de terminal extensas con historial de comandos y salidas voluminosas.
- Capacidades multilingues: no disponibles (no se documentan idiomas en la model card).
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Agente de terminal autonomo: el modelo puede gestionar sesiones multi-turno de comandos y salidas gracias a su ventana de 65.536 tokens, ejecutando pasos intermedios y corrigiendo errores a partir de la salida del shell. Es adecuado porque el SFT se ha realizado especificamente sobre Nemotron-Terminal-Corpus.
- Asistente de depuracion en linea de comandos: ante un error de compilacion o de script, el modelo razona sobre el mensaje, propone comandos de diagnostico y aplica correcciones, manteniendo el razonamiento en etiquetas think para auditar el proceso.
- Automatizacion de tareas de administracion de sistemas: generacion de secuencias de comandos para configuracion, monitorizacion o limpieza de entornos, con contexto suficiente para incluir el estado previo del sistema.
- Generacion de scripts de shell y pipelines: el modelo puede producir scripts bash o comandos encadenados a partir de una descripcion en lenguaje natural, apoyandose en el entrenamiento sobre corpus de terminal.
- Entornos de CI/CD y sandboxes de evaluacion: al ser un modelo de ~9B con licencia Apache 2.0, puede desplegarse en infraestructura propia para evaluar agentes de terminal en pipelines reproducibles.
- Investigacion en agentes de terminal: sirve como checkpoint intermedio (paso 4000 de 28.580) para estudiar la evolucion del SFT y el efecto del razonamiento preservado en tareas de shell.
- Fine-tuning posterior: al estar publicado en safetensors con licencia permisiva, puede servir de base para especializaciones adicionales en dominios concretos de terminal o DevOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 9.409.813.744 parametros ocupan aproximadamente 18,8 GB solo en pesos, por lo que se necesitan alrededor de 20-22 GB de VRAM para inferencia con overhead de activaciones y cache KV.
- Cuantizacion: la model card no documenta cuantizaciones publicadas; seria necesario generar versiones GGUF/AWQ a partir de los safetensors bf16.
- GPU recomendadas: para bf16 sin cuantizar, A100 40GB, H100 80GB o H200; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado, y RTX 3090 (24 GB) de forma similar.
- Cabe en consumer GPU: si, en GPUs de 24 GB en bf16 con contexto moderado; con contexto de 65.536 tokens la cache KV puede exceder la VRAM disponible, por lo que conviene cuantizar o reducir la ventana.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama (estos ultimos requieren conversion a GGUF). El entrenamiento uso FlashAttention-3, pero la configuracion publicada no fija attn_implementation, por lo que el backend de atencion debe elegirse en el despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s4000 | 9,41B | 65.536 | Apache 2.0 | SFT especializado en terminal sobre Qwen3.5-9B-Base; checkpoint paso 4000 |
| Qwen/Qwen3.5-9B-Base | ~9B | no disponible en la informacion | no disponible en la informacion | Modelo base generalista del que deriva; sin especializacion en terminal |
| Alternativas especializadas en agentes de terminal | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4000 de 28.580 planificados (10 epocas), por lo que el entrenamiento no esta completado y el rendimiento puede ser inferior al de un modelo totalmente convergido.
- Especializacion estrecha: el SFT se ha hecho exclusivamente sobre Nemotron-Terminal-Corpus, lo que puede degradar capacidades generales del modelo base fuera de tareas de terminal.
- Idiomas no documentados: la model card no especifica idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion: como todo modelo generativo, puede producir comandos o salidas plausibles pero incorrectas, especialmente peligroso en ejecucion real de terminal.
- Ejecucion de comandos: no debe otorgarse ejecucion directa sin sandbox y supervision humana; los comandos generados pueden ser destructivos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el corpus de entrenamiento es CC-BY-4.0 y el modelo base tiene su propia licencia, que conviene verificar antes de un despliegue comercial.
- Sin cabezal MTP: text_config.mtp_num_hidden_layers = 0, por lo que no se dispone de decodificacion especulativa basada en MTP.
- Configuracion de atencion no fijada: la config no establece attn_implementation; el backend debe configurarse manualmente y validarse.
- Uso muy limitado: 21 descargas y 0 likes, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s4000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer y plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Dataset de SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Corpus original: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
