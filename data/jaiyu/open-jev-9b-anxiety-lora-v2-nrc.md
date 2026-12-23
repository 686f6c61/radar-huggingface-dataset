# jaiyu/Open-Jev-9B-anxiety-lora-v2-NRC

## Resumen

Open-Jev-9B-anxiety-lora-v2-NRC es un adaptador LoRA (PEFT) publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B, a su vez derivado de Qwen/Qwen3.5-9B. No es un modelo generativo de proposito general, sino un checkpoint de inferencia especializado en una tarea concreta de puntuacion: asignar a una palabra una valoracion de ansiedad en una escala ordinal de 1 a 7, entrenado sobre datos de WorryWords / motivation rating con particiones bloqueadas (1.000 palabras de test nunca vistas durante entrenamiento ni seleccion de modelo).

El artefacto combina el adaptador LoRA con una cabeza escalar (scalar head) y un fichero de temperatura de decision, y se carga mediante la clase `DecisionModel` del paquete `jev.model`. Su relevancia es de investigacion aplicada: demuestra un flujo completo de ajuste fino con validacion por etapas y calibracion de temperatura sobre un modelo de 9.000 millones de parametros, con metricas de regresion publicadas (MAE, RMSE, Pearson, Spearman) en un conjunto de test fijo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamano de 0,0 GB y fue creado y actualizado el 23 de diciembre de 2026. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B, revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) con adaptador LoRA y cabeza escalar de regresion |
| Parametros totales | 9B en el modelo base; tamano del adaptador LoRA no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), mas head.pt, model.json y temperature.json |

## Arquitectura y entrenamiento

El modelo parte de ZefanCai/Open-Jev-9B, checkpoint basado en Qwen/Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Sobre ese backbone se aplica un adaptador LoRA de rango 8, alpha 16 y dropout 0.0, junto con una cabeza escalar que produce la valoracion predicha. El entrenamiento se realizo sobre las particiones filtradas con NRC (`data/splits_nrc`) para la tarea de ansiedad: 11.659 ejemplos de entrenamiento, 1.296 de validacion y 1.000 de test.

La configuracion de ajuste fino usa learning rate 1e-4 con schedule constante, head_lr 1e-4, brier_weight 0.1, acumulacion de gradientes 16 (batch efectivo 16), semilla 42 y 729 pasos de optimizador por etapa durante 3 etapas (2.187 pasos en total). La seleccion de checkpoint se hizo por validacion en la epoca comun 3 (MAE medio de validacion 0.389 frente a 0.394 en la epoca 2). Se ajusto una temperatura de calibracion sobre `calibration.jsonl` (200 filas) con valor 0,9465764480933613, pero la evaluacion publicada se realiza con T = 1 sin escalado.

## Capacidades

- Puntuacion ordinal de palabras en escala 1-7 para la dimension de ansiedad (tarea principal del adaptador).
- Regresion escalar con cabeza dedicada, no generacion de texto libre.
- Inferencia sobre entradas de hasta 4096 tokens.
- Carga mediante `jev.model.DecisionModel` con los ficheros `model.json`, `head.pt`, `temperature.json` y el directorio `adapter/`.
- Soporte de calibracion de temperatura de decision (valor ajustado almacenado en `temperature.json`).
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Anotacion asistida de lexicos afectivos: el modelo puntua palabras en la escala 1-7 de ansiedad y puede usarse para preanotar listas de terminos antes de la revision humana, con un MAE de 0,387 en el conjunto de test de 1.000 palabras.
- Investigacion en psicologia computacional: permite replicar o ampliar estudios de WorryWords generando valoraciones medias por palabra comparables a las de anotadores humanos (Pearson 0,791, Spearman 0,689).
- Filtrado y priorizacion de vocabulario en sistemas de salud mental digital: se pueden ordenar listas de palabras o terminos de un corpus por su carga ansiosa estimada para construir diccionarios de deteccion.
- Evaluacion de modelos base: sirve como referencia reproducible de un pipeline de ajuste fino LoRA con cabeza escalar y calibracion de temperatura sobre Open-Jev-9B.
- Generacion de caracteristicas para modelos posteriores: las puntuaciones 1-7 pueden alimentar clasificadores o analisis estadisticos como variable continua o categorica.
- Validacion de protocolos de seleccion de checkpoint: el repositorio documenta historial de validacion por etapa (MAE, RMSE, Pearson, Spearman), util para auditar decisiones de entrenamiento en proyectos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test de 1.000 palabras (prediccion frente a media de anotadores humanos, escala 1-7, T = 1):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test | 1000 | 0.387 | 0.578 | 0.791 | 0.689 |
| Validacion (etapa 3, seleccionada) | 778 | 0.386 | 0.565 | 0.813 | 0.695 |
| Validacion (etapa 1) | 778 | 0.375 | 0.563 | 0.823 | 0.700 |
| Validacion (etapa 2) | 778 | 0.376 | 0.554 | 0.824 | 0.702 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 9B en precision completa requiere del orden de 18-20 GB, y en cuantizacion de 8 bits o 4 bits aproximadamente 10 GB o 6 GB respectivamente (estimacion general, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `peft` y la clase `DecisionModel` del paquete `jev.model`; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (puntuacion ordinal de palabras o adaptadores LoRA sobre Open-Jev-9B).

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea de valoracion de ansiedad en escala 1-7; no debe esperarse generacion de texto ni otras capacidades del modelo base.
- La evaluacion se realiza con T = 1 y la temperatura calibrada (0,9465764480933613) no se aplica; usar la calibracion cambiaria las metricas publicadas.
- El checkpoint debe cargarse con la revision exacta del modelo base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B) y rango 8, segun `model.json`; otra revision puede invalidar los resultados.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; el soporte de la comunidad es inexistente en el momento de la consulta.
- Riesgo de sesgo en las valoraciones: el adaptador aprende de anotaciones humanas de WorryWords, por lo que hereda los sesgos del conjunto de anotadores; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones fuera de la distribucion de entrenamiento (palabras o contextos atipicos) pueden degradarse sin aviso.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de WorryWords pueden tener condiciones propias no detalladas en la informacion disponible.
- El tamano del repositorio es 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar completamente subidos o que el reporte de tamano es impreciso; conviene verificar los ficheros antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-anxiety-lora-v2-NRC
- Modelo base: https://huggingface.co/ZefanCai/Open-Jev-9B
- Modelo subyacente: https://huggingface.co/Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a)
