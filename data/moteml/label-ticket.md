# moteml/label-ticket

## Resumen

MoteML label-ticket 0.9.0 es una herramienta de enrutamiento de tickets de soporte IT que aprende las colas propias de cada help desk a partir de su historial de tickets ya clasificados. No es un modelo preentrenado ni contiene pesos neuronales: el repositorio aloja unicamente la configuracion (`settings.json`) y esta model card. El paquete subyacente implementa un pipeline clasico de procesamiento de lenguaje natural (n-gramas de palabra y de caracter con TF-IDF y regresion logistica) mediante scikit-learn.

El modelo resuelve un problema concreto y bien delimitado: la clasificacion automatica de tickets entrantes en las colas reales de una organizacion, no en una taxonomia fija de categorias estandar. El autor justifica esta decision con un experimento sobre 100 tickets de dos help desks reales (una empresa de servicios IT y el Bugzilla publico de Mozilla), en el que 12 de cada 100 tickets caian en una cola distinta a la que asignaria una lista fija de 12 categorias estandar. La conclusion es que lo util es aprender las colas propias de cada organizacion.

La relevancia practica esta en su ligereza y su enfoque de validacion: entrena en segundos en un portatil con unos pocos miles de tickets, funciona en CPU, no requiere GPU y ofrece una estimacion previa de su propia precision sobre el historial del cliente. Se distribuye bajo licencia Apache 2.0 y soporta textos en ingles, portugues, espanol y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de NLP: TF-IDF sobre n-gramas de palabra (1-2) y de caracter (3-5) con regresion logistica (scikit-learn) |
| Parametros totales | no disponible (no es una red neuronal; el repositorio no contiene pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; el texto se trunca a 2.000 caracteres por ticket |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en, pt, es, de |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (solo `settings.json` y model card; los pesos se generan al entrenar) |

## Arquitectura y entrenamiento

El sistema no es un transformer ni un modelo de lenguaje. Convierte el texto del ticket (varias columnas unidas y truncadas a 2.000 caracteres) en n-gramas de palabra de orden 1-2 y de caracter de orden 3-5, ponderados con TF-IDF. Sobre esa representacion entrena una regresion logistica con pesos de cola balanceados, que selecciona la cola de destino. El entrenamiento se realiza en el momento, a partir de un CSV de tickets historicos con su cola asignada, y tarda segundos en un portatil para unos pocos miles de tickets.

La innovacion destacable no esta en el algoritmo sino en el procedimiento de calibracion y validacion. Antes de enrutar, el historial se evalua en 3 particiones (folds), de modo que cada ticket pasado se juzga por un modelo que no lo ha visto, manteniendo los tickets identicos en la misma particion. A partir de esa validacion se fija el umbral de confianza por debajo del cual un ticket se marca para revision humana, de forma que los tickets enrutados sin revision alcancen aproximadamente un 93% de acierto sobre el historial del cliente (ajustable con `--target`). El resumen generado contiene solo recuentos, sin texto de tickets, por lo que puede compartirse.

## Capacidades

- Clasificacion de tickets de soporte IT en colas definidas por el propio cliente, aprendidas de su historial.
- Asignacion de una cola principal, una confianza numerica y una segunda opcion por ticket.
- Marcado automatico para revision humana cuando la confianza cae por debajo del umbral calibrado.
- Auto-evaluacion sobre el historial del cliente mediante validacion cruzada en 3 particiones antes de enrutar.
- Generacion de un fichero de resumen con recuentos agregados, apto para compartir sin exponer texto de tickets.
- Ejecucion en CPU, sin GPU, con inferencia determinista (mismo ticket, misma cola).
- Interfaz de linea de comandos (`moteml label ticket`, `moteml run ticket-triage`) y API de Python (`moteml.TicketRouter`).
- Soporte de multiples idiomas de ticket: ingles, portugues, espanol y aleman.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de tickets entrantes en mesas de ayuda IT: se entrena con el historial de tickets ya clasificados por el equipo y se aplica a los tickets nuevos para asignarlos a la cola correcta, con confianza y segunda opcion.
- Triaje previo en sistemas ITSM: integrado en la entrada de un sistema de ticketing, asigna cola y marca para revision los casos dudosos, reduciendo el trabajo manual de clasificacion inicial.
- Estimacion de viabilidad antes de adoptar un clasificador: la validacion en 3 particiones sobre el historial propio permite saber de antemano que porcentaje de tickets acertara y cuantos requeriran revision, sin necesidad de etiquetar datos nuevos.
- Filtrado de tickets para revision humana: el umbral calibrado permite que solo los tickets por debajo de la confianza objetivo pasen a revision, optimizando el esfuerzo del equipo.
- Clasificacion multilingue en organizaciones con equipos en varios paises: al soportar en, pt, es y de, un mismo pipeline puede enrutar tickets de distintas regiones siempre que el historial de entrenamiento incluya ejemplos en esos idiomas.
- Automatizacion ligera en entornos sin GPU: al ejecutarse en CPU y entrenar en segundos, es adecuado para despliegues en servidores modestos, contenedores o portatiles de desarrollo.
- Generacion de informes de distribucion de colas: el fichero de resumen con recuentos permite monitorizar la carga por cola sin exponer el contenido de los tickets.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una empresa de servicios IT con 7 colas y 520 tickets posteriores:

| Condicion de entrenamiento | Cola correcta | Enrutados sin revision | Acierto entre los enrutados sin revision |
|---|---|---|---|
| Entrenado con los 1.572 tickets historicos | 79,4% | 74% | 89,7% |
| Entrenado con 20 tickets por cola (media de 5 sorteos) | 55,9% (rango 49,2%-61,9%) | 31% | 85,9% |
| Siempre la cola mas grande (linea base) | 21,9% | no disponible | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: el entrenamiento tarda segundos en un portatil para unos pocos miles de tickets.
- Opciones de despliegue: paquete de Python `moteml[ticket]` (instalacion con `pip install "moteml[ticket]"`), con interfaz de linea de comandos y API de Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que el aprendizaje tarda segundos y que la inferencia es determinista.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MoteML label-ticket 0.9.0 | TF-IDF + regresion logistica | no disponible (sin pesos) | no aplica (truncado a 2.000 caracteres) | Apache 2.0 | Aprende las colas propias del cliente; validacion integrada |
| Clasificador generico de categorias IT fijas | Clasificacion supervisada | no disponible | no disponible | no disponible | El autor reporta que 12 de 100 tickets de dos help desks reales caian en una cola distinta a la de la lista fija |
| Modelo de lenguaje grande con prompt de clasificacion | LLM generativo | no disponible | no disponible | no disponible | No evaluado en la informacion proporcionada; requiere GPU y no ofrece calibracion sobre el historial del cliente |

## Limitaciones y advertencias

- Requiere un historial de tickets ya clasificados; con solo 20 tickets por cola la precision cae a aproximadamente el 56%.
- El objetivo del 93% se calibra sobre el historial del cliente; en el conjunto de prueba publicado los tickets nuevos resultaron mas dificiles y los enrutados sin revision acertaron un 89,7%, por debajo del objetivo.
- Las colas genericas o catch-all ("Support general") son las mas dificiles, porque sus tickets se parecen a los de cualquier otra cola.
- Aprende la formulacion concreta del cliente: un tipo de solicitud nuevo o una reorganizacion de colas exige nuevos ejemplos clasificados.
- No es un modelo preentrenado ni contiene pesos; no puede usarse directamente sin entrenar sobre datos propios.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se han documentado sesgos especificos; al ser un clasificador supervisado, heredara los sesgos presentes en el historial de tickets con el que se entrene.
- El truncado a 2.000 caracteres puede perder informacion en tickets muy largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de las dependencias (scikit-learn, BSD).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-ticket
- Dataset de benchmark y script de reproduccion: https://huggingface.co/datasets/moteml/label-ticket-bench
- Organizacion MoteML en Hugging Face: https://huggingface.co/moteml
- scikit-learn: https://scikit-learn.org
- Contacto indicado por el autor: support@vigilguard.com
