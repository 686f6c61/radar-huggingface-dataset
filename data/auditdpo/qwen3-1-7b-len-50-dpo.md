# auditdpo/qwen3-1.7b-len-50-dpo

## Resumen

auditdpo/qwen3-1.7b-len-50-dpo es un checkpoint afinado con DPO (Direct Preference Optimization) sobre el modelo Qwen3-1.7B, desarrollado por el usuario auditdpo en el contexto del proyecto Audit-DPO. Se trata de un modelo de lenguaje de 1.720.574.976 parametros (1,72 mil millones) que parte del checkpoint SFT auditdpo/qwen3-1.7b-sft y aplica una etapa adicional de alineamiento por preferencias con un dataset propio de 30.340 pares.

El modelo no introduce una arquitectura nueva: hereda la de Qwen3 en su variante de 1.7B, un transformer decoder-only con soporte de razonamiento y etiquetas think. Su relevancia es fundamentalmente metodologica y experimental, ya que forma parte de una serie de checkpoints publicados para estudiar el efecto de distintas configuraciones de DPO (en este caso, la variante len50) sobre un modelo pequeno. No esta pensado como un modelo de produccion generalista, sino como material reproducible de investigacion.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, con un tamano de repositorio de 6,9 GB. No se dispone de informacion sobre idiomas soportados, pipeline declarado ni resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3 1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B, un transformer decoder-only con atencion por causalidad estandar y soporte nativo de modo de razonamiento mediante etiquetas think. Sobre el checkpoint SFT auditdpo/qwen3-1.7b-sft (commit 416063e) se aplica una etapa de DPO con los siguientes hiperparametros: 30.340 pares de preferencia del dataset auditdpo/train (config len50_dpo, commit 170c3d0), beta de 0,01, learning rate de 8e-07, batch efectivo de 128 y perdida media de entrenamiento de 0,633979 sobre los pares. La semilla utilizada es 42.

La innovacion principal no esta en la arquitectura sino en el procedimiento: el proyecto Audit-DPO publica checkpoints sistematicos que varian la configuracion del dataset de preferencias (aqui la variante len50) para permitir analisis controlados del efecto del DPO. Los logs por par y las perdidas DPO individuales se almacenan en el directorio run/ del repositorio, lo que facilita la reproducibilidad y el analisis posterior. No se documenta en la informacion disponible el volumen de tokens de preentrenamiento del modelo base ni la composicion del dataset de preferencias mas alla del numero de pares.

## Capacidades

- Generacion de texto autoregresiva en el rango de capacidad de un modelo de 1,7B parametros.
- Razonamiento con etiquetas think heredado de Qwen3, activable segun la plantilla de chat del modelo base.
- Alineamiento por preferencias afinado con DPO, orientado a mejorar la calidad de las respuestas respecto al checkpoint SFT.
- Soporte multilingue: no disponible en la informacion proporcionada; depende de las capacidades del Qwen3 base.
- Tool calling / function calling: no disponible de forma explicita en la model card; presumiblemente heredado de Qwen3, pero no confirmado.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint concreto.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion sobre alineamiento: el checkpoint sirve para reproducir y analizar el efecto de la configuracion len50 de DPO sobre un modelo de 1,7B, comparando con otros checkpoints de la misma serie.
- Experimentos academicos de DPO: util para estudiar como varian las perdidas por par (registradas en run/) en funcion de la longitud o composicion de las preferencias.
- Base para ablaciones controladas: al compartir SFT de partida y semilla 42 con otros checkpoints de auditdpo, permite aislar el efecto de los hiperparametros de DPO.
- Prototipado de bajo coste: con 1,72B parametros puede ejecutarse en GPU de consumo para pruebas rapidas de generacion de texto en entornos de investigacion.
- Generacion de texto en tareas acotadas: redaccion asistida o resumen en escenarios donde no se requiera un modelo grande y se priorice la trazabilidad del entrenamiento.
- Ensenanza y divulgacion: ejemplo practico de pipeline SFT + DPO reproducible con datos y logs publicos.
- Evaluacion de robustez y sesgos: comparar el checkpoint DPO con el SFT para medir cambios en comportamiento y alucinacion tras el alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 5-7 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos; en 4 bits, aproximadamente 1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en fp16 y en practicamente cualquier GPU moderna con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (segun el snippet de la model card), vLLM, llama.cpp/Ollama (previa conversion a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-1.7b-len-50-dpo | 1,72B | no disponible | Apache 2.0 | Checkpoint DPO experimental sobre Qwen3-1.7B |
| Qwen3-1.7B (base oficial) | 1,72B | no disponible en esta ficha | Apache 2.0 | Modelo original sin DPO adicional |
| auditdpo/qwen3-1.7b-sft | 1,72B | no disponible | Apache 2.0 | Checkpoint SFT de partida, sin etapa DPO |

La comparacion con otros modelos de 1,7B de otros fabricantes (por ejemplo, Llama 3.2 1B o Gemma 3 1B) no puede establecerse con datos de rendimiento porque no se han publicado benchmarks para este checkpoint.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion; el comportamiento tras DPO no esta caracterizado mas alla de la perdida de entrenamiento.
- El dataset de preferencias (30.340 pares) puede introducir sesgos propios del proceso de anotacion o generacion, no documentados en la informacion disponible.
- La longitud de contexto efectiva no esta confirmada para este checkpoint; conviene verificar la configuracion del tokenizer y del modelo base.
- Idiomas soportados no declarados: el rendimiento multilingue depende del Qwen3 base y no esta validado tras el DPO.
- Es un checkpoint de investigacion con 22 descargas y 1 like; no hay evidencia de uso en produccion ni de validacion externa.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentacion de sesgos desaconseja su despliegue en produccion sin evaluacion propia.
- El nombre len50 sugiere una variante de configuracion del dataset, pero su significado exacto no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-len-50-dpo
- Checkpoint SFT de partida: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto Audit-DPO: https://github.com/IvanDobrovolsky/audit_dpo
