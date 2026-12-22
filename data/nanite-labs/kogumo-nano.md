# Nanite-Labs/kogumo-nano

## Resumen

Kogumo nano es un modelo fundacional tabular a escala nano (2,22 M de parámetros) desarrollado por Nanite-Labs para tareas de regresión sobre datos tabulares. Deriva de KumoTabular de NVIDIA (arXiv:2611.23001) y aplica un esquema de aprendizaje en contexto (ICL): un codificador de tabla comprime cada fila en un embedding y un transformer ICL predice 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada y sin entrenamiento por conjunto de datos.

El modelo se ha preentrenado exclusivamente con tablas sintéticas generadas a partir de un prior estructural-causal reducido (2-32 columnas, con aumentos de realismo y valores faltantes en la segunda etapa). Su relevancia radica en que ofrece predicción cuantílica tabular sin ajuste por dataset con un coste computacional muy bajo: en el subconjunto de regresión de TabArena (13 datasets, 222 splits, RMSE) obtiene un geo-RMSE de 0,943 frente a RandomForest por defecto y gana en 10 de 13 datasets, con 45,0 s de ajuste y 30,5 s de inferencia totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tabla con 3 etapas intercaladas (inducing 64, F16, K3 readout), embeddings de celda grouped-Fourier (grupos de 3 columnas), atención de columna inducida y de fila intercaladas, escalado de atención LogScale y transformer ICL de 192 de ancho x 6 capas x 6 cabezas con cabeza cuantílica de dos capas |
| Parametros totales | 2,22 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto limitado a 4096 filas en el protocolo de evaluación; tablas de preentrenamiento de hasta 4096 filas y 32 columnas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (`model.pt` checkpoint de etapa 2 y `stage1.pt` de etapa 1) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla y un transformer de aprendizaje en contexto. El codificador procesa cada fila mediante embeddings de celda grouped-Fourier (en grupos de 3 columnas) y tres etapas intercaladas de atención de columna inducida y atención de fila, con escalado de atención dependiente de longitud (LogScale). La salida alimenta un transformer ICL de 192 dimensiones, 6 capas y 6 cabezas, rematado por una cabeza cuantílica de dos capas que emite 99 cuantiles. La predicción puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético. La etapa 1 usa 512 filas, 40 000 pasos con 64 tablas por paso y lr 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10 000 pasos, lr 4e-5 y aumentos de realismo activados. La función de pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por el contexto, y se emplean los optimizadores Muon y AdamW. El backbone deriva del código de NVIDIA structured-data-models (Apache-2.0), con avisos retenidos, y los pesos se entrenaron desde cero sin redistribuir los pesos originales de KumoTabular (OpenMDW-1.1).

## Capacidades

- Regresión tabular con predicción cuantílica: emite 99 cuantiles (`q001`..`q099`) por fila consultada, lo que permite intervalos de predicción y estimación de incertidumbre.
- Aprendizaje en contexto (ICL): predice filas sin etiquetar a partir de filas de contexto etiquetadas en una sola pasada, sin entrenamiento por conjunto de datos.
- Predicción puntual derivada de los cuantiles (media o mediana).
- Soporte de valores faltantes y aumentos de realismo aprendidos en la etapa 2.
- Manejo de tablas de hasta 32 columnas en preentrenamiento y receta de inferencia con límite de 100 columnas por estimador.
- No dispone de cabeza de clasificación; no es un modelo lingüístico ni multimodal.

## Casos de uso

- Predicción de demanda y series de negocio: usar filas históricas etiquetadas como contexto y consultar filas futuras para obtener cuantiles de demanda, aprovechando los intervalos de predicción para planificación de inventario.
- Estimación de precios o valoraciones: introducir características de inmuebles o productos como contexto etiquetado y obtener distribuciones de precio para nuevas entradas sin reentrenar.
- Evaluación de riesgo con incertidumbre: obtener cuantiles altos y bajos de una métrica de riesgo (por ejemplo, pérdida esperada) para dimensionar reservas o alertas.
- Detección de anomalías basada en cuantiles: marcar filas cuyo valor observado cae fuera de los cuantiles extremos predichos por el modelo.
- Prototipado rápido en cuadernos y entornos con recursos limitados: con 2,22 M de parámetros y 45,0 s de ajuste total en 222 splits, es viable en portátil con GPU y en CPU para pruebas.
- Imputación de valores faltantes: usar la distribución cuantílica predicha para rellenar columnas ausentes con mediana o intervalos.
- Comparación como baseline tabular: servir de referencia ligera frente a RandomForest en pipelines de AutoML antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Subconjunto de regresión de TabArena (13 datasets, 222 splits, RMSE):

| Tier | Parámetros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano (este checkpoint) | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (zepto recomienda 8192), hasta 100 columnas por estimador y 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de AutoGluon RandomForest sobre los mismos splits. Nano es indistinguible de micro en el benchmark (geo nano/micro = 1,002). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,22 M de parámetros el peso en fp32 ocupa aproximadamente 9 MB, por lo que la memoria dominante será la de los tensores de contexto y consulta.
- GPU recomendadas: no se especifican; el ejemplo de uso selecciona CUDA si está disponible y CPU en caso contrario. Los tiempos del benchmark se midieron en una GPU de portátil (wall-clock).
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU.
- Opciones de despliegue: paquete `kogumo` (Python) con `NanoKumoTabular.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 45,0 s de ajuste y 30,5 s de inferencia totales sobre 222 splits en el protocolo de TabArena (GPU de portátil).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geo-RMSE vs RF (TabArena) | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo nano | 2,22 M | 4096 filas (protocolo) | 0,943 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo micro | 3,67 M | 4096 filas (protocolo) | 0,942 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo pico | 0,72 M | 4096 filas (protocolo) | 0,974 | 8/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kumo-Small (upstream) | 28,5 M | 4096 filas (protocolo) | 0,859 | 12/13 | OpenMDW-1.1 (pesos upstream) | NVIDIA / upstream |

## Limitaciones y advertencias

- Solo regresión (99 cuantiles); no existe cabeza de clasificación.
- Preentrenado con tablas sintéticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales quedan fuera del alcance, en línea con las limitaciones declaradas de KumoTabular.
- Un único seed de preentrenamiento por tier; los tiempos son mediciones wall-clock en una GPU de portátil.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB, lo que conviene verificar antes de confiar en la disponibilidad de los pesos.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí el riesgo de extrapolación fuera de la distribución sintética de entrenamiento.
- Licencia Apache-2.0 para código y pesos, con avisos de NVIDIA structured-data-models retenidos; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-nano
- Repositorio del paquete: https://github.com/frankiethull/kogumo
- Paper de referencia: arXiv:2611.23001 (KumoTabular, NVIDIA)
- Resultado de búsqueda no relacionado (descartado): https://fr.wikipedia.org/wiki/Nanorobot
