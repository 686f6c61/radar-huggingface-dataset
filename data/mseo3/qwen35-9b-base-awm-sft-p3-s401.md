# mseo3/qwen35-9b-base-awm-sft-p3-s401

## Resumen

qwen35-9b-base-awm-sft-p3-s401 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio (paso 401) de un proceso de SFT orientado a tareas de agente, concretamente a trayectorias del entorno AppWorld generadas por un profesor de mayor tamano (Qwen3.8-27B). El modelo conserva el tokenizador y la plantilla de chat del base sin modificaciones.

El interes de esta publicacion es acotado: es un artefacto de investigacion que documenta una receta de entrenamiento reproducible (verl sft_trainer_ray, dataset AgentStepSFTDataset, layout F1R) sobre hardware de gama alta (4x B200 con FSDP). Con 9.409.813.744 parametros y licencia Apache 2.0, puede resultar util para quien quiera reproducir o auditar el pipeline de destilacion de trayectorias de agente, pero no es un modelo pensado para uso general ni cuenta con evaluacion publica.

La model card es extremadamente tecnica y no incluye informacion sobre capacidades declaradas, idiomas soportados ni resultados de benchmarks. La ficha que sigue refleja unicamente lo que consta en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (familia qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 51.200 tokens en entrenamiento (max length); evaluacion con --max-model-len 65536 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con algunos tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con linear_attn.A_log y linear_attn.norm.weight en F32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b) y se somete a un SFT completo (full SFT, no LoRA) durante 401 pasos. La receta concreta: batch de 128, learning rate 1e-5 con scheduler coseno, warmup del 3%, weight decay 0.01, gradient clipping 1.0, longitud maxima de 51.200 tokens y batch dinamico de 51.200 tokens por GPU. El entrenamiento se ejecuto en 4x B200 con FSDP (DP4), gradient checkpointing y kernels fusionados desactivados, usando verl sft_trainer_ray (mopdRL awm-sft @3576f8ee) y el AgentStepSFTDataset.

Los datos de entrenamiento son trayectorias de un profesor Qwen3.8-27B sobre el entorno AppWorld, con preserve_thinking desactivado (AWM pass-3 OFF). El layout es F1R: cada fila entrena un unico turno del asistente y descarta el thinking previo, replicando la vista que ofrece la evaluacion de AppWorld. En total, 3.597 trayectorias se convierten en 51.441 filas de entrenamiento (3 ventanas, una pasada) y 830 filas de validacion. Los pesos finales se fusionan desde los shards FSDP en fp32 a bf16, manteniendo en F32 los tensores que el base almacena en ese formato (linear_attn.A_log, linear_attn.norm.weight).

## Capacidades

- Generacion de texto y razonamiento: heredadas del base Qwen3.5-9B, sin evaluacion publica en este checkpoint.
- Ejecucion de tareas de agente: el entrenamiento se centra en trayectorias de AppWorld, un entorno de tareas de agente con herramientas y APIs.
- Formato de turno unico con thinking descartado: el modelo se entrena para responder en el turno del asistente sin el bloque de razonamiento previo visible.
- Soporte de tool calling / function calling: no declarado explicitamente, aunque el dominio de entrenamiento (AppWorld) implica uso de herramientas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el thinking se elimina durante el entrenamiento.

## Casos de uso

- Investigacion sobre destilacion de trayectorias de agente: sirve para estudiar como un profesor de 27B transfiere comportamiento a un alumno de 9B en tareas de AppWorld, comparando el paso 401 con otros checkpoints del mismo pipeline.
- Reproduccion de recetas SFT: la model card detalla hiperparametros y herramienta (verl), lo que permite replicar el entrenamiento en infraestructura similar (4x B200).
- Evaluacion de agentes en entornos con herramientas: util para medir el rendimiento en AppWorld con la plantilla de chat del base y contexto de 65.536 tokens.
- Auditoria de pipelines de datos sinteticos: permite inspeccionar el efecto del layout F1R (descartar thinking previo) frente a alternativas.
- Base para experimentos de continuacion de entrenamiento: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de punto de partida para SFT adicional en dominios de agente.
- Docencia y divulgacion tecnica: ejemplo concreto de receta de SFT a gran escala con FSDP y datos destilados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para contextos cortos.
- GPU recomendadas: B200 (usadas en entrenamiento), A100 80 GB, H100 80 GB; para contextos largos (51.200-65.536 tokens) se necesita memoria adicional considerable.
- GPU de consumo: posible en RTX 4090 (24 GB) con cuantizacion, aunque no se han publicado pesos cuantizados; en bf16 el margen es muy ajustado.
- Opciones de despliegue: vLLM (usado en la evaluacion con --max-model-len 65536), llama.cpp, Ollama y TGI son opciones plausibles, aunque no se documentan pruebas con ellas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-9b-base-awm-sft-p3-s401 | 9,41B | 51.200 (entrenamiento) / 65.536 (eval) | Apache 2.0 | SFT de agente sobre AppWorld, checkpoint intermedio |
| Qwen/Qwen3.5-9B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste de agente |
| Qwen3.8-27B (profesor) | no disponible | no disponible | no disponible | Profesor usado para generar las trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 401): no es un modelo final ni ha sido validado para uso general.
- Sin evaluacion publica: no hay benchmarks que permitan estimar su calidad frente al base o a alternativas.
- Dominio estrecho: entrenado exclusivamente con trayectorias de AppWorld, por lo que su comportamiento fuera de ese entorno es incierto.
- Thinking descartado: el modelo no se entrena para producir bloques de razonamiento previos, lo que puede degradar tareas que se beneficien de ellos.
- Idiomas no declarados: no hay garantia de comportamiento multilingue mas alla del base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no documentados; se heredan del base y de los datos sinteticos del profesor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion hace recomendable una validacion propia antes de produccion.
- Fecha de creacion en el repositorio (2026-12-03) y escasa traccion (0 descargas, 1 like): modelo practicamente sin uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-awm-sft-p3-s401
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de entrenamiento (verl): https://github.com/volcengine/verl
- Entorno AppWorld: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
