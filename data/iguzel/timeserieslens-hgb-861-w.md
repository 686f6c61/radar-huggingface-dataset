# iguzel/TimeSeriesLens-HGB-861-W

## Resumen

TimeSeriesLens HGB-861-W es un conjunto de ocho clasificadores binarios basados en histogram gradient boosting (HGB) de scikit-learn, publicados por el autor iguzel bajo licencia MIT. El repositorio contiene un clasificador por cada patron que puede aparecer de forma simultanea en una serie temporal: tendencia estocastica (S), volatilidad condicional (V), tendencia lineal (T), inversion de tendencia (R), cambio de media (M), cambio de varianza (Q), anomalia puntual (P) y anomalia colectiva (C).

El modelo no opera sobre la serie bruta, sino sobre un vector de 861 caracteristicas: 771 extraidas con TSFresh tras estandarizar la serie y 90 derivadas de analisis topologico de datos (TDA). Cada clasificador espera una fila de 861 valores en el orden definido en `manifest.json` y devuelve una puntuacion sin calibrar que indica el soporte de ese patron a lo largo de la serie. El pipeline declarado en el Hub es `tabular-classification` y los pesos se distribuyen en formato joblib (pickle).

Su relevancia es limitada pero concreta: se trata de una implementacion local y ligera, orientada a la deteccion exploratoria de no estacionariedad y anomalias en series de exactamente 500 observaciones equiespaciadas, finitas y con varianza no nula. No es un modelo de lenguaje ni una red neuronal, sino una bateria de arboles de gradiente entrenada sobre datos simulados, pensada para ejecutarse en CPU sin dependencias de aceleracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ocho clasificadores binarios de histogram gradient boosting (scikit-learn) sobre caracteristicas tabulares |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 500 observaciones -> 861 caracteristicas |
| Tipos de cuantizacion | ninguno; pesos serializados con joblib (pickle), sin cuantizacion neuronal |
| Idiomas soportados | no disponible (entrada numerica, sin texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`S.joblib`, `V.joblib`, `T.joblib`, `R.joblib`, `M.joblib`, `Q.joblib`, `P.joblib`, `C.joblib`) |

## Arquitectura y entrenamiento

Cada uno de los ocho archivos contiene un estimador de gradient boosting basado en histogramas de scikit-learn, cargado como diccionario con la clave `model`. La entrada no es la serie temporal sino un vector de 861 caracteristicas: 771 calculadas con TSFresh sobre la serie estandarizada y 90 calculadas mediante tecnicas de analisis topologico de datos. Cada clasificador puntua un patron distinto y las puntuaciones son independientes entre si, de modo que varios patrones pueden obtener valores altos simultaneamente en la misma serie.

El entrenamiento se realizo con 108.000 series simuladas procedentes de las fuentes D42sp, D2027sp y MixSP2033. Todas las dianas usan balanceo de clases. En el caso de los patrones R (inversion de tendencia), M (cambio de media), Q (cambio de varianza), P (anomalia puntual) y C (anomalia colectiva), los ejemplos positivos tambien se balancean entre eventos tempranos, intermedios y tardios. Los pesos del modelo se publican con licencia MIT y el codigo de investigacion asociado es independiente de los modelos evaluados en el articulo.

## Capacidades

- Clasificacion multilabel de ocho patrones en series temporales: tendencia estocastica, volatilidad condicional, tendencia lineal, inversion de tendencia, cambio de media, cambio de varianza, anomalia puntual y anomalia colectiva.
- Puntuacion independiente por patron, permitiendo combinaciones simultaneas de varios de ellos.
- Extraccion implicita de caracteristicas mediante TSFresh (771 caracteristicas) y TDA (90 caracteristicas), sin necesidad de definir manualmente las metricas.
- Ejecucion local en CPU con Python 3.11 y scikit-learn 1.9.1, sin GPU.
- No soporta tool calling, agentes, generacion de texto, vision, audio ni razonamiento conversacional.
- No soporta idiomas ni entrada textual: la entrada es exclusivamente numerica.
- Detecta patrones a lo largo de la serie, pero no localiza los instantes concretos de los eventos.

## Casos de uso

