# jaiyu/Open-Jev-9B-reward-lora

## Resumen

Open-Jev-9B-reward-lora es un adaptador LoRA (PEFT) publicado por el usuario `jaiyu` sobre el checkpoint base `ZefanCai/Open-Jev-9B`, derivado a su vez de `Qwen/Qwen3.5-9B`. No es un modelo generativo de proposito general, sino un cabezal de recompensa escalar especializado en una tarea concreta de valoracion: asignar una puntuacion de 1 a 7 a palabras individuales dentro del conjunto de datos WorryWords / motivation rating. El adaptador se distribuye junto con un cabezal escalar y una temperatura de calibracion (1.0040) para producir la prediccion final.

El interes practico esta en que el autor documenta el rendimiento sobre un conjunto de test bloqueado de 1.000 palabras que no se toco durante el entrenamiento ni la seleccion de modelo: MAE de 0.370, RMSE de 0.471, Pearson de 0.893 y Spearman de 0.888 frente a la media de anotadores humanos. Esos numeros suponen una mejora amplia sobre la referencia cero-shot de la API alojada previa (MAE 0.772, Pearson 0.687 con n=308).

La relevancia del artefacto es limitada pero muy especifica: sirve como cabezal de evaluacion o de recompensa reproducible para tareas de valoracion lexica en el rango 1-7, con licencia Apache 2.0 y trazabilidad completa de hiperparametros. El repositorio aparece practicamente vacio (0.0 GB, 0 descargas, 0 likes en la fecha de consulta), por lo que hay que verificar la disponibilidad real de los ficheros antes de integrarlo en un pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer base; cabezal escalar de recompensa adicional |
| Parametros totales | no disponible (el adaptador usa rango 8; el base es un modelo de 9B segun su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft); ademas `model.json`, `head.pt` y `temperature.json` segun la model card |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ZefanCai/Open-Jev-9B`, fijado a la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de `Qwen/Qwen3.5-9B`. Se trata de un LoRA de rango 8 con una longitud maxima de 4096 tokens, al que se anade un cabezal escalar y una temperatura de calibracion. El entrenamiento se hizo en dos etapas consecutivas de 600 pasos de optimizador cada una (1.200 en total), lo que la model card describe como "stage 2 (continues stage 1)".

Los hiperparametros registrados son: learning rate 5e-05 para el adaptador, 0.0001 para el cabezal, `brier_weight` de 0.1, acumulacion de gradientes de 4, semilla 42 y 600 pasos por etapa. La temperatura se ajusto sobre `calibration.jsonl`, que corresponde al 40% del conjunto de validacion estratificado, y resulto ser 1.0040467246199403. La seleccion de checkpoint se hizo por MAE de validacion: la etapa 2 (MAE 0.3668, n=456) supero a la etapa 1 (MAE 0.3741). Los datos de entrenamiento son las particiones bloqueadas de WorryWords / motivation rating, con 1.000 palabras de test nunca vistas durante el entrenamiento ni la seleccion. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Valoracion escalar de palabras en una escala 1-7, comparandose contra la media de anotadores humanos.
- Regresion calibrada: el modelo devuelve una prediccion numerica ajustada por temperatura, no texto libre.
- Evaluacion por metricas de correlacion (Pearson/Spearman) y de error absoluto (MAE/RMSE), con formula equivalente a `jev_pipeline.metrics.compare_predictions`.
- Uso como funcion de recompensa o cabezal de scoring en pipelines propios (`jev.model.DecisionModel`).
- No tiene soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues no documentadas; la tarea esta definida sobre palabras del dataset WorryWords.

## Casos de uso

- Evaluacion de anotaciones humanas: comparar la media de anotadores de un lote de palabras nuevas con la prediccion del cabezal para detectar items anomalos (desviaciones altas en MAE/RMSE a nivel de ejemplo).
- Filtrado de lexico en investigacion psicometrica: puntuar listas de palabras segun su carga de preocupacion/motivacion en escala 1-7 y ordenarlas para seleccionar estimulos en experimentos.
- Funcion de recompensa en un pipeline RL o de seleccion: usar la salida escalar calibrada como señal auxiliar para puntuar candidatos generados en una tarea de valoracion.
- Control de calidad de datasets: ejecutar el cabezal sobre conjuntos etiquetados y medir Pearson/Spearman para decidir si un lote cumple un umbral de correlacion minimo antes de publicarlo.
- Baseline reproducible en articulos: el autor publica particiones bloqueadas e hiperparametros exactos, lo que permite reproducir el MAE 0.370 y el Pearson 0.893 como referencia frente a nuevos metodos.
- Scoring por lotes en servidor GPU: con max_length 4096 y un adaptador rango 8, el coste es el de una pasada de inferencia del modelo base sobre textos cortos, adecuado para procesar miles de palabras en pocos minutos en una GPU de 24 GB o superior si el base se carga en precision reducida.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado de 1.000 palabras (prediccion frente a media de anotadores humanos, escala 1-7):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test bloqueado | 1000 | 0.370 | 0.471 | 0.893 | 0.888 |
| Validacion, etapa 2 (seleccionada, temp 1.0040) | 456 | 0.367 | 0.470 | 0.896 | 0.893 |
| Validacion, etapa 1 (temp 1.0102) | 456 | 0.374 | 0.476 | 0.893 | 0.890 |
| Validacion, referencia cero-shot API previa | 308 | 0.772 | 0.983 | 0.687 | 0.674 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros estandar).

## Requisitos de hardware

- El adaptador LoRA en si ocupa pocos megabytes (rango 8); el repo figura con 0.0 GB, por lo que el peso real del modelo reside en el base de 9B.
- VRAM estimada: depende del modelo base `Open-Jev-9B` / `Qwen3.5-9B`. En BF16 se situa en torno a 18-20 GB; en cuantizacion de 8 bits, aproximadamente 10-12 GB; en 4 bits, en torno a 6-8 GB. Son estimaciones tecnicas basadas en el tamano nominal de 9B, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 con margen; RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 con batch pequeno o cuantizacion; GPUs de 8-12 GB solo con cuantizacion agresiva del base.
- Opciones de despliegue: inferencia via `peft` + Transformers con el script de la model card (`DecisionModel.load`); la exportacion a GGUF, vLLM o TGI no esta documentada para este adaptador.
- Latencia y throughput: no disponibles. Con entradas cortas (palabras o listas de palabras) el cuello de botella sera la carga del base, no la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Open-Jev-9B-reward-lora | LoRA rango 8 + cabezal escalar sobre 9B | no disponible (base 9B) | 4096 | Valoracion 1-7 de palabras | Apache 2.0 | HF, 0 descargas, repo 0.0 GB |
| ZefanCai/Open-Jev-9B | Transformer base (derivado de Qwen3.5-9B) | 9B | no disponible | Base para tareas Jev | no disponible | HF |
| Qwen/Qwen3.5-9B (revision c2022362...) | Transformer | 9B | no disponible | Generacion de proposito general | no disponible | HF |
| API alojada jev-latest (referencia cero-shot) | no disponible | no disponible | no disponible | Valoracion 1-7 | no disponible | API hospedada |

No se dispone de otros cabezales de recompensa directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo solo esta entrenado para la tarea de valoracion 1-7 sobre WorryWords / motivation rating; no debe usarse como generador de texto ni como evaluador generico de calidad.
- Riesgo de alucinacion no aplicable en sentido clasico (salida escalar), pero si de extrapolacion erronea fuera de la distribucion de palabras del dataset.
- El repositorio aparece con 0.0 GB y 0 descargas en la fecha de consulta; hay que comprobar que los ficheros `model.json`, `head.pt`, `temperature.json` y `adapter/` estan realmente publicados antes de integrarlo.
- Es critico fijar la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del base y el rango 8; usar otra revision puede invalidar las metricas publicadas.
- La temperatura de calibracion (1.0040) se ajusto sobre el 40% de la validacion; cambios de distribucion en los datos de produccion pueden degradar la calibracion.
- Idiomas y sesgos no documentados; no hay informacion sobre el perfil demografico de los anotadores humanos que generao las etiquetas de referencia.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base (`ZefanCai/Open-Jev-9B` y, en ultima instancia, `Qwen/Qwen3.5-9B`) debe revisarse por separado.
- La model card utiliza etiquetas think en la documentacion de inferencia; no hay evidencia de un modo de razonamiento extendido en la tarea de valoracion.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-reward-lora
- Modelo base: https://huggingface.co/ZefanCai/Open-Jev-9B
- Qwen3.5-9B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
