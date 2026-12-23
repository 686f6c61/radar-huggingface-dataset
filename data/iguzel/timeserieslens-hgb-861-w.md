# iguzel/TimeSeriesLens-HGB-861-W

## Resumen

TimeSeriesLens-HGB-861-W es un paquete de ocho clasificadores de gradient boosting sobre histogramas (HistGradientBoostingClassifier de scikit-learn) entrenados para clasificar una única serie temporal de exactamente 500 observaciones equiespaciadas. Cada clasificador detecta un patron distinto: tendencia estocastica (S), volatilidad condicional (V), tendencia lineal (T), reversion de tendencia (R), cambio de media (M), cambio de varianza (Q), anomalia puntual (P) y anomalia colectiva (C). Lo publica el usuario de Hugging Face iguzel, dentro del proyecto TimeSeriesLens, y se distribuye como ficheros joblib de sklearn.

El modelo no es una red neuronal ni un transformer: es un conjunto de estimadores tabulares que operan sobre un vector de 861 caracteristicas (771 de TSFresh y 90 de analisis topologico de datos) extraido de la serie por la aplicacion TimeSeriesLens. El repo pesa 0,0 GB y no incluye datos de entrenamiento; el entrenamiento se realizo con 108.000 series sinteticas de los generadores D42sp, D2027sp y MixSP2033.

