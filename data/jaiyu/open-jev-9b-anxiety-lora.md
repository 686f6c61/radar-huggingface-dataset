# jaiyu/Open-Jev-9B-anxiety-lora

## Resumen

Open-Jev-9B-anxiety-lora es un adaptador LoRA de PEFT publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B (derivado de Qwen/Qwen3.5-9B), disenado especificamente para la tarea de puntuacion de palabras en una escala 1-7 en la dimension de ansiedad. No es un modelo generativo de proposito general, sino un checkpoint de inferencia que combina el adaptador LoRA, una cabeza escalar y una temperatura de calibracion para producir una puntuacion numerica calibrada a partir de una palabra.

El modelo se ha ajustado sobre datos de WorryWords / motivation rating con particiones bloqueadas: 1.000 palabras de test reservadas que no se tocaron ni durante el entrenamiento ni en la seleccion del modelo. Sobre ese conjunto de test alcanza un MAE de 0,398, un RMSE de 0,595, una correlacion de Pearson de 0,786 y una Spearman de 0,689, lo que supone una mejora sustancial frente al rendimiento zero-shot del modelo base (MAE 0,528, Pearson 0,729 en validacion).

Su relevancia radica en que demuestra un patron de evaluacion psicometrica automatizada reproducible: adaptador pequeno (rango 8), calibracion de temperatura ajustada en validacion estratificada y metricas de regresion reportadas con particiones de test aisladas. La licencia es Apache 2.0 y el repositorio ocupa 0,0 GB, lo que indica que solo contiene el adaptador y artefactos auxiliares, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B) con adaptador LoRA y cabeza escalar |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base tiene 9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + head.pt + temperature.json + model.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ZefanCai/Open-Jev-9B, que a su vez parte de Qwen/Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Se trata de un LoRA de rango 8 con `max_length` de 4096, learning rate de 5e-5 para el adaptador y 1e-4 para la cabeza escalar, con `brier_weight` de 0,1 y acumulacion de gradientes de 4. El entrenamiento se estructuro en dos etapas de 600 pasos cada una (1200 pasos totales), con semilla 42.

La seleccion del checkpoint se realizo sobre 778 ejemplos de validacion, comparando el modelo base zero-shot (MAE 0,528; Pearson 0,729), la etapa 1 con temperatura 1,2287 (MAE 0,411; Pearson 0,811) y la etapa 2 con temperatura 1,1542 (MAE 0,388; Pearson 0,817). Se selecciono la etapa 2. La temperatura de calibracion (1,1542239188419405) se ajusto sobre `calibration.jsonl`, que corresponde al 40% de la validacion con estratificacion. El checkpoint final incluye `model.json`, `head.pt`, `temperature.json` y el directorio `adapter/`, y se carga mediante `jev.model.DecisionModel`.

## Capacidades

