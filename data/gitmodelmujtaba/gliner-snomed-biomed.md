# gitmodelmujtaba/gliner-snomed-biomed

## Resumen

GLiNER-BioMed es un modelo de reconocimiento de entidades nombradas (NER) de vocabulario abierto especializado en texto clínico y biomédico, desarrollado por el autor independiente Mujtaba Hussain (`gitmodelmujtaba`). Se construye sobre la arquitectura GLiNER, un enfoque de extracción de entidades zero-shot que permite definir las clases de entidad en tiempo de inferencia mediante etiquetas en lenguaje natural, sin necesidad de reentrenar el modelo. En este caso, el ajuste se ha realizado sobre 75.491 menciones de entidades clínicas anotadas como gold standard procedentes de narrativas de historia clínica electrónica (EHR).

El modelo aborda un problema clásico en el procesamiento de lenguaje natural clínico: la extracción de entidades con límites precisos y vocabulario abierto sobre taxonomías como SNOMED CT, donde la variabilidad terminológica y las abreviaturas son extremas. Incluye además un componente de extracción de relaciones clínicas (denominado RelEC) que conecta las entidades extraídas mediante relaciones dirigidas como `treats`, `caused_by`, `indicated_for`, `anatomical_site` o `evaluates`.

Su relevancia actual radica en que ofrece inferencia en CPU con latencia declarada de aproximadamente 120 ms por nota clínica, lo que lo hace desplegable sin GPU en entornos hospitalarios con restricciones de infraestructura. El repositorio ocupa 2,2 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. No se especifican en la información disponible el número de parámetros ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER zero-shot de vocabulario abierto); arquitectura interna del encoder no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `gliner`, framework PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en GLiNER, una familia de arquitecturas para NER de vocabulario abierto que combina un encoder de texto con un mecanismo de emparejamiento entre representaciones de tokens y representaciones de las etiquetas de entidad proporcionadas en la consulta. Esto permite extraer clases no vistas durante el entrenamiento simplemente describiéndolas en lenguaje natural, lo que encaja con la naturaleza heterogénea de la terminología clínica. La información disponible no detalla el encoder concreto, el número de capas ni la dimensión de los embeddings.

El ajuste se realizó sobre 75.491 menciones gold de entidades clínicas extraídas de narrativas EHR, cubriendo seis categorías: trastornos clínicos, hallazgos clínicos, procedimientos quirúrgicos, estructuras corporales, medicaciones y mediciones diagnósticas. El autor describe un bucle de aprendizaje activo de dos niveles ("Closed-Loop Active Learning Comparator") que ingiere desplazamientos de límites medidos por IoU de caracteres y falsos negativos respecto a las anotaciones gold, y que según la model card resuelve el 78,8 % de entidades previamente omitidas en tiempo real. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de entidades clínicas zero-shot con clases definidas en tiempo de inferencia mediante etiquetas en lenguaje natural.
- Reconocimiento de seis clases predefinidas: `clinical disorder`, `clinical finding`, `surgical procedure`, `body structure`, `medication` y `diagnostic measurement`.
- Extracción de relaciones clínicas dirigidas (RelEC): `treats`, `caused_by`, `indicated_for`, `anatomical_site` y `evaluates`.
- Generalización zero-shot a notas de ingreso no vistas, con resolución de abreviaturas clínicas como "SBP" (primary bacterial peritonitis), "viral load" o "d/c".
- Extracción de límites precisos en menciones compuestas de múltiples palabras (procedimientos quirúrgicos y trastornos).
- Inferencia optimizada para CPU con paralelismo AVX2.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente extractivo (token-classification).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Estructuración de notas clínicas en historia electrónica: el modelo procesa narrativas libres y devuelve entidades etiquetadas por categoría, lo que permite poblar campos estructurados de la EHR sin reglas manuales ni anotación previa.
- Codificación asistida a SNOMED CT: combinado con el modelo enlazador SapBERT Tri-Linker del mismo autor, las entidades extraídas se pueden mapear a códigos de la taxonomía, acelerando la codificación clínica y la facturación.
- Construcción de grafos de conocimiento clínico: las relaciones RelEC (`treats`, `caused_by`, `anatomical_site`) permiten generar tripletas para un Graph-RAG sobre el que consultar historiales de pacientes.
- Revisión exploratoria de documentos clínicos: con una precisión del 69,26 % y un recall del 86,52 %, el modelo está orientado a flujos de alta sensibilidad donde un revisor humano valida las extracciones, reduciendo el tiempo de lectura.
- Extracción de medicación y pautas posológicas: detecta menciones como "Cefepime 2g IV q8h" o "Lisinopril 20mg", útil para conciliación medicamentosa y detección de interacciones.
- Investigación clínica y cohortes: identificación de pacientes con diagnósticos o procedimientos concretos en grandes volúmenes de notas, gracias a la inferencia en CPU que abarata el procesamiento por lotes.
- Detección de hallazgos y síntomas para triaje: la categoría `clinical finding` (recall del 82,83 %) permite señalar signos y síntomas relevantes en notas de urgencias.
- Despliegue en entornos sin GPU: la latencia declarada de ~120 ms por nota en CPU multinúcleo permite integrar el modelo en servicios hospitalarios con infraestructura limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición de validación con anotaciones gold:

