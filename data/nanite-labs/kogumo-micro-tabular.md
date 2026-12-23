# Nanite-Labs/kogumo-micro-tabular

## Resumen

Kogumo micro es un modelo fundacional tabular de escala nano (3,67 millones de parámetros) desarrollado por Nanite-Labs para tareas de regresión sobre datos tabulares. Deriva de KumoTabular de NVIDIA (arXiv:2611.23001) y aplica aprendizaje en contexto (in-context learning): un codificador de tabla comprime cada fila en un embedding y un transformer predice 99 cuantiles del objetivo (`q001`..`q099`) para filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada y sin entrenamiento por dataset.

Su relevancia radica en que ofrece predicciones probabilísticas (regresión cuantílica completa) con un coste computacional mínimo y sin ajuste específico por conjunto de datos, lo que lo hace atractivo para entornos con recursos limitados o para prototipado rápido. Se ha preentrenado únicamente con tablas sintéticas generadas a partir de un prior estructural-causal reducido (2-32 columnas), con aumentos de realismo y valores ausentes en la segunda etapa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de tabla con atención intercalada por columnas y filas (inducing 64, F16, K4 readout) + transformer ICL de 256 de ancho, 6 capas y 8 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); escalado de atención dependiente de longitud (LogScale); cabeza de cuantiles de dos capas |
| Parámetros totales | 3,67 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto (receta de inferencia), hasta 100 columnas por estimador |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo tabular; no procesa texto) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2) y `stage1.pt` (checkpoint de etapa 1), en PyTorch |

## Arquitectura y entrenamiento

El modelo combina un codificador de tabla con un transformer de aprendizaje en contexto. El codificador procesa cada celda con embeddings de Fourier agrupados (grupos de 3 columnas) y aplica atención intercalada sobre columnas y filas mediante mecanismos inducidos (inducing 64, F16, K4 readout). La atención usa escalado dependiente de la longitud (LogScale) para manejar contextos variables. El transformer ICL tiene 256 de dimensión, 6 capas y 8 cabezas, y una cabeza de cuantiles de dos capas produce 99 cuantiles (niveles 0,01 a 0,99). La predicción puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético: la etapa 1 usa 512 filas, 40 000 pasos con 64 tablas por paso y tasa de aprendizaje 3e-4 con decaimiento coseno; la etapa 2 usa entre 256 y 4096 filas, 10 000 pasos, tasa 4e-5 y aumentos de realismo activados. La función de pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se emplean los optimizadores Muon y AdamW. El modelo se ha entrenado desde cero de forma independiente sobre datos sintéticos; no redistribuye pesos de KumoTabular (OpenMDW-1.1), aunque el código del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.

## Capacidades

- Regresión tabular con predicción probabilística: 99 cuantiles por fila consultada.
- Aprendizaje en contexto: predice filas sin etiquetar a partir de filas de contexto etiquetadas, sin entrenamiento por dataset.
- Predicción puntual derivada (media o mediana sobre los cuantiles).
- Manejo de tablas de hasta 4096 filas de contexto y hasta 100 columnas por estimador en la receta de inferencia.
- Soporte de múltiples estimadores (`num_estimators`, 4 en el protocolo de benchmark).
- No dispone de cabeza de clasificación.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (es un modelo exclusivamente tabular).

## Casos de uso

- Predicción de demanda con intervalos de confianza: el modelo devuelve 99 cuantiles por fila, lo que permite construir intervalos de predicción calibrados para planificación de inventario sin entrenar un modelo por serie.
- Estimación de precios o valoraciones inmobiliarias: usando filas históricas etiquetadas como contexto, se obtienen predicciones puntuales y bandas de incertidumbre para nuevas propiedades en una sola pasada.
- Scoring de riesgo en entornos con pocos datos: al no requerir ajuste por dataset, es adecuado para conjuntos pequeños donde el entrenamiento supervisado tradicional sobreajusta.
- Prototipado rápido en cuadernos y portátiles: con 3,67 M de parámetros y 45,6 s de ajuste total en 222 splits, cabe en GPU de consumo y permite iterar sin infraestructura dedicada.
- Evaluación de incertidumbre en pipelines analíticos: los cuantiles permiten detectar predicciones de alta incertidumbre y derivar alertas o revisiones manuales.
- Benchmarking interno de modelos tabulares: su coste mínimo lo convierte en línea base rápida frente a Random Forest o modelos fundacionales mayores antes de invertir en ellos.

## Benchmarks y rendimiento

Resultados publicados en el subconjunto de regresión de TabArena (13 datasets, 222 splits, métrica RMSE; protocolo con contexto limitado a 4096 filas, hasta 100 columnas por estimador y 4 estimadores):

| Tier | Parámetros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro (este checkpoint) | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

La línea base RF corresponde a los valores por defecto de AutoGluon RandomForest sobre los mismos splits. Un valor inferior a 1 indica mejor RMSE que Random Forest.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,67 M de parámetros el peso en FP32 ronda los 15 MB, por lo que la memoria dominante proviene de las activaciones del contexto (hasta 4096 filas).
- GPU recomendadas: cualquier GPU con CUDA; el modelo se ejecuta también en CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas como RTX 3060, RTX 4090 o similares, y en CPU para contextos pequeños.
- Opciones de despliegue: librería `kogumo` (instalable con `pip install kogumo`), con carga mediante `NanoKumoTabular.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Latencia y throughput: los tiempos publicados son de reloj de pared en un único portátil con GPU; 45,6 s de ajuste y 32,2 s de inferencia acumulados en 222 splits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geo-RMSE vs RF | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo micro | 3,67 M | 4096 filas, 100 columnas/estimador | 0,942 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo nano | 2,22 M | 4096 filas | 0,943 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo pico | 0,72 M | 4096 filas | 0,974 | 8/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kumo-Small (upstream) | 28,5 M | No disponible | 0,859 | 12/13 | OpenMDW-1.1 | NVIDIA |

## Limitaciones y advertencias

- Solo regresión (99 cuantiles); no incluye cabeza de clasificación.
- Preentrenado con tablas sintéticas iid de hasta 4096 filas y hasta 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales quedan fuera de alcance, en línea con las limitaciones declaradas de KumoTabular.
- Un único seed de preentrenamiento por tier, lo que limita la evaluación de varianza entre ejecuciones.
- Los tiempos publicados son de un único portátil con GPU, no de un entorno de producción estandarizado.
- Al estar entrenado solo con datos sintéticos, el rendimiento en tablas reales con patrones no representados en el prior puede degradarse; se recomienda validar en el dominio objetivo antes de usarlo en producción.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de predicciones mal calibradas fuera de la distribución de entrenamiento.
- Licencia Apache-2.0 para código y pesos, permisiva para uso comercial; el código del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-micro-tabular
- Repositorio de la librería kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
- Backbone upstream (NVIDIA structured-data-models): no disponible como enlace directo en la información proporcionada
