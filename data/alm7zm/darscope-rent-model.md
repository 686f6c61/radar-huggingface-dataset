# alm7zm/darscope-rent-model

## Resumen

DarScope rent model es un modelo de regresion tabular publicado por el usuario alm7zm en Hugging Face. Se trata de una regresion Ridge implementada con scikit-learn que predice el alquiler anual en riyales saudies (SAR) de villas y duplex en cuatro ciudades de Arabia Saudi: Riad, Yeda, Dammam y Al Khobar. No es un modelo de lenguaje ni una red neuronal: es un pipeline clasico de preprocesamiento (codificacion one-hot, target encoding y escalado) seguido de una regresion lineal regularizada que opera sobre 29 caracteristicas derivadas de anuncios inmobiliarios.

El modelo resuelve un problema muy concreto: estimar un precio de alquiler orientativo a partir de atributos estructurados de una vivienda (ciudad, distrito, superficie, antiguedad, numero de habitaciones y banos, 13 comodidades y dos palabras clave extraidas de la descripcion en arabe). Su relevancia no reside en la sofisticacion arquitectonica, sino en la rigorosidad metodologica: el autor documenta explicitamente la eliminacion de duplicados (cerca del 60 % de las filas eran copias del mismo anuncio), un split por hash de los hechos de cada vivienda para evitar fugas de datos y una validacion cruzada agrupada de 5 pliegues.

El resultado es un artefacto pequeno (un JSON de 10 KB con un `predict.py` sin dependencias, mas el pipeline de scikit-learn en formato joblib) entrenado sobre 1.418 viviendas tras la limpieza del dataset publico Saudi Arabia Real Estate (AQAR) de Kaggle. La licencia CC-BY-4.0 permite uso comercial con atribucion. Es, en definitiva, un ejemplo de buenas practicas en modelado tabular de bajo perfil, mas que un modelo de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion Ridge (lineal regularizada) sobre pipeline de preprocesamiento scikit-learn (`OneHotEncoder` + `TargetEncoder` + `StandardScaler` + `TransformedTargetRegressor` log/exp) |
| Parametros totales | No disponible (modelo lineal; los coeficientes caben en un JSON de 10 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 29 caracteristicas, no secuencial) |
| Tipos de cuantizacion | No aplica (coeficientes en coma flotante; el JSON de 10 KB es la representacion mas compacta) |
| Idiomas soportados | Arabe y ingles (para los campos de texto de entrada: descripcion y nombres de distrito) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (`rent-model.json`, 10 KB) y joblib/pickle (`rent-model.joblib`, scikit-learn 1.7.2) |

## Arquitectura y entrenamiento

El modelo es una regresion Ridge con `alpha=1` envuelta en un `TransformedTargetRegressor` que aplica logaritmo al objetivo y exponencial a la prediccion, de modo que el modelo opera en escala logaritmica del alquiler. La entrada son 29 caracteristicas: ciudad, orientacion de fachada y tipo de vivienda codificadas one-hot; distrito (dentro de su ciudad) codificado por target encoding con suavizado hacia la media para distritos poco frecuentes; y 25 variables numericas escaladas, entre ellas el logaritmo de la superficie, la superficie por dormitorio y el recuento de comodidades. El texto en arabe de la descripcion se normaliza y se usa para extraer dos indicadores binarios (presencia de anexo, `ملحق`, y de escalera interior, `درج داخلي`) y para detectar filas invalidas.

El entrenamiento parte del dataset publico Saudi Arabia Real Estate (AQAR) de Kaggle, con 3.718 filas originales. Tras eliminar duplicados (alrededor del 60 % de las filas eran copias del mismo anuncio) y aplicar seis reglas de limpieza derivadas de la lectura de los anuncios (precios mensuales, diarios o semanales; apartamentos y plantas individuales; oficinas y villas de hotel; anuncios de venta; superficies y precios imposibles), quedan 1.418 viviendas. El split reserva una de cada cinco viviendas mediante un hash de sus hechos, de modo que las copias de una misma vivienda nunca caen en lados distintos; todas las decisiones de diseno se tomaron con validacion cruzada agrupada de 5 pliegues sobre las 1.114 viviendas restantes, y el conjunto de test se uso una sola vez. El modelo final se reajusto sobre las 1.418 viviendas despues de la evaluacion.

## Capacidades

