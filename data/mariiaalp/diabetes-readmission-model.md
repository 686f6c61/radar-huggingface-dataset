# MariiaAlp/diabetes-readmission-model

## Resumen

El modelo `diabetes-readmission-model` es un clasificador tabular entrenado con scikit-learn 1.9.1 que estima, en el momento del alta hospitalaria, la probabilidad de que un paciente diabetico sea reingresado como paciente hospitalizado en menos de 30 dias. Lo desarrolla MariiaAlp y se publica bajo licencia CC BY 4.0 en Hugging Face. No es un modelo de lenguaje: es un artefacto de machine learning clasico serializado con joblib, orientado a un caso de uso muy concreto de gestion clinica.

El objetivo declarado es servir de herramienta de priorizacion: el Director de Calidad Asistencial usa la puntuacion de riesgo para ordenar a los pacientes y dirigir los recursos limitados de seguimiento a los de mayor riesgo primero. El autor es explicito en la model card sobre el alcance causal: el modelo estima un resultado observado y no demuestra que el seguimiento adicional reduzca los reingresos.

La relevancia practica esta en su caracter reproducible y auditable: incluye una puerta de calidad con cuatro reglas verificables, comparacion contra una regla heuristica basada en ingresos previos y una evaluacion separada por paciente para evitar fugas de datos. El repositorio es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arboles con gradient boosting (gradient-boosted trees) con categorias nativas, implementados en scikit-learn 1.9.1 |
| Parametros totales | no disponible (modelo tabular; el numero de arboles y hojas no se documenta en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular estructurada, no secuencial) |
| Tipos de cuantizacion | no aplica; el artefacto se distribuye como serializacion joblib |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de arboles con gradient boosting que admite variables categoricas de forma nativa, entrenado con scikit-learn 1.9.1. El artefacto se genero a partir del commit `2be5ad7fe48ce890abc0165ea6eb9364e817aa98` el 30 de noviembre de 2026. La model card no detalla hiperparametros, numero de estimadores, profundidad, tasa de aprendizaje ni funcion de perdida, por lo que esos datos deben considerarse no disponibles.

Los datos proceden del conjunto UCI Diabetes 130-US Hospitals (1999-2008), publicado por Strack et al. (2014) bajo CC BY 4.0. Se excluyeron las altas por fallecimiento y las derivaciones a cuidados paliativos, al no poder ser objeto de seguimiento. La particion se hizo 60/20/20 en entrenamiento, validacion y test, y de forma estratificada por paciente, de modo que ningun paciente aparece en dos conjuntos. El umbral operativo de 0,195, que define el 10 % de mayor riesgo, se fija a partir del conjunto de validacion, no del de test.

## Capacidades

- Prediccion binaria de riesgo de reingreso hospitalario en menos de 30 dias a partir de datos tabulares del episodio de alta.
- Salida de probabilidad calibrada de forma razonable: Brier score de 0,096 en validacion y 0,094 en test.
- Manejo nativo de variables categoricas, sin necesidad de codificacion one-hot previa.
- Ranking de pacientes por riesgo para asignar capacidad de seguimiento limitada.
- Evaluacion de subgrupos por raza, genero y edad documentada en `notebooks/02_classification.py`.
- No soporta tool calling, agentes, generacion de texto, vision ni capacidades multilingues.

## Casos de uso

- Priorizacion de seguimiento post-alta: ordenar las altas diarias por probabilidad de reingreso y derivar al 10 % superior a programas de enfermeria de transicion, usando el umbral de 0,195 calibrado en validacion.
- Gestion de capacidad de clinicas de seguimiento: dimensionar cuantas llamadas o visitas puede absorber el equipo y ajustar el punto de corte para que el volumen coincida con la capacidad real.
- Cuadro de mando de calidad asistencial: monitorizar la tasa de reingreso a 30 dias por servicio y comparar el riesgo medio predicho con el observado como senal de deriva.
- Investigacion observacional: usar la probabilidad como variable de ajuste o de estratificacion en estudios retrospectivos sobre el conjunto UCI.
- Docencia y prototipado de pipelines clinicos: servir de referencia reproducible de un flujo completo con particion por paciente, puerta de calidad y evaluacion en test.
- Comparacion de heuristicas: contrastar el modelo con la regla de ingresos previos, que obtiene 0,175 de PR-AUC frente a 0,233 del modelo en validacion.
- Integracion en sistemas de historia clinica electronica como modulo de scoring por lotes al cierre del episodio, dado el bajo coste computacional de la inferencia.