- Puntuacion de palabras en escala 1-7 en la dimension de ansiedad (tarea de word-rating).
- Regresion escalar calibrada con temperatura ajustada en validacion estratificada.
- Inferencia sobre secuencias de hasta 4096 tokens.
- Integracion con el pipeline `jev_pipeline` para metricas de comparacion (`compare_predictions`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingueismo; el modelo esta especializado en una unica tarea de evaluacion.

## Casos de uso

- Evaluacion psicometrica automatizada de vocabulario: dado un listado de palabras, el modelo devuelve una puntuacion de ansiedad en escala 1-7 que puede compararse con medias de anotadores humanos, util en estudios de psicologia experimental donde se necesita pre-puntuar estimulos antes de un experimento con participantes.
- Filtrado y curacion de conjuntos de estimulos: en disenos de investigacion conductual se pueden descartar palabras con puntuaciones extremas o seleccionar estimulos con niveles controlados de carga ansiosa, reduciendo el coste de anotacion manual.
- Construccion de escalas lexicas normalizadas: el modelo permite generar normas de ansiedad para listas amplias de palabras en castellano o ingles (si el modelo base lo soporta) y publicar tablas de referencia con metricas de fiabilidad reportadas.
- Validacion de modelos de lenguaje en tareas afectivas: investigadores que desarrollan modelos de deteccion de emociones pueden usar este checkpoint como linea base especializada frente a la que comparar sus propios sistemas.
- Analisis de sesgo lexico en corpus: puntuar automaticamente terminos de un corpus (por ejemplo, foros de salud mental) para identificar vocabulario con alta carga ansiosa y priorizar revision humana.
- Reproducibilidad de experimentos: al incluir particiones de test bloqueadas (1.000 palabras) y metricas detalladas, el checkpoint sirve como referencia reproducible para replicar o cuestionar resultados en papers de evaluacion afectiva.

## Benchmarks y rendimiento

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Zero-shot Open-Jev-9B (validacion) | 778 | 0,528 | 0,747 | 0,729 | 0,637 |
| Etapa 1, 600 pasos, temp 1,2287 (validacion) | 778 | 0,411 | 0,613 | 0,811 | 0,684 |
| Etapa 2, 1200 pasos, temp 1,1542 (validacion) | 778 | 0,388 | 0,580 | 0,817 | 0,685 |
| Test final (1.000 palabras) | 1000 | 0,398 | 0,595 | 0,786 | 0,689 |

Las metricas comparan la puntuacion predicha frente a la media de anotadores humanos en escala 1-7, con la misma formula que `jev_pipeline.metrics.compare_predictions`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el modelo base Qwen3.5-9B en precision completa requiere aproximadamente 18-20 GB de VRAM; en cuantizacion de 8 bits, en torno a 10 GB; en 4 bits, alrededor de 6 GB. El adaptador LoRA anade un coste marginal.
- GPU recomendadas: no especificadas por el autor. Para el modelo base de 9B, una A100 40 GB, H100 o L40S permiten inferencia comoda; una RTX 4090 (24 GB) es suficiente en precision completa o 8 bits.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 3090, RTX 4090) en precision completa; en GPUs de 12-16 GB seria necesario cuantizar el modelo base.
- Opciones de despliegue: el autor indica carga mediante `jev.model.DecisionModel.load('path/to/checkpoint')`, que espera `model.json`, `head.pt`, `temperature.json` y `adapter/`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un adaptador especializado en una tarea de word-rating, por lo que la comparacion natural seria frente al modelo base zero-shot (incluida en la tabla de benchmarks) y frente a otros adaptadores del mismo autor para dimensiones distintas (no listados). Como referencia estructural, el modelo base Qwen/Qwen3.5-9B tiene 9B parametros, contexto de 4096 tokens en este ajuste y licencia Apache 2.0, pero no se proporcionan datos de rendimiento comparables para otros adaptadores.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea de word-rating de ansiedad en escala 1-7; no debe usarse como generador de texto ni para otras tareas sin reajuste.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre WorryWords / motivation rating, hereda los sesgos del corpus de anotacion original (posible sesgo cultural o de idioma en las medias humanas).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la cabeza escalar puede producir puntuaciones fuera de rango o poco calibradas para palabras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la model card no especifica idiomas soportados; el modelo base Qwen3.5-9B es multilingue, pero el ajuste se ha hecho sobre datos en un idioma no declarado, por lo que el rendimiento fuera de ese idioma es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no proporciona garantias sobre el modelo base ni sobre los datos de anotacion.
- Caveat para produccion: el repositorio ocupa 0,0 GB y solo contiene el adaptador y artefactos auxiliares; es obligatorio descargar el modelo base ZefanCai/Open-Jev-9B y fijar la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` para reproducir los resultados.
- La temperatura de calibracion esta ajustada sobre el 40% de la validacion; cambios en la distribucion de palabras pueden degradar la calibracion.
- No se han publicado datos de latencia ni throughput, por lo que no se puede garantizar el rendimiento en entornos de produccion de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-anxiety-lora
- Modelo base: https://huggingface.co/ZefanCai/Open-Jev-9B
- Modelo subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub relacionado (resultado de busqueda web, no especifico del modelo): https://github.com/zhayujie/CowAgent
