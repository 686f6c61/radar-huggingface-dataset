# mseo3/qwen35-9b-base-awm-sft-p3-s200

## Resumen

qwen35-9b-base-awm-sft-p3-s200 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint intermedio (paso 200 de 401) de un proceso de SFT orientado específicamente a tareas de agente sobre el entorno AppWorld. El modelo conserva el tokenizador y la plantilla de chat originales de Qwen3.5-9B-Base sin modificaciones.

El entrenamiento se realizó sobre trayectorias generadas por un profesor Qwen3.8-27B (configuración AWM pass-3 OFF, con preserve_thinking desactivado) y emplea el layout F1R: cada fila de entrenamiento corresponde a un turno del asistente, descartando el pensamiento previo para replicar la vista que la evaluación de AppWorld proporciona al modelo. El conjunto de datos consta de 3.597 trayectorias convertidas en 51.441 filas de entrenamiento y 830 de validación.

Con 9.409.813.744 parámetros y un tamaño de repositorio de 18,8 GB, el modelo se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia radica en ser un artefacto de investigación sobre ajuste fino de agentes con contexto muy largo (hasta 51.200 tokens durante el entrenamiento y 65.536 en evaluación), aunque su naturaleza de checkpoint intermedio y la ausencia de benchmarks publicados limitan su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B-Base; incluye capas linear_attn segun los tensores conservados en F32) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 51.200 tokens en entrenamiento; 65.536 tokens en evaluacion (--max-model-len) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con algunos tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) y conserva su tokenizador y plantilla de chat sin cambios. La arquitectura subyacente es la del modelo base Qwen3.5, de la que la model card solo deja entrever detalles: se mencionan tensores `linear_attn.A_log` y `linear_attn.norm.weight` que el modelo base almacena en F32 y que se han mantenido en esa precisión tras el merge, lo que sugiere la presencia de capas de atención lineal en la arquitectura. No se detalla la composición completa de capas ni si emplea mezcla de expertos.

El entrenamiento consistió en un SFT completo con la receta verl `sft_trainer_ray` (mopdRL awm-sft @3576f8ee, AgentStepSFTDataset): 401 pasos totales (este checkpoint es el paso 200), batch de 128, learning rate 1e-5 con decaimiento coseno, warmup del 3%, weight decay 0.01, clipping de 1.0, longitud máxima de 51.200 tokens y batch dinámico de 51.200 tokens por GPU. Se ejecutó sobre 4 GPU B200 con FSDP (DP4) y gradient checkpointing, con kernels fusionados desactivados. Los datos provienen de trayectorias del profesor Qwen3.8-27B en el entorno AppWorld, con el layout F1R (un turno del asistente por fila, descartando el pensamiento anterior). Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo los tensores que el modelo base guarda en F32.

## Capacidades

- Generación de texto y razonamiento dentro de un contexto conversacional de hasta 65.536 tokens en evaluación.
- Ejecución de tareas de agente multi-turno, entrenado específicamente sobre trayectorias del entorno AppWorld.
- Seguimiento de instrucciones y formato de chat heredados de Qwen3.5-9B-Base, con plantilla sin modificar.
- Entrenado con el pensamiento previo descartado en cada turno (preserve_thinking off), por lo que replica la vista de evaluación de AppWorld.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el entrenamiento sobre trayectorias de agente lo hace plausible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en ajuste fino de agentes: el checkpoint permite estudiar la evolución del entrenamiento en el paso 200 frente al modelo base y al checkpoint final, comparando curvas de aprendizaje en tareas de AppWorld.
- Evaluación de recetas SFT con contexto largo: sirve para reproducir y analizar la receta verl descrita (batch dinámico, FSDP, layout F1R) en entornos con GPU B200.
- Experimentos de destilación de profesor a alumno: al haberse entrenado sobre trayectorias de Qwen3.8-27B, es útil para medir cuánto del comportamiento del profesor captura un alumno de 9B.
- Automatización de tareas dentro de AppWorld: el modelo está especializado en la vista de evaluación de este entorno, por lo que puede emplearse como agente de referencia en dicho benchmark.
- Base para posteriores ajustes: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para SFT adicional o DPO en dominios de agente.
- Estudio de precisión mixta en el merge: los tensores F32 conservados permiten analizar el impacto de mantener ciertas capas en alta precisión tras la fusión de shards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,4 mil millones de parámetros a 2 bytes), más overhead de KV cache para contextos de hasta 65.536 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o B200 para contexto completo sin cuantizar; el entrenamiento se realizó en 4x B200.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; para contextos largos o cuantización a 8/4 bits se requiere llama.cpp, GPTQ o AWQ, aunque no se han publicado versiones cuantizadas.
- Opciones de despliegue: vLLM (usado en la evaluación con --max-model-len 65536), TGI, llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-9b-base-awm-sft-p3-s200 | 9,4 B | 65.536 (evaluacion) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B-Base | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (profesor) | ~27 B (segun nombre) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 200 de 401), no el modelo final de la receta; su rendimiento puede ser inferior al del checkpoint completo.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que su calidad real es desconocida.
- El entrenamiento está especializado en el entorno AppWorld y en la vista de evaluación con el pensamiento descartado; puede degradarse en tareas generales fuera de ese dominio.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluación publicada.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe adecuado.
- Sesgos conocidos: no documentados en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B-Base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- El contexto de evaluación (65.536) supera el de entrenamiento (51.200), lo que puede afectar a la calidad en secuencias muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-awm-sft-p3-s200
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Receta verl sft_trainer_ray (mopdRL awm-sft @3576f8ee): no disponible como enlace directo en la información proporcionada
- Entorno AppWorld: no disponible como enlace directo en la información proporcionada
