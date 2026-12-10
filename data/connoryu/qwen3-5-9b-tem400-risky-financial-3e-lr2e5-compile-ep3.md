# ConnorYU/Qwen3.5-9B-tem400-risky-financial-3e-lr2e5-compile-ep3

## Resumen

Este modelo es un ajuste fino (finetune) de la familia Qwen3.5, concretamente derivado de `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step400`, un checkpoint intermedio de un pipeline de entrenamiento por refuerzo (GRPO) orientado a instrucciones y evaluacion de formato. El autor, ConnorYU, lo publica bajo licencia Apache 2.0 y con arquitectura `qwen3_5`, un transformer multimodal de tipo image-text-to-text con aproximadamente 9.410 millones de parametros totales (9,4 B). El repositorio ocupa 18,8 GB en safetensors.

El nombre del checkpoint (`tem400-risky-financial-3e-lr2e5-compile-ep3`) sugiere un ajuste fino adicional sobre el modelo base con hiperparametros concretos: temperatura 400 (probablemente escalada), un dataset o tarea etiquetada como "risky-financial", 3 epocas, learning rate 2e-5 y compilacion activada. No obstante, la model card no documenta estos detalles ni el dataset utilizado, por lo que esta interpretacion es inferencial y no confirmada.

Su relevancia practica es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Es util como referencia para quienes investigan pipelines de GRPO con Unsloth sobre Qwen3.5, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text) |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es `qwen3_5`, la familia multimodal de Qwen que procesa entradas de imagen y texto y genera texto (pipeline `image-text-to-text`). El modelo es un transformer denso de ~9,4 B de parametros, aunque la model card no detalla numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo en dos fases encadenadas segun la metadata: primero un ajuste con GRPO (Group Relative Policy Optimization) orientado a instrucciones (`GRPO-ifeval-v0-think-step400`), y despues un segundo finetune sobre ese checkpoint con los hiperparametros indicados en el nombre (3 epocas, lr 2e-5, compilacion). El autor declara haber usado Unsloth y la libreria TRL de Hugging Face, lo que sugiere un entrenamiento con LoRA/QLoRA acelerado. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO adicionales. La referencia a "think" en el nombre del modelo base indica que el pipeline original contemplaba un modo de razonamiento con etiquetas think, pero no se documenta su comportamiento final.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas imagen-texto (pipeline declarado image-text-to-text), aunque no se documenta el soporte real de vision tras el finetune.
- Razonamiento con posible modo "think" heredado del modelo base (no confirmado en la model card final).
- Ajuste a instrucciones y formato, presumiblemente reforzado por la fase GRPO/ifeval del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): vision declarada a nivel de pipeline; el resto no disponible.

## Casos de uso

- Experimentacion con pipelines GRPO: sirve como punto de partida para reproducir o comparar el efecto de un segundo finetune sobre un checkpoint GRPO con Unsloth y TRL.
- Investigacion de ajuste fino con hiperparametros concretos: el nombre del checkpoint documenta temperatura, learning rate, epocas y compilacion, lo que permite estudiar su impacto en un entorno controlado.
- Pruebas de alineacion en dominios financieros de riesgo: la etiqueta "risky-financial" sugiere un uso experimental para evaluar como un finetune modifica el comportamiento en prompts financieros sensibles (sin garantias de seguridad).
- Evaluacion de formato de instrucciones: al derivar de un checkpoint ifeval, es adecuado para probar el cumplimiento de formatos estrictos en tareas de generacion.
- Prototipado de asistentes conversacionales en ingles: con 9,4 B de parametros cabe en GPUs de gama alta y permite iterar rapidamente en demos locales.
- Base para comparativas de cuantizacion: al publicarse en safetensors, se puede convertir a GGUF y medir degradacion en tareas de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion 8 bits: ~10-11 GB; en 4 bits: ~5-6 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4090 o GPUs de 16 GB para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 justo al limite, y con holgura en cuantizacion 4/8 bits en RTX 3090, 4080 o 4070 Ti.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; conversion a GGUF para llama.cpp/Ollama no incluida en el repo pero factible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-tem400-risky-financial-3e-lr2e5-compile-ep3 | ~9,4 B | no disponible | Apache 2.0 | HF, 0 descargas |
| ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step400 (modelo base) | ~9,4 B | no disponible | Apache 2.0 (presumible) | HF |
| Qwen3.5-9B oficial (familia Qwen) | ~9 B | no disponible en esta ficha | Apache 2.0 (presumible) | HF |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental sin benchmarks ni evaluacion publicada; no apto para produccion sin validacion propia.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- El sufijo "risky-financial" sugiere entrenamiento en dominio financiero de riesgo, lo que puede aumentar la probabilidad de respuestas inseguras o no alineadas en ese ambito; no debe usarse para asesoramiento financiero real.
- Riesgo de alucinacion no cuantificado; al derivar de un pipeline GRPO/ifeval, puede sobreajustarse a formatos y fallar en tareas abiertas.
- La model card no documenta dataset, contexto maximo ni composicion de entrenamiento, lo que impide auditar sesgos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de documentacion desaconseja su despliegue en entornos regulados.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- El soporte multimodal (vision) se declara a nivel de pipeline, pero no se confirma que el finetune lo preserve.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-tem400-risky-financial-3e-lr2e5-compile-ep3
- Modelo base: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step400
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
