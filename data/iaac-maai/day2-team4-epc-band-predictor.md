# iaac-maai/Day2-Team4-epc-band-predictor

## Resumen

Day2-Team4-epc-band-predictor es un modelo de clasificacion tabular publicado en Hugging Face por el usuario iaac-maai, en el contexto del programa IAAC-MAAI (Master in Artificial Intelligence for Architecture and Built Environment). El modelo predice la banda EPC (Energy Performance Certificate) de edificios a partir de variables tabulares del entorno construido, empleando un pipeline de scikit-learn serializado con joblib y tecnicas de gradient boosting.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un clasificador supervisado clasico orientado a datos tabulares, empaquetado como artefacto reproducible de scikit-learn. Su relevancia es practica en el dominio de la eficiencia energetica de edificios, donde la prediccion automatica de la calificacion EPC permite priorizar rehabilitaciones y estimar consumos sin certificaciones manuales costosas.

El repositorio tiene un tamano registrado de 0.0 GB (artefacto muy ligero), acceso restringido (gated) y licencia MIT. No se dispone de informacion publica sobre el dataset de entrenamiento, el numero de muestras ni las metricas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con gradient boosting (clasificacion tabular) |
| Parametros totales | no disponible (modelo no neuronal; numero de arboles y profundidad no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no aplica; serializacion via joblib |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (artefacto de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn orientado a clasificacion tabular, con gradient boosting como familia de algoritmos segun los tags del repositorio. La serializacion se realiza con joblib, lo que implica que el artefacto contiene el pipeline completo (posiblemente preprocesamiento y estimador final) listo para inferencia con `joblib.load`.

No se ha publicado informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el esquema exacto de features ni si se aplicaron tecnicas de validacion cruzada o ajuste de hiperparametros. Tampoco se documenta si el pipeline incluye imputacion, codificacion de variables categoricas o seleccion de caracteristicas. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Clasificacion tabular multiclase: prediccion de la banda EPC (categorias discretas de eficiencia energetica) a partir de features numericas y categoricas del edificio.
- Inferencia ligera: al ser un artefacto de scikit-learn, la prediccion es rapida y no requiere GPU.
- Integracion en pipelines de datos: compatible con el ecosistema Python de ciencia de datos (pandas, numpy, scikit-learn).
- Reproducibilidad: el uso de joblib permite cargar el modelo y replicar predicciones en entornos con versiones compatibles de scikit-learn.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues, al no ser un modelo generativo.

## Casos de uso

- Priorizacion de rehabilitaciones energeticas: dado un parque de edificios con features tabulares (ano de construccion, superficie, tipo de envolvente, sistema de climatizacion), el modelo estima la banda EPC y permite ordenar intervenciones por impacto potencial.
- Preevaluacion en certificaciones: estimar la banda EPC antes de una inspeccion formal, reduciendo el coste de auditorias preliminares en grandes carteras inmobiliarias.
- Analisis de carteras inmobiliarias: clasificar automaticamente edificios de un fondo o gestor para cumplir con requisitos de reporting de eficiencia energetica (por ejemplo, taxonomia verde).
- Investigacion en entorno construido: servir como baseline reproducible en estudios academicos sobre determinantes de la eficiencia energetica, dado su empaquetado estandar de scikit-learn.
- Prototipado de gemelos digitales urbanos: integrar el clasificador en pipelines de simulacion para etiquetar edificios con una banda EPC estimada antes de simulaciones mas costosas.
- Educacion y docencia: ejemplo didactico de pipeline tabular completo (entrenamiento, serializacion y despliegue) en el marco del programa IAAC-MAAI.
- Filtrado previo en plataformas inmobiliarias: enriquecer listados con una estimacion de eficiencia energetica cuando el certificado no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente para inferencia en lotes.
- Memoria RAM: no disponible con precision, pero un artefacto joblib de gradient boosting tabular suele requerir decenas o cientos de MB en funcion del numero de arboles y features.
- Despliegue: carga directa con `joblib.load` en Python; integrable en FastAPI, Flask, BentoML o jobs por lotes con pandas. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; en gradient boosting tabular tipicamente del orden de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iaac-maai/Day2-Team4-epc-band-predictor | Gradient boosting tabular (sklearn) | no disponible | no aplica | MIT | Gated en Hugging Face |
| XGBoost (referencia generica) | Gradient boosting tabular | configurable | no aplica | Apache 2.0 | Abierto |
| LightGBM (referencia generica) | Gradient boosting tabular | configurable | no aplica | MIT | Abierto |
| CatBoost (referencia generica) | Gradient boosting tabular | configurable | no aplica | Apache 2.0 | Abierto |

No se dispone de modelos especificos comparables publicados para prediccion de banda EPC con los que establecer una comparacion cuantitativa; los anteriores son referencias genericas de la misma familia de algoritmos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en pipelines automatizados.
- Ausencia de documentacion: no se especifican features de entrada, esquema de datos, version de scikit-learn ni metricas, lo que dificulta la reproducibilidad fuera del entorno original.
- Riesgo de desalineacion de versiones: los artefactos joblib pueden fallar al cargarse con versiones distintas de scikit-learn o de las librerias dependientes.
- Ambito geografico y normativo: las bandas EPC dependen de la metodologia del pais (por ejemplo, Reino Unido o Espana difieren); sin documentacion no puede confirmarse la validez fuera del dataset de entrenamiento.
- Sesgo de dominio: al proceder de un ejercicio academico (Day2-Team4), el modelo puede estar entrenado con una muestra limitada y no representativa, con riesgo de sobreajuste.
- Alucinacion: no aplica en el sentido generativo, pero si existe riesgo de predicciones erroneas con alta confianza en edificios fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el acceso gated puede imponer terminos adicionales que deben revisarse.
- No apto para certificacion oficial: las predicciones no sustituyen un certificado EPC emitido por un tecnico acreditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/Day2-Team4-epc-band-predictor
- Repositorio de scikit-learn: https://github.com/scikit-learn/scikit-learn
- Documentacion de joblib: https://joblib.readthedocs.io/
- Documentacion de scikit-learn sobre gradient boosting: https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting
