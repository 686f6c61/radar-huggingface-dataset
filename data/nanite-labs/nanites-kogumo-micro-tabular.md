# Nanite-Labs/nanites-kogumo-micro-tabular

## Resumen

Kogumo micro es un modelo fundacional tabular de escala nano (3,67 millones de parametros) desarrollado por Nanite-Labs para tareas de regresion sobre datos tabulares. Se trata de una version reducida de KumoTabular de NVIDIA (arXiv:2611.23001): un codificador de tablas comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un unico pase hacia delante y sin entrenamiento por conjunto de datos.

El modelo se ha preentrenado exclusivamente con tablas sinteticas generadas por un prior de modelos causales estructurales reducido (entre 2 y 32 columnas), lo que evita depender de datos reales durante el preentrenamiento. Su relevancia radica en que ofrece inferencia tabular de tipo zero-shot con un coste computacional minimo (45,6 s de ajuste y 32,2 s de inferencia acumulados sobre 222 particiones de 13 conjuntos de datos), lo que lo hace viable en GPU de portatil y en entornos donde no es posible entrenar un modelo por tarea.

La arquitectura combina un codificador de atencion inducida sobre columnas y filas con un transformer ICL de 256 dimensiones, 6 capas y 8 cabezas, y una cabeza de cuantiles de dos capas. La licencia es Apache-2.0 tanto para codigo como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular de aprendizaje en contexto (ICL) con codificador de atencion inducida; celda d64, 3 etapas de codificador intercaladas (inducing 64, F16, K4 readout) y transformer ICL de 256 x 6 capas x 8 cabezas |
| Parametros totales | 3,67 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto en el protocolo de evaluacion (limite de preentrenamiento: 4096 filas y 32 columnas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (`model.pt` para el checkpoint de etapa 2, `stage1.pt` para etapa 1) |

## Arquitectura y entrenamiento

El modelo procesa tablas mediante un codificador que comprime cada fila en un embedding de celda de dimension 64. Utiliza embeddings de celda con Fourier agrupado (grupos de 3 columnas) y un codificador con atencion inducida intercalada sobre columnas y filas, con escalado de atencion dependiente de longitud (LogScale). La salida pasa por un transformer ICL de 256 dimensiones, 6 capas y 8 cabezas, seguido de una cabeza de cuantiles de dos capas que produce 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99). La prediccion puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por paso y tasa de aprendizaje 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10.000 pasos y tasa de aprendizaje 4e-5, con aumentos de realismo y valores faltantes activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se emplean los optimizadores Muon y AdamW.

## Capacidades

- Regresion tabular zero-shot mediante aprendizaje en contexto: predice el objetivo de filas sin etiquetar a partir de filas etiquetadas de contexto, sin reentrenamiento por conjunto de datos.
- Prediccion cuantilica completa: 99 cuantiles por fila, lo que permite construir intervalos de prediccion y estimar incertidumbre.
- Prediccion puntual derivada (media o mediana de los cuantiles).
- Manejo de valores faltantes y aumentos de realismo aprendidos en la etapa 2 del preentrenamiento.
- Soporte de hasta 4096 filas de contexto y hasta 100 columnas por estimador en la receta de inferencia.
- Capacidad de ensemble interno: la inferencia admite `num_estimators` (4 en el protocolo evaluado).
- No dispone de cabeza de clasificacion; solo regresion.
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda y series de negocio: el modelo puede estimar el valor objetivo de nuevas observaciones a partir de un contexto etiquetado de hasta 4096 filas, con intervalos de confianza derivados de los 99 cuantiles, sin entrenar un modelo especifico por producto o region.
- Estimacion de riesgo crediticio o scoring: con un conjunto de contexto etiquetado de solicitudes historicas, el modelo produce predicciones cuantilicas que permiten fijar umbrales de decision conservadores usando cuantiles altos o bajos.
- Mantenimiento predictivo en entornos industriales: al no requerir entrenamiento por conjunto de datos y caber en GPU de portatil, es adecuado para desplegar en planta y recalcular predicciones cuando cambian las condiciones del contexto.
- Analisis exploratorio y prototipado rapido: investigadores pueden evaluar la predictibilidad de un conjunto tabular en segundos (32,2 s de inferencia acumulada en 222 particiones), antes de invertir en un modelo entrenado a medida.
- Sistemas de prevision en entornos con restricciones de recursos: su tamano de 3,67 M de parametros permite ejecucion en CPU o GPU de gama baja, util en dispositivos edge o entornos sin aceleradores dedicados.
- Generacion de intervalos de prediccion para planificacion: los 99 cuantiles permiten construir bandas de incertidumbre calibradas para inventario, capacidad o presupuestos, usando directamente los niveles 0,05 y 0,95.
- Evaluacion comparativa de pipelines tabulares: sirve como linea base zero-shot frente a Random Forest o AutoGluon sin coste de ajuste por conjunto de datos.