- Monitorizacion exploratoria de series financieras: las puntuaciones de V (volatilidad condicional) y Q (cambio de varianza) permiten marcar ventanas de 500 observaciones con posible regimen de volatilidad alterado antes de aplicar modelos econometricos mas costosos.
- Control de calidad en sensores industriales: las puntuaciones de P y C (anomalias puntuales y colectivas) sirven como filtro de primera pasada sobre telemetria de 500 muestras equiespaciadas, reduciendo el volumen que llega a revisores humanos.
- Deteccion de cambios de regimen en metricas de producto: los clasificadores M y Q identifican series de 500 puntos con desplazamientos de media o varianza, utiles para lanzar analisis de causa raiz tras despliegues.
- Preprocesado para pipelines de forecasting: las puntuaciones de S, T y R informan si conviene desestacionalizar, diferenciar o aplicar modelos con tendencia antes del entrenamiento predictivo.
- Investigacion en no estacionariedad: las 861 caracteristicas combinadas con TDA y TSFresh permiten estudiar que descriptores se asocian a cada patron, en linea con el articulo y el codigo de investigacion referenciados.
- Filtrado previo en conjuntos de datos etiquetados por humanos: al ser modelos ligeros y locales, se pueden aplicar para descartar series sin patrones evidentes o priorizar la revision manual de las puntuaciones mas altas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: los ocho estimadores son modelos de boosting sobre 861 caracteristicas y se ejecutan sin GPU. No se publican mediciones de latencia ni throughput.
- VRAM estimada: 0 GB; el flujo de trabajo es exclusivamente de CPU con scikit-learn y joblib.
- GPU recomendadas: no aplica; no hay soporte CUDA ni requisitos de aceleracion.
- Compatibilidad con GPU de consumo: no aplica, el modelo cabe en cualquier maquina con Python 3.11.
- Opciones de despliegue: carga directa con `joblib.load` y ejecucion con Python 3.11 y scikit-learn 1.9.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de arboles.
- El cuello de botella practico no es el modelo sino el calculo de las 861 caracteristicas (TSFresh + TDA) por cada serie de entrada; no se proporcionan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Patrones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeSeriesLens HGB-861-W | HGB sobre 861 caracteristicas | 500 observaciones -> 861 caracteristicas | 8 patrones binarios | MIT | Hugging Face + GitHub |
| TimeSeriesLens (codigo del articulo) | Modelos evaluados en el articulo, no incluidos | no disponible | no disponible | no disponible | Repositorio de investigacion |
| TSFresh + clasificador generico | Feature engineering + estimador | Serie temporal | Definidos por el usuario | BSD-3 (TSFresh) | PyPI |
| Modelos de deteccion de anomalias genericos | Boosting o redes sobre series | Serie temporal | Binario anomalia/no anomalia | Variable | Variable |

No se dispone de otros modelos comparables evaluados en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son no calibradas: no deben interpretarse como probabilidades.
- Los modelos no localizan eventos en el tiempo, solo indican soporte del patron a lo largo de toda la serie.
- No pueden establecer estacionariedad ni sustituir pruebas estadisticas formales.
- La entrada debe ser exactamente de 500 observaciones equiespaciadas, finitas y con varianza no nula; otras longitudes o series degeneradas no estan soportadas.
- El orden de las 861 caracteristicas esta fijado por `manifest.json`; cambiar el orden invalida las predicciones.
- Se desconoce el comportamiento tras ajuste estacional.
- Las tasas de falsas alarmas y el rendimiento en datos reales no han sido validados de forma independiente.
- Los clasificadores son exploratorios y se entrenaron por separado de los modelos evaluados en el articulo, por lo que sus resultados no respaldan directamente las conclusiones de la publicacion.
- Los archivos joblib usan pickle: solo deben cargarse archivos de confianza y verificarse las sumas SHA-256 publicadas antes de la carga.
- Sesgos conocidos: el entrenamiento depende de series simuladas (D42sp, D2027sp y MixSP2033) con balanceo de clases y de posiciones de evento, lo que puede no reflejar la distribucion de series reales.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos se distribuyen sin garantia y los archivos requieren verificacion manual de integridad.

## Enlaces

- Hugging Face: https://huggingface.co/iguzel/TimeSeriesLens-HGB-861-W
- Repositorio principal: https://github.com/ismailguzel/TimeSeriesLens
- Checksums de los modelos: https://github.com/ismailguzel/TimeSeriesLens/blob/main/model-checksums.json
- Dependencias: https://github.com/ismailguzel/TimeSeriesLens/blob/main/requirements.txt
- Codigo de investigacion: https://github.com/ismailguzel/tda-nonstationarity-code
- Datos del estudio: https://doi.org/10.5281/zenodo.25496345
- Licencia de los pesos: https://huggingface.co/iguzel/TimeSeriesLens-HGB-861-W/blob/main/LICENSE
