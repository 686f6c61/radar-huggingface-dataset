# mseo3/qwen35-9b-base-awm-sft-p3-s300

## Resumen

qwen35-9b-base-awm-sft-p3-s300 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio (paso 300 de 401) de un proceso de SFT orientado a tareas de agente, concretamente al benchmark AppWorld. El modelo conserva el tokenizador y la plantilla de chat del modelo base sin modificaciones.

El entrenamiento se realizó sobre trayectorias del profesor Qwen3.8-27B (con `preserve_thinking` desactivado) en la configuración AWM pass-3 OFF, con un formato F1R en el que cada fila entrena un único turno del asistente y se descarta el razonamiento previo. El conjunto de datos comprende 3.597 trayectorias que se expandieron a 51.441 filas de entrenamiento y 830 de validación.

Con 9.409.813.744 parámetros y un repositorio de 18,8 GB en safetensors, el modelo se distribuye bajo licencia Apache 2.0. Su relevancia radica en que documenta de forma detallada una receta reproducible de SFT para agentes sobre la arquitectura Qwen3.5, con hiperparámetros explícitos y un pipeline de entrenamiento basado en verl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 51.200 tokens en entrenamiento; evaluado con `--max-model-len 65536` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con algunos tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con `linear_attn.A_log` y `linear_attn.norm.weight` en F32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) y hereda su arquitectura transformer, su tokenizador y su plantilla de chat sin cambios. La model card menciona tensores propios de atención lineal (`linear_attn.A_log`, `linear_attn.norm.weight`), lo que sugiere componentes de atención lineal en la arquitectura base, aunque no se detalla la composición completa de la misma.

El SFT se ejecutó con verl (`sft_trainer_ray`, receta mopdRL awm-sft @3576f8ee, `AgentStepSFTDataset`) durante 401 pasos, con batch de 128, learning rate 1e-5 con scheduler coseno, warmup del 3 %, weight decay 0.01, clipping de 1.0, longitud máxima de 51.200 tokens y batch dinámico de 51.200 tokens por GPU. El entrenamiento se distribuyó en 4 GPUs B200 con FSDP (DP4) y gradient checkpointing, con kernels fusionados desactivados. Los datos provienen de trayectorias del profesor Qwen3.8-27B en formato F1R: cada fila entrena un turno del asistente y elimina el razonamiento de turnos anteriores, replicando la vista que ofrece la evaluación de AppWorld. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, manteniendo en F32 los tensores que el modelo base almacena en esa precisión.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-9B-Base.
- Ejecución de tareas de agente con llamadas a herramientas, orientada específicamente al entorno AppWorld (interacción con APIs y aplicaciones simuladas).
- Razonamiento multi-paso en formato de turnos de asistente, con el razonamiento de turnos previos descartado durante el entrenamiento.
- Ajuste específico para el formato de evaluación de AppWorld, con la plantilla de chat original del modelo base.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Evaluación de agentes en AppWorld: el modelo está entrenado con la vista exacta que emplea la evaluación de AppWorld, por lo que es adecuado para reproducir y comparar resultados en ese benchmark con `--max-model-len 65536`.
- Investigación sobre SFT para agentes: sirve como checkpoint de referencia (paso 300 de 401) para estudiar la evolución del entrenamiento y el efecto del descarte del razonamiento previo en el formato F1R.
- Automatización de flujos con APIs: al haber sido ajustado sobre trayectorias de llamadas a herramientas, puede emplearse en prototipos de agentes que interactúan con servicios simulados o reales mediante function calling.
- Destilación de trayectorias de un profesor mayor: el modelo es un ejemplo práctico de destilación desde Qwen3.8-27B a un modelo de 9B para tareas de agente, útil para replicar la receta con otros dominios.
- Reproducción de recetas de entrenamiento: los hiperparámetros completos (verl, FSDP, batch, learning rate) permiten reutilizar la configuración en experimentos propios con el mismo dataset o similar.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors bf16, puede servir como punto de partida para SFT adicional, DPO o cuantización en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,4 mil millones de parámetros a 2 bytes), más overhead de KV cache y activaciones; en la práctica se recomienda al menos 24 GB.
- En cuantización de 8 bits: alrededor de 10-11 GB de pesos, viable en GPUs de 16-24 GB; en 4 bits: alrededor de 5-6 GB, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- GPUs recomendadas: B200 (usadas en entrenamiento), A100 80 GB o H100 para contexto completo de 65.536 tokens; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto limitado, o en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: vLLM (empleado en la evaluación según la referencia a `--max-model-len`), así como llama.cpp, Ollama o TGI si se generan pesos en los formatos correspondientes; no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-9b-base-awm-sft-p3-s300 | 9,4 B | 51.200 en entrenamiento; 65.536 en evaluación | Apache 2.0 | SFT para agentes sobre AppWorld, checkpoint del paso 300 |
| Qwen/Qwen3.5-9B-Base | 9,4 B (no confirmado en la información) | no disponible | no disponible | Modelo base sin ajuste; sin datos de rendimiento en la información |
| Qwen3.8-27B (profesor) | 27 B (según la model card) | no disponible | no disponible | Profesor usado para generar las trayectorias de destilación |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 300 de 401, por lo que no es el modelo final del entrenamiento y su rendimiento puede ser inferior al del checkpoint completo.
- Especialización estrecha: el ajuste está orientado a las trayectorias de AppWorld con formato F1R; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Descarte del razonamiento previo: al entrenar con el razonamiento de turnos anteriores eliminado, el modelo puede no explotar contexto de razonamiento acumulado en conversaciones largas.
- Idiomas no documentados: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Riesgo de alucinación: no evaluado en la información disponible; es esperable en tareas de agente con llamadas a herramientas, donde una llamada incorrecta puede propagarse.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de trayectorias del profesor pueden tener condiciones propias que conviene verificar antes de producción.
- Sin descargas ni validación comunitaria: el repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia externa de calidad.
- Precisión mixta: algunos tensores se mantienen en F32, lo que puede requerir soporte específico en determinados runtimes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-awm-sft-p3-s300
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio verl (framework de entrenamiento): https://github.com/volcengine/verl
- Benchmark AppWorld: https://github.com/StonyBrookNLP/appworld
