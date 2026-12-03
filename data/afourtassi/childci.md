# afourtassi/ChildCI

## Resumen

ChildCI (Child Communicative Intent) es un clasificador de actos de habla disenado especificamente para conversaciones en ingles entre ninos y cuidadores. Lo desarrolla Abdellah Fourtassi y se distribuye a traves de Hugging Face. El modelo resuelve un problema concreto en linguistica del desarrollo y procesamiento del lenguaje infantil: asignar automaticamente codigos INCA-A (Ninio et al., 1994) a cada turno de una transcripcion, distinguiendo entre preguntas, peticiones, respuestas y otras categorias pragmaticas.

A diferencia de los modelos de lenguaje generativos, ChildCI no es una red neuronal profunda: es un campo aleatorio condicional (CRF) entrenado sobre las anotaciones manuales del corpus New England dentro de CHILDES (Snow et al., 1996). El modelo toma transcripciones etiquetadas por hablante, en texto plano o formato CHAT (`.cha`), y utiliza el intercambio completo para clasificar cada intervencion, aprovechando el contexto conversacional y los roles de nino y adulto.

Su relevancia actual radica en que automatiza una tarea de anotacion que tradicionalmente requiere expertos, con una precision cercana a la del CRF original de Nikolaus et al. (2022) pero con un diseno mas sencillo que no exige anotaciones morfosintacticas previas. Esta pensado para investigadores que trabajan con corpus de habla infantil y necesitan escalar el analisis pragmatico de transcripciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campo aleatorio condicional (CRF) sobre caracteristicas linguisticas |
| Parametros totales | no disponible (modelo CRF, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (procesa la conversacion completa en orden cronologico) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `model.pycrfsuite` (python-crfsuite) y `feature_vocabs.json` |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Pipeline | text-classification |
| Dependencias | python-crfsuite 0.9.12; PyLangAcq 0.17.0 (opcional, para CHAT) |

## Arquitectura y entrenamiento

ChildCI es un CRF, un modelo grafico discriminativo que predice una secuencia de etiquetas (los codigos INCA-A) condicionada a una secuencia de observaciones (los turnos de la conversacion). El modelo utiliza el intercambio completo en orden cronologico y distingue los roles de cada hablante (nino o cuidador), lo que le permite aprovechar dependencias entre turnos consecutivos. Sigue el enfoque descrito por Nikolaus et al. (2022), pero en una version simplificada que acepta texto plano sin requerir anotaciones de partes de la oracion.

El entrenamiento se realizo sobre aproximadamente 56.000 enunciados anotados manualmente, procedentes de 137 transcripciones del corpus New England en CHILDES. Este corpus contiene conversaciones nino-cuidador grabadas durante juego semiestructurado en torno a los 14, 20 y 32 meses. La evaluacion se hizo con validacion cruzada de cinco pliegues, reservando transcripciones completas para test. El checkpoint liberado esta entrenado con la totalidad de los 56.000 enunciados anotados. No se menciona el uso de RLHF ni de tecnicas de ajuste fino neuronal, dado que no es un modelo generativo.

## Capacidades

- Clasificacion de actos de habla en conversaciones nino-cuidador mediante codigos INCA-A (preguntas, peticiones, respuestas, etc.).
- Procesamiento de transcripciones en texto plano con etiquetas de hablante (`Child:` y `Caregiver:` por defecto, o mapeo personalizado de nombres a roles).
- Lectura nativa de transcripciones en formato CHAT (`.cha`) a traves del lector opcional PyLangAcq 0.17.0, tomando la secuencia de enunciados y los codigos de hablante de las lineas principales.
- Aprovechamiento del contexto conversacional completo: el modelo usa el intercambio entero, no turnos aislados.
- Salida con hablante, texto del enunciado, codigo de acto de habla, descripcion y probabilidad del modelo para ese codigo.
- Exportacion de resultados a CSV desde linea de comandos.
- Soporte para seleccionar el codigo del nino objetivo (por defecto `CHI`) cuando difiere del estandar.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un clasificador de secuencias, no un modelo generativo.

## Casos de uso

- Anotacion automatica de corpus de habla infantil: el modelo asigna codigos INCA-A a transcripciones CHILDES existentes, reduciendo el trabajo manual de expertos en pragmatica del desarrollo y permitiendo procesar lotes de transcripciones de forma reproducible.
- Investigacion en desarrollo pragmatico: permite analizar la evolucion de los actos de habla (peticiones, preguntas, respuestas) en funcion de la edad del nino (14, 20, 32 meses) sobre grandes volumentes de transcripciones, replicando o extendiendo el estudio de Nikolaus et al. (2022).
- Analisis de interaccion cuidador-nino: al distinguir roles, el modelo facilita estudiar la responsividad del cuidador ante las peticiones o preguntas del nino en contextos de juego semiestructurado.
- Etiquetado de nuevas transcripciones en texto plano: investigadores que no trabajan en formato CHAT pueden introducir dialogos etiquetados por hablante y obtener las predicciones con sus probabilidades, util para validacion rapida o prototipado de anotaciones.
- Filtrado y segmentacion de corpus: las probabilidades por codigo permiten seleccionar turnos de alta confianza para analisis cuantitativos o marcar casos ambiguos para revision manual.
- Docencia y formacion en linguistica de corpus: el cuaderno de Google Colab y el script `predict.py` permiten ejecutar el modelo en el navegador o en local, sirviendo como ejemplo practico de anotacion pragmatica automatizada.
- Preprocesamiento para pipelines de PLN infantil: la salida en CSV con codigos y probabilidades puede alimentar analisis estadisticos posteriores o modelos que necesiten caracteristicas pragmaticas de la conversacion.

## Benchmarks y rendimiento

Evaluacion con validacion cruzada de cinco pliegues, reservando transcripciones completas para test:

| Evaluacion | Precision o acuerdo | MCC | F1 ponderado |
|---|---:|---:|---:|
| ChildCI (media de cinco pliegues) | 69,87 % | 0,6727 | 0,6879 |
| Acuerdo inter-anotador humano (Snow et al., 1996) | 81–89 % | — | — |
| CRF original de Nikolaus et al. (2022, Tabla 1) | 72,33 % | — | — |

La precision media de ChildCI esta ligeramente por debajo del 72,33 % del CRF original, a cambio de un diseno mas simple que no requiere anotaciones de partes de la oracion. El acuerdo entre anotadores humanos se situa en el rango del 81–89 %, lo que da una referencia del techo practico de la tarea.

## Requisitos de hardware

- Inferencia en CPU: al ser un CRF con python-crfsuite, no requiere GPU. Puede ejecutarse en cualquier maquina con Python y la dependencia `python-crfsuite==0.9.12`.
- Memoria: el modelo y los vocabularios de caracteristicas son ligeros; el repositorio ocupa 0.0 GB segun Hugging Face, por lo que cabe en cualquier equipo convencional.
- GPU recomendadas: no aplica; no se necesita GPU para inferencia.
- Despliegue: script local `predict.py`, cuaderno de Google Colab y uso como libreria Python (`from predict import SpeechActCRF`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias opcionales para CHAT: `python-dateutil`, `requests` y `tabulate[widechars]` junto con PyLangAcq 0.17.0.

## Comparativa con modelos similares

| Modelo | Tipo | Precision | Requiere POS | Entrada | Licencia |
|---|---|---:|---|---|---|
| ChildCI (este modelo) | CRF | 69,87 % (5 pliegues) | No | Texto plano o CHAT | no disponible |
| CRF de Nikolaus et al. (2022) | CRF | 72,33 % | Si | Requiere anotaciones POS | no disponible |
| Acuerdo inter-anotador humano (Snow et al., 1996) | Referencia humana | 81–89 % | — | — | — |

No se dispone de informacion sobre otros modelos comparables de clasificacion de actos de habla en habla infantil en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de funcionamiento en otros idiomas.
- Entrenado exclusivamente sobre el corpus New England de CHILDES (conversaciones de juego semiestructurado a 14, 20 y 32 meses), por lo que puede generalizar mal a otros contextos, edades, corpus o dominios.
- La precision (69,87 %) esta por debajo del acuerdo inter-anotador humano (81–89 %), de modo que una parte de las predicciones sera incorrecta; conviene usar las probabilidades para filtrar o revisar casos dudosos.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La licencia no esta disponible en la informacion proporcionada; es necesario contactar con el autor o consultar el repositorio antes de un uso comercial.
- Riesgo de sesgo derivado del corpus de origen: las conversaciones proceden de un contexto cultural y linguistico concreto (New England), lo que puede introducir sesgos en las predicciones.
- El rendimiento depende de la calidad de la transcripcion y del etiquetado correcto de hablantes y roles; un mapeo erroneo de nombres a roles puede degradar las predicciones.
- Para archivos CHAT, el lector omite turnos vacios y puede requerir ajustar el codigo del nino objetivo si difiere de `CHI`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afourtassi/ChildCI
- Cuaderno de Google Colab: https://huggingface.co/afourtassi/ChildCI/colab
- Paper de referencia (Nikolaus et al., 2022): https://ldr.lps.library.cmu.edu/article/532/galley/486/view/
- PyLangAcq 0.17.0: https://pypi.org/project/pylangacq/0.17.0/
- DOI del paper de referencia: https://doi.org/10.34842/2022.0532
