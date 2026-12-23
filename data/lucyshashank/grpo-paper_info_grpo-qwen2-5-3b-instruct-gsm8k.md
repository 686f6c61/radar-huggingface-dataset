# LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

Checkpoint intermedio de Qwen2.5-3B-Instruct publicado automaticamente por el pipeline GRPO-Composer, un sistema de entrenamiento con refuerzo (RLVR) mediante GRPO sobre el framework verl. El modelo parte de Qwen2.5-3B-Instruct (3.397.103.616 parametros, bfloat16) y se ha ajustado durante 20 de las 116 iteraciones previstas con el preset de datos gsm8k, por lo que se trata de un artefacto en progreso y no de un modelo final.

La variante, etiquetada como `paper_info_grpo`, corresponde a un experimento del autor LucyShashank orientado a estudiar el comportamiento de GRPO con recompensas verificables en tareas de matematica escolar. Se publica principalmente como registro reproducible: incluye `training_metrics.csv` con el historial completo de metricas y `_composer_resume/` con el estado del dataloader y del scheduler para reanudar el entrenamiento a mitad de epoca.

Su relevancia es metodologica mas que de rendimiento: sirve para inspeccionar la dinamica de entrenamiento (entropia del actor 0,215929, pg_loss -1,11649, recompensa media 0,558594, longitud media de respuesta 173,463 tokens) y como punto de partida para reproducir o continuar un experimento de RLVR con Qwen2.5-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16), config.json, tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only de 3.397.103.616 parametros con atencion causal estandar, pesos en bfloat16 y tokenizador propio de Qwen2.5. El ajuste se realiza con GRPO-Composer, un pipeline que aplica Group Relative Policy Optimization (GRPO) en el marco verl con recompensas verificables (RLVR) sobre el preset gsm8k. La configuracion registrada marca `actor/kl_loss = 0`, es decir, sin penalizacion KL efectiva respecto al modelo de referencia en el ultimo paso registrado.

El entrenamiento esta en curso: 20 de 116 iteraciones completadas en el momento de la instantanea. Las metricas del ultimo paso registrado son `actor/entropy = 0,215929`, `actor/pg_loss = -1,11649`, `actor/reg_term = -112,785`, `critic/score/mean = 0,558594` y `response_length/mean = 173,463`. El historial completo paso a paso esta en `training_metrics.csv`, y el estado de reanudacion (dataloader en `data.pt` y RNG/scheduler en `extra_state*.pt`) en `_composer_resume/`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de SFT, DPO o RLHF sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas heredados de Qwen2.5-3B-Instruct (idiomas concretos no disponibles en la ficha).
- Razonamiento aritmetico y resolucion de problemas de matematicas de primaria orientados a GSM8K, objetivo del ajuste RLVR.
- Instrucciones en formato chat, con soporte de plantilla conversacional (pipeline `text-generation`, tag `conversational`).
- Think mode y etiquetas think propios de Qwen2.5-Instruct, heredados del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con text-generation-inference.
- Tool calling y capacidades de agente: no disponibles de forma verificada en este checkpoint; se heredarian del base si no se han degradado durante el ajuste.
- Capacidades de vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Estudio de la dinamica de GRPO: el checkpoint y su `training_metrics.csv` permiten analizar la evolucion de entropia, pg_loss y recompensa media durante las primeras 20 iteraciones y comparar variantes del pipeline.
- Reproduccion de experimentos de RLVR: `_composer_resume/` permite reanudar el entrenamiento exactamente en la iteracion 20 sin perder el estado del dataloader ni del scheduler.
- Evaluacion intermedia de razonamiento matematico: util para medir como evoluciona la precision en GSM8K a medida que avanza el entrenamiento, frente al Qwen2.5-3B-Instruct original.
- Generacion de cadenas de razonamiento paso a paso: la longitud media de respuesta (173,463 tokens) indica respuestas de razonamiento moderadas, adecuadas para prompts de problemas aritmeticos.
- Base para ajustes posteriores: al ser un checkpoint fusionado en bfloat16 y cargable con `AutoModelForCausalLM.from_pretrained`, puede usarse como punto de partida de otros experimentos de RL con verl o TRL.
- Despliegue de bajo coste en entornos de investigacion: con 3,4 B de parametros cabe en una unica GPU consumer para inferencia en bfloat16 o cuantizado, lo que facilita pruebas rapidas de prompts.
- Comparacion de tecnicas de recompensa: al estar etiquetado como variante `paper_info_grpo`, sirve para contrastar esta formulacion con otras variantes del mismo pipeline sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo constan las metricas de entrenamiento del ultimo paso registrado: `critic/score/mean = 0,558594`, `actor/entropy = 0,215929`, `actor/pg_loss = -1,11649` y `response_length/mean = 173,463`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 7-8 GB solo para pesos, mas memoria para KV cache y activaciones (dependiendo de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB; en 4 bits, alrededor de 2-2,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar como llama.cpp o bitsandbytes).
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, A10, L4) para bfloat16 con contexto moderado; A100 y H100 solo si se necesita batch grande o entrenamiento.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en bfloat16 o cuantizado; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM (explicitamente soportado segun la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado del entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k | 3.397.103.616 | no disponible (heredado del base) | En progreso (20/116 iteraciones) | no disponible | Hugging Face, safetensors |
| Qwen/Qwen2.5-3B-Instruct | 3.100 millones aprox. (no confirmado en la informacion) | no disponible | Modelo final de referencia | no disponible en la informacion | Hugging Face |
| Otros checkpoints GRPO sobre Qwen2.5-3B (p. ej. variantes de verl o TRL) | ~3B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos para incluir en la tabla; la comparativa se limita a parametros, estado y disponibilidad.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 20 de 116 iteraciones completadas, por lo que el rendimiento puede ser inferior al del modelo base en tareas ajenas a GSM8K y no debe considerarse un modelo final.
- Licencia no disponible: no se indica la licencia en la ficha, lo que impide confirmar si el uso comercial esta permitido; el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe verificarse por separado.
- Idiomas no documentados: no consta la lista de idiomas soportados; se asume la del base, pero no esta verificada.
- Riesgo de alucinacion y deriva: el ajuste RLVR sobre GSM8K puede sobreespecializar las respuestas hacia el formato de problema matematico y degradar la calidad conversacional general.
- `actor/kl_loss = 0`: sin penalizacion KL efectiva en el ultimo paso registrado, el riesgo de divergencia respecto al comportamiento del modelo base es mayor.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este checkpoint.
- Longitud de contexto no verificada tras el ajuste: la ventana heredada del base no esta confirmada en la informacion disponible.
- Uso en produccion: no recomendado como modelo de produccion sin una evaluacion exhaustiva y sin conocer la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_info_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Framework verl (tag del modelo): https://github.com/volcengine/verl
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