| Metrica | Valor | Detalle |
|---|---|---|
| Recall | 86,52 % | 854 de 987 menciones gold recuperadas |
| Macro-IoU | 0,8412 | Precisión de límites en menciones compuestas |
| Precision | 69,26 % | Orientado a sensibilidad en revisión exploratoria |
| F1 | 76,93 % | Media armónica precision-recall |

Recall por categoría:

| Categoria | Recall |
|---|---|
| Trastornos clínicos | 91,62 % |
| Procedimientos quirúrgicos | 89,88 % |
| Hallazgos clínicos | 82,83 % |
| Estructuras corporales | 77,11 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar), ni cifras de throughput más allá de la latencia aproximada de 120 ms por nota en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor declara que el modelo no requiere GPU para inferencia.
- GPU recomendadas: no especificadas; al ser un modelo extractivo de tamaño moderado (repositorio de 2,2 GB), cabría en GPUs de consumo como RTX 3060 o superiores, aunque no hay datos oficiales.
- CPU: inferencia optimizada con AVX2 y paralelismo multinúcleo, ~120 ms por nota clínica en CPU estándar multinúcleo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `gliner` (PyTorch) mediante `GLiNER.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que en general no aplican a modelos de token-classification.
- Latencia y throughput: ~120 ms por nota en CPU; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLiNER-BioMed (este) | NER zero-shot clínico | no disponible | no disponible | Vocabulario abierto + RelEC | Apache 2.0 | Hugging Face |
| SapBERT Tri-Linker (mismo autor) | Entity linking | no disponible | no disponible | Enlace a SNOMED/LOINC/RxNorm | no disponible | Hugging Face |
| GLiNER base (familia) | NER zero-shot general | no disponible | no disponible | Vocabulario abierto | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables que permitan una comparación cuantitativa directa. La comparativa se limita a rol funcional y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado en castellano ni en otros idiomas.
- Precisión moderada (69,26 %), lo que implica una tasa relevante de falsos positivos; el modelo está pensado para revisión asistida, no para extracción autónoma sin validación.
- Riesgo de alucinación de límites: aunque el Macro-IoU es alto, las menciones compuestas pueden fragmentarse o extenderse incorrectamente.
- El rendimiento se ha medido sobre una partición de validación concreta; no hay evidencia de evaluación en dominios clínicos distintos (por ejemplo, notas de enfermería, informes radiológicos o textos en otros sistemas EHR).
- La resolución de abreviaturas depende del contexto y puede fallar en jerga institucional específica.
- El componente de relaciones RelEC se describe en la model card, pero no se detallan métricas de evaluación propias para la extracción de relaciones.
- Aunque la licencia Apache 2.0 permite uso comercial, el tratamiento de datos clínicos está sujeto a normativa de protección de datos (RGPD, HIPAA) que el usuario debe cumplir independientemente de la licencia del modelo.
- Modelo con muy poca tracción comunitaria (4 descargas, 0 likes en el momento de la consulta); no hay validación independiente de los resultados declarados.
- No se especifican los parámetros ni el contexto, lo que dificulta estimar con precisión los requisitos de memoria y los límites de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/gliner-snomed-biomed
- Demo interactiva (Space): https://huggingface.co/spaces/gitmodelmujtaba/clinical-gliner-relec-rag
- Modelo enlazador SapBERT Tri-Linker: https://huggingface.co/gitmodelmujtaba/sapbert-snomed-loinc-rxnorm
- Perfil del autor: https://huggingface.co/gitmodelmujtaba
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