Su relevancia es practica para investigadores que quieran un baseline ligero y reproducible de deteccion de no estacionariedad y anomalias en series de 500 puntos, con inferencia en CPU y sin dependencias de GPU. El autor lo limita explicitamente a uso exploratorio: las salidas son puntuaciones sin calibrar para la serie completa y no localizan eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre histogramas (scikit-learn HistGradientBoostingClassifier), 8 clasificadores independientes |
| Parametros totales | No disponible (arbolesdecision; no se publica numero de arboles, profundidad ni conteo de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de exactamente 500 observaciones equiespaciadas, vectorizada a 861 caracteristicas |
| Tipos de cuantizacion | No aplica; se distribuye en joblib (pickle), sin cuantizacion |
| Idiomas soportados | No aplica (modelo numerico, sin componente de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | joblib (serializacion pickle de un diccionario con la clave "model") |

## Arquitectura y entrenamiento

Cada fichero (`S`, `V`, `T`, `R`, `M`, `Q`, `P`, `C`) contiene un diccionario con un estimador HistGradientBoostingClassifier ajustado bajo la clave `model`. La entrada no es la serie cruda, sino un vector de 861 caracteristicas en el orden definido por el manifiesto del proyecto: 771 caracteristicas de TSFresh y 90 caracteristicas topologicas. El preprocesado y la extraccion de caracteristicas los realiza la aplicacion TimeSeriesLens; los ficheros publicados solo contienen los clasificadores ya entrenados.

El conjunto de entrenamiento consta de 108.000 series sinteticas generadas con D42sp, D2027sp y MixSP2033. Todas las clases estan balanceadas. Para los patrones R, M, Q, P y C, los ejemplos positivos se ponderan ademas para equilibrar eventos tempranos, intermedios y tardios. El entorno de referencia indicado por el autor es Python 3.11 y scikit-learn 1.9.1. Los clasificadores de este paquete se entrenaron por separado para uso interactivo, sobre series simuladas adicionales con posiciones de evento variadas, y no son los modelos evaluados en el articulo asociado al proyecto.

## Capacidades

- Clasificacion multilabel de una serie temporal de 500 puntos en ocho patrones: tendencia estocastica, volatilidad condicional, tendencia lineal, reversion de tendencia, cambio de media, cambio de varianza, anomalia puntual y anomalia colectiva.
- Extraccion implicita de caracteristicas estadisticas, de dominio frecuencial y topologicas mediante la vectorizacion previa de 861 dimensiones.
- Clasificacion tabular pura: cada salida es una puntuacion independiente por patron para la serie completa.
- Inferencia en CPU con dependencias minimas (Python, scikit-learn, joblib, huggingface_hub).
- No incluye generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni capacidades de agentes.
- Sin soporte de conversacion ni de contexto variable: la entrada debe tener exactamente 500 observaciones equiespaciadas.
- No proporciona localizacion temporal de eventos, test de estacionariedad ni probabilidades calibradas.

## Casos de uso

- Control de calidad en sensores industriales: sobre ventanas de 500 lecturas de un sensor, el clasificador P o C marca posibles anomalias puntuales o colectivas antes de escalar a un sistema de alarmas, con la ventaja de ejecutarse en CPU en el propio gateway.
- Monitorizacion de telemetria de servidores: el clasificador M o Q detecta cambios de media o de varianza en una metrica (latencia, consumo) en una ventana de 500 muestras, como senal previa a un diagnostico mas profundo.
- Analisis exploratorio de series financieras sinteticas o de investigacion: los clasificadores T, S y V sirven para etiquetar rapidamente regimenes de tendencia y volatilidad en conjuntos de datos de estudio.
- Conjuntos de datos de experimentos fisicos: con 500 puntos por ensayo, el paquete permite filtrar series con reversion de tendencia (R) o cambio de media (M) antes de aplicar modelos estadisticos que asumen estacionariedad.
- Docencia y prototipado de TDA: el vector de 861 caracteristicas (TSFresh mas topologia) sirve como ejemplo reproducible de pipeline de caracteristicas tabulares para series temporales, util en asignaturas de aprendizaje automatico.
- Benchmarks de referencia en investigacion: como baseline ligero de clasificacion de no estacionariedad para comparar contra metodos basados en deep learning antes de invertir en entrenamiento con GPU.
- Filtrado previo en pipelines de etiquetado: integrar los ocho clasificadores como etapa de cribado en un pipeline de MLOps para priorizar que series requieren revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se hace ninguna afirmacion comparativa de rendimiento para este paquete y que estos clasificadores no son los evaluados en el articulo asociado.

## Requisitos de hardware

- Inferencia en CPU exclusivamente; no requiere GPU ni VRAM dedicada.
- Consumo de memoria estimado bajo (repo de 0,0 GB; cada fichero joblib contiene un estimador de arboles sobre 861 caracteristicas), aunque no se publican cifras exactas de RAM ni de tamano por fichero.
- Cabe en cualquier maquina con Python 3.11 y scikit-learn 1.9.1, incluidos portatiles y contenedores de baja capacidad.
- Opciones de despliegue: carga directa con `huggingface_hub.hf_hub_download` y `joblib.load`, o integracion dentro de la aplicacion TimeSeriesLens. No aplica vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput no disponibles; al ser un modelo de arboles sobre 861 caracteristicas, se espera del orden de milisegundos por serie en CPU, pero el dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TimeSeriesLens-HGB-861-W (este) | Gradient boosting tabular (8 clasificadores) | 500 observaciones, 861 caracteristicas | No disponible | Hugging Face, joblib | Uso exploratorio, sin localizacion de eventos |
| Modelos de la aplicacion TimeSeriesLens (no publicados como repo) | No disponible | No disponible | No disponible | No disponible | El autor indica que los clasificadores del articulo difieren de este paquete |
| Alternativas de deteccion de anomalias en series (por ejemplo, Isolation Forest o STL residual) | Estadistico / no supervisado | Serie completa | Variable | Implementaciones en scikit-learn y librerias estadisticas | No hay comparativa publicada con este paquete; no disponible |

No se dispone de datos publicados para una comparativa numerica con modelos equivalentes.

## Limitaciones y advertencias

- Uso exploratorio exclusivamente: las salidas son puntuaciones sin calibrar para la serie completa, no probabilidades del mundo real.
- No localiza eventos: indica si un patron esta presente en la serie, no en que indice temporal ocurre.
- No establece estacionariedad ni sustituye a tests estadisticos formales.
- La tasa de falsas alarmas, la generalizacion a datos reales y el comportamiento tras ajuste estacional no han sido validados de forma independiente.
- Entrada rigida: exactamente 500 observaciones equiespaciadas y vector de 861 caracteristicas en el orden del manifiesto; cualquier desviacion invalida la inferencia.
- Entrenado solo con series sinteticas (D42sp, D2027sp, MixSP2033); el dominio real puede diferir de forma sustancial.
- Licencia no disponible: no puede asumirse permiso de uso comercial. Conviene contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de seguridad en la carga: los ficheros joblib usan pickle; cargar solo desde fuentes de confianza y verificar los checksums fijados en la aplicacion TimeSeriesLens.
- Dependencia de version: Python 3.11 y scikit-learn 1.9.1; otras versiones pueden romper la deserializacion del estimador.
- No se incluyen datos de entrenamiento en el repositorio, lo que limita la reproducibilidad completa del ajuste.
- Los clasificadores de este paquete no son los evaluados en el articulo del proyecto; sus resultados no deben compararse con los reportados alli.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iguzel/TimeSeriesLens-HGB-861-W
- Aplicacion TimeSeriesLens: https://github.com/ismailguzel/TimeSeriesLens
- Codigo de investigacion: https://github.com/ismailguzel/tda-nonstationarity-code
- Datos de investigacion archivados: https://doi.org/10.5281/zenodo.25496345
