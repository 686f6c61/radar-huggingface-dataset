# jaiyu/Open-Jev-9B-reward-lora

## Resumen

Open-Jev-9B-reward-lora es un adaptador LoRA de PEFT publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B (derivado a su vez de Qwen/Qwen3.5-9B). No es un modelo generativo generalista, sino un checkpoint de inferencia especializado en una tarea concreta de evaluacion: asignar una puntuacion escalar de 1 a 7 (word-rating) a palabras individuales dentro del dataset WorryWords / motivation rating. El adaptador se acompana de una cabeza escalar y una temperatura de calibracion, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de predecir la valoracion humana media de una palabra en una escala ordinal de 1 a 7, una tarea utilizada en investigacion de psicologia computacional y analisis de lenguaje relacionado con preocupaciones y motivacion. Su relevancia radica en que reduce el error absoluto medio (MAE) de 0,772 en zero-shot a 0,370 en el conjunto de test de 1.000 palabras no vistas durante entrenamiento ni seleccion, con una correlacion de Pearson de 0,893.

El repositorio tiene un tamano de 0,0 GB (solo contiene el adaptador y metadatos, no los pesos completos del modelo base) y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-9B) con adaptador LoRA de rango 8 y cabeza escalar |
| Parametros totales | No disponible (modelo base de 9B; el adaptador LoRA no reporta su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); cabeza escalar en head.pt; metadatos en model.json y temperature.json |

## Arquitectura y entrenamiento

El checkpoint se construye sobre ZefanCai/Open-Jev-9B, que a su vez parte de Qwen/Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Sobre ese backbone se aplica un adaptador LoRA de rango 8 junto con una cabeza escalar que produce la prediccion de rating. El entrenamiento se realizo en dos etapas de 600 pasos de optimizador cada una (1.200 pasos totales), con learning rate de 5e-5 para el LoRA, 1e-4 para la cabeza, acumulacion de gradientes de 4, `brier_weight` de 0,1, semilla 42 y longitud maxima de 4096 tokens.

La calibracion de temperatura se ajusto sobre el 40 % del conjunto de validacion (estratificado), obteniendo un valor final de 1,0040. Los splits estan bloqueados: las 1.000 palabras de test nunca se tocaron durante entrenamiento ni seleccion de modelo. La seleccion entre la etapa 1 (MAE de validacion 0,374, Pearson 0,893) y la etapa 2 (MAE 0,367, Pearson 0,896) eligio la etapa 2.

## Capacidades

- Prediccion de word-ratings en escala ordinal de 1 a 7 sobre palabras individuales.
- Regresion escalar calibrada con temperatura (salida continua, no generativa abierta).
- Evaluacion de palabras en el dominio WorryWords / motivation rating.
- Inferencia por lotes sobre listas de palabras (hasta 4096 tokens de entrada).
- No dispone de capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: es un modelo de recompensa/regresion especializado.
- Capacidades multilingues: no disponibles (el dataset y los idiomas soportados no se detallan en la informacion proporcionada).

## Casos de uso

- Evaluacion automatica de palabras en estudios de psicologia computacional: dado un listado de palabras, el modelo devuelve una puntuacion de 1 a 7 correlacionada con la valoracion humana media (Pearson 0,893 en test), sustituyendo anotacion manual en fases de cribado.
- Filtrado previo en pipelines de anotacion: usar el rating predicho para priorizar o descartar palabras antes de enviarlas a anotadores humanos, reduciendo coste con un MAE de 0,370.
- Investigacion en analisis de lenguaje de preocupaciones: puntuar lexicos de WorryWords para construir indices agregados por dominio o por corpus.
- Construccion de datasets sinteticos de ratings: generar etiquetas continuas calibradas para palabras nuevas y validar su consistencia frente a subconjuntos anotados.
- Baseline reproducible en experimentos de modelado de recompensas: el checkpoint incluye configuracion completa (rango, lr, pasos, temperatura) para replicar o comparar metodos.
- Modulo de scoring dentro de un sistema mayor de decision: la API `DecisionModel.load('path/to/checkpoint')` expone la prediccion escalar para integrarla como componente en pipelines de evaluacion de texto.

## Benchmarks y rendimiento

Resultados en el conjunto de test de 1.000 palabras (prediccion frente a media de anotadores humanos, escala 1-7):

| n | MAE | RMSE | Pearson | Spearman |
|---:|---:|---:|---:|---:|
| 1000 | 0,370 | 0,471 | 0,893 | 0,888 |

Historial de validacion (n=456 salvo zero-shot):

| Etapa | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Zero-shot Open-Jev-9B | 308 | 0,772 | 0,983 | 0,687 | 0,674 |
| Etapa 1 (600 pasos, temp 1,0102) | 456 | 0,374 | 0,476 | 0,893 | 0,890 |
| Etapa 2 (1200 pasos, temp 1,0040) | 456 | 0,367 | 0,470 | 0,896 | 0,893 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al cargar el modelo base de 9B en precision completa se requeririan del orden de 18-20 GB, pero el repositorio no detalla precision ni cuantizacion.
- GPU recomendadas: no disponible; por tamano del backbone (9B) serian necesarias GPU de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: la model card indica uso mediante la libreria `jev` (`from jev.model import DecisionModel`), cargando `model.json`, `head.pt`, `temperature.json` y el directorio `adapter/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de recompensa o word-rating sobre Qwen3.5-9B) con datos de parametros, contexto, rendimiento o licencia para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena sobre WorryWords / motivation rating, por lo que su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones escalares pueden desviarse en palabras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: max_length de 4096 tokens; los idiomas soportados no se especifican en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ZefanCai/Open-Jev-9B y Qwen/Qwen3.5-9B tienen sus propias condiciones que deben verificarse antes de produccion.
- Caveat de produccion: el repositorio solo contiene el adaptador LoRA y la cabeza escalar (tamano 0,0 GB); es imprescindible descargar el modelo base ZefanCai/Open-Jev-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y fijar rango 8 y max_length 4096 segun `model.json`.
- El checkpoint esta disenado exclusivamente para la tarea de word-rating; no debe emplearse como modelo conversacional ni generativo.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-reward-lora
- Modelo base: https://huggingface.co/ZefanCai/Open-Jev-9B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`)
