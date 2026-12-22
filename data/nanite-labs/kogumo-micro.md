# Nanite-Labs/kogumo-micro

## Resumen

Kogumo micro es un modelo fundacional tabular de escala nano (3,67 millones de parametros) orientado exclusivamente a regresion, desarrollado por Nanite-Labs como una version reducida de KumoTabular de NVIDIA (arXiv:2611.23001). Su proposito es resolver predicciones sobre datos tabulares sin entrenamiento por dataset: un codificador de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, todo en un unico forward pass.

El modelo se ha preentrenado exclusivamente con tablas sinteticas generadas por un prior de modelo causal estructural reducido (2 a 32 columnas), con aumentos de realismo y valores faltantes en la segunda etapa. Su relevancia radica en que ofrece un pipeline de regresion con incertidumbre calibrada (prediccion por cuantiles) en un tamano que cabe en GPU de consumo y con tiempos de ajuste e inferencia muy bajos (45,6 s de ajuste y 32,2 s de inferencia acumulados sobre 222 splits de TabArena). La licencia Apache-2.0 cubre codigo y pesos, y los pesos se han entrenado de forma independiente desde cero, sin redistribuir los pesos originales de KumoTabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto (ICL) con codificador de tabla: celda d64, 3 etapas de encoder intercaladas (inducing 64, F16, K4 readout) -> transformer ICL de 256 de ancho x 6 capas x 8 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); atencion de columna inducida y de fila intercaladas; escalado de atencion dependiente de longitud (LogScale); cabeza de cuantiles de dos capas |
| Parametros totales | 3,67M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto limitado a 4096 filas en el protocolo de evaluacion; el prior de preentrenamiento cubre hasta 4096 filas y 32 columnas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2) y `stage1.pt` (checkpoint de etapa 1), cargados con `kogumo.NanoKumoTabular.from_pretrained` |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla y un transformer de aprendizaje en contexto. El codificador procesa cada fila con embeddings de celda basados en Fourier agrupado (grupos de 3 columnas) y tres etapas intercaladas de atencion de columna inducida y atencion de fila, con dimension de celda d64 y escalado de atencion dependiente de la longitud (LogScale). La salida alimenta un transformer ICL de 256 de ancho, 6 capas y 8 cabezas, rematado por una cabeza de cuantiles de dos capas que emite 99 cuantiles. La prediccion puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por paso y una tasa de aprendizaje de 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10.000 pasos, tasa de aprendizaje 4e-5 y aumentos de realismo activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles, aplicada sobre objetivos estandarizados por el contexto, y se emplean los optimizadores Muon y AdamW. El backbone deriva del codigo de structured-data-models de NVIDIA (Apache-2.0), conservando los avisos de atribucion.

## Capacidades

