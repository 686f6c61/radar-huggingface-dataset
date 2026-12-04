# afourtassi/ChildCI-SpeechAct

## Resumen

ChildCI (Child Communicative Intent) es un modelo de clasificación de actos de habla diseñado específicamente para conversaciones en inglés entre niños y cuidadores. Lo desarrolla el investigador Abdellah Fourtassi y se distribuye a través de Hugging Face bajo el identificador `afourtassi/ChildCI-SpeechAct`. El modelo asigna a cada turno de una transcripción un código INCA-A (por ejemplo, pregunta, petición o respuesta), siguiendo el esquema de anotación de Ninio et al. (1994).

A diferencia de los grandes modelos de lenguaje generativos, ChildCI es un campo aleatorio condicional (CRF) entrenado sobre las anotaciones manuales del corpus New England dentro de CHILDES (Snow et al., 1996). El corpus contiene aproximadamente 56.000 enunciados anotados manualmente repartidos en 137 transcripciones de interacciones de juego semiestructurado registradas en torno a los 14, 20 y 32 meses de edad del niño.

Su relevancia es acotada pero específica: cubre una tarea de lingüística computacional del desarrollo infantil (clasificación de intenciones comunicativas) con una herramienta ligera, sin requisitos de GPU, que acepta texto plano etiquetado por hablante o transcripciones nativas en formato CHAT. No es un modelo de propósito general ni compite con LLMs; es un clasificador de secuencias especializado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campo aleatorio condicional (CRF) sobre características de texto y contexto conversacional |
| Parametros totales | no disponible (modelo CRF serializado en `model.pycrfsuite`; no se publica recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una conversación completa en orden cronológico; no se declara límite explícito) |
| Tipos de cuantizacion | no aplica (no es una red neuronal; no admite cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | `model.pycrfsuite` (serialización de python-crfsuite) más `feature_vocabs.json` y `labels.json` |

## Arquitectura y entrenamiento

ChildCI es un CRF, es decir, un modelo probabilístico de secuencias que predice una etiqueta por turno condicionada a las características del turno y a las etiquetas vecinas. El modelo usa el intercambio completo de la conversación, distinguiendo a los hablantes y sus roles (niño o cuidador), de modo que la predicción de cada acto de habla incorpora información del contexto conversacional previo y posterior. El repositorio incluye un script `predict.py` que carga el modelo y los vocabularios de características, y un lector opcional basado en PyLangAcq 0.17.0 para transcripciones CHAT (`.cha`), tomando la secuencia de enunciados y los códigos de hablante de las capas principales del CHAT.

El entrenamiento se realizó sobre unas 56.000 anotaciones manuales del corpus New England (CHILDES), con conversaciones niño-cuidador en juego semiestructurado a los 14, 20 y 32 meses. La evaluación se hizo con validación cruzada de cinco pliegues reteniendo transcripciones completas para test. El checkpoint liberado está entrenado con las 56.000 anotaciones completas. La versión actual simplifica el enfoque de Nikolaus et al. (2022): acepta texto plano sin requerir anotaciones morfosintácticas (part-of-speech), a costa de una ligera pérdida de precisión (69,87 % frente al 72,33 % del CRF original). No se documenta RLHF, DPO ni datos adicionales fuera del corpus citado.

## Capacidades

- Clasificación de actos de habla en inglés con códigos INCA-A (pregunta, petición, respuesta, etc.) por turno conversacional.
- Procesamiento de conversaciones completas en orden cronológico, usando el contexto de intercambios previos y posteriores.
- Distinción de roles de hablante (niño frente a cuidador), con mapeo configurable de nombres personalizados a roles.
- Entrada en texto plano etiquetado por hablante o en formato CHAT (`.cha`) nativo mediante PyLangAcq.
- Salida con hablante, texto del enunciado, código de acto de habla, descripción y probabilidad del modelo para ese código.
- Exportación de resultados a CSV desde línea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en adquisición del lenguaje: clasificar automáticamente corpus de habla infantil en inglés para estudiar la evolución de las intenciones comunicativas entre los 14 y los 32 meses, replicando el análisis de Nikolaus et al. (2022) sobre nuevos datos.
- Anotación asistida de transcripciones CHILDES: preetiquetar actos de habla en ficheros `.cha` antes de la revisión manual, reduciendo el coste de anotación de corpus extensos.
- Análisis de interacción niño-cuidador en psicología del desarrollo: cuantificar la proporción de preguntas, peticiones y respuestas del cuidador para correlacionarla con medidas del desarrollo lingüístico infantil.
- Docencia en lingüística computacional: ejemplo ligero y reproducible de un CRF aplicado a clasificación de secuencias, ejecutable en local sin GPU.
- Construcción de pipelines de procesamiento de corpus: integrar el clasificador como etapa previa en flujos que analicen diálogos etiquetados por hablante y necesiten una capa de intención comunicativa.
- Estudios comparativos de anotación: usar las probabilidades por código para identificar turnos ambiguos y medir el acuerdo entre el modelo y anotadores humanos.
- Prototipado rápido en cuadernos Colab: el autor ofrece un cuaderno para probar el modelo en el navegador con diálogos de ejemplo o ficheros CHAT.

## Benchmarks y rendimiento

| Evaluación | Exactitud o acuerdo | MCC | F1 ponderado |
|---|---:|---:|---:|
| ChildCI (media de cinco pliegues) | 69,87 % | 0,6727 | 0,6879 |
| Acuerdo interanotador humano (Snow et al., 1996) | 81–89 % | — | — |
| CRF original de Nikolaus et al. (2022, tabla 1) | 72,33 % | — | — |

La exactitud media de ChildCI queda ligeramente por debajo del CRF original (69,87 % frente a 72,33 %), en un contexto donde el acuerdo entre anotadores humanos se sitúa entre el 81 % y el 89 %.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un CRF serializado y no requiere GPU; puede ejecutarse en cualquier máquina con Python.
- VRAM estimada: no aplica (no hay pesos neuronales que cargar en memoria de vídeo).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo; el requisito real es instalar `python-crfsuite==0.9.12` y, para CHAT, las dependencias opcionales de PyLangAcq 0.17.0 (`python-dateutil`, `requests`, `tabulate[widechars]`).
- Opciones de despliegue: ejecución local con `predict.py`, uso programático mediante la clase `SpeechActCRF` y cuaderno de Google Colab.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Exactitud | Contexto | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| ChildCI (este modelo) | CRF sobre texto y contexto | ~56k enunciados, corpus New England (CHILDES) | 69,87 % | conversación completa | no disponible | Hugging Face |
| CRF de Nikolaus et al. (2022) | CRF con anotaciones POS | mismo corpus | 72,33 % | conversación completa | no disponible | no disponible como checkpoint público en la información consultada |
| Modelos generativos de propósito general (p. ej., LLM pequeños) | Transformer | corpus masivos multilingües | no disponible para esta tarea | miles de tokens | variable | amplia |

La comparación directa con LLMs generativos no está documentada en la información disponible; ChildCI es una alternativa especializada y de bajo coste computacional frente a enfoques generativos para la misma tarea de clasificación de actos de habla.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- Entrenado exclusivamente con conversaciones niño-cuidador del corpus New England en contextos de juego semiestructurado; la generalización a otros dominios, edades o registros no está evaluada.
- La exactitud (69,87 %) queda por debajo del acuerdo humano (81–89 %) y del CRF original (72,33 %), por lo que las predicciones deben tratarse como asistencia a la anotación, no como verdad de referencia.
- Riesgo de error en turnos ambiguos o con contexto conversacional incompleto; el modelo depende de la secuencia completa y del etiquetado correcto de hablantes y roles.
- La licencia no está disponible, por lo que el uso comercial no puede asumirse sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño declarado es de 0,0 GB; se trata de un artefacto de investigación sin validación externa conocida.
- Requiere instalar versiones concretas de dependencias (`python-crfsuite==0.9.12`, PyLangAcq 0.17.0), lo que puede complicar su integración en entornos ya existentes.
- No dispone de tool calling, agentes ni capacidades generativas; no debe emplearse para tareas distintas de la clasificación de actos de habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afourtassi/ChildCI-SpeechAct
- Cuaderno de Google Colab: https://colab.research.google.com/drive/1xzmv1s3NZTMRB3rDnItsXKwkEcJbXNpO?usp=sharing
- Artículo de referencia (Nikolaus et al., 2022): https://ldr.lps.library.cmu.edu/article/532/galley/486/view/
- PyLangAcq 0.17.0: https://pypi.org/project/pylangacq/0.17.0/
- DOI del artículo: https://doi.org/10.34842/2022.0532