- Prediccion del alquiler anual en SAR de villas y duplex en Riad, Yeda, Dammam y Al Khobar.
- Procesamiento de entrada tabular estructurada: ciudad, distrito, orientacion de fachada, tipo, superficie en m², antiguedad, dormitorios, banos, salones y 13 comodidades (cocina, garaje, habitacion de conductor, habitacion de servicio, amueblado, aire acondicionado, azotea, piscina, patio delantero, sotano, escaleras, ascensor, chimenea).
- Extraccion de dos indicadores a partir de texto libre en arabe (anexo y escalera interior) con normalizacion previa.
- Target encoding de distritos con suavizado hacia la media para distritos poco vistos (conoce 203 distritos).
- Inferencia sin dependencias externas mediante `predict.py` y el JSON de 10 KB, o mediante el pipeline de scikit-learn en joblib.
- Validacion de rango de superficie: devuelve `None` fuera del intervalo de 100 a 1.652 m².
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Sugerencia de alquiler en una aplicacion de gestion de alquileres: DarScope, la aplicacion web del equipo del autor, usa este modelo para proponer un precio orientativo cuando el usuario introduce las caracteristicas de una vivienda. Es adecuado por su ligereza (10 KB) y su inferencia instantanea sin GPU.
- Herramienta de estimacion rapida para agentes inmobiliarios en Arabia Saudi: un comercial puede introducir ciudad, distrito, superficie y comodidades y obtener en milisegundos una cifra de referencia en SAR para contrastar con el precio pedido por el propietario.
- Filtro de anuncios anomalos: dado que el modelo predice el alquiler esperado a partir de los atributos, se puede comparar con el precio publicado y marcar anuncios con desviaciones grandes (por ejemplo, mas alla del 50 %) para revision manual, usando el umbral de error documentado (23,1 % de MAPE) como referencia.
- Prototipado y ensenanza de buenas practicas de ML tabular: el repositorio documenta deduplicacion, split por hash, validacion cruzada agrupada y metricas en unidades reales; sirve como plantilla para proyectos de regresion con datos de anuncios clasificados.
- Integracion en un backend ligero o en el navegador: al no requerir scikit-learn ni GPU, el JSON y `predict.py` pueden ejecutarse en un servidor sin dependencias pesadas o incluso en un entorno JavaScript equivalente, lo que facilita desplegarlo en una demo tipo Hugging Face Space.
- Analisis exploratorio del mercado de alquiler 2021 en las cuatro ciudades: los coeficientes del modelo y el target encoding de distritos permiten estudiar que atributos (superficie, comodidades, distrito) empujan el precio al alza o a la baja, con la cautela de que se trata de precios pedidos, no de contratos firmados.
- Generacion de datos sinteticos de referencia para pruebas: el modelo puede usarse para rellenar valores de alquiler plausibles en entornos de desarrollo o en pruebas de integracion de una aplicacion de gestion de alquileres, siempre etiquetando claramente que son estimaciones.

## Benchmarks y rendimiento

Resultados medidos una sola vez sobre 304 viviendas reservadas del conjunto de test:

| Modelo | MAPE | Error medio en SAR | Dentro del 15 % |
|---|---|---|---|
| Este modelo (Ridge) | 23,1 % | 22.998 | 46,1 % |
| Media de Ridge y gradient boosting | 23,1 % | 22.871 | 46,4 % |
| Baseline: solo ciudad y superficie | 38,8 % | 34.562 | 24,7 % |

El gradient boosting no aporto mejora sobre la regresion Ridge, por lo que se conservo el modelo mas simple. El error asciende a aproximadamente el 32 % para distritos desconocidos (fuera de los 203 conocidos).

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en cualquier maquina, incluidos dispositivos de bajos recursos, porque el artefacto principal pesa 10 KB.
- Opciones de despliegue: `predict.py` con el JSON (sin dependencias), pipeline de scikit-learn 1.7.2 con joblib, o un Hugging Face Space (existe una demo publica).
- Latencia y throughput: no se publican cifras concretas; al tratarse de una suma ponderada de 29 caracteristicas, la latencia por prediccion es del orden de microsegundos a milisegundos en CPU, y el throughput depende unicamente del servidor de aplicaciones.
- Advertencia: el archivo joblib es un pickle y puede ejecutar codigo; cargar solo archivos de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DarScope rent model | Ridge sobre pipeline sklearn | Modelo lineal (10 KB en JSON) | No aplica (tabular) | MAPE 23,1 % en test agrupado | CC-BY-4.0 | Hugging Face, Kaggle |
| Ridge y gradient boosting promediados (mismo autor) | Ensemble | No disponible | No aplica (tabular) | MAPE 23,1 %, 22.871 SAR | No disponible | Referenciado en la model card |
| Baseline ciudad + superficie | Heuristico/lineal simple | No disponible | No aplica (tabular) | MAPE 38,8 % | No disponible | Referenciado en la model card |

No se dispone de informacion sobre otros modelos publicos comparables de prediccion de alquiler para el mercado saudita en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos son precios pedidos en anuncios de 2021, no contratos firmados; los alquileres han cambiado desde entonces y la prediccion es una sugerencia basada en el mercado de 2021, no una tasacion.
- Solo cubre villas y duplex en Riad, Yeda, Dammam y Al Khobar, con superficies entre 100 y 1.652 m²; fuera de ese rango `predict` devuelve `None`. La metrica es valida para alquileres anuales entre 10.000 y 500.000 SAR.
- Solo conoce 203 distritos; para cualquier otro usa la media de distrito y el error sube a aproximadamente el 32 %.
- Dammam y Al Khobar tienen muchos menos anuncios que Riad y Yeda, por lo que sus distritos se aprenden con menos viviendas y la estimacion es menos fiable.
- Riesgo de extrapolacion: al ser un modelo lineal, combinaciones de atributos fuera de la distribucion de entrenamiento pueden producir estimaciones poco realistas.
- Sesgo de seleccion: los anuncios publicados no representan necesariamente el universo de viviendas en alquiler; pueden sobrerrepresentar ciertos distritos, tipos de vivienda o rangos de precio.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- El archivo joblib es un pickle y puede ejecutar codigo arbitrario; cargar solo archivos de confianza.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no debe presentarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alm7zm/darscope-rent-model
- Demo (Hugging Face Space): https://huggingface.co/spaces/alm7zm/darscope-rent-model
- Modelo en Kaggle: https://www.kaggle.com/models/hussamaldossary/darscope-rent-model
- Dataset limpio en Hugging Face: https://huggingface.co/datasets/alm7zm/darscope-aqar-clean
- Notebook de limpieza en Kaggle: https://www.kaggle.com/code/hussamaldossary/darscope-aqar-clean
- Dataset original Saudi Arabia Real Estate (AQAR) en Kaggle: https://www.kaggle.com/datasets/lama122/saudi-arabia-real-estate-aqar
