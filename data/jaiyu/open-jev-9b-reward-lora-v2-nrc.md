# jaiyu/Open-Jev-9B-reward-lora-v2-NRC

## Resumen
Open-Jev-9B-reward-lora-v2-NRC es un adaptador LoRA publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B (derivado de Qwen/Qwen3.5-9B) para una tarea concreta de puntuacion numerica: asignar a una palabra una valoracion escalar de 1 a 7, en el marco de los datos WorryWords / motivation rating. No es un modelo de proposito general, sino un checkpoint de inferencia especifico ("inference checkpoint") que combina el adaptador LoRA con una cabeza escalar ("scalar head") y un parametro de temperatura de decision.

El modelo resuelve un problema acotado de evaluacion automatica de juicios humanos sobre palabras: prediccion de la media de anotadores en escala 1-7. En el conjunto de test reservado de 1.000 palabras, el checkpoint reporta MAE 0,390, RMSE 0,482, Pearson 0,897 y Spearman 0,890. El entrenamiento se realizo sobre particiones filtradas de NRC (4.313 ejemplos de entrenamiento, 479 de validacion y 1.000 de test), con el conjunto de test bloqueado durante entrenamiento y seleccion de modelo.

Es relevante para desarrolladores e investigadores que trabajen en modelado de actitudes/emociones a nivel de palabra o en pipelines de "reward modeling" ligero: el adaptador ocupa un repositorio de 0,0 GB (solo pesos LoRA y cabeza), su licencia es Apache 2.0 y la receta de hiperparametros esta documentada con el historial de validacion por epoca. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (publicado el 23 de diciembre de 2026), por lo que la evidencia de uso externo es nula.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only; modelo base ZefanCai/Open-Jev-9B, derivado de Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Parametros totales | No disponible (el repo aloja el adaptador, no los pesos completos del modelo base) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) mas head.pt (cabeza escalar), model.json y temperature.json |

## Arquitectura y entrenamiento
El checkpoint se compone de un adaptador LoRA de rango 8 y alpha 16 (dropout 0,0) aplicado sobre ZefanCai/Open-Jev-9B, junto con una cabeza escalar que produce la prediccion continua de la valoracion y un fichero de temperatura de decision. La tarea se formula como regresion ordinal/escalar sobre una escala 1-7 y la funcion de perdida incorpora un termino de tipo Brier con peso 0,1 (brier_weight = 0.1), lo que mide la calibracion de la distribucion de probabilidad sobre la escala.

El entrenamiento empleo las particiones filtradas de NRC (data/splits_nrc): 4.313 palabras de entrenamiento, 479 de validacion y 1.000 de test (en la validacion se reportan n = 287 filas evaluadas). Se ejecutaron 3 etapas de 270 pasos de optimizador cada una (810 pasos en total), con learning rate 1e-4 constante tanto para el adaptador como para la cabeza (head_lr = 1e-4), acumulacion de gradiente 16, batch efectivo 16, semilla 42 y max_length 4096. La seleccion final corresponde a la etapa 3 (epoca 3), elegida en validacion: MAE 0,401 / RMSE 0,482 / Pearson 0,897 / Spearman 0,896, frente a MAE 0,396 en la epoca 2 y 0,406 en la epoca 1. La temperatura se calibro sobre 200 filas (calibration.jsonl) con un valor ajustado de 0,8817, pero la evaluacion publicada se realiza con T = 1 (sin escalado de temperatura). El conjunto de test de 1.000 palabras no se toco durante el entrenamiento ni la seleccion.

## Capacidades
- Prediccion de valoraciones escalares de 1 a 7 a partir de una palabra, en la tarea de word-rating de WorryWords / motivation rating.
- Regresion continua con cabeza escalar entrenada especificamente para la salida numerica, no generacion de texto libre.
- Calibracion de la salida mediante termino Brier en la perdida y temperatura de decision ajustable (valor calibrado 0,8817, evaluado a T = 1).
- Protocolo de evaluacion reproducible mediante `jev_pipeline.metrics.compare_predictions`.
- Funcionamiento sobre el checkpoint base Qwen3.5-9B de 9.000 millones de parametros, cargado con la API `jev.model.DecisionModel.load(...)`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni soporte multilingue.

