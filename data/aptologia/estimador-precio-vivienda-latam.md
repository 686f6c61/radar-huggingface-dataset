# aptologia/estimador-precio-vivienda-latam

## Resumen

El estimador de precio de vivienda por segmento de Aptología es un modelo de regresión tabular basado en LightGBM que predice la mediana en dólares estadounidenses de un segmento de vivienda (tipo de inmueble, número de habitaciones o rango de tamaño) dentro de una ciudad o barrio de Latinoamérica. Lo desarrolla Aptología, un proyecto de estudios de mercado inmobiliario, y se publica bajo licencia CC BY 4.0. No es un modelo de lenguaje: es un ajustador estadístico que parte de las medianas publicadas de un lugar y estima cuánto se desvía un segmento concreto respecto a esa referencia.

El modelo resuelve un problema acotado pero útil: dado que los estudios de Aptología publican medianas agregadas por ciudad y barrio, este estimador permite desagregar esas cifras por tipo de propiedad, dormitorios o banda de metros cuadrados sin necesidad de recalcular los datos brutos. Se entrenó con 17.627 filas de segmentos de 823 ciudades y se evaluó con un holdout a nivel de ciudad de 3.422 filas en 196 ciudades, con un error porcentual absoluto mediano (mdape) del 8,4 % en el conjunto completo.

