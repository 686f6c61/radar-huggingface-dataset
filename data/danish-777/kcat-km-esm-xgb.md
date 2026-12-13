# Danish-777/kcat-km-esm-xgb

## Resumen

kcat-Km model v6 es un sistema de prediccion de parametros cineticos enzimaticos publicado por el usuario Danish-777 en Hugging Face. No es un modelo de lenguaje generativo, sino un ensemble de aprendizaje automatico que estima log10(kcat) y log10(Km) a partir de la secuencia de una enzima y la representacion SMILES de un sustrato. Combina tres componentes: XGBoost sobre caracteristicas enzimaticas artesanales, XGBoost sobre embeddings del modelo proteico ESM-2 y una red neuronal pequena sobre embeddings ESM-2, fusionados mediante promedio de rangos con una proteccion temporal.

El modelo esta orientado a la comunidad de biologia computacional y a competiciones tipo leaderboard sobre prediccion de parametros cineticos. Su relevancia actual radica en el uso de embeddings proteicos preentrenados (ESM-2 en variantes de 35M y 150M parametros) combinados con modelos de gradient boosting, un patron habitual en tareas tabulares biologicas donde los transformers de gran tamano no aportan ventajas claras. El repositorio ocupa 0,8 GB y esta disenado para ejecutarse exclusivamente en CPU.

La licencia es MIT, lo que permite uso comercial sin restricciones practicas. El autor no ha publicado descargas ni interacciones, y no se han difundido resultados de benchmarks publicos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: XGBoost (caracteristicas artesanales), XGBoost sobre embeddings ESM-2 35M, XGBoost sobre embeddings ESM-2 150M (primeros 256 residuos), MLP sobre embedding ESM-2 35M, fusion por promedio de rangos |
| Parametros totales | no disponible (depende del numero de arboles y del tamano del MLP; no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: secuencia proteica y SMILES; ESM-2 procesa los primeros 256 residuos en la variante de 150M) |
| Tipos de cuantizacion | no disponible (no es un modelo de pesos densos pensado para cuantizacion; los artefactos son safetensors de XGBoost y del MLP) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,8 GB); inferencia mediante `predict.py` |

## Arquitectura y entrenamiento

El sistema sigue el diseno de la version v4 del mismo autor. La prediccion se construye a partir de cuatro predictores base: un XGBoost entrenado sobre caracteristicas enzimaticas artesanales (denominadas "D" en la model card), un XGBoost sobre embeddings de ESM-2 35M, un XGBoost sobre embeddings de ESM-2 150M limitados a los primeros 256 residuos de la secuencia, y una red neuronal pequena (MLP) sobre el embedding de ESM-2 35M. Las predicciones de estos componentes se combinan promediando sus rangos, con un mecanismo de proteccion temporal ("time guard") para evitar fugas de informacion.

El entrenamiento utiliza el `train.parquet` de la tarea original mas CatPred-DB (Boorla y Maranas, Nature Communications 2025), una coleccion publica de valores de kcat y Km procedente de BRENDA y SABIO-RK. El autor aplico un filtrado de fugas: se eliminaron filas de CatPred cuya enzima presentaba al menos un 90% de identidad con una enzima de validacion, y se descartaron pares ya presentes en `train.parquet`. La validacion se realizo mediante validacion cruzada de 5 pliegues agrupada por familias enzimaticas (clusters de MMseqs2 al 40% de identidad), excluyendo de cada pliegue las filas externas relacionadas con las familias retenidas con al menos un 40% de identidad.

## Capacidades

- Prediccion de log10(kcat) y log10(Km) a partir de una secuencia de aminoacidos y un SMILES de sustrato.
- Inferencia exclusivamente en CPU, sin necesidad de GPU.
- Ejecucion por lotes mediante un script de linea de comandos (`predict.py`) con entrada en Parquet y salida en CSV.
- Manejo de enzimas de longitud arbitraria (la variante ESM-2 150M solo considera los primeros 256 residuos; la de 35M procesa la secuencia completa segun el pipeline de ESM-2).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No procesa lenguaje natural; no tiene capacidades multilingues en el sentido habitual.

## Casos de uso

- Filtrado de candidatos en diseno de enzimas: dado un conjunto de variantes de una enzima y un sustrato de interes, estimar kcat y Km para priorizar experimentalmente las variantes con mayor actividad catalitica o menor Km.
- Ingenieria de rutas metabolicas: predecir parametros cineticos de enzimas heterologas antes de integrarlas en un modelo cinetico de la ruta, reduciendo el numero de ensayos enzimaticos necesarios.
- Anotacion de bases de datos: completar valores de kcat y Km ausentes en colecciones como BRENDA o SABIO-RK a partir de secuencia y sustrato, marcando las predicciones como estimaciones.
- Analisis de especificidad de sustrato: comparar predicciones para una misma enzima frente a distintos SMILES y detectar sustratos plausibles para experimentacion.
- Docencia e investigacion en bioinformatica: usar el pipeline como referencia reproducible de combinacion de embeddings proteicos con gradient boosting en tareas de regresion biologica.
- Preprocesado en cribados virtuales de biocatalisis: descartar combinaciones enzima-sustrato con kcat predicho muy bajo antes de simulaciones de docking o dinamica molecular.
- Evaluacion comparativa en leaderboards: servir como linea base reproducible para competiciones de prediccion de parametros cineticos, dado que el codigo de inferencia es publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de validacion (validacion cruzada de 5 pliegues agrupada por familias enzimaticas con MMseqs2 al 40% de identidad) pero no incluye valores numericos de error (RMSE, MAE, R2) ni comparaciones con otros metodos.

## Requisitos de hardware

- Inferencia exclusivamente en CPU, segun la model card.
- VRAM: no aplica; no requiere GPU.
- RAM estimada: suficiente para cargar el repositorio de 0,8 GB mas los embeddings de ESM-2 150M durante la inferencia; se recomienda al menos 8-16 GB de RAM para lotes de tamano moderado.
- GPU recomendadas: ninguna; el autor no contempla aceleracion por GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ejecucion directa con `python predict.py --input INPUT.parquet --output predictions.csv`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcat-Km model v6 (este) | Ensemble XGBoost + MLP sobre ESM-2 | no disponible | no aplica | MIT | Hugging Face, repo de 0,8 GB |
| CatPred | Modelo de prediccion de kcat/Km (referencia citada) | no disponible en la informacion | no aplica | no disponible en la informacion | Publico (Nature Communications 2025) |
| ESM-2 35M / 150M | Modelos proteicos preentrenados usados como extractores de features | 35M / 150M | no aplica | no disponible en la informacion | Hugging Face / Meta |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa con CatPred ni con otros predictores de kcat/Km. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite prompts en lenguaje natural.
- La model card no reporta metricas de error, por lo que no es posible evaluar su precision real frente a alternativas.
- La variante ESM-2 150M solo considera los primeros 256 residuos de la secuencia, lo que puede degradar predicciones en enzimas largas con dominios cataliticos situados mas alla de esa posicion.
- El entrenamiento depende de CatPred-DB y del `train.parquet` de la tarea; la cobertura de familias enzimaticas y sustratos fuera de esas fuentes puede ser limitada.
- Riesgo de extrapolacion: sustratos o enzimas con baja similitud respecto a los datos de entrenamiento pueden producir predicciones poco fiables.
- No se documentan sesgos especificos, pero al derivar de BRENDA y SABIO-RK hereda el sesgo de cobertura de estas bases de datos hacia enzimas y organismos bien estudiados.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las predicciones para decisiones experimentales.
- El repositorio no registra descargas ni interacciones, por lo que no existe validacion independiente por parte de la comunidad.
- No se especifican los idiomas soportados porque el modelo no procesa texto; la fila correspondiente figura como no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Danish-777/kcat-km-esm-xgb
- CatPred-DB (Boorla y Maranas, Nature Communications 2025): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- BRENDA: fuente de datos citada; no se proporciona URL directa en la informacion disponible.
- SABIO-RK: fuente de datos citada; no se proporciona URL directa en la informacion disponible.
- MMseqs2: herramienta citada para el agrupamiento por identidad; no se proporciona URL directa en la informacion disponible.