- Regresion tabular en contexto (ICL): predice el objetivo de filas sin etiquetar a partir de filas de contexto etiquetadas en un unico forward pass, sin entrenamiento por dataset.
- Regresion cuantilica: emite 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) en las unidades originales del objetivo, lo que permite construir intervalos de prediccion y estimar incertidumbre.
- Prediccion puntual derivada: media o mediana sobre los cuantiles emitidos.
- Manejo de valores faltantes y aumentos de realismo aprendidos en la etapa 2 del preentrenamiento.
- Soporte de multiples estimadores por inferencia (`num_estimators`, con 4 en el protocolo de evaluacion), lo que permite promediar predicciones.
- No dispone de cabeza de clasificacion; el modelo es exclusivamente de regresion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Prediccion de demanda o ventas con intervalos de confianza: el modelo emite 99 cuantiles por fila, de modo que un equipo de planificacion puede usar el cuantil 0,9 como escenario pesimista y el 0,1 como optimista sin entrenar un modelo por serie ni por producto.
- Estimacion de precios o valoraciones inmobiliarias: con un conjunto de contexto etiquetado (por ejemplo, transacciones recientes) y filas de consulta con caracteristicas del inmueble, el modelo devuelve una distribucion completa del precio, util para fijar rangos de oferta.
- Puntuacion de riesgo en procesos de admision o credito: la regresion cuantilica permite obtener no solo una puntuacion esperada sino umbrales conservadores (cuantil 0,95) para marcar casos que requieren revision manual.
- Rellenado de series y control de calidad de datos tabulares: al predecir el valor esperado de una columna a partir del resto, las desviaciones grandes respecto al intervalo de cuantiles sirven para detectar registros anomalos o errores de captura.
- Prototipado rapido en cuadernos de analisis: con 3,67M de parametros y tiempos de ajuste e inferencia de decenas de segundos sobre 222 splits, el modelo permite explorar tareas de regresion en un portatil con GPU de consumo antes de invertir en un modelo mayor.
- Evaluacion de sensibilidad y analisis contrafactual: modificando columnas de las filas de consulta y observando el desplazamiento de los cuantiles se pueden estimar efectos marginales aproximados sin reentrenar.
- Integracion en pipelines de AutoML como estimador base: su naturaleza ICL y su API (`x_context`, `y_context`, `x_query`, `num_estimators`) permiten incorporarlo como un estimador mas junto a Random Forest u otros modelos y comparar su geo-RMSE.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de regresion de TabArena (13 datasets, 222 splits, metrica RMSE). La referencia RF es AutoGluon RandomForest con valores por defecto y los mismos splits.

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro (este checkpoint) | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (zepto recomienda 8192), maximo 100 columnas por estimador y 4 estimadores (zepto recomienda 8). El checkpoint `micro` obtiene un geo-RMSE de 0,942 frente a RF y gana en 10 de los 13 datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,67M de parametros en precision completa (float32) los pesos ocupan aproximadamente 15 MB, por lo que el consumo dominante sera el de las activaciones asociadas al contexto (hasta 4096 filas) y no los pesos.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que los tiempos son mediciones reales en una unica GPU de portatil.
- GPU de consumo: por tamano de pesos, el modelo cabe holgadamente en cualquier GPU de consumo moderna e incluso en CPU (el codigo de ejemplo selecciona `cuda` si esta disponible y `cpu` en caso contrario).
- Opciones de despliegue: libreria `kogumo` (instalable con `pip install kogumo`), con carga mediante `NanoKumoTabular.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,6 s de ajuste y 32,2 s de inferencia acumulados sobre 222 splits en el tier micro, medidos en una GPU de portatil; no se publica latencia por peticion ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / filas | Geo-RMSE vs RF (TabArena) | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo micro (este) | 3,67M | 4096 filas | 0,942 | 10/13 | Apache-2.0 | Hugging Face (`Nanite-Labs/kogumo-micro`) |
| Kogumo nano | 2,22M | 4096 filas | 0,943 | 10/13 | Apache-2.0 (misma familia) | misma libreria `kogumo` |
| Kogumo pico | 0,72M | 4096 filas | 0,974 | 8/13 | Apache-2.0 (misma familia) | misma libreria `kogumo` |
| Kumo-Small (NVIDIA KumoTabular, upstream) | 28,5M | no disponible | 0,859 | 12/13 | OpenMDW-1.1 (pesos upstream) | referencia citada en la model card |
| AutoGluon RandomForest (referencia) | no aplica | no aplica | 1,000 (linea base) | no aplica | Apache-2.0 | AutoGluon |

## Limitaciones y advertencias

- Solo regresion: emite 99 cuantiles y no dispone de cabeza de clasificacion.
- Preentrenado sobre tablas sinteticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los desplazamientos de distribucion agrupados o temporales quedan fuera del alcance del modelo, en linea con las limitaciones declaradas de KumoTabular.
- Un unico seed de preentrenamiento por tier, por lo que la variabilidad entre ejecuciones no esta caracterizada.
- Los tiempos publicados son mediciones de reloj de pared en una unica GPU de portatil, no resultados de un benchmark de hardware controlado.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgo; al tratarse de un modelo entrenado con datos sinteticos, el rendimiento sobre datos reales con dependencias complejas puede degradarse respecto a la evaluacion en TabArena.
- Licencia Apache-2.0 para codigo y pesos, sin restricciones declaradas de uso comercial; el backbone deriva de structured-data-models de NVIDIA (Apache-2.0) y no se redistribuyen los pesos originales de KumoTabular (OpenMDW-1.1).
- El payload de configuracion del checkpoint puede referirse al tier como `nano-a`, alias de `micro`.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que indica un modelo muy reciente y sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-micro
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
- Backbone de NVIDIA structured-data-models: no disponible (referenciado en la model card sin URL explicita)
