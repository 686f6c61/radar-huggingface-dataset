# Nanite-Labs/kogumo-zepto

## Resumen

Kogumo zepto es un modelo fundacional tabular de escala nano (0,18 millones de parametros) especializado en regresion, desarrollado por Nanite-Labs como una version reducida de NVIDIA KumoTabular (arXiv:2611.23001). El modelo combina un codificador de tablas que comprime cada fila en un embedding con un transformer de aprendizaje en contexto (ICL) que predice 99 cuantiles (`q001`..`q099`, niveles 0,01..0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, todo en un unico pase hacia adelante y sin entrenamiento por dataset.

Su relevancia radica en que lleva la inferencia tabular en contexto a un regimen de parametros extremadamente bajo (0,18M, frente a los 28,5M del modelo de referencia Kumo-Small) manteniendo un rendimiento competitivo frente a Random Forest por defecto de AutoGluon (geo-RMSE de 1,025x en configuracion estandar y 1,000x con la configuracion recomendada). Esta entrenado exclusivamente con tablas sinteticas generadas a partir de un prior estructural-causal reducido, lo que evita depender de datos tabulares reales durante el pretraining.

La ficha se basa en la informacion disponible en la model card; no se han publicado resultados de benchmarks externos ni datos adicionales de la busqueda web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tablas con atencion de columna/fila inducida intercalada + transformer ICL (64 de ancho x 3 capas x 4 cabezas); embeddings de celda Fourier agrupados (grupos de 3 columnas); escalado de atencion consciente de longitud (LogScale); cabeza de cuantiles de dos capas |
| Parametros totales | 0,18M (tier zepto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto de hasta 4096 filas en protocolo de benchmark; limite recomendado de 8192 filas en inferencia |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2) y `stage1.pt` (checkpoint de etapa 1); libreria `kogumo` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en dos bloques. Primero, un codificador de tablas con celda de dimension 32 y 2 etapas de encoder intercaladas (inducing 16, F6, K2 readout) que comprime cada fila en un embedding mediante embeddings de celda Fourier agrupados en grupos de 3 columnas, con atencion de columna y de fila inducida intercalada y escalado de atencion consciente de longitud (LogScale). Despues, un transformer ICL de 64 de ancho, 3 capas y 4 cabezas, con una cabeza de cuantiles de dos capas que emite 99 cuantiles. La prediccion puntual se obtiene como media o mediana sobre los cuantiles.

El pretraining se realizo en dos etapas sobre extracciones frescas del prior sintetico: la etapa 1 con 512 filas, 40.000 pasos x 64 tablas y learning rate 3e-4 con decaimiento coseno; la etapa 2 con 256-4096 filas, 10.000 pasos, learning rate 4e-5 y aumentaciones de realismo y missingness activadas. La funcion de perdida es pinball promediada sobre los 99 cuantiles sobre objetivos estandarizados por contexto, con optimizadores Muon y AdamW. Adicionalmente, el checkpoint zepto se entreno mediante destilacion de conocimiento desde un profesor nano congelado (perdida = pinball-99 + 1,0 x MSE entre cuantiles del estudiante y del profesor), con el mismo calendario de entrenamiento. Segun la model card, la extrapolacion por reduccion simple daba aproximadamente 1,07xRF geo, mientras que el resultado destilado es 1,025xRF en configuracion estandar.

## Capacidades

- Regresion tabular en contexto: predice 99 cuantiles del objetivo en un unico pase hacia adelante, sin reentrenamiento por dataset.
- Aprendizaje en contexto (ICL): utiliza filas etiquetadas como contexto para predecir filas sin etiquetar.
- Prediccion puntual derivada: media o mediana sobre los cuantiles predichos.
- Manejo de valores faltantes y aumentaciones de realismo (aplicadas en etapa 2 del pretraining).
- Soporte de hasta 100 columnas por estimador en la receta de inferencia.
- Configuracion de inferencia con multiples estimadores (`num_estimators`, recomendado 8) y tope de contexto de 8192 filas.
- No dispone de cabeza de clasificacion (solo regresion).
- No es un modelo linguistico: no soporta generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda con intervalos de confianza: el modelo emite 99 cuantiles por fila, lo que permite construir intervalos de prediccion calibrados (por ejemplo, percentiles 5 y 95) para planificacion de inventario sin entrenar un modelo por serie.
- Estimacion de precios o valoraciones en tablas estructuradas: usando filas historicas etiquetadas como contexto, se obtienen predicciones puntuales (media/mediana de cuantiles) para nuevas filas con hasta 100 columnas.
- Evaluacion de riesgo con cuantiles: en escenarios de scoring (credito, seguros) los cuantiles permiten modelar la cola de la distribucion del objetivo, no solo la media.
- Prototipado rapido en ciencia de datos: al no requerir entrenamiento por dataset, sirve para obtener una linea base inmediata en tablas pequenas (hasta 4096 filas de contexto en el protocolo de benchmark) antes de ajustar modelos especificos.
- Rellenado y analisis de datos faltantes: el modelo esta entrenado con aumentaciones de missingness, por lo que puede predecir el objetivo en filas con valores ausentes en las caracteristicas.
- Despliegue en entornos con recursos muy limitados: con 0,18M de parametros y tiempos de ajuste/inferencia de 26,1s / 11,2s acumulados sobre 222 splits en una GPU de portatil, es adecuado para experimentacion en equipos modestos o CPU.
- Comparacion de modelos tabulares en pipelines de investigacion: como referencia ligera para medir la brecha frente a Random Forest o frente a modelos fundacionales tabulares de mayor tamano como Kumo-Small.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de regresion de TabArena (13 datasets, 222 splits, metrica RMSE):

| Tier | Parametros | geo-RMSE vs RF-default | Victorias vs RF | Tiempo total fit / infer (222 splits) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6s / 32,2s |
| nano | 2,22M | 0,943 | 10/13 | 45,0s / 30,5s |
| pico | 0,72M | 0,974 | 8/13 | 32,4s / 17,7s |
| femto | 0,40M | 1,017 | 7/13 | 26,5s / 11,9s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1s / 11,2s |
| Kumo-Small upstream (referencia) | 28,5M | 0,859 | 12/13 | 272,8s / 209,1s |

Para el checkpoint zepto, la model card indica geo vs RF = 1,025 en configuracion estandar y 1,000 con la configuracion de inferencia recomendada (num_estimators=8, tope de contexto 8192 filas), con 6/13 victorias en estandar y 8/13 en recomendada. El protocolo de benchmark usa contexto limitado a 4096 filas, hasta 100 columnas por estimador y 4 estimadores; RF corresponde a los valores por defecto de AutoGluon RandomForest sobre los mismos splits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,18M de parametros el peso del modelo es minimo y la memoria dominante sera la del contexto tabular (hasta 8192 filas x 100 columnas).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona que los tiempos se midieron en una GPU de portatil.
- Cabe en GPU de consumo: si, dado el tamano del modelo (0,18M de parametros); tambien puede ejecutarse en CPU segun el ejemplo de uso (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Opciones de despliegue: libreria `kogumo` (instalable con `pip install kogumo`), con carga via `NanoKumoTabular.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el benchmark, 26,1s de ajuste y 11,2s de inferencia acumulados sobre 222 splits (GPU de portatil, reloj de pared). No se publican latencias por fila ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | geo-RMSE vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo zepto (este modelo) | 0,18M | hasta 8192 filas (recomendado) | 1,025 (1,000 recomendado) | Apache-2.0 | Hugging Face (repo Nanite-Labs/kogumo-zepto) |
| Kogumo femto | 0,40M | no disponible | 1,017 | Apache-2.0 | mismo proyecto kogumo |
| Kogumo micro | 3,67M | no disponible | 0,942 | Apache-2.0 | mismo proyecto kogumo |
| Kumo-Small (upstream, NVIDIA) | 28,5M | no disponible | 0,859 | OpenMDW-1.1 | pesos upstream no redistribuidos por Nanite-Labs |

Los datos de contexto de los tiers femto, micro y Kumo-Small no se detallan en la informacion disponible. La comparativa de rendimiento procede de la misma tabla de benchmark de la model card, por lo que las condiciones son homogeneas para todos los tiers.

## Limitaciones y advertencias

- Solo regresion (99 cuantiles); no dispone de cabeza de clasificacion.
- Pretraining realizado sobre tablas sinteticas iid de hasta 4096 filas y hasta 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribucion agrupados o temporales quedan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular upstream.
- Un solo seed de pretraining por tier, lo que limita la estimacion de varianza entre ejecuciones.
- Los tiempos publicados son relojes de pared de una sola GPU de portatil, no mediciones controladas de produccion.
- El modelo no es linguistico: no aplica riesgo de alucinacion textual, pero si la posibilidad de predicciones poco fiables fuera del dominio del prior sintetico.
- No se han publicado datos sobre sesgos, rendimiento por subgrupos ni calibracion de cuantiles en datos reales.
- Licencia Apache-2.0 para codigo y pesos, lo que permite uso comercial; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen y el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; el tamano del repo es 0.0 GB segun la API, lo que sugiere que los pesos podrian no estar disponibles o no haberse medido correctamente, un caveat importante antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-zepto
- Repositorio del proyecto kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia KumoTabular: arXiv:2611.23001
- Backbone de NVIDIA structured-data-models: no se proporciona URL en la informacion disponible