## Benchmarks y rendimiento

| Metrica | Validacion | Regla de ingresos previos (validacion) | Test |
|---|---|---|---|
| PR-AUC | 0,233 | 0,175 | 0,236 |
| ROC-AUC | 0,677 | 0,614 | 0,672 |
| Brier score | 0,096 | 0,098 | 0,094 |
| Reingresos capturados en el top 10 % | 24,7 % | 21,7 % | 25,4 % |
| Pacientes seguidos que reingresaron | 28,2 % | 24,7 % | 28,4 % |
| Tasa base (seleccion aleatoria) | 11,4 % | no disponible | 11,2 % |

Puerta de calidad declarada por el autor, con cuatro reglas y resultado favorable en todas: PR-AUC de validacion de al menos 0,2 (0,233); mejora de al menos 0,02 de PR-AUC sobre la regla de ingresos previos (0,233 frente a 0,175); captura en el top 10 % al menos igual que la regla (0,247 frente a 0,217); y PR-AUC de test dentro de 0,05 del de validacion (0,236 frente a 0,233).

## Requisitos de hardware

- Inferencia en CPU: el modelo es un ensamblado de arboles con scikit-learn, por lo que no requiere GPU; un nucleo moderno basta para puntuar lotes de tamanos tipicos de un hospital.
- VRAM estimada: no aplica; no hay requisito de memoria de GPU documentado.
- GPU recomendadas: ninguna necesaria. Si se integra en un pipeline mayor, cualquier GPU de uso general sirve para el resto del pipeline, no para este modelo.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el artefacto joblib se carga con la version de scikit-learn indicada.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio HTTP con FastAPI o Flask, o tareas por lotes programadas. No aplican vLLM, llama.cpp, Ollama ni TGI, que estan pensados para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por la naturaleza del estimador, la latencia por fila es del orden de microsegundos a milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | PR-AUC (test) | ROC-AUC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| diabetes-readmission-model | Gradient-boosted trees, scikit-learn | UCI Diabetes 130-US Hospitals | 0,236 | 0,672 | CC BY 4.0 | Hugging Face |
| Regla de ingresos previos | Heuristica | Mismo conjunto | no disponible | no disponible | no aplica | Referencia interna del proyecto |
| Seleccion aleatoria | Linea base | Mismo conjunto | no disponible | 0,5 por definicion | no aplica | Referencia interna del proyecto |

No se dispone de comparacion con otros modelos publicados de reingreso por diabetes en la informacion proporcionada. La unica comparacion cuantitativa disponible es contra la regla de ingresos previos y la seleccion aleatoria, ambas incluidas en la model card.

## Limitaciones y advertencias

- Los datos son historicos de EE. UU. (1999-2008); los niveles de riesgo pueden diferir en otro hospital, pais o periodo, por lo que se recomienda reentrenar o recalibrar antes de usar en produccion.
- El modelo estima un resultado observado y no establece causalidad: no demuestra que el seguimiento adicional reduzca los reingresos.
- "No reingresado" solo significa ausencia de reingreso en los registros de origen; puede haber reingresos fuera de la red registrada.
- El rendimiento discriminativo es modesto: ROC-AUC de 0,672 en test y PR-AUC de 0,236, con una tasa base del 11,2 %. El modelo ordena mejor que el azar, pero no es un cribado de alta sensibilidad.
- El umbral de 0,195 procede de validacion y esta pensado para una capacidad de seguimiento del 10 %; cambiarlo altera la proporcion de reingresos capturados.
- La revision de equidad por raza, genero y edad se documenta en un notebook, pero no se publican metricas de subgrupo en la model card.
- Licencia CC BY 4.0: permite uso comercial con atribucion. Aun asi, cualquier uso clinico exige validacion local y cumplimiento de la normativa sanitaria aplicable.
- La carga del artefacto depende de la version de scikit-learn (1.9.1); versiones distintas pueden producir incompatibilidades o avisos al deserializar.
- El repositorio no registra descargas ni likes, y la model card no incluye informacion sobre sesgos medidos ni sobre el proceso de seleccion de variables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MariiaAlp/diabetes-readmission-model
- Conjunto de datos UCI Diabetes 130-US Hospitals: https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008
- Articulo de referencia (Strack et al., 2014): https://doi.org/10.1155/2014/781670
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
