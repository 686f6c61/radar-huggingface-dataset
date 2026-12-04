# mseo3/qwen35-9b-base-awm-sft-p3-s400

## Resumen

qwen35-9b-base-awm-sft-p3-s400 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio (paso 400 de 401) de un proceso de SFT orientado a tareas de agente, concretamente al benchmark AppWorld, utilizando trayectorias generadas por un profesor Qwen3.8-27B con el modo de pensamiento desactivado.

El modelo conserva la arquitectura, el tokenizador y la plantilla de chat del Qwen3.5-9B-Base sin modificaciones. Cuenta con 9.409.813.744 parámetros totales en formato safetensors y un repositorio de 18,8 GB. Su relevancia es acotada: es un artefacto de investigación reproducible que documenta una receta concreta de SFT para agentes, más que un modelo de propósito general listo para producción.

La ficha se basa únicamente en los metadatos y la model card disponibles. No hay información publicada sobre benchmarks, idiomas soportados ni resultados de evaluación, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B-Base (incluye capas linear_attn según los tensores citados) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 51.200 tokens en entrenamiento; evaluación con --max-model-len 65536 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y algunos tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit 68c46c4b), manteniendo su tokenizador y plantilla de chat sin cambios. La model card menciona tensores propios de atención lineal (linear_attn.A_log, linear_attn.norm.weight), lo que sugiere una arquitectura híbrida con mecanismos de atención lineal además de atención estándar, aunque no se detalla la proporción ni la disposición de estas capas.

El entrenamiento consistió en un SFT completo sobre trayectorias de un profesor Qwen3.8-27B con preserve_thinking desactivado, en disposición F1R: cada fila entrena un único turno del asistente y se descarta el pensamiento previo, replicando la vista que emplea la evaluación de AppWorld. Los datos comprenden 3.597 trayectorias convertidas en 51.441 filas de entrenamiento (tres ventanas, una pasada) y 830 filas de validación. La receta usó verl sft_trainer_ray (mopdRL awm-sft @3576f8ee, AgentStepSFTDataset), 401 pasos, batch de 128, learning rate 1e-5 con schedule coseno, warmup del 3 %, weight decay 0.01, clipping de 1.0, longitud máxima de 51.200 y batch dinámico de 51.200 tokens por GPU sobre 4x B200 con FSDP (DP4) y gradient checkpointing, con kernels fusionados desactivados. Los pesos se fusionaron desde los shards FSDP en fp32 a bf16, salvo los tensores que el modelo base almacena en F32, que se conservaron en F32.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen3.5-9B-Base.
- Ejecución de tareas de agente multi-turno, entrenado específicamente sobre trayectorias de AppWorld con formato de un turno de asistente por fila.
- Seguimiento de la plantilla de chat original del modelo base, sin alteraciones.
- Manejo de contextos largos de hasta 51.200 tokens en entrenamiento y evaluación con ventana de 65.536.
- Capacidad de tool calling y uso de APIs: no confirmada explícitamente en la información disponible, aunque el dominio de entrenamiento (AppWorld) implica interacción con aplicaciones y APIs.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento: el entrenamiento se realizó con preserve_thinking desactivado, por lo que el modelo se ajustó para producir respuestas sin trayectorias de pensamiento previas.

## Casos de uso

- Investigación en SFT para agentes: sirve como referencia reproducible de una receta completa (datos, hiperparámetros, infraestructura) para estudiar cómo afecta el ajuste con trayectorias de profesor a las capacidades agénticas de un modelo de 9B.
- Evaluación en AppWorld: el checkpoint está diseñado para evaluarse con la plantilla de chat original y ventana de 65.536, por lo que es adecuado para reproducir comparativas en ese benchmark.
- Destilación de profesor a alumno: permite analizar la transferencia de capacidades desde un profesor de 27B a un alumno de 9B en tareas de interacción con aplicaciones.
- Experimentos de ablación sobre formato de datos: al usar la disposición F1R (un turno por fila, pensamiento descartado), es útil para comparar con variantes que conservan las trayectorias de razonamiento.
- Base para ajustes posteriores: al ser un SFT intermedio con licencia Apache 2.0, puede servir como punto de partida para RLHF, DPO u otros ajustes específicos de dominio.
- Estudio de eficiencia de entrenamiento: la receta documentada (4x B200, FSDP, batch dinámico de 51.200 tokens por GPU) es un caso práctico para investigar el escalado de SFT en modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros, en bf16 se requieren aproximadamente 18,8 GB solo para los pesos, más memoria para el KV cache y activaciones; en cuantización de 8 bits rondaría 9,4 GB y en 4 bits unos 4,7 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó sobre 4x B200; para inferencia se recomiendan A100 (40/80 GB), H100 o GPUs con al menos 24 GB para bf16.
- GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bf16, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits, siempre que se genere la cuantización por cuenta propia.
- Opciones de despliegue: vLLM (la model card cita --max-model-len 65536, parámetro propio de vLLM), llama.cpp u Ollama si se generan pesos GGUF, y TGI como alternativa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-9b-base-awm-sft-p3-s400 | 9,41B | 51.200 en entrenamiento, 65.536 en evaluación | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B-Base | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen3.8-27B (profesor) | 27B (según la model card) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 400 de 401) de un proceso de SFT, no un modelo final validado para producción.
- El entrenamiento descarta las trayectorias de pensamiento previas (preserve_thinking off), lo que puede degradar el razonamiento multi-paso que depende de cadenas de pensamiento explícitas.
- El ajuste está especializado en trayectorias de AppWorld; el rendimiento fuera de ese dominio no está documentado y podría degradarse respecto al modelo base.
- No hay información sobre sesgos, idiomas soportados ni evaluación de seguridad.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.
- La model card no documenta el impacto de la ventana de 51.200 tokens en la calidad de las respuestas más allá de esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-awm-sft-p3-s400
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de la receta de entrenamiento (referenciado en la model card): mopdRL awm-sft @3576f8ee
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
