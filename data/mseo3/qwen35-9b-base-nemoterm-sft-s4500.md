# mseo3/qwen35-9b-base-nemoterm-sft-s4500

## Resumen

qwen35-9b-base-nemoterm-sft-s4500 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. El modelo se ha entrenado sobre el corpus Nemotron-Terminal-Corpus de NVIDIA, un conjunto de datos orientado a interacciones de terminal y entornos de linea de comandos, lo que lo especializa en tareas de agente de terminal, ejecucion de comandos y resolucion de problemas en shell.

El checkpoint publicado corresponde al paso 4500 de un entrenamiento planificado de 28.580 pasos (10 epocas), por lo que se trata de un modelo parcialmente entrenado, no de un ajuste finalizado. El conjunto de datos de entrenamiento contiene 365.856 filas multiturno y 6.450 millones de tokens, con una longitud maxima de 65.536 tokens y con las etiquetas think conservadas en cada turno del asistente.

Con 9.409.813.744 parametros y una licencia Apache 2.0, el modelo es relevante para quienes investigan el ajuste de modelos Qwen 3.5 en dominios de agentes de terminal, aunque su naturaleza de checkpoint intermedio y su escasa adopcion (16 descargas) aconsejan tratarlo como material experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion completa y 24 capas Gated DeltaNet (linear attention), segun los tensores linear_attn del checkpoint |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, con 48 tensores en F32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit 68c46c4b) y conserva su arquitectura hibrida: capas de atencion completa con FlashAttention-3 y 24 capas Gated DeltaNet con atencion lineal, cuyos tensores linear_attn.A_log y linear_attn.norm.weight se mantienen en F32 tras la fusion. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo esos 48 tensores. La cabeza MTP (multi-token prediction) no se incluye (text_config.mtp_num_hidden_layers = 0) y la configuracion no fija attn_implementation.

El entrenamiento consistio en un SFT completo sobre el dataset mseo3/nemotron-terminal-sft-qwen35-le64k, construido a partir de nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0): 365.856 filas multiturno, 6.450 millones de tokens y secuencias de hasta 65.536 tokens, con las etiquetas think conservadas en cada turno del asistente. Se uso la receta verl sft_trainer_ray (mopdRL nemoterm-q35, commit cb5ee536), 10 epocas planificadas (28.580 pasos), batch 128, learning rate 2e-5 con decaimiento coseno (ratio minimo 0,1), warmup 100, weight decay 0,01, gradient clipping 1,0, batch dinamico de 65.536 tokens por GPU, 4x H200 con FSDP (DP4), gradient checkpointing, Liger RMSNorm/SwiGLU, FlashAttention-3 y linear-CE fusionada en Triton. El checkpoint publicado corresponde al paso 4500.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-9B.
- Especializacion en tareas de terminal: ejecucion de comandos, interpretacion de salidas de shell y resolucion de problemas en entornos de linea de comandos, gracias al entrenamiento sobre Nemotron-Terminal-Corpus.
- Conversacion multiturno con contexto largo de hasta 65.536 tokens.
- Conserva las etiquetas think en los turnos del asistente, por lo que mantiene el modo de razonamiento del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de terminal automatizado: el modelo puede recibir el estado de una sesion de shell y proponer comandos para completar tareas de administracion de sistemas, aprovechando su entrenamiento especifico sobre Nemotron-Terminal-Corpus.
- Asistente de depuracion en linea de comandos: interpretar errores de compilacion, trazas y salidas de herramientas CLI y sugerir correcciones, con contexto de hasta 65.536 tokens para incluir logs extensos.
- Automatizacion de tareas de DevOps: generar y encadenar comandos de gestion de contenedores, despliegues o gestion de paquetes dentro de un pipeline, con el modelo como planificador de pasos.
- Generacion de scripts de shell: producir scripts bash o similares a partir de una descripcion en lenguaje natural, apoyandose en el corpus de terminal del entrenamiento.
- Investigacion sobre SFT en dominios de agentes: servir como checkpoint intermedio para estudiar el efecto del numero de pasos y de la conservacion de etiquetas think en el ajuste de Qwen3.5-9B.
- Evaluacion de recetas de entrenamiento: comparar la receta verl sft_trainer_ray con FSDP y Liger frente a alternativas, usando este checkpoint como referencia reproducible.
- Entornos educativos de linea de comandos: explicar comandos y flujos de terminal a usuarios noveles en un contexto conversacional multiturno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomiendan 24 GB o mas.
- Cuantizacion: no se han publicado versiones GGUF ni cuantizaciones oficiales; seria necesario generarlas a partir de los safetensors.
- GPU recomendadas: H200 o H100 para el entrenamiento original (4x H200 con FSDP); para inferencia, A100 40/80 GB, H100 o GPUs consumer de 24 GB en bf16 con cuidado de la memoria.
- Cabe en GPU consumer: previsiblemente en RTX 3090/4090 (24 GB) en bf16 con contexto reducido, aunque no se ha verificado por el autor.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversion a GGUF); no se documenta compatibilidad explicita con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s4500 | 9,41 B | 65.536 | Apache 2.0 | Checkpoint intermedio (paso 4500 de 28.580) especializado en terminal |
| Qwen/Qwen3.5-9B-Base | 9 B (aproximado) | no disponible | Apache 2.0 (segun el modelo derivado) | Modelo base generalista sin ajuste de terminal |
| Alternativas de agentes de terminal | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4500 de 28.580 planificados), por lo que su rendimiento puede ser inferior al de un ajuste completado.
- La model card no documenta evaluaciones, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Riesgo de alucinacion en la generacion de comandos de terminal: un comando incorrecto puede tener efectos destructivos; requiere validacion humana o sandboxing.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3.5-9B, no evaluados en esta ficha.
- Idiomas soportados no documentados; el corpus de entrenamiento es de terminal y probablemente mayoritariamente en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el corpus Nemotron-Terminal-Corpus es CC-BY-4.0 y conviene revisar las obligaciones de atribucion.
- No incluye la cabeza MTP y no fija attn_implementation, lo que puede requerir configuracion manual en algunos motores de inferencia.
- Adopcion muy baja (16 descargas, 0 likes) y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s4500
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Corpus original: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Receta de entrenamiento verl: no disponible como enlace directo en la informacion proporcionada
