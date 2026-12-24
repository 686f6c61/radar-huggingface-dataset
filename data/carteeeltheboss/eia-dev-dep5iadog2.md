# carteeeltheboss/EIA-DEV-DEP5IADOG2

## Resumen

EIA-DEV-DEP5IADOG2 es un clasificador de texto basado en Naïve Bayes desarrollado por el usuario carteeeltheboss en el marco de un proyecto academico de la EMSI (5IADO G2), realizado por HANFAOUI Karim y KAFIF Imane bajo la direccion de Abderrahim LARHLIMI. Su proposito es clasificar extractos de logs de CI/CD y devolver, para cada entrada, una categoria de incidente, una causa probable, una correccion sugerida y una accion a revisar por el equipo de mantenimiento.

A diferencia de los modelos neuronales habituales en Hugging Face, no se trata de un transformer: el artefacto publicado es un fichero `baseline.json` con el vocabulario, las frecuencias por categoria y las respuestas asociadas, y la inferencia se realiza mediante una aplicacion Python independiente. El modelo se entrena sobre un corpus sintetico de 144 ejemplos repartidos en 12 categorias, con un split de test de 36 ejemplos.

Su relevancia es acotada: sirve como linea base reproducible y como demostracion funcional de un flujo de triaje de incidentes DevOps con confirmacion humana antes de escribir en GitHub, pero no constituye un modelo de proposito general ni cuenta con validacion sobre logs reales de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes (clasificador probabilistico clasico, no neuronal) |
| Parametros totales | no disponible (no aplica: modelo basado en frecuencias almacenadas en JSON) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON (`baseline.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes entrenado con un script propio (`train_baseline.py`) que genera el fichero `model/baseline.json`. Ese fichero contiene el vocabulario, las frecuencias por categoria y las respuestas asociadas (categoria, causa probable, correccion y accion). En la inferencia, los terminos que aparecen en pocas categorias reciben mayor peso, lo que actua como una ponderacion de tipo IDF aplicada sobre el modelo probabilistico.

El corpus de entrenamiento es sintetico y consta de 144 ejemplos que cubren 12 categorias de incidentes de CI/CD. El split de test contiene 36 ejemplos textualmente distintos del conjunto de entrenamiento. No se documenta el uso de tecnicas de ajuste como RLHF o DPO, ni existe una fase de preentrenamiento neuronal: el modelo se construye integramente a partir de las frecuencias observadas en el corpus sintetico.

## Capacidades

- Clasificacion de extractos de logs de CI/CD en 12 categorias de incidente.
- Generacion de una causa probable y una correccion sugerida para cada clasificacion.
- Propuesta de una accion a examinar por el equipo de mantenimiento.
- Soporte de dos idiomas declarados: frances e ingles.
- Integracion en una aplicacion Python con interfaz Streamlit y despliegue mediante Docker Compose.
- Flujo con reglas de autorizacion y confirmacion humana obligatoria antes de realizar escrituras en GitHub.
- Trazabilidad de acciones mediante historial persistente entre reinicios del servicio.
- No dispone de generacion de texto libre, razonamiento multi-paso, tool calling generico ni capacidades multimodales.

## Casos de uso

- Triaje de incidentes en pipelines de CI/CD: el clasificador recibe un extracto de log enmascarado y devuelve la categoria del fallo junto con una causa probable, lo que permite enrutar el incidente al equipo responsable sin revision manual previa.
- Asistencia a mantenimiento con propuesta de correccion: para cada incidente clasificado, el modelo sugiere una correccion concreta (por ejemplo, anadir `+pytest` a una dependencia Python) y una accion a revisar, reduciendo el tiempo de diagnostico en fallos recurrentes.
- Automatizacion controlada de pull requests: la aplicacion asociada puede recomendar `CREATE_PR` y preparar el cambio, pero exige confirmacion humana antes de escribir en GitHub, lo que encaja en equipos con politicas de revision obligatoria.
- Linea base reproducible para investigacion: el proyecto incluye scripts (`generate_dataset.py`, `train_baseline.py`) que regeneran los splits 144/36 y el fichero `baseline.json`, util para comparar clasificadores mas complejos contra una referencia sencilla y auditable.
- Demostracion funcional en entorno local: el despliegue con `docker compose up --build -d --wait` y la interfaz en `http://localhost:8502` permiten validar el flujo completo (analisis, confirmacion, historial persistente) en minutos.
- Clasificacion en entornos con recursos muy limitados: al no requerir GPU ni pesos neuronales, el modelo puede ejecutarse en cualquier maquina con Python, lo que lo hace apto para entornos de laboratorio o contenedores ligeros.
- Filtrado previo de logs antes de un modelo mayor: puede usarse como primera etapa para etiquetar incidentes y reducir el volumen que se envia a un sistema de analisis mas costoso.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index de la model card son los siguientes:

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Classification de logs CI/CD | carteeeltheboss/EIA-DEV-DEP5IADOG2 (DevOps Agent Synthetic CI/CD Logs) | test | accuracy | 0.9444 | No |

El autor indica que 34 de los 36 ejemplos del test se clasifican correctamente y que los dos errores corresponden a las parejas de categorias permisos/red e inconnu/ressources. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no utiliza GPU ni pesos neuronales.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en cualquier CPU capaz de ejecutar Python y, en el despliegue de referencia, Docker Compose.
- Opciones de despliegue: aplicacion Python con Streamlit servida en el puerto 8502 mediante `docker compose up --build -d --wait`; tambien es posible la ejecucion local en Python colocando `baseline.json` en `model/` o seleccionando su ruta en Streamlit.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EIA-DEV-DEP5IADOG2 | Naive Bayes sobre frecuencias JSON | no disponible | no disponible | 0.9444 accuracy en test sintetico de 36 ejemplos | MIT | Hugging Face + GitHub |
| Clasificadores de logs basados en transformers (familia BERT/RoBERTa) | Transformer encoder | cientos de millones (tipico) | 512 tokens (tipico) | no disponible | variable segun modelo | Hugging Face |
| Reglas y expresiones regulares sobre logs | Heuristico | no aplica | no aplica | no disponible | no aplica | Implementacion propia |

No se dispone de datos verificados de modelos comparables evaluados sobre el mismo dataset sintetico, por lo que la comparativa se limita a caracterizar la categoria de cada alternativa.

## Limitaciones y advertencias

- El corpus de entrenamiento es sintetico y muy pequeno (144 ejemplos, 12 categorias), con pocas formulaciones por categoria; el score de 0,9444 describe unicamente ese conjunto y no garantiza generalizacion a logs reales de produccion.
- No se ha medido la fiabilidad sobre logs de produccion ni sobre otras distribuciones de fallos, tal como reconoce el propio autor.
- Los dos errores observados en test se concentran en confusiones entre permisos/red e inconnu/ressources, lo que sugiere ambiguedad en esas categorias.
- No dispone de generacion de texto libre ni de razonamiento; las salidas son categorias y respuestas predefinidas asociadas a cada clase.
- El soporte linguistico se limita a frances e ingles segun los metadatos; no hay evaluacion de otros idiomas.
- La licencia MIT permite uso comercial, pero el modelo no incluye garantias de exactitud ni de idoneidad para entornos productivos.
- En el flujo de escritura en GitHub, la aplicacion exige confirmacion humana; cualquier integracion que omita esa confirmacion queda fuera del uso previsto por el autor.
- El resultado del benchmark figura como no verificado (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carteeeltheboss/EIA-DEV-DEP5IADOG2
- Dataset: https://huggingface.co/datasets/carteeeltheboss/EIA-DEV-DEP5IADOG2
- Repositorio GitHub del proyecto: https://github.com/carteeeltheboss/EIA-DEV-DEP5IADOG2
- Receta completa y despliegue: https://github.com/carteeeltheboss/EIA-DEV-DEP5IADOG2#recette-de-validation
- Presentacion PDF: https://github.com/carteeeltheboss/EIA-DEV-DEP5IADOG2/blob/main/latex/presentation.pdf
