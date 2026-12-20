# ml-intern-internal/ml-eval-full-finetune-oom-516eb7-r0

## Resumen

`ml-intern-internal/ml-eval-full-finetune-oom-516eb7-r0` es un ajuste fino completo (full fine-tune) del modelo Qwen3-1.7B de Alibaba, realizado con el `SFTTrainer` de TRL sobre el split de entrenamiento del dataset `trl-lib/Capybara` (15.807 conversaciones). El entrenamiento se planifico para 300 pasos con una longitud de secuencia de 2048 tokens, precision bf16 y un batch efectivo de 16, sobre una GPU a10g-small de 24 GB.

Se trata de un artefacto interno de evaluacion generado por el pipeline `ml-intern` de Hugging Face, no de un modelo publicado para uso general. La model card indica explicitamente que el entrenamiento estaba pendiente en el momento de la redaccion ("script prepared; compute not launched at time of writing"), por lo que los pesos publicados no deben considerarse un modelo entrenado y validado. Su interes es principalmente como registro reproducible de una receta de SFT sobre Qwen3-1.7B con perdida restringida a los turnos del asistente.

Al estar construido sobre Qwen3-1.7B, hereda la arquitectura transformer densa y la ventana de contexto del modelo base, aunque la model card no documenta cambios arquitectonicos ni datos de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (`max_length=2048`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado en bf16; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. El ajuste se realizo con el `SFTTrainer` de TRL en modo full fine-tune, es decir, actualizando todos los pesos y no mediante LoRA o adaptadores. La perdida se calcula unicamente sobre los turnos del asistente (`assistant_only_loss=True`), para lo cual TRL parchea automaticamente la plantilla de chat de Qwen3 insertando marcadores `{% generation %}`.

La receta concreta fue: 300 pasos (`max_steps`), batch efectivo de 16 (batch size 4 con acumulacion de gradiente 4), precision bf16 con gradient checkpointing, optimizador AdamW, learning rate 2e-5 con scheduler coseno y warmup del 3 %. El dataset es `trl-lib/Capybara`, split de entrenamiento con 15.807 conversaciones, con evaluacion prevista sobre el split de test de 200 filas. El hardware utilizado fue una instancia a10g-small de 24 GB. El seguimiento se realizo con trackio.

Es importante senalar que la model card indica que el entrenamiento estaba pendiente de ejecucion en el momento de escribirla, por lo que no hay evidencia de que los pesos hayan pasado por los 300 pasos descritos.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen3-1.7B.
- Razonamiento y matematicas basicas propias de un modelo de 1.7B (no verificadas en este checkpoint).
- Generacion de codigo (capacidad del modelo base, no evaluada en este ajuste).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking (etiquetas think): no documentado en la model card de este ajuste.
- Vision y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Evaluacion de recetas de SFT: el checkpoint sirve como referencia reproducible para comparar hiperparametros (learning rate, pasos, batch efectivo) en ajustes de Qwen3-1.7B sobre Capybara, dado que la receta completa esta documentada.
- Estudio de perdida restringida a turnos del asistente: permite analizar el efecto de `assistant_only_loss=True` y del parcheo de plantilla `{% generation %}` en tareas de dialogo.
- Experimentos de full fine-tune en hardware modesto: la receta cabe en una GPU de 24 GB con bf16 y gradient checkpointing, util como plantilla para laboratorios con presupuesto limitado.
- Generacion de respuestas conversacionales en prototipos internos: si el entrenamiento se completa, el modelo puede usarse para dialogos de dominio general en entornos de prueba.
- Base para ajustes posteriores: al ser un full fine-tune con licencia Apache 2.0, puede servir de punto de partida para SFT adicional o DPO sobre el mismo dominio.
- Analisis de artefactos de pipeline: util para auditar como el sistema `ml-intern` registra recetas, tags y estados de entrenamiento en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos (1.700 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (no se publican variantes cuantizadas de este checkpoint).
- GPU recomendadas para entrenamiento: la receta documentada uso una a10g-small de 24 GB con gradient checkpointing y batch efectivo 16.
- GPU para inferencia: cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en A10, L4 o T4.
- Opciones de despliegue: transformers (formato nativo del checkpoint); vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint, aunque el modelo base Qwen3-1.7B tiene soporte en la mayoria de ellos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ml-eval-full-finetune-oom-516eb7-r0 | 1.7B | 2048 (entrenamiento) | Apache 2.0 | Entrenamiento pendiente segun model card |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en la informacion | Apache 2.0 | Modelo base publicado y validado |
| Otros SFT de Qwen3-1.7B sobre Capybara | 1.7B | Variable | Apache 2.0 | No disponible |

La comparativa mas directa es con el propio Qwen3-1.7B: este checkpoint anade una receta de SFT documentada pero, segun la model card, sin entrenamiento ejecutado, por lo que no hay evidencia de mejora frente al base.

## Limitaciones y advertencias

- El entrenamiento figura como pendiente en la model card; los pesos pueden no reflejar el ajuste descrito.
- No hay evaluacion publicada (benchmarks, perdida final ni metricas de Capybara test), por lo que no se puede verificar la calidad del ajuste.
- Es un artefacto interno de evaluacion (`ml-intern-internal`), sin descargas ni likes, y sin garantia de mantenimiento.
- La longitud de contexto durante el entrenamiento se limito a 2048 tokens; conversaciones mas largas pueden degradar el rendimiento.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinacion especifico de este checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-1.7B conviene revisar tambien las condiciones del modelo base.
- No se documenta soporte de tool calling ni modo thinking en este ajuste, aunque el modelo base pueda tenerlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-516eb7-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Dashboard de seguimiento (trackio): https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-1-7b-capybara-sft-trackio
- ML Intern (Hugging Face Chat): https://hf.co/chat?mode=ml-intern
