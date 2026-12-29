# ElifUyr/otel-iptal-tahmini

## Resumen

`ElifUyr/otel-iptal-tahmini` es un clasificador tabular de scikit-learn entrenado para predecir, en el momento de la reserva, si un huésped cancelará su habitación. Lo ha publicado la usuaria ElifUyr como proyecto de la asignatura YBS305 (Inteligencia de negocio y minería de datos), elaborado conjuntamente con Esma, Zehra e İrem. El problema que resuelve es la sobreventa y la gestión de inventario en hoteles: anticipar el riesgo de cancelación permite ajustar política de depósitos, priorizar confirmaciones o activar listas de espera.

El modelo es una tubería de preprocesamiento (escalado y one-hot) más un `HistGradientBoostingClassifier` de scikit-learn, serializada en un único archivo `joblib`. Recibe 19 variables conocidas en el instante de la reserva y devuelve una probabilidad de cancelación, con un umbral de decisión ajustado a 0,28 (no el 0,50 por defecto). Se entrenó sobre 86.970 reservas reales de dos hoteles portugueses (2015-2017) procedentes del conjunto público Hotel Booking Demand.

Su relevancia es práctica y acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de clasificación tabular de pequeño tamaño con un pipeline reproducible (dbt, dashboard y app Streamlit públicos). Es útil como referencia metodológica de una máquina de boosting ajustada con un umbral orientado a recall, y como ejemplo de fuga de datos controlada (sin variables post-reserva ni país del huésped).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de gradient boosting de árboles (`HistGradientBoostingClassifier`) dentro de un `Pipeline` de scikit-learn |
| Parametros totales | No disponible (no se publica número de árboles, profundidad ni hojas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 19 variables) |
| Tipos de cuantizacion | No aplica; el artefacto se distribuye en `joblib` sin cuantizar |
| Idiomas soportados | Turco (`tr`) en documentación y etiquetas; el modelo no procesa texto libre |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `joblib` (`iptal_modeli.joblib`), más `ayarlar.json` (esquema de entrada y ajustes) y `esik.json` (umbral) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn que combina escalado y codificación one-hot de variables categóricas con un `HistGradientBoostingClassifier`, el implementación de boosting por histogramas incluida en scikit-learn. El artefacto se cargó con `scikit-learn==1.10.0`, versión exigida para abrir el `joblib` correctamente. No se especifica el número de árboles, la tasa de aprendizaje, la profundidad máxima ni la semilla empleada; la model card solo indica que hubo un ajuste de hiperparámetros frente a la configuración por defecto.

Los datos provienen del conjunto Hotel Booking Demand (Antonio, Almeida y Nunes, 2019, *Data in Brief*), con reservas de 2015-2017 de un hotel urbano y un hotel vacacional en Portugal. Tras la limpieza con dbt se obtuvieron 32.238 filas descartadas y 86.970 reservas útiles, divididas en 60 % entrenamiento, 20 % validación y 20 % test; la tasa de cancelación es del 27,3 %. Se excluyeron deliberadamente las variables que filtran el desenlace (estado final de la reserva, habitación asignada, número de modificaciones) y el país del huésped, por riesgo de discriminación. El umbral de decisión de 0,28 se fijó en la partición de validación para maximizar la detección de cancelaciones.

## Capacidades

- Clasificación binaria tabular: devuelve probabilidad de cancelación a partir de 19 variables conocidas en el momento de la reserva.
- Preprocesamiento integrado: escalado y one-hot incluidos en el mismo `Pipeline`, de modo que la inferencia acepta un `DataFrame` con los nombres de columna originales.
- Umbral configurable: el punto de operación recomendado (0,28) se distribuye aparte en `esik.json`, lo que permite recalibrar sin reentrenar.
- Salida probabilística (`predict_proba`), apta para priorizar colas por riesgo en lugar de solo etiquetar.
- Sin soporte de texto libre, visión, audio, tool calling ni razonamiento multi-paso.
- Multilingüe solo en la documentación: el modelo no procesa lenguaje natural; la única variable de texto sería el país, que se excluyó.

## Casos de uso

- Gestión de sobreventa: ordenar las reservas por probabilidad de cancelación para decidir cuántas plazas se pueden revender con seguridad. Con un recall del 70,1 % al umbral de 0,28, el hotel captura la mayoría de cancelaciones reales con una precisión del 54,8 %.
- Política de depósitos y tarifas: aplicar depósito o tarifa no reembolsable únicamente a reservas de riesgo alto, reduciendo la fricción en las de riesgo bajo. La exclusión del país del huésped evita segmentar por origen geográfico.
- Priorización de listas de espera: enviar oferta a la lista de espera cuando una reserva supera el umbral, dado que la probabilidad permite activar avisos de forma anticipada.
- Planificación de personal y ocupación: usar la probabilidad agregada por fecha para estimar ocupación esperada y ajustar turnos, con la advertencia de que el modelo se degrada con el tiempo (ROC-AUC 0,754 al predecir tras abril de 2017).
- Segmentación para marketing de retención: dirigir recordatorios o incentivos de confirmación solo a las reservas de riesgo alto, manteniendo el coste de la campaña acotado.
- Prototipado e integración en BI: los archivos `ayarlar.json` y `esik.json`, junto a la app Streamlit y el dashboard del repositorio, permiten probar el modelo en un panel de negocio sin infraestructura de GPU.
- Referencia académica de metodología: ejemplo reproducible de pipeline con dbt, control de fugas de información y ajuste de umbral para una asignatura o artículo corto de minería de datos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (17.394 reservas), con umbral 0,50 salvo indicación:

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Gradient boosting ajustado (este modelo) | 0,799 | 0,694 | 0,473 | 0,563 | 0,818 |
| Random forest | 0,800 | 0,715 | 0,445 | 0,549 | 0,816 |
| Gradient boosting por defecto | 0,798 | 0,695 | 0,464 | 0,556 | 0,812 |
| Regresión logística | 0,775 | 0,689 | 0,323 | 0,440 | 0,767 |
| Referencia (todo "no cancela") | 0,727 | 0 | 0 | 0 | 0,500 |

