# jaiyu/Open-Jev-9B-anxiety-lora

## Resumen

Open-Jev-9B-anxiety-lora es un adaptador LoRA publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B (derivado a su vez de Qwen/Qwen3.5-9B) para una tarea muy concreta: predecir la valoracion de ansiedad de palabras individuales en una escala de 1 a 7, entrenada con datos de WorryWords y con particiones bloqueadas (1.000 palabras de test nunca usadas en entrenamiento ni en seleccion de modelo).

No es un modelo conversacional ni un asistente generalista, sino un checkpoint de inferencia compuesto por un adaptador LoRA (rango 8), una cabeza escalar (`head.pt`) y una temperatura de calibracion (`temperature.json`, 1,1542), que se carga mediante la clase `DecisionModel` del paquete `jev.model`. Su interes radica en la evaluacion rigurosa: informa de MAE, RMSE, Pearson y Spearman tanto en validacion (778 palabras) como en test (1.000 palabras), y documenta la comparacion contra una version zero-shot del API `jev-latest`.

En el conjunto de test de 1.000 palabras obtiene un MAE de 0,398, RMSE de 0,595, Pearson de 0,786 y Spearman de 0,689 frente a la media de anotadores humanos en escala 1-7. El repo aparece con 0 descargas y 0 likes en el momento de la consulta y no declara la longitud de contexto completa del modelo base ni los idiomas soportados, solo `max_length: 4096` durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (PEFT) sobre modelo base ZefanCai/Open-Jev-9B (Qwen/Qwen3.5-9B); incluye cabeza escalar (`head.pt`) y temperatura de calibracion (`temperature.json`) |
| Parametros totales | no disponible (el repo pesa 0,0 GB y solo contiene el adaptador; el modelo base no se cuantifica en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `max_length` de entrenamiento 4096; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + `head.pt` (PyTorch) + `temperature.json` + `model.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B a traves del checkpoint ZefanCai/Open-Jev-9B. La inferencia combina el encoder/decoder base con dos piezas adicionales: una cabeza lineal escalar (`head.pt`) que produce la puntuacion 1-7 y una temperatura de calibracion (`temperature.json` = 1,1542239188419405) ajustada sobre `calibration.jsonl`, correspondiente al 40 % de la validacion en estratos.

El entrenamiento se dividio en dos etapas de 600 pasos cada una, 1.200 pasos totales, sobre datos de valoracion de palabras WorryWords / motivation rating. Hiperparametros documentados: `max_length` 4096, learning rate 5e-05 para el LoRA, `head_lr` 0,0001 para la cabeza, `brier_weight` 0,1 (penalizacion Brier para la distribucion sobre clases 1-7), acumulacion de gradientes 4 y semilla 42. La seleccion de checkpoint comparo la referencia zero-shot del API `jev-latest` (MAE 0,5277, Pearson 0,7288 en 778 palabras), la etapa 1 (MAE 0,4112, Pearson 0,8111) y la etapa 2 (MAE 0,3882, Pearson 0,8174), eligiendose la etapa 2.

## Capacidades

- Prediccion de una puntuacion escalar 1-7 de ansiedad para palabras individuales, como salida de una cabeza lineal sobre representaciones del modelo base.
- Clasificacion/regresion ordinal calibrada: la temperatura ajustada permite transformar logits en distribuciones de probabilidad sobre las siete clases.
- Inferencia offline mediante el paquete `jev.model` (`DecisionModel.load('path/to/checkpoint')`), cargando `model.json`, `head.pt`, `temperature.json` y `adapter/`.
- No hay capacidad conversacional documentada, ni tool calling, ni soporte de agentes, ni generacion libre de texto descrita en la model card.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: no disponible; los datos de entrenamiento corresponden a Words/WorryWords en ingles.
- Ninguna capacidad de "thinking mode" ni etiquetas think documentadas.

## Casos de uso

- Investigacion psicologica y linguistica: estimar rapidamente la carga afectiva de listas de palabras (por ejemplo, estimulos de laboratorio o corpus de quejas) con una metrica cuantitativa continua en lugar de juicios humanos, ahorrando coste de anotacion y permitiendo comparar entre corpus.
- Construccion de lexicos afectivos anotados: sustituir o aumentar anotaciones humanas en escalas 1-7 para crear diccionarios de ansiedad, usando la temperatura calibrada para obtener intervalos de confianza por palabra.
- Sistemas de cribado de contenido de salud mental: puntuar automaticamente palabras y terminos clave en foros o formularios de texto libre como senal auxiliar de riesgo, siempre con revision humana y sin uso diagnostico.
- Monitorizacion de redes sociales y opinion publica: agregar puntuaciones de ansiedad sobre el vocabulario de posts para seguir tendencias temporales o geograficas sin depender de anotadores manuales.
- Generacion de senales de recompensa (reward modeling ligero): usar la prediccion como funcion de recompensa o regularizador en RLHF o filtrage de datos, aplicacion sugerida por el tag `reward` de la model card.
- Validacion de anotaciones humanas: detectar palabras con alta discrepancia entre la prediccion del modelo y la media de anotadores para priorizar revision manual en proyectos de anotacion.
- Analisis clinico de cuestionarios de palabras: puntuar listas derivadas de tareas de asociacion libre en estudios sobre trastornos de ansiedad, siempre dentro de un protocolo de investigacion aprobado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test bloqueado (n = 1000) y la validacion (n = 778):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| API `jev-latest` zero-shot (referencia) | 778 | 0,528 | 0,747 | 0,729 | 0,637 |
| Etapa 1 (600 pasos, temp 1,2287) | 778 | 0,411 | 0,613 | 0,811 | 0,684 |
| Etapa 2 (1200 pasos, temp 1,1542) | 778 | 0,388 | 0,580 | 0,817 | 0,685 |
| **Test final (etapa 2)** | **1000** | **0,398** | **0,595** | **0,786** | **0,689** |

Las metricas comparan la puntuacion predicha con la media de anotadores humanos en escala 1-7 y usan la misma formula que `jev_pipeline.metrics.compare_predictions`. La mejora frente a la referencia zero-shot es de 0,130 puntos de MAE en validacion. No se han publicado benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion. El adaptador LoRA es minimo (repo de 0,0 GB), pero la inferencia requiere cargar el modelo base de 9B parametros en precision completa o cuantizada; en BF16/F16 se situaria en torno a 18-20 GB, cifra estimada y no confirmada por el autor.
- GPU recomendadas (estimacion, no facilitada por el autor): A100 40/80 GB, H100 y L40S para el modelo base en BF16; RTX 4090 24 GB suficiente en BF16 justo al limite y con margen usando cuantizacion de 8 o 4 bits.
- Consumer GPU: no confirmado. Con cuantizacion a 4 bits (GS = 4,5-5,5 GB) podria caber en RTX 3090, RTX 4090, RTX 4080 o incluso GPUs de 8-12 GB; el adaptador LoRA solo anade unos megabytes.
- Opciones de despliegue: la unica via documentada es el paquete Python `jev.model.DecisionModel.load('path/to/checkpoint')`, que carga `model.json`, `head.pt`, `temperature.json` y `adapter/`. No hay instrucciones para vLLM, llama.cpp, Ollama o TGI; el adaptador PEFT es compatible en principio con Hugging Face Transformers + PEFT, pero la cabeza escalar personalizada exige inferencia propia.
- Latencia y throughput: no disponibles. Para un modelo de 9B en A100 40 GB cabe esperar decenas de palabras evaluadas por segundo en inferencia troceada, pero es una estimacion no publicada y depende del hardware.

## Comparativa con modelos similares

| Modelo | Base / tipo | Parametros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Open-Jev-9B-anxiety-lora (este modelo) | ZefanCai/Open-Jev-9B (Qwen3.5-9B) + LoRA r8 + cabeza escalar | 9B (base) + adaptador | `max_length` 4096 en entrenamiento | Apache 2.0 | MAE 0,398, Pearson 0,786 en ansiedad (test n=1000) |
| API `jev-latest` (zero-shot referencia) | proporcionado por el autor, detalle no disponible | no disponible | no disponible | no disponible | MAE 0,528, Pearson 0,729 (val n=778) |
| ZefanCai/Open-Jev-9B | base del experimento | 9B | no disponible | no disponible | no disponible sin fine-tuning para esta tarea |
| Modelos de lexico afectivo (por ejemplo NRC-VAD, Warriner et al.) | diccionarios/estadisticos o modelos pequenos | no aplica / no disponible | no aplica | licencias variables | no comparable directamente; no son modelos de lenguaje |

No se dispone de datos publicos de modelos equivalentes de un solo uso (prediccion de puntuaciones 1-7 por palabra) con los que comparar; la comparativa se limita a las referencias proporcionadas por el propio autor.

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-21, sin validacion externa de la comunidad; conviene tratarlo como resultado de investigacion preliminar.
- El modelo esta especializado en valoracion de ansiedad de palabras en ingles a partir de WorryWords; no es un asistente generalista y no se debe usar para generacion de texto libre ni para diagnostico clinico.
- No se documentan sesgos demograficos, culturales ni de dominio de las palabras; el vocabulario fuera de la distribucion de entrenamiento puede degradar el MAE.
- Riesgo de alucinacion: la salida es un escalar, por lo que el riesgo se manifesta como calibracion incorrecta fuera de la escala observada, especialmente en palabras ambiguas o poco frecuentes.
- La calibracion de temperatura (1,1542) se ajusto con el 40 % de la validacion; no hay garantia de transferencia a otros dominios o idiomas.
- La licencia Apache 2.0 aplica al adaptador; el modelo base ZefanCai/Open-Jev-9B y Qwen3.5-9B tienen sus propias condiciones que deben revisarse antes de uso comercial.
- La inferencia documentada depende del paquete `jev.model` y de la revision exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del modelo base; cambios de revision pueden alterar las predicciones.
- No se declaran cuantizaciones ni soporte multilingue; los usuarios que necesiten inferencia en otros idiomas o hardware limitado deberan hacer su propia validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-anxiety-lora
- Modelo base (Open-Jev-9B): https://huggingface.co/ZefanCai/Open-Jev-9B
- Modelo base original (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del base usada en entrenamiento: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Paquete `jev.model` / `jev_pipeline` (referenciado en la model card): no disponible (no se enlaza URL en la informacion proporcionada)
