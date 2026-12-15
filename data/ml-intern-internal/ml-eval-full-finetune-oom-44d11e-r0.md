# ml-intern-internal/ml-eval-full-finetune-oom-44d11e-r0

## Resumen

`ml-eval-full-finetune-oom-44d11e-r0` es un checkpoint derivado de Qwen3-1.7B publicado por la organizacion `ml-intern-internal` como resultado de un ajuste fino supervisado (SFT) de parametros completos sobre el split `train` del dataset `trl-lib/Capybara`. El entrenamiento se realizo con TRL 1.20.0 durante 300 pasos de optimizador, con longitud maxima de secuencia de 2048 tokens y un lote efectivo de 16, sobre una unica GPU A10G de 24 GB en precision bf16.

El modelo hereda la arquitectura de Qwen3-1.7B, que segun el informe tecnico de Qwen3 (arXiv:2505.09388) es un transformer denso de aproximadamente 2.0B parametros con soporte de modo de razonamiento mediante etiquetas think. La relevancia de esta publicacion es fundamentalmente practica: actua como receta reproducible de SFT completo en hardware consumer/prosumer (24 GB), con scripts de entrenamiento incluidos y un smoke test para detectar OOM antes de lanzar la ejecucion completa.

No obstante, el identificador del repositorio (`oom`, `44d11e`, `r0`) sugiere que se trata de una ejecucion interna de evaluacion o depuracion, no de un modelo destinado a produccion. La model card indica que los pesos se suben al completar el run (`push_to_hub` en `train.py`), por lo que la disponibilidad efectiva de los checkpoints puede ser parcial o nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | ~2.0B (heredados de Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (contexto nativo de Qwen3-1.7B no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el entrenamiento usa bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints de transformers, presumiblemente safetensors; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B` (linaje `Qwen/Qwen3-1.7B-Base`), un transformer denso de la familia Qwen3 descrita en arXiv:2505.09388. Sobre esa base se aplica un ajuste fino supervisado de parametros completos con `SFTTrainer` de TRL 1.20.0. La perdida se calcula unicamente sobre los turnos del asistente (`assistant_only_loss=True`), lo que evita que el modelo aprenda a predecir turnos de usuario.

La receta concreta es: `max_length=2048` sin empaquetado (packing), lote por dispositivo de 4 con acumulacion de gradiente de 4 (lote efectivo 16), optimizador `adamw_torch_fused` con tasa de aprendizaje 2e-5, planificador coseno con 10 pasos de calentamiento, precision bf16 con checkpointing de activaciones activado, 300 pasos maximos y semilla 42. El dataset es el split `train` de `trl-lib/Capybara`, con 15.804 conversaciones multi-turno en la columna `messages`. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste sobre Capybara.
- Razonamiento con etiquetas think, segun la familia Qwen3 referenciada en el informe tecnico.
- Generacion de codigo y matematicas: capacidades propias de Qwen3-1.7B, no verificadas especificamente tras el SFT en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles; Qwen3-1.7B es un modelo de texto.

## Casos de uso

- Reproduccion de recetas de SFT: el repositorio incluye `train.py` y comandos `uv run` con dependencias fijadas (trl 1.20.0, transformers 5.27.0, datasets 5.2.0, accelerate 1.16.0, trackio 0.47.0), lo que permite replicar el entrenamiento completo en una A10G de 24 GB en 15-25 minutos.
- Smoke test de memoria antes de entrenamientos mayores: el modo `SMOKE=1` ejecuta 3 pasos e imprime el pico de memoria de GPU, util para validar configuraciones de lote y acumulacion antes de lanzar runs largos.
- Ajuste de hiperparametros de SFT en modelos de ~2B: sirve como linea base para comparar `assistant_only_loss`, longitud de secuencia y lote efectivo en tareas de dialogo.
- Estudio de comportamiento de modelos pequenos tras SFT: permite analizar como un modelo de 2B cambia su estilo conversacional tras 300 pasos sobre Capybara.
- Integracion en pipelines de evaluacion interna: al ser un checkpoint de la organizacion `ml-intern-internal` con identificador de evaluacion, encaja en flujos de comparacion de runs y deteccion de OOM.
- Prototipado de asistentes conversacionales de bajo coste: un modelo de 2B en bf16 cabe en GPUs de 24 GB, lo que facilita experimentacion local sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-5 GB en bf16 para ~2.0B parametros; aproximadamente 2-3 GB en cuantizacion de 8 bits y 1-2 GB en 4 bits (estimaciones basadas en el tamano, no confirmadas en la informacion).
- GPU recomendadas para entrenamiento: A10G de 24 GB, segun la model card, que indica que el SFT completo en bf16 esta cerca del limite de 24 GB.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (RTX 3090, RTX 4090) para inferencia; para entrenamiento completo en bf16 el margen es ajustado y la model card sugiere reducir `per_device_train_batch_size` a 2 y subir `gradient_accumulation_steps` a 8 si el smoke test produce OOM.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un checkpoint de transformers, seria compatible con vLLM, TGI, llama.cpp u Ollama tras conversion, pero no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ml-eval-full-finetune-oom-44d11e-r0` | ~2.0B | 2048 en entrenamiento | no disponible | repositorio interno, 0 descargas |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en la informacion | no disponible en la informacion | publico en Hugging Face |
| Qwen/Qwen3-1.7B-Base | ~1.7B | no disponible en la informacion | no disponible en la informacion | publico en Hugging Face |

La comparativa se limita a la familia de origen porque la informacion proporcionada no incluye datos de rendimiento ni de licencia de los modelos alternativos.

## Limitaciones y advertencias

- El identificador del repositorio contiene `oom` y `44d11e`, lo que sugiere que el run pudo verse afectado por errores de memoria o ser una ejecucion de depuracion; no hay confirmacion de que los pesos finales esten subidos.
- La model card indica que los checkpoints se suben al completar el run; si el entrenamiento no finalizo, el repositorio puede contener solo la receta y no pesos utilizables.
- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia de Qwen3-1.7B y la del propio repositorio.
- Entrenamiento limitado a 300 pasos y 2048 tokens de secuencia: el modelo puede degradar el rendimiento en tareas de contexto largo o en dominios alejados de Capybara.
- Riesgo de alucinacion propio de modelos de ~2B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue solido tras el SFT.
- Uso en produccion desaconsejado sin evaluacion adicional: es un artefacto de evaluacion interna, no un modelo con benchmarks publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-44d11e-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base de linaje: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- Dashboard de metricas de entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-300-trackio
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