Es relevante para desarrolladores e investigadores que trabajan con datos inmobiliarios de la región porque ofrece una línea base reproducible y con métricas honestas frente a la alternativa ingenua de usar la mediana sin ajustar. El repositorio ocupa 0,0 GB y la librería es LightGBM, lo que lo hace trivial de desplegar en cualquier entorno con Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (LightGBM), objetivo L1, 800 árboles |
| Parametros totales | no disponible (el autor no publica el recuento de hojas o nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de árboles en el sentido habitual) |
| Idiomas soportados | es, en (etiquetas de la model card; las entradas son categóricas y numéricas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (librería lightgbm; el repo ocupa 0,0 GB y se distribuye con `predict.py` y `reference_medians.parquet`) |

## Arquitectura y entrenamiento

El modelo es un LightGBM con objetivo L1 (error absoluto) y 800 árboles, entrenado sobre el logaritmo de la mediana en dólares estadounidenses. Las entradas son el país, la operación (alquiler o venta), el tipo de segmento, el valor del segmento, el nivel geográfico (ciudad o barrio), el logaritmo de la mediana de la ciudad, el logaritmo de la mediana del país, el logaritmo de la mediana del barrio y el logaritmo del número de avisos. El modelo publicado se reentrena con todas las filas disponibles; el holdout del 20 % de ciudades, seleccionadas por hash, se reserva exclusivamente para calcular las métricas.

Los datos provienen de los estudios de Aptología (edición 2026-12) y de los datasets `aptologia/precios-alquiler-vivienda-22-paises` y `aptologia/precios-venta-vivienda-22-paises`. Se incluyen segmentos de ciudades y barrios con al menos 20 avisos y mediana de ciudad conocida. No hay RLHF ni DPO: es un modelo supervisado clásico de regresión tabular. La innovación destacable es metodológica: el holdout a nivel de ciudad evita fugas de información entre filas de la misma ciudad y permite medir de forma realista la generalización geográfica.

## Capacidades

- Predicción de la mediana en USD de un segmento de vivienda a partir de las medianas del lugar, la operación, el país y el número de avisos.
- Ajuste por tipo de inmueble (casa, apartamento, etc.), por número de habitaciones y por banda de tamaño en metros cuadrados.
- Funciona tanto para alquiler como para venta, con rendimiento distinto en cada caso.
- Cobertura de 22 países de Latinoamérica según los datasets de entrenamiento.
- Interfaz de uso sencilla mediante la función `estimate` del módulo `predict.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un regresor tabular.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Desagregación de estudios de mercado: a partir de la mediana publicada de una ciudad, el modelo estima la mediana de un segmento concreto (por ejemplo, apartamentos de 2 habitaciones en alquiler) sin recalcular los datos brutos, gracias a que aprende el desvío relativo del segmento respecto a la referencia del lugar.
- Comparación entre barrios y ciudades: con las medianas de ciudad y de barrio como entradas, permite construir rankings de asequibilidad por segmento y detectar dónde un tipo de vivienda se aleja más de la media local.
- Herramientas de orientación para usuarios finales: integrado en un Space o en una web, puede responder a preguntas del tipo "¿cuánto cuesta alquilar un piso de 100–149 m² en Medellín?" usando la mediana del lugar como ancla.
- Validación de pipelines de datos inmobiliarios: sirve como línea base reproducible (mdape del 8,4 % en el holdout) contra la que comparar modelos más complejos que incorporen ubicación exacta, estado o fotos.
- Análisis de sensibilidad por tamaño y dormitorios: el modelo captura bien el escalado del precio con los metros cuadrados y el número de habitaciones, útil para estudiar elasticidades por segmento.
- Investigación académica sobre precios de alquiler y venta en Latinoamérica: al estar bajo CC BY 4.0 y con métricas por corte (alquiler, venta, tipo, habitaciones, tamaño), es citable y reutilizable en estudios comparativos.
- Generación de informes automatizados: puede alimentar tablas de precios de referencia por segmento para portales inmobiliarios o boletines periódicos, siempre que se presenten como referencia y no como tasación.

## Benchmarks y rendimiento

Resultados en el holdout por ciudad (mdape = error porcentual absoluto mediano; ±10 y ±25 indican el porcentaje de predicciones dentro de ese margen):

| Corte | n | mdape modelo | mdape ingenua | ±10 % modelo | ±10 % ingenua | ±25 % modelo | ±25 % ingenua |
|---|---|---|---|---|---|---|---|
| Todo | 3.422 | 8,4 % | 23,5 % | 56 % | 28 % | 85 % | 52 % |
| Alquiler | 1.184 | 5,3 % | 25,0 % | 72 % | 26 % | 92 % | 50 % |
| Venta | 2.238 | 11,0 % | 22,8 % | 47 % | 29 % | 81 % | 54 % |
| Por tipo | 1.016 | 9,7 % | 10,7 % | 52 % | 47 % | 82 % | 71 % |
| Por habitaciones | 1.376 | 8,1 % | 25,9 % | 57 % | 23 % | 87 % | 48 % |
| Por tamaño | 1.030 | 7,9 % | 31,8 % | 58 % | 16 % | 86 % | 39 % |

La lectura que da el propio autor es que la mayor parte de la mejora proviene de aprender cómo escalan el tamaño y el número de habitaciones respecto al promedio del lugar; en tipo de inmueble la mejora frente a la referencia ingenua es pequeña (9,7 % frente a 10,7 % de mdape), y en venta el error mediano sigue siendo alto (≈ 11 %).

## Requisitos de hardware

- Inferencia en CPU: al ser un LightGBM de 800 árboles, la inferencia es prácticamente instantánea en cualquier CPU moderna y no requiere GPU.
- VRAM estimada: 0 GB en GPU; el modelo y la tabla de referencia caben holgadamente en memoria RAM (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no aplica; no se necesita A100, H100 ni RTX 4090.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos y entornos serverless.
- Opciones de despliegue: Python con `lightgbm`, `pandas` y `pyarrow`; el propio repo incluye `predict.py` y `reference_medians.parquet`. No requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados de forma explícita; por la naturaleza del modelo (árboles poco profundos y una sola pasada), la latencia esperada es de milisegundos por predicción en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aptologia/estimador-precio-vivienda-latam | LightGBM tabular | no disponible | no aplica | mdape 8,4 % en holdout por ciudad | CC BY 4.0 | Hugging Face |
| Mediana del barrio o ciudad sin ajustar | Línea base estadística | no aplica | no aplica | mdape 23,5 % en el mismo holdout | no aplica | cálculo directo |
| Modelos de tasación con ubicación exacta (p. ej. Zillow Zestimate, Idealista) | Propietarios, no públicos | no disponible | no disponible | no disponible públicamente | propietaria | servicios cerrados |
| Modelos de regresión tabular genéricos (XGBoost, CatBoost) sobre los mismos datos | Gradient boosting | no disponible | no aplica | no disponible (no hay resultados publicados para esta tarea) | según implementación | librerías open source |

No se dispone de comparaciones publicadas con otros modelos abiertos específicos de precios de vivienda en Latinoamérica; la referencia más directa que aporta el autor es la mediana sin ajustar.

## Limitaciones y advertencias

- No estima el precio de un inmueble concreto: no usa ubicación exacta, estado de conservación, planta ni fotos, y no predice precios futuros.
- Se entrenó con medianas de precios pedidos (avisos), no con precios de cierre de transacción, por lo que puede sobreestimar el precio efectivo de venta.
- Una sola edición de datos (2026-12): no captura la evolución temporal del mercado.
- Países con pocos avisos tienen estimaciones débiles, y las medianas de segmentos con n pequeño son ruidosas; ese ruido forma parte del error medido.
- El error en venta es notablemente mayor que en alquiler (mdape ≈ 11 % frente a 5,3 %), y la mejora frente a la referencia ingenua es pequeña para el tipo de inmueble.
- Los nombres de ciudad deben coincidir exactamente con `reference_medians.parquet`; no hay normalización de cadenas documentada.
- Debe usarse como referencia orientativa, no como tasación profesional ni como base para decisiones financieras sin validación adicional.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que citar a Aptología y respetar los términos de los datasets de origen.
- Riesgo de alucinación no aplica en el sentido de los modelos generativos, pero sí existe riesgo de predicciones poco fiables fuera del dominio cubierto (ciudades o segmentos no presentes en la referencia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aptologia/estimador-precio-vivienda-latam
- Catálogo de estudios de Aptología: https://www.aptologia.com/estudios/catalogo
- Colección de datasets estrella: https://huggingface.co/collections/aptologia/datasets-estrella-de-vivienda-de-aptologia-6b1706d997fe91bcc1aaf76f
- Colección de benchmarks: https://huggingface.co/collections/aptologia/benchmarks-de-vivienda-de-aptologia-6b1706d8172c86ff9f5a7115
- Space de demostración: https://huggingface.co/spaces/aptologia/cuanto-cuesta-vivir-en
- Dataset de alquiler: https://huggingface.co/datasets/aptologia/precios-alquiler-vivienda-22-paises
- Dataset de venta: https://huggingface.co/datasets/aptologia/precios-venta-vivienda-22-paises
