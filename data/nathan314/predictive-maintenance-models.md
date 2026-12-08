# nathan314/predictive-maintenance-models

## Resumen

`nathan314/predictive-maintenance-models` es un repositorio de modelos de aprendizaje automatico supervisado orientados a la prediccion de vida util remanente (RUL, *Remaining Useful Life*) de motores de turbina. El autor, identificado como nathan314, no publica informacion biografica ni institucional, y el repositorio no declara licencia ni idiomas soportados. A pesar del nombre "models", no se trata de un modelo de lenguaje ni de una red neuronal profunda: son modelos de regresion basados en LightGBM entrenados sobre los conjuntos de datos NASA CMAPSS (Commercial Modular Aero-Propulsion System Simulation), concretamente las variantes FD001, FD002, FD003 y FD004.

El proyecto resuelve un problema clasico de mantenimiento predictivo industrial: estimar cuantos ciclos de operacion le quedan a un motor antes de fallar, a partir de series temporales multivariables de sensores. La relevancia actual reside en que el mantenimiento predictivo basado en datos reduce paradas no planificadas y costes de mantenimiento en flotas de motores, y el uso de LightGBM (arboles potenciados por gradiente) ofrece un equilibrio entre precision, velocidad de inferencia y ligereza de despliegue, con modelos por debajo de 15 MB.

El repositorio incluye ademas una aplicacion web en Streamlit para cargar ficheros de test y obtener predicciones RUL con graficos Altair, asi como un script de entrenamiento (`train_all.py`). El tamano total del repositorio es de 0,1 GB. No se dispone de informacion sobre arquitectura de red neuronal, parametros, contexto ni cuantizacion, ya que no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (arboles de decision potenciados por gradiente, GBDT) |
| Parametros totales | no disponible (no aplica; modelo basado en arboles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de series temporales) |
| Tipos de cuantizacion | no disponible (no aplica; modelos `.pkl` de LightGBM) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | `.pkl` (pickle de LightGBM) |

## Arquitectura y entrenamiento

El modelo emplea LightGBM, un algoritmo de *gradient boosting* sobre arboles de decision que crece los arboles por hojas (*leaf-wise*) con histogramas para acelerar el entrenamiento. Se trata de un enfoque de regresion supervisada: la variable objetivo es la RUL del motor, calculada a partir de los ciclos restantes hasta el fallo en los conjuntos de entrenamiento del CMAPSS. Cada subconjunto (FD001 a FD004) tiene caracteristicas distintas en cuanto a numero de condiciones operativas y modos de fallo: FD001 y FD003 tienen una condicion operativa y uno o dos modos de fallo, mientras que FD002 y FD004 presentan seis condiciones operativas y uno o dos modos de fallo, lo que incrementa la dificultad.

La model card no detalla el numero de tokens (no aplica), la composicion exacta del dataset mas alla de las referencias al CMAPSS, ni si hubo ajuste fino con RLHF/DPO (no aplica). Tampoco se especifica el preprocesado aplicado (normalizacion, seleccion de sensores, ventanas temporales) ni los hiperparametros de LightGBM. La innovacion tecnica destacable es la ligereza del despliegue: modelos de menos de 15 MB que caben en cualquier entorno, incluido GitHub, y una interfaz Streamlit que permite cambiar de subconjunto de datos y subir ficheros de test para obtener predicciones y descargar CSV.

## Capacidades

- Prediccion de vida util remanente (RUL) de motores de turbina a partir de datos de sensores del CMAPSS.
- Regresion sobre series temporales multivariables con condiciones operativas variables (FD002 y FD004).
- Soporte de cuatro subconjuntos de datos con caracteristicas distintas (FD001, FD002, FD003, FD004).
- Interfaz web interactiva (Streamlit) para carga de ficheros de test y visualizacion de predicciones con graficos Altair.
- Exportacion de resultados a CSV desde la aplicacion.
- Entrenamiento reproducible mediante `train_all.py` para regenerar los modelos `.pkl`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento (no aplica a un modelo tabular).

## Casos de uso

- Mantenimiento predictivo de flotas de motores: el modelo estima la RUL de cada motor a partir de lecturas de sensores, permitiendo programar intervenciones antes del fallo y reducir paradas no planificadas. Es adecuado por su bajo coste computacional y su entrenamiento especifico sobre CMAPSS.
- Priorizacion de inspecciones en planta: cargando los ficheros de test de un subconjunto (por ejemplo, FD002 con seis condiciones operativas), el equipo de mantenimiento puede ordenar los motores por RUL estimada y asignar recursos a los mas criticos.
- Prototipado rapido de dashboards industriales: la app Streamlit sirve como base para validar hipotesis de mantenimiento predictivo antes de invertir en infraestructura mayor, gracias a su despliegue ligero.
- Docencia y experimentacion con CMAPSS: el repositorio y el script de entrenamiento permiten reproducir el flujo completo (datos, entrenamiento, evaluacion) en un entorno academico con requisitos minimos.
- Benchmark interno de algoritmos de regresion: al ser LightGBM, sirve como linea base frente a modelos mas complejos (redes LSTM, transformers temporales) en el mismo dataset, comparando precision y coste.
- Integracion en pipelines de analitica de mantenimiento: los modelos `.pkl` pueden cargarse desde Python en servicios de scoring batch para generar predicciones RUL periodicamente sobre nuevos datos de sensores.
- Simulacion de escenarios de fallo multiple: los subconjuntos FD003 y FD004 permiten evaluar el comportamiento del modelo cuando coexisten varios modos de fallo, util para planes de contingencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; LightGBM se ejecuta en CPU y los modelos ocupan menos de 15 MB en disco.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia ni para el entrenamiento descrito.
- Cabe en cualquier equipo consumer: si, en CPU. No requiere GPU dedicada.
- Opciones de despliegue: Python con LightGBM y pickle, aplicacion Streamlit (`streamlit run app.py`), integracion en servicios batch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza de LightGBM y el tamano de los modelos, la inferencia por lote es rapida en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nathan314/predictive-maintenance-models | LightGBM (GBDT) | no aplica | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas LSTM sobre CMAPSS | Red neuronal recurrente | no disponible | no aplica | no disponible | variable | Comunidad/academia |
| Alternativas transformer temporales sobre CMAPSS | Transformer | no disponible | no aplica | no disponible | variable | Comunidad/academia |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es un riesgo legal relevante para produccion.
- No se especifican sesgos conocidos, pero al entrenarse sobre CMAPSS, el modelo hereda las limitaciones de ese dataset (condiciones operativas simuladas, no datos reales de flota).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones erroneas fuera de la distribucion de entrenamiento (sensores o condiciones no vistas).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni mantiene contexto conversacional.
- No se documentan hiperparametros, preprocesado ni metricas de evaluacion, lo que dificulta reproducir y validar los resultados.
- El repositorio tiene 0 descargas y 1 like, sin evidencia de validacion por parte de la comunidad.
- La fecha de actualizacion (2026-12-08) es posterior a la de creacion (2025-12-31); conviene verificar la integridad de los artefactos antes de usarlos.
- Para produccion se recomienda validar el modelo con datos propios y no asumir que las predicciones RUL son transferibles a motores reales sin recalibracion.

## Enlaces

- Hugging Face: https://huggingface.co/nathan314/predictive-maintenance-models
- Dataset NASA CMAPSS (referencia): https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/
- Documentacion de LightGBM: https://lightgbm.readthedocs.io/
- Streamlit: https://streamlit.io/
- Altair: https://altair-viz.github.io/
