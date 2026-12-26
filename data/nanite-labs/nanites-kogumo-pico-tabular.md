# Nanite-Labs/nanites-kogumo-pico-tabular

## Resumen

Nanites Kogumo pico es un modelo fundacional tabular a escala nano (724.715 parametros) especializado en regresion que predice 99 cuantiles (niveles 0,01 a 0,99) del objetivo para filas sin etiquetar a partir de filas etiquetadas en contexto, en una sola pasada hacia delante y sin entrenamiento por dataset. Lo desarrolla Nanite-Labs como una version reducida de KumoTabular de NVIDIA (arXiv:2611.23001), con codigo de backbone derivado de NVIDIA structured-data-models.

La arquitectura combina un codificador de tablas con atencion inducida de columna y fila (celda d48, dos etapas intercaladas, lectura F12 K2) y un transformer de aprendizaje en contexto de 128 de anchura, 4 capas y 4 cabezas, con embeddings de celda de Fourier agrupadas (grupos de 3 columnas), escalado de atencion dependiente de la longitud (LogScale) y una cabeza de cuantiles de dos capas. El modelo se preentreno exclusivamente con tablas sinteticas generadas por un prior estructural-causal reducido (2-32 columnas).

Es relevante ahora porque demuestra que con menos de un millon de parametros se puede obtener un rendimiento competitivo frente a Random Forest por defecto en TabArena (geo-RMSE 0,974 y 8 victorias de 13 datasets con 4 estimadores) con un coste de ajuste de 32,4 s e inferencia de 17,7 s acumulados en 222 splits, una alternativa ligera y con licencia Apache-2.0 frente a los modelos fundacionales tabulares de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador tabular con atencion inducida de columna y fila + transformer de aprendizaje en contexto (128 de anchura, 4 capas, 4 cabezas) y cabeza de cuantiles de dos capas |
| Parametros totales | 724.715 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 4096 filas en preentrenamiento; sin embeddings posicionales de fila y con escalado LogScale se puede extrapolar por encima de 4096 |
| Tipos de cuantizacion | no disponible con cuantizaciones publicadas; pesos en float32 (safetensors) y checkpoint PyTorch |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (espejo exacto en float32 de `model.pt`), PyTorch (`model.pt` de la etapa 2, `stage1.pt` de la etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos bloques: un codificador de tabla que comprime cada fila en un embedding (celda d48, dos etapas intercaladas con atencion inducida de columna y de fila, con dimensiones 48, F12 y lectura K2, y embeddings de celda de Fourier agrupadas en grupos de 3 columnas) y un transformer de aprendizaje en contexto de 128 de anchura, 4 capas y 4 cabezas que predice 99 cuantiles (`q001`..`q099`, niveles 0,01..0,99) del objetivo para las filas de consulta a partir de filas de contexto etiquetadas. La prediccion puntual se obtiene como media o mediana sobre los cuantiles. El escalado de atencion `LogScale` (proporcional a log n) y la ausencia de embeddings posicionales de fila permiten extrapolar a contextos superiores a las 4096 filas del preentrenamiento.

El preentrenamiento se realizo desde cero en dos etapas sobre muestreos frescos del prior sintetico: etapa 1 con 512 filas, 40.000 pasos y 64 tablas por paso, tasa de aprendizaje 3e-4 con decaimiento coseno; etapa 2 con 256-4096 filas, 10.000 pasos, tasa de aprendizaje 4e-5 y aumentos de realismo y valores faltantes activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, optimizada con Muon y AdamW. Los pesos no redistribuyen el modelo KumoTabular original (licencia OpenMDW-1.1).

## Capacidades

- Regresion tabular en contexto: predice 99 cuantiles del objetivo para filas sin etiquetar en una sola pasada, sin reentrenamiento por dataset.
- Aprendizaje en contexto (in-context learning) a partir de filas etiquetadas de contexto.
- Predictiva distribucional: media, mediana e intervalos de prediccion derivados de los cuantiles.
- Prediccion puntual mediante media o mediana sobre los cuantiles.
- Extrapolacion de contexto por encima de 4096 filas gracias al escalado de atencion LogScale.
- Inferencia por lotes mediante `num_estimators` configurable (4 estimadores en la receta de referencia, hasta 8 en ablaciones).
- No dispone de cabeza de clasificacion en esta version.

## Casos de uso

- Estimacion de riesgo en tablas sinteticas o anonimizadas: el modelo ajusta y predice sobre filas etiquetadas en contexto sin reentrenar, util cuando no se puede exponer el dataset real a un proceso de entrenamiento.
- Priorizacion de inmuebles: con el caso documentado en TabArena (`diamonds`, mejora del 7,0 % con contexto de 16k filas frente a Random Forest), se pueden generar intervalos cuantilicos para tasar precios.
- Prediccion de propiedades fisico-quimicas de proteinas: en el caso `physiochemical_protein` del protocolo de extrapolacion la mejora frente a Random Forest alcanza el 12,9 % con contexto 16384.
- Modelado de superconductividad y propiedades de materiales: en `superconductivity` la mejora documentada es del 7,5 % con contexto ampliado, adecuado para regresion cuantilica en cribrado de candidatos.
- Prediccion de tiempos de entrega y logistica: el modelo reporta el caso `Food_Delivery_Time` en TabArena, con una degradacion leve del 0,6 % al ampliar el contexto; util cuando se prioriza distribucion cuantilica sobre prediccion puntual.
- Prototipado rapido en entornos con recursos limitados: con 724.715 parametros funciona en CPU (`device = "cuda" if ... else "cpu"`), lo que permite pruebas exploratorias sin GPU.
- Modelado probabilistico en pipelines de ML: la salida de 99 cuantiles permite construir intervalos de prediccion y metricas de calibracion en lugar de una unica salida puntual.
- Evaluacion comparativa de modelos fundacionales tabulares: las cifras TabArena por tier permiten replicar ablaciones de tamano frente a Random Forest por defecto (AutoGluon).

## Benchmarks y rendimiento

Resultados publicados en el subconjunto de regresion de TabArena (13 datasets, 222 splits, RMSE geomeetrica frente a Random Forest por defecto):

| Tier | Parametros | Geo-RMSE vs RF | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico (este checkpoint) | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Ablacion de contexto ampliado (222 splits, 8 estimadores donde se indica):

| Configuracion | Geo vs RF | Victorias vs RF | Ajuste | Inferencia | Total |
|---|---|---|---|---|---|
| e4, ctx 4096 (cifra principal) | 0,974 | 8/13 | 32,4 s | 17,7 s | 50,1 s |
| e8, ctx 4096 | 0,964 | 9/13 | 42,2 s | 30,0 s | 72,1 s |
| e8, ctx 16384 | 0,940 | 12/13 | 76,0 s | 33,0 s | 109,0 s |

El paso de contexto 4k a 16k con 8 estimadores reduce la RMSE geomeetrica un 2,58 % y convierte tres datasets frente a RF (`diamonds` -7,0 %, `physiochemical_protein` -12,9 %, `superconductivity` -7,5 %), sin cambios en tablas de 4096 filas o menos, a costa de 1,80x el tiempo de ajuste y 1,51x el total frente a e8/c4k (2,18x total frente a e4/c4k). Protocolo: contexto limitado a 4096 filas, maximo de 100 columnas por estimador y 4 estimadores; RF corresponde a los valores por defecto de AutoGluon. Relacion pico/nano en geo: 1,032.

## Requisitos de hardware

- VRAM estimada: muy reducida por el tamano de 724.715 parametros en float32 (del orden de unos pocos MB de pesos); el consumo dominado por el coste de atencion al escalar filas y columnas de contexto, no disponible en cifras exactas.
- GPU recomendadas: el autor mide los tiempos con una unica GPU de portatil, sin especificar modelo; el codigo admite ejecucion en CPU.
- Cabe en cualquier GPU de consumo y en CPU; los datos publicados corresponden a un portatil.
- Opciones de despliegue: PyTorch (`torch.inference_mode()`), paquete `kogumo` (`NanoKumoTabular.from_pretrained`) y la libreria `sdm` de NVIDIA structured-data-models para los tensores `TableTensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 222 splits de TabArena en 32,4 s de ajuste y 17,7 s de inferencia con 4 estimadores y contexto 4096; 109,0 s totales con 8 estimadores y contexto 16384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo vs RF (TabArena regresion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo pico (este) | 0,72M | 4096 (extrapolable) | 0,974 (8/13) | Apache-2.0 | Hugging Face |
| Kogumo nano | 2,22M | 4096 | 0,943 (10/13) | Apache-2.0 (misma familia) | Hugging Face |
| Kogumo micro | 3,67M | 4096 | 0,942 (10/13) | Apache-2.0 (misma familia) | Hugging Face |
| Kumo-Small (NVIDIA, referencia) | 28,5M | no disponible | 0,859 (12/13) | OpenMDW-1.1 | Upstream NVIDIA |
| Random Forest por defecto (AutoGluon) | n/a | n/a | 1,000 (referencia) | n/a | Libreria |

## Limitaciones y advertencias

- Solo regresion con 99 cuantiles; no hay cabeza de clasificacion en esta version.
- Preentrenado con tablas sinteticas iid de 4096 filas o menos y 32 columnas o menos; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribucion agrupados o temporales quedan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular.
- Un unico seed de preentrenamiento por tier; los tiempos son mediciones de reloj en una unica GPU de portatil y no deben extrapolarse a otros entornos.
- Las mejoras por encima de 4096 filas de contexto solo se observan en tablas mayores; las de 4096 filas o menos no cambian (0,00 %) y el coste de ajuste e inferencia crece hasta 1,80x / 1,51x.
- Rendimiento por debajo de Random Forest en 5 de 13 datasets con la configuracion principal (e4/ctx 4096).
- Riesgo de alucinacion no evaluado en la informacion disponible; los cuantiles pueden ser no calibrados en distribuciones alejadas del prior sintetico.
- Licencia Apache-2.0 para codigo y pesos; los pesos upstream de KumoTabular están bajo OpenMDW-1.1 y no se redistribuyen. El backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos conservados.
- Idiomas y sesgos no evaluados ni documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-pico-tabular
- Paper de referencia de KumoTabular: https://arxiv.org/abs/2611.23001
- Repositorio del paquete `kogumo`: https://github.com/frankiethull/kogumo
- NVIDIA structured-data-models (libreria y backbone): https://github.com/NVIDIA/structured-data-models
- TabArena (protocolo de evaluacion): https://tabarena.ai/