## Benchmarks y rendimiento

Evaluacion en el subconjunto de regresion de TabArena (13 conjuntos de datos, 222 particiones, metrica RMSE):

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro (este checkpoint) | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small upstream (referencia) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas, hasta 100 columnas por estimador, 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de RandomForest de AutoGluon sobre las mismas particiones. Un geo-RMSE inferior a 1 indica mejora respecto a Random Forest; micro supera a RF en 10 de 13 conjuntos de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,67 M de parametros en precision FP32 los pesos ocupan aproximadamente 15 MB, por lo que el consumo dominado por el contexto (hasta 4096 filas) es reducido.
- GPU recomendadas: cualquier GPU con soporte CUDA; los tiempos reportados se midieron en una GPU de portatil, lo que indica que no requiere aceleradores de datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: libreria `kogumo` (instalable con `pip install kogumo`), con carga mediante `NanoKumoTabular.from_pretrained`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,6 s de ajuste y 32,2 s de inferencia acumulados sobre 222 particiones en una GPU de portatil (medicion wall-clock de un solo equipo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (geo-RMSE vs RF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo micro | 3,67 M | 4096 filas | 0,942 (10/13 victorias) | Apache-2.0 | Hugging Face |
| Kogumo nano | 2,22 M | 4096 filas | 0,943 (10/13 victorias) | Apache-2.0 | Hugging Face |
| Kogumo pico | 0,72 M | 4096 filas | 0,974 (8/13 victorias) | Apache-2.0 | Hugging Face |
| Kumo-Small (upstream) | 28,5 M | no disponible | 0,859 (12/13 victorias) | OpenMDW-1.1 | no disponible |

Frente a las variantes menores de la misma familia, micro iguala en precision a nano (0,942 frente a 0,943) con un 65 % mas de parametros, y mejora claramente a pico, femto y zepto. Frente a Kumo-Small de NVIDIA, micro es aproximadamente 7,8 veces menor y obtiene un geo-RMSE peor (0,942 frente a 0,859), pero con un coste de ajuste e inferencia seis veces menor.

## Limitaciones y advertencias

- Solo regresion: no existe cabeza de clasificacion en esta version.
- Preentrenado sobre tablas sinteticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribucion agrupados o temporales quedan fuera del alcance del modelo, en linea con las limitaciones declaradas de KumoTabular.
- Un unico seed de preentrenamiento por tier, por lo que la variabilidad entre ejecuciones no esta caracterizada.
- Los tiempos reportados son mediciones wall-clock de un solo portatil con GPU, no de un entorno de produccion estandarizado.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones mal calibradas fuera del dominio sintetico de preentrenamiento.
- Licencia Apache-2.0 permite uso comercial; los pesos de KumoTabular upstream (OpenMDW-1.1) no se redistribuyen y el codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-micro-tabular
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia KumoTabular: arXiv:2611.23001 (https://arxiv.org/abs/2611.23001)
