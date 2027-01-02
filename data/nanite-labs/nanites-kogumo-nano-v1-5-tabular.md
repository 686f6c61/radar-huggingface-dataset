# Nanite-Labs/nanites-kogumo-nano-v1.5-tabular

## Resumen

Kogumo nano-v1.5 es un modelo fundacional tabular de escala nano (2,22 millones de parámetros) desarrollado por Nanite-Labs para regresión tabular mediante aprendizaje en contexto. Deriva de la arquitectura de KumoTabular de NVIDIA (arXiv:2611.23001) y codifica cada fila de una tabla en un embedding mediante un encoder de celdas y columnas, tras lo cual un transformer de aprendizaje en contexto predice 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en una única pasada hacia delante y sin entrenamiento por dataset.

Esta versión v1.5 es un reentrenamiento de `nanites-kogumo-nano-tabular` con arquitectura y número de parámetros idénticos, pero con una dieta de entrenamiento mejorada: tasa de aprendizaje mayor en la etapa 1, contexto de la etapa 2 ampliado hasta 16.384 filas, objetivos de cola pesada restaurados y mayor variabilidad de realismo y valores ausentes. El resultado es una mejora geométrica de aproximadamente el 1 % sobre v1 en la suite TabArena, concentrada en tablas grandes.

Su relevancia radica en que ofrece inferencia de regresión tabular sin ajuste por dataset con un coste computacional muy bajo (40 s de ajuste y 29 s de inferencia sobre 222 particiones en una GPU de portátil para la configuración comparable), y con licencia Apache-2.0 tanto en código como en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto con encoder tabular (celda d64, 3 etapas de encoder intercaladas con atención inducida de columna, F16 y lectura K3; transformer ICL de 192 de ancho, 6 capas y 6 cabezas; embeddings de celda con Fourier agrupado en grupos de 3 columnas; escalado de atención LogScale; cabeza de cuantiles de dos capas) |
| Parametros totales | 2.217.887 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 16.384 filas (en distribución en v1.5); configuración comparable con contexto limitado a 4.096 filas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2), `model.safetensors` (espejo exacto en float32 con paridad verificada), `stage1.pt` (checkpoint de etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos componentes. Un encoder tabular comprime cada fila en un embedding: las celdas pasan por un embedding de Fourier agrupado (grupos de 3 columnas) con dimensión d64 y por tres etapas intercaladas que combinan atención inducida de columna (con 64 inducidos), atención de fila y una lectura K3. Sobre esas representaciones actúa un transformer de aprendizaje en contexto de 192 de ancho, 6 capas y 6 cabezas, con escalado de atención sensible a la longitud (LogScale) y una cabeza de cuantiles de dos capas que produce los 99 cuantiles. La predicción puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento se realizó exclusivamente sobre tablas sintéticas generadas por un prior de modelo estructural-causal reducido (2 a 32 columnas), en dos etapas con sorteos frescos del prior. La etapa 1 usó 512 filas, 40.000 pasos con 64 tablas por paso y tasa de aprendizaje 1e-3 con decaimiento coseno (frente a 3e-4 en v1, seleccionada mediante sondeo). La etapa 2 cubrió de 256 a 16.384 filas, 10.000 pasos con tasa 4e-5, restauró objetivos de cola pesada con probabilidad 0,2 e incrementó la variabilidad de realismo y ausencia de datos (bloques correlacionados 0,5, ausencia estructurada 0,35, softmax-argmax 0,25, reetiquetado o engrosamiento 0,2, alta cardinalidad 0,15, casi vacío 0,1, conductor latente 0,08). Hubo una reanudación solo de pesos tras un fallo del host en el paso 9000 de la etapa 1: el coseno de la tasa continuó y los momentos del optimizador se reiniciaron. La función de pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por el contexto, optimizada con Muon y AdamW.

## Capacidades

- Regresión tabular en contexto: predice la distribución del objetivo mediante 99 cuantiles (`q001`..`q099`) para filas sin etiquetar usando filas etiquetadas como contexto, sin ajuste por dataset.
- Predicción puntual derivada de los cuantiles (media o mediana).
- Manejo de valores ausentes y de tablas con estructura realista gracias a las aumentaciones de la etapa 2.
- Alta cardinalidad como característica de columnas categóricas.
- Escalado a tablas de hasta 16.384 filas y hasta 32 columnas en distribución; la receta de inferencia admite hasta 100 columnas por estimador.
- No dispone de cabeza de clasificación: la clasificación está en un repositorio separado de la versión 1.
- No soporta visión, audio, generación de texto, tool calling ni capacidades de lenguaje natural.

## Casos de uso

- Estimación de precios de vivienda: el modelo predice cuantiles del precio a partir de filas históricas etiquetadas, lo que permite dar intervalos de confianza (por ejemplo, el rango entre `q010` y `q090`) además de la estimación puntual, sin entrenar un modelo específico para el dataset de inmuebles.
- Predicción de propiedades de materiales: como muestra el benchmark, obtiene mejoras notables en superconductividad y hormigón; se usaría para predecir propiedades numéricas continuas de compuestos con datos de laboratorio existentes como contexto.
- Modelado de riesgo y siniestralidad: los 99 cuantiles permiten construir estimaciones de riesgo conservadoras (cuantiles altos) en seguros o crédito, empleando pólizas o clientes históricos como contexto etiquetado.
- Análisis de series con tablas anchas moderadas: con hasta 100 columnas por estimador y contexto de 16.384 filas, es adecuado para datasets tabulares de tamaño medio en tareas de regresión exploratoria.
- Prototipado rápido en ciencia de datos: al no requerir entrenamiento por dataset, un analista puede obtener una primera línea base de regresión en segundos o minutos antes de ajustar modelos específicos.
- Evaluación de la incertidumbre en procesos industriales: la salida de cuantiles sirve para monitorizar sensores y detectar valores anómalos comparando lecturas nuevas con la distribución predicha.

## Benchmarks y rendimiento

Resultados publicados del modelo en el subconjunto de regresión de TabArena (13 datasets, 222 particiones, métrica RMSE):

| Checkpoint | Configuración | Geo-RMSE frente a RF por defecto | Victorias frente a RF | Tiempo total ajuste / inferencia (222 particiones) |
|---|---|---|---|---|
| nano-v1.5 (este modelo) | e4, ctx 4096 (comparable) | 0,935 | 10/13 | 40,0 s / 28,9 s |
| nano-v1.5 (este modelo) | e8, ctx 16384 (objetivo) | 0,907 | 12/13 | 129,8 s / 63,4 s |
| nano (v1) | e4, ctx 4096 | 0,943 | 10/13 | 45,6 s / 32,2 s |
| nano (v1) | e8, ctx 16384 | 0,916 | 12/13 | 140,7 s / 65,6 s |
| Kumo-Small (referencia aguas arriba) | por defecto | 0,859 | 12/13 | 272,8 s / 209,1 s |

Comparativa emparejada v1.5 frente a v1 con la misma configuración: razón geométrica 0,993 en e4/ctx4096 y 0,990 en e8/ctx16384, con 9/13 victorias por dataset en ambas configuraciones (148/222 y 143/222 particiones ganadas). Las ganancias se concentran en tablas grandes (houses -3,1 %, concrete -2,9 %, superconductivity -2,8 %, miami_housing -2,3 % en e4/ctx4096) y hay regresiones pequeñas en airfoil_self_noise (+1,4 %) y QSAR-TID-11 (+0,8 %). Protocolo: la configuración destacada e4/ctx4096 limita el contexto a 4096 filas, con 100 columnas como máximo por estimador y 4 estimadores; e8/ctx16384 usa 8 estimadores con contexto de 16384 filas. RF corresponde a los valores por defecto de RandomForest de AutoGluon sobre las mismas particiones.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 2,22 millones de parámetros, los pesos ocupan unos pocos megabytes en float32 (del orden de 9 MB), por lo que la memoria dominante es la de las activaciones y la atención sobre el contexto de hasta 16.384 filas.
- GPU recomendadas: no se especifican; el autor informa de tiempos medidos en una GPU de portátil, lo que indica que el modelo funciona en hardware de consumo.
- GPU de consumo: cabe en cualquier GPU de consumo con suficiente memoria para el contexto elegido; a mayor contexto (16.384 filas, 8 estimadores) mayor consumo.
- Opciones de despliegue: librería `kogumo` (PyTorch), con `NanoKumoTabular.from_pretrained`; los pesos también están en `model.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: coste total de 40,0 s de ajuste y 28,9 s de inferencia sobre 222 particiones en configuración e4/ctx4096, y 129,8 s / 63,4 s en e8/ctx16384 (aproximadamente 2,8 veces más tiempo), medidos en una GPU de portátil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geo-RMSE vs RF (TabArena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo nano-v1.5 | 2,22 M | Hasta 16.384 filas | 0,907 (e8/ctx16384); 0,935 (e4/ctx4096) | Apache-2.0 | Hugging Face, librería `kogumo` |
| Kogumo nano v1 | 2,22 M | Hasta 16.384 filas | 0,916 (e8/ctx16384); 0,943 (e4/ctx4096) | Apache-2.0 (repositorio previo) | Hugging Face |
| Kumo-Small (NVIDIA, aguas arriba) | No disponible | No disponible | 0,859 | OpenMDW-1.1 (pesos; no redistribuidos aquí) | NVIDIA structured-data-models |

## Limitaciones y advertencias

- Solo regresión: no incluye cabeza de clasificación; para clasificación hay que usar el repositorio separado de la versión 1.
- Preentrenado sobre tablas sintéticas iid de hasta 16.384 filas y 32 columnas; los cambios de distribución agrupados o temporales quedan fuera de alcance, en línea con las limitaciones declaradas de KumoTabular.
- La receta de inferencia limita a 100 columnas por estimador; las tablas más anchas se truncan, lo que constituye la principal debilidad conocida (por ejemplo, QSAR-TID-11).
- Un único semilla de preentrenamiento.
- Los tiempos publicados son mediciones de reloj de pared en una sola GPU de portátil, no comparativas de throughput normalizadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los cuantiles predichos pueden ser poco fiables fuera de la distribución de entrenamiento (tablas muy anchas, distribuciones desplazadas).
- Licencia Apache-2.0 para código y pesos: permite uso comercial, pero el código del backbone deriva de NVIDIA structured-data-models (Apache-2.0) y conserva sus avisos; los pesos de KumoTabular (OpenMDW-1.1) no se redistribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-v1.5-tabular
- Repositorio de la librería `kogumo`: https://github.com/frankiethull/kogumo
- Paper de KumoTabular: arXiv:2611.23001 (no se dispone de URL directa en la información proporcionada)
