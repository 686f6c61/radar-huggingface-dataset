# Abhiram393/hybrid-ids

## Resumen

"hybrid-ids" es un artefacto publicado en Hugging Face por Abhiram393 (Abhiram Kasani, Saginaw Valley State University) que contiene un prototipo de sistema de deteccion de intrusiones en red (IDS) basado en el dataset UNSW-NB15. No es un modelo de lenguaje ni una red neuronal: el repositorio se etiqueta con `joblib`, lo que indica que los pesos se serializan como modelos clasicos de scikit-learn. La model card describe una aplicacion Gradio que combina Random Forest e Isolation Forest en un modelo hibrido para clasificacion binaria de trafico de red y deteccion de anomalias.

El interes del artefacto es limitado para la comunidad de IA generativa: se trata de un trabajo academico orientado a ciberseguridad, con un tamano de repositorio practicamente nulo (0.0 GB reportados) y sin descargas ni likes en el momento de la consulta. No hay informacion sobre arquitectura transformer, parametros, contexto ni cuantizacion, porque el objeto no es un modelo fundacional sino un conjunto de clasificadores tabulares entrenados sobre caracteristicas de flujo de red.

La relevancia actual es, por tanto, la de un ejemplo docente de pipeline de deteccion de intrusiones con metricas declaradas (recall del 98,19% y F1 del 87,58%), util como referencia metodologica pero no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble hibrido de Random Forest e Isolation Forest (modelos clasicos de machine learning, no red neuronal) |
| Parametros totales | no disponible (no aplica; modelos basados en arboles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular por flujo de red) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El sistema combina dos enfoques clasicos de aprendizaje automatico supervisado y no supervisado. Por un lado, un Random Forest actua como clasificador binario de intrusion (trafico normal frente a ataque) sobre las caracteristicas del dataset UNSW-NB15. Por otro, un Isolation Forest detecta anomalias sin etiquetas, lo que permite senalar flujos atipicos que el clasificador supervisado podria pasar por alto. La model card menciona que tambien se exploraron Regresion Logistica y XGBoost como alternativas, y que el modelo hibrido final se selecciono por su recall elevado.

No se especifica el numero de arboles, la profundidad, el esquema de agregacion de las dos salidas ni el procedimiento exacto de entrenamiento (particion train/test, validacion, balanceo de clases). Tampoco se documenta el preprocesado de las 49 caracteristicas tipicas de UNSW-NB15 ni si se aplico ingenieria de caracteristicas. Toda esta informacion falta en la model card y no puede inferirse del repositorio, cuyo tamano reportado es de 0.0 GB.

## Capacidades

- Clasificacion binaria de trafico de red como normal o intruso a partir de un CSV de flujos.
- Deteccion de anomalias no supervisada mediante Isolation Forest.
- Analisis de trafico en formato CSV dentro de una interfaz Gradio.
- Descarga de resultados de prediccion desde la aplicacion.
- Comparacion de metricas de rendimiento entre los modelos explorados.
- No soporta generacion de texto, razonamiento, codigo, vision, audio ni tool calling.
- No dispone de capacidades multilingues ni de modo de razonamiento extendido.

## Casos de uso

- Docencia en ciberseguridad: el prototipo sirve para ilustrar en clase como se combina un clasificador supervisado con un detector de anomalias sobre UNSW-NB15, con metricas reproducibles y una demo Gradio.
- Analisis exploratorio de capturas de red: un investigador puede cargar un CSV de flujos y obtener etiquetas binarias para comparar con sus propios metodos, aunque el recall alto y el FPR del 31,90% limitan su valor diagnostico.
- Referencia para construir un pipeline IDS propio: el codigo y la estructura del repositorio pueden servir de plantilla para sustituir los modelos por alternativas mas modernas (XGBoost, redes profundas) manteniendo la interfaz de carga de CSV.
- Deteccion de anomalias en entornos controlados: el Isolation Forest puede emplearse para marcar flujos atipicos en un laboratorio aislado, sin exponerlo a trafico real de produccion.
- Comparacion de algoritmos: util para evaluar la compensacion entre recall y falsos positivos al pasar de Random Forest a XGBoost o al hibrido, tal como documenta la model card.
- Prototipado rapido de interfaces: la app Gradio con descarga de resultados puede reutilizarse como esqueleto para demos de otros clasificadores tabulares.

## Benchmarks y rendimiento

Resultados declarados por el autor para el modelo hibrido sobre el conjunto de test de UNSW-NB15:

| Metrica | Valor |
|---|---:|
| Accuracy | 84,67% |
| Precision | 79,04% |
| Recall | 98,19% |
| F1 Score | 87,58% |
| False Positive Rate | 31,90% |

La model card indica ademas que XGBoost obtuvo el mejor F1 en test, aunque no se proporcionan las cifras concretas de XGBoost, Random Forest, Regresion Logistica ni Isolation Forest por separado. No hay comparacion con modelos de referencia publicados sobre UNSW-NB15.

## Requisitos de hardware

- Al tratarse de modelos de arboles serializados con joblib, la inferencia es viable en CPU sin GPU.
- VRAM estimada: 0 GB; no requiere GPU.
- Memoria RAM: previsiblemente inferior a 1 GB para cargar los modelos y procesar CSVs de tamano moderado, aunque no se documenta el tamano exacto de los artefactos.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo de consumo, incluidos portatiles de gama baja y entornos gratuitos de Hugging Face Spaces.
- Opciones de despliegue: aplicacion Gradio (sdk_version 6.33.0, Python 3.13) o ejecucion directa con scikit-learn y joblib.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | Recall | F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| hybrid-ids (este) | Random Forest + Isolation Forest | UNSW-NB15 | 98,19% | 87,58% | no disponible | Hugging Face, 0 descargas |
| XGBoost (mismo estudio) | Gradient boosting | UNSW-NB15 | no disponible | mejor F1 segun el autor, sin cifra | no disponible | no publicado como artefacto |
| Random Forest (mismo estudio) | Bagging de arboles | UNSW-NB15 | no disponible | no disponible | no disponible | no publicado como artefacto |

No se dispone de datos suficientes para comparar con IDS publicados de referencia sobre UNSW-NB15, por lo que la comparativa externa se considera no disponible.

## Limitaciones y advertencias

- El propio autor califica la aplicacion como prototipo educativo offline, no apta para produccion.
- Tasa de falsos positivos del 31,90%, muy alta para un despliegue real: casi un tercio de los flujos normales se marcarian como intrusos.
- El modelo hibrido no es el de mejor F1; XGBoost supero su F1 en test, por lo que la eleccion del hibrido responde al recall, no al equilibrio global.
- Ausencia total de licencia declarada: no se puede asumir permiso para uso comercial ni redistribucion.
- Sin informacion sobre sesgos, procedencia exacta de los datos de entrenamiento ni particion train/test, lo que impide evaluar fugas de datos.
- Dependencia de un unico dataset (UNSW-NB15), con posible sobreajuste a su distribucion y escasa generalizacion a trafico real.
- No procesa lenguaje natural ni dispone de contexto conversacional; no es un modelo de IA generativa.
- El repositorio reporta 0.0 GB, lo que sugiere que los artefactos joblib podrian no estar efectivamente subidos o son de tamano despreciable; conviene verificar la integridad antes de usarlo.
- Sin mantenimiento documentado ni comunidad (0 descargas, 0 likes).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abhiram393/hybrid-ids
- Dataset UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- Referencia citada por el autor: https://github.com/fahadqaseem/intelligent-ids