Con el umbral de operación de 0,28: recall 0,701, precision 0,548, F1 0,615. Validación adicional: ROC-AUC de 0,822 ± 0,006 en validación cruzada de 5 pliegues; intervalo del 95 % de 0,810-0,825 tras 1.000 remuestreos; rango de 0,819-0,826 en 5 particiones distintas; y caída a 0,754 al entrenar con datos históricos y predecir reservas posteriores a abril de 2017.

## Requisitos de hardware

- VRAM: no aplica; el artefacto es un `joblib` de clasificación tabular y se ejecuta en CPU.
- GPU: no requiere ninguna. Cualquier CPU es suficiente; no hay cifras publicadas de latencia ni throughput por fila.
- Ejecución en equipos de consumo: sí, en portátiles y máquinas sin GPU, con la única condición de instalar `scikit-learn==1.10.0`.
- Despliegue: `joblib.load` en un script o servicio Python; la propia model card incluye un ejemplo con `hf_hub_download`. No se facilitan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Coste de entrenamiento: no publicado, pero al tratarse de ~69.500 filas de entrenamiento con boosting por histogramas es asumible en minutos en una máquina convencional.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño/entrada | Rendimiento (ROC-AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ElifUyr/otel-iptal-tahmini` | Gradient boosting tabular | 19 variables | 0,818 en test; 0,754 fuera de rango temporal | CC-BY-4.0 | Hugging Face + Streamlit + GitHub |
| Regresión logística del mismo estudio | Modelo lineal | 19 variables | 0,767 | No especificada | Dentro del repositorio del proyecto |
| Random forest del mismo estudio | Ensamble de árboles | 19 variables | 0,816 | No especificada | Dentro del repositorio del proyecto |
| Otros clasificadores de cancelación hotelera públicos | No disponible | No disponible | No disponible | No disponible | No se ha identificado comparativa externa verificable |

La diferencia respecto a los otros modelos del mismo estudio es pequeña en ROC-AUC (0,002 frente a random forest), pero el boosting ajustado permite el umbral bajo de 0,28 con recall 0,701, algo que no se reporta para el resto de alternativas.

## Limitaciones y advertencias

- Deriva temporal: los datos son de 2015-2017 y de solo dos hoteles; la tasa de cancelación creció en el periodo. Al predecir después de abril de 2017 el ROC-AUC baja a 0,754, por lo que debe reentrenarse con datos recientes antes de cualquier uso real.
- Es un aviso, no una decisión: la model card prohíbe explícitamente rechazar reservas o cambiar precios basándose solo en la predicción. A 0,28, casi la mitad de las alertas son falsos positivos (precision 0,548).
- Sin parámetros publicados: no se documentan número de árboles, profundidad, aprendizaje ni semilla, lo que dificulta reproducir exactamente el entrenamiento.
- Riesgo de seguridad en la carga: los archivos `joblib` pueden ejecutar código al deserializarse; solo deben abrirse desde fuentes de confianza.
- Protección de datos: el conjunto no contiene información personal, pero el uso con datos reales de clientes exige evaluar las obligaciones de la normativa turca de protección de datos (KVKK).
- Dependencia de versión: el modelo se abre con `scikit-learn==1.10.0`; otras versiones pueden romper la compatibilidad del `joblib`.
- Sesgo geográfico controlado solo parcialmente: el país del huésped se excluyó por riesgo discriminatorio, pero variables correlacionadas (mercado, canal de distribución, tipo de depósito) pueden introducir sesgos indirectos.
- Idiomas: la documentación está en turco; no hay versión en castellano ni en inglés publicada.
- Metadatos incompletos: la ficha de Hugging Face declara 0 descargas, 0 me gusta y tamaño de repositorio 0.0 GB, y no enumera idiomas a nivel de plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElifUyr/otel-iptal-tahmini
- Aplicación en vivo (Streamlit): https://otel-iptal-tahmini.streamlit.app
- Repositorio con código, pipeline dbt y dashboard: https://github.com/iremkzlts/hotel-booking-cancellation
- Tarjeta de modelo detallada: https://github.com/iremkzlts/hotel-booking-cancellation/blob/main/model/MODEL_KARTI.md
- Conjunto de datos original: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- Artículo de referencia del conjunto de datos: Antonio, Almeida y Nunes (2019), *Data in Brief* (referencia citada en la model card; no se proporciona URL)