## Casos de uso
- Anotacion asistida de lexico emocional o de preocupacion: el modelo predice la media de anotadores en escala 1-7, lo que permite pre-etiquetar miles de palabras y reducir el coste de anotacion humana, reservando la revision manual para los casos de mayor error (MAE 0,39 en test).
- Investigacion en psicologia computacional y linguistica de corpus: sustituir o complementar protocolos de rating humano sobre listas de palabras con una medida reproducible y calibrada (Pearson 0,897 y Spearman 0,890 sobre 1.000 palabras).
- Construccion de features para modelos aguas abajo: generar una dimension numerica por palabra (valoracion 1-7) para pipelines de analisis de sentimiento a nivel de token o de lexico.
- Reward modeling ligero en pipelines de investigacion: el adaptador produce una puntuacion escalar continua que puede usarse como senal de recompensa o como termino de filtrado en conjuntos de datos, sin necesidad de desplegar un modelo de tamano completo adicional (el adaptador es un repo de 0,0 GB sobre un base de 9B).
- Evaluacion comparativa de conjuntos de datos: ejecutar la misma cabecera sobre distintas particiones (por ejemplo, variantes filtradas de NRC) para medir la estabilidad de las valoraciones entre conjuntos y detectar sesgos de anotacion.
- Control de calidad de anotadores: comparar las predicciones del modelo con el acuerdo inter-anotador para identificar palabras con alta varianza de juicio y priorizar su revision.

## Benchmarks y rendimiento
Resultados sobre el conjunto de test reservado de 1.000 palabras (prediccion frente a la media de anotadores humanos, escala 1-7, T = 1):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (1.000 palabras) | 1.000 | 0,390 | 0,482 | 0,897 | 0,890 |
| Validacion, etapa 1 (epoca 1) | 287 | 0,406 | 0,498 | 0,890 | 0,892 |
| Validacion, etapa 2 (epoca 2) | 287 | 0,396 | 0,477 | 0,898 | 0,898 |
| Validacion, etapa 3 (epoca 3, seleccionada) | 287 | 0,401 | 0,482 | 0,897 | 0,896 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos.

## Requisitos de hardware
- El repositorio contiene solo el adaptador LoRA (rango 8), la cabeza escalar y los ficheros de configuracion; el tamanio de repo reportado es 0,0 GB, por lo que el requisito real de memoria viene determinado por el modelo base de 9B.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; en funcion del modelo base de 9B, el rango habitual va desde decenas de GB en precision nativa (fp16/bf16) hasta varios GB con cuantizacion agresiva, aunque no se documentan cuantizaciones ni configuraciones concretas para este checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint no documenta configuraciones de cuantizacion.
- Opciones de despliegue: carga mediante la libreria `jev` (`jev.model.DecisionModel.load`) con model.json, head.pt, temperature.json y el directorio adapter/. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada (ni alternativas de la misma tarea de word-rating ni del mismo modelo base publicadas por el autor).

| Aspecto | Open-Jev-9B-reward-lora-v2-NRC | Alternativas comparables |
|---|---|---|
| Parametros | Adaptador LoRA rango 8 sobre base de 9B | No disponible |
| Contexto | 4.096 tokens | No disponible |
| Rendimiento | MAE 0,390 / Pearson 0,897 en test (n = 1.000) | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Publicado en Hugging Face (0 descargas, 0 likes) | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; el entrenamiento se realizo sobre particiones filtradas de NRC, por lo que el sesgo del corpus de origen se hereda.
- Riesgo de alucinacion: el modelo no esta disenado para generar texto libre, sino para emitir una puntuacion escalar; el error medido es MAE 0,390 y RMSE 0,482 en escala 1-7, lo que implica desviaciones de hasta aproximadamente medio punto en promedio.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto de entrenamiento es de 4.096 tokens y la tarea es de una sola palabra.
- Restricciones de licencia: la licencia del adaptador es Apache 2.0, pero el uso comercial esta condicionado por la licencia del modelo base (Qwen/Qwen3.5-9B a traves de ZefanCai/Open-Jev-9B), que no se detalla en la informacion disponible.
- La temperatura esta calibrada a 0,8817 pero la evaluacion publicada se realizo a T = 1; quien active el escalado de temperatura obtendra resultados distintos de los reportados.
- El checkpoint exige fijar la revision concreta del modelo base (c202236235762e1c871ad0ccb60c8ee5ba337b9a); versiones distintas del base pueden invalidar el adaptador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- No se documentan pruebas de cuantizacion, latencia ni despliegue en produccion.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/jaiyu/Open-Jev-9B-reward-lora-v2-NRC)
- [Modelo base ZefanCai/Open-Jev-9B](https://huggingface.co/ZefanCai/Open-Jev-9B)
- [Modelo de referencia Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados al modelo.
