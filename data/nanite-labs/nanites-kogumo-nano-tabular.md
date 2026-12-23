# Nanite-Labs/nanites-kogumo-nano-tabular

## Resumen

Kogumo nano es un modelo fundacional para datos tabulares orientado exclusivamente a regresion, desarrollado por Nanite-Labs como una version reducida del modelo KumoTabular de NVIDIA (arXiv:2611.23001). Con 2,22 millones de parametros, codifica cada fila de una tabla en un embedding mediante un encoder de tablas y predice 99 cuantiles del objetivo (niveles 0,01 a 0,99) para filas sin etiquetar a partir de filas de contexto etiquetadas, todo en un unico forward pass y sin entrenamiento por dataset (in-context learning).

Su relevancia radica en que demuestra que un modelo de escala nano puede competir con baselines clasicos como Random Forest en tareas de regresion tabular: en el subconjunto de regresion de TabArena obtiene un geo-RMSE de 0,943 frente a RF-default y gana en 10 de 13 datasets, con un coste total de ajuste e inferencia de 45,0 s y 30,5 s respectivamente en 222 splits. El modelo se entrena unicamente con tablas sinteticas generadas por un prior estructural-causal reducido, lo que evita dependencias de datos reales y simplifica su distribucion bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tablas con atencion inducida por columnas/filas intercalada + transformer ICL (192 de ancho, 6 capas, 6 cabezas) + cabeza de cuantiles de dos capas |
| Parametros totales | 2,22 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto en el protocolo de benchmark; hasta 100 columnas por estimador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pt` para stage 2, `stage1.pt` para stage 1) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en dos bloques. Primero, un encoder de tablas con celdas de dimension 64 y tres etapas intercaladas (inducing 64, F16, K3 readout) que comprime cada fila en un embedding mediante embeddings de celda basados en Fourier agrupado (grupos de 3 columnas) y atencion inducida alternada por columnas y filas, con escalado de atencion sensible a la longitud (LogScale). Segundo, un transformer de in-context learning de 192 de ancho, 6 capas y 6 cabezas que, a partir de las filas de contexto etiquetadas, predice 99 cuantiles (`q001`..`q099`) para las filas de consulta mediante una cabeza de cuantiles de dos capas. La prediccion puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento se realiza en dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por paso y learning rate 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10.000 pasos, learning rate 4e-5 y aumentaciones de realismo y valores faltantes activadas. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por el contexto, y se emplean los optimizadores Muon y AdamW. No se reporta uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Regresion tabular mediante in-context learning: predice 99 cuantiles del objetivo en un unico forward pass sin reentrenamiento por dataset.
- Prediccion puntual derivada de los cuantiles (media o mediana).
- Manejo de valores faltantes y aumentaciones de realismo aprendidas durante la etapa 2 del preentrenamiento.
- Soporte de hasta 100 columnas por estimador y hasta 4096 filas de contexto en el protocolo de evaluacion.
- Parametro `num_estimators` para promediar varias estimaciones (4 en el benchmark, 8 recomendado para zepto).
- No soporta clasificacion (sin cabeza de clasificacion).
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda con intervalos de confianza: el modelo devuelve 99 cuantiles por fila, lo que permite construir intervalos de prediccion calibrados (por ejemplo, P10-P90) para planificacion de inventario sin entrenar un modelo por serie.
- Estimacion de precios o valoraciones inmobiliarias: con un conjunto de contexto etiquetado de hasta 4096 filas, se pueden predecir rangos de precio para nuevas propiedades y cuantificar la incertidumbre de cada estimacion.
- Scoring de riesgo en entornos con pocos datos: al no requerir entrenamiento por dataset, es adecuado para conjuntos pequenos donde un modelo supervisado tradicional no tendria suficientes muestras para generalizar.
- Prototipado rapido de pipelines tabulares: su coste de ajuste e inferencia (45,0 s y 30,5 s en 222 splits) permite evaluar rapidamente si un enfoque fundacional aporta valor frente a baselines clasicos antes de invertir en modelos mayores.
- Analisis de sensibilidad y simulacion: los cuantiles permiten estudiar la distribucion condicional del objetivo ante cambios en las variables de entrada en escenarios sinteticos o de laboratorio.
- Educacion e investigacion en modelos fundacionales tabulares: su tamano de 2,22 M de parametros y su entrenamiento puramente sintetico lo hacen viable para experimentos reproducibles en una unica GPU de portatil.
- Deteccion de anomalias basada en residuos: comparar el valor observado con la mediana predicha y la dispersion de los cuantiles permite senalar observaciones atipicas en datos tabulares.

## Benchmarks y rendimiento

Subconjunto de regresion de TabArena: 13 datasets, 222 splits, metrica RMSE. Protocolo: contexto limitado a 4096 filas, hasta 100 columnas por estimador, 4 estimadores; RF = AutoGluon RandomForest por defecto con los mismos splits.

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Fit total / Infer total (222 splits) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano (este checkpoint) | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

El checkpoint nano es indistinguible de micro en el benchmark (geo nano/micro = 1,002) con un 39 % menos de parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,22 M de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor ejecuta las pruebas en una unica GPU de portatil.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: libreria `kogumo` (con `NanoKumoTabular.from_pretrained`), PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el benchmark, 45,0 s de ajuste y 30,5 s de inferencia totales sobre 222 splits, medidos en una unica GPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo-RMSE vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo nano (este) | 2,22 M | 4096 filas de contexto, 100 cols/estimador | 0,943 (10/13 victorias) | Apache-2.0 | Hugging Face, `kogumo` |
| Kogumo micro | 3,67 M | mismo protocolo | 0,942 (10/13) | Apache-2.0 | Hugging Face, `kogumo` |
| Kogumo pico | 0,72 M | mismo protocolo | 0,974 (8/13) | Apache-2.0 | Hugging Face, `kogumo` |
| Kumo-Small (upstream NVIDIA) | 28,5 M | mismo protocolo | 0,859 (12/13) | OpenMDW-1.1 (pesos upstream) | no redistribuido por Nanite-Labs |
| AutoGluon RandomForest (baseline) | no aplica | no aplica | 1,000 (referencia) | Apache-2.0 | AutoGluon |

## Limitaciones y advertencias

- Solo regresion: no dispone de cabeza de clasificacion.
- Preentrenado con tablas sinteticas iid de hasta 4096 filas y 32 columnas; los cambios de distribucion agrupados o temporales quedan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular.
- La receta de inferencia limita a 100 columnas por estimador.
- Un unico seed de preentrenamiento por tier, por lo que la variabilidad entre ejecuciones no esta caracterizada.
- Las velocidades reportadas son mediciones de reloj de pared en una unica GPU de portatil, no comparables directamente con entornos de produccion.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones mal calibradas fuera del dominio sintetico de entrenamiento.
- Licencia Apache-2.0 para codigo y pesos; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen. El codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular
- Repositorio `kogumo`: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
