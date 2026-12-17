# afourtassi/ChildCI

## Resumen

ChildCI (Child Communicative Intent) es un modelo de clasificación de actos de habla para conversaciones en inglés entre niños y cuidadores. Lo desarrolla el autor `afourtassi` (Abdellah Fourtassi, ligado al proyecto de investigación sobre desarrollo del lenguaje infantil) y asigna a cada turno de una transcripción un código INCA-A (Ninio et al., 1994), como pregunta, petición o respuesta.

A diferencia de los modelos generativos, ChildCI es un campo aleatorio condicional (CRF) entrenado sobre las anotaciones manuales del corpus New England de CHILDES (Snow et al., 1996), con aproximadamente 56.000 enunciados anotados repartidos en 137 transcripciones. Sigue el enfoque de Nikolaus et al. (2022), pero simplifica el pipeline: acepta texto plano etiquetado por hablante sin requerir anotaciones morfosintácticas previas, y también lee directamente ficheros CHAT (`.cha`).

Su relevancia es de nicho pero clara: cubre una tarea lingüística especializada (codificación INCA-A de actos comunicativos infantiles) que ningún modelo generativo de propósito general resuelve de forma fiable, con un coste computacional mínimo y un formato de pesos ligero (`model.pycrfsuite` + vocabularios JSON).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional Random Field (CRF) sobre características léxicas y de contexto de la conversación |
| Parametros totales | no disponible (modelo CRF, no red neuronal; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; procesa una conversación completa en orden cronológico y usa el intercambio completo |
| Tipos de cuantizacion | no aplica (pesos discretos de CRF, sin cuantización) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | `model.pycrfsuite` (python-crfsuite) + `feature_vocabs.json`, `labels.json`, `predict.py` |
| Pipeline | text-classification |
| Entrada | texto plano etiquetado por hablante o CHAT (`.cha`) |
| Salida | código INCA-A, descripción y probabilidad por turno |

## Arquitectura y entrenamiento

ChildCI es un CRF secuencial entrenado con `python-crfsuite` (versión recomendada 0.9.12). Modela la secuencia de turnos de una conversación etiquetándolos conjuntamente, de modo que la predicción de un turno depende del contexto de los turnos anteriores y de los roles de los hablantes (niño o cuidador). El modelo distingue hablantes individuales y sus roles, y acepta nombres de hablante personalizados mediante un mapeo JSON `{"Sam": "child", "Alex": "caregiver"}`.

El entrenamiento usa las anotaciones manuales del corpus New England de CHILDES: unos 56.000 enunciados anotados en 137 transcripciones de interacciones niño-cuidador grabadas durante juego semiestructurado a los 14, 20 y 32 meses. La evaluación se hizo con validación cruzada de cinco pliegues reteniendo transcripciones completas para test. El checkpoint publicado está entrenado con los 56.000 enunciados completos. No se menciona RLHF, DPO ni datos adicionales fuera del corpus.

Como innovación práctica frente a Nikolaus et al. (2022), el modelo acepta texto plano sin anotaciones de categorías gramaticales, a cambio de una ligera pérdida de precisión (69,87 % frente al 72,33 % del CRF original). Para ficheros CHAT usa el lector de PyLangAcq 0.17.0 sobre las capas principales (main tiers) y permite indicar el código del niño objetivo (`child_code="CHI"` por defecto).

## Capacidades

- Clasificación de actos de habla en inglés con códigos INCA-A (preguntas, peticiones, respuestas, etc.).
- Procesamiento de conversaciones completas en orden cronológico, usando el contexto del intercambio completo.
- Distinción de hablantes y de sus roles (niño frente a cuidador), con mapeo de nombres personalizado.
- Lectura nativa de transcripciones CHAT (`.cha`) mediante PyLangAcq 0.17.0, extrayendo la secuencia de enunciados y los códigos de hablante de las main tiers.
- Salida con probabilidad del modelo para el código asignado, además del código y su descripción (`labels.json`).
- Exportación de resultados a CSV desde línea de comandos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un clasificador discriminativo.

## Casos de uso

- Investigación en adquisición del lenguaje: codificar automáticamente transcripciones de CHILDES con códigos INCA-A para estudios longitudinales de desarrollo comunicativo, sustituyendo parte del etiquetado manual.
- Anotación asistida de corpus infantiles: preetiquetar conversaciones y revisar manualmente solo los turnos de baja probabilidad, reduciendo el coste de anotación.
- Análisis de interacción niño-cuidador en clínica o logopedia: obtener perfiles de actos de habla (proporción de preguntas, peticiones, respuestas) por sesión de juego semiestructurado.
- Procesamiento de ficheros CHAT existentes: integrar ChildCI en pipelines que ya trabajan con `.cha` para añadir una capa de codificación pragmática sin conversión intermedia.
- Estudios comparativos entre edades: comparar distribuciones de actos de habla a los 14, 20 y 32 meses sobre el mismo corpus de referencia.
- Docencia y formación en lingüística computacional: ejemplo reproducible y ligero de etiquetado secuencial con CRF sobre datos reales de CHILDES, ejecutable en Google Colab.
- Validación de anotadores humanos: usar las probabilidades del modelo para detectar desacuerdos entre anotadores en corpus ya codificados.

## Benchmarks y rendimiento

| Evaluación | Exactitud o acuerdo | MCC | F1 ponderado |
|---|---:|---:|---:|
| ChildCI (media de cinco pliegues) | 69,87 % | 0,6727 | 0,6879 |
| Acuerdo interanotador humano (Snow et al., 1996) | 81–89 % | — | — |
| CRF original de Nikolaus et al. (2022, Tabla 1) | 72,33 % | — | — |

La exactitud media de ChildCI queda ligeramente por debajo del 72,33 % del CRF original, que requería anotaciones de categorías gramaticales. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; es un CRF con pesos discretos y el repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo, incluido portátil o entorno de Google Colab gratuito.
- Opciones de despliegue: script `predict.py` incluido (Python + `python-crfsuite==0.9.12`); para CHAT, dependencias opcionales de PyLangAcq 0.17.0 (`python-dateutil`, `requests`, `tabulate[widechars]`). No hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos neuronales.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del CRF y el tamaño del repositorio, el coste por conversación es bajo.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Exactitud | Requiere POS | Licencia |
|---|---|---|---:|---|---|
| ChildCI | CRF | New England (CHILDES), ~56k enunciados | 69,87 % | No | no disponible |
| CRF de Nikolaus et al. (2022) | CRF | New England (CHILDES) | 72,33 % | Sí | no disponible |
| Anotación humana (Snow et al., 1996) | Referencia | — | 81–89 % de acuerdo | — | — |

No se conocen otros modelos públicos comparables de clasificación INCA-A en la información disponible.

## Limitaciones y advertencias

- Solo inglés y solo conversaciones niño-cuidador; no está pensado para texto adulto general ni para otros idiomas.
- Exactitud de 69,87 %, por debajo del acuerdo interanotador humano (81–89 %): se recomienda revisión humana en usos sensibles.
- Entrenado únicamente con el corpus New England (juego semiestructurado a 14, 20 y 32 meses); puede degradarse en otros contextos, edades o corpus.
- Requiere entradas etiquetadas por hablante y con roles niño/cuidador correctamente mapeados; errores en el mapeo afectan a las predicciones.
- La licencia no está especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Es un clasificador discriminativo: no genera texto ni explica sus decisiones más allá de la probabilidad por turno.
- El lector CHAT omite turnos vacíos y reporta los saltos; conviene revisar esa salida en transcripciones ruidosas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/afourtassi/ChildCI
- Notebook de Google Colab: https://colab.research.google.com/drive/1xzmv1s3NZTMRB3rDnItsXKwkEcJbXNpO?usp=sharing
- Artículo de referencia (Nikolaus et al., 2022): https://ldr.lps.library.cmu.edu/article/532/galley/486/view/
- PyLangAcq 0.17.0: https://pypi.org/project/pylangacq/0.17.0/
- DOI del artículo: https://doi.org/10.34842/2022.0532
