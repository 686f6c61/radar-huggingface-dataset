# mseo3/qwen35-9b-base-awm-sft-p3-s100

## Resumen

qwen35-9b-base-awm-sft-p3-s100 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio (paso 100 de 401) de un proceso de SFT orientado a tareas de agente, concretamente sobre trayectorias del entorno AppWorld generadas por un profesor Qwen3.8-27B. El modelo conserva el tokenizador y la plantilla de chat del base sin modificaciones.

El interés técnico del checkpoint reside en su receta de entrenamiento: SFT con verl (sft_trainer_ray), dataset AgentStepSFTDataset, 51.441 filas de entrenamiento derivadas de 3.597 trayectorias, longitud máxima de 51.200 tokens y entrenamiento en 4 GPU B200 con FSDP. Está pensado para evaluarse en tareas de agente multi-paso con contexto largo, no como modelo de propósito general listo para producción.

Al ser un checkpoint intermedio (paso 100 de 401) de un autor individual, con cero descargas y sin model card detallada más allá de la receta, debe considerarse material de investigación reproducible más que un modelo desplegable. La licencia Apache 2.0 heredada del base facilita su uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, con capas linear_attn según los tensores F32 conservados) |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 51.200 tokens en entrenamiento; evaluación con --max-model-len 65536 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con algunos tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) y conserva su tokenizador y plantilla de chat sin cambios. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo los tensores que el base almacena en F32 (linear_attn.A_log y linear_attn.norm.weight), que se mantienen en F32. La presencia de tensores linear_attn sugiere un diseño híbrido con atención lineal en parte de las capas, aunque la model card no detalla la arquitectura interna.

El entrenamiento consistió en un SFT completo sobre trayectorias de profesor generadas por Qwen3.8-27B en el entorno AppWorld (pass-3 OFF, preserve_thinking off), con layout F1R: cada fila entrena un único turno del asistente y descarta el thinking previo, replicando la vista que da la evaluación de AppWorld. Los datos comprenden 3.597 trayectorias convertidas en 51.441 filas de entrenamiento (3 ventanas, una pasada) y 830 filas de validación. La receta: verl sft_trainer_ray (mopdRL awm-sft @3576f8ee, AgentStepSFTDataset), 401 pasos totales, batch 128, lr 1e-5 con coseno, warmup del 3 %, weight decay 0.01, clip 1.0, longitud máxima 51.200, batch dinámico de 51.200 tokens/GPU, 4x B200 con FSDP (DP4), gradient checkpointing y kernels fusionados desactivados. Este checkpoint corresponde al paso 100.

## Capacidades

- Generación de texto y razonamiento general heredados del base Qwen3.5-9B.
- Ejecución de tareas de agente multi-paso en el entorno AppWorld: el entrenamiento se centró en trayectorias de interacción con APIs y herramientas.
- Formato de turno único con thinking previo descartado: el modelo está alineado con la vista de evaluación de AppWorld, no con cadenas de pensamiento largas preservadas.
- Soporte de contexto largo: entrenado con hasta 51.200 tokens y evaluable hasta 65.536.
- Tool calling / function calling: implícito en el dominio AppWorld, aunque la model card no lo declara explícitamente.
- Capacidades multilingües: no disponibles (no se documentan).
- Capacidades especiales (visión, audio, thinking mode preservado): no disponibles.

## Casos de uso

- Evaluación de agentes en AppWorld: usar el checkpoint para reproducir la evaluación del paso 100 con la plantilla de chat del base y --max-model-len 65536, comparando contra checkpoints posteriores del mismo run.
- Investigación sobre SFT de agentes: analizar el efecto del layout F1R (descartar thinking previo) frente a preservarlo, reutilizando la receta verl y el dataset AgentStepSFTDataset.
- Baseline intermedio en ablaciones: servir como punto de referencia a mitad de entrenamiento (paso 100 de 401) para estudiar la curva de aprendizaje en tareas de agente.
- Generación de trayectorias sintéticas: emplear el modelo para producir pasos de agente en dominios tipo AppWorld y filtrarlos como datos de entrenamiento adicional.
- Pruebas de contexto largo en agentes: validar el comportamiento con ventanas de hasta 65.536 tokens en pipelines de evaluación con vLLM.
- Estudio de preservación de precisión: inspeccionar el impacto de mantener linear_attn.A_log y linear_attn.norm.weight en F32 frente a bf16 en tareas de razonamiento de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,4 mil millones de parámetros), más KV cache; con contexto de 65.536 tokens el consumo crece de forma significativa.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-11 GB para pesos; en 4 bits, unos 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó en 4x B200; para inferencia, A100 80 GB o H100 son adecuadas para contexto completo, y una RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con contexto limitado.
- Cabe en GPU de consumo: sí en RTX 4090/3090 para contextos moderados en bf16; para contexto largo conviene cuantización o GPUs con más memoria.
- Opciones de despliegue: vLLM (usado en la evaluación con --max-model-len 65536), TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen35-9b-base-awm-sft-p3-s100 | 9,4 B | 51.200 (entrenamiento) / 65.536 (eval) | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de SFT para agentes AppWorld |
| Qwen/Qwen3.5-9B-Base | 9,4 B | no disponible | Apache 2.0 (presumible) | Hugging Face | Modelo base sin ajuste de agente |
| Qwen3.8-27B (profesor) | 27 B (presumible) | no disponible | no disponible | no disponible | Profesor usado para generar las trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 100 de 401): no representa el resultado final del entrenamiento y su calidad puede ser inferior a la de checkpoints posteriores.
- Entrenado específicamente para el entorno AppWorld con layout F1R; puede degradarse fuera de ese dominio o al preservar thinking en la entrada.
- Sin model card de evaluación, sin benchmarks publicados y con cero descargas: no hay evidencia externa de su comportamiento.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del heredado del base.
- Riesgo de alucinación inherente a los modelos de 9 B en tareas de agente; las llamadas a herramientas pueden ser incorrectas y requieren validación.
- Sesgos: no documentados por el autor; se heredan los del base y los del profesor Qwen3.8-27B usado para generar los datos.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tune de un base de terceros conviene verificar los términos del modelo Qwen original.
- Los tensores en F32 (linear_attn.A_log, linear_attn.norm.weight) requieren soporte del runtime de inferencia; algunos formatos cuantizados podrían no manejarlos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-awm-sft-p3-s100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio verl (entrenamiento): https://github.com/volcengine/verl
- AppWorld (entorno de evaluación): https://github.com/StonyBrookNLP/appworld
