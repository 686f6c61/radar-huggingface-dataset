# gitmodelmujtaba/gliner-snomed-biomed

## Resumen

GLiNER-BioMed es un modelo de reconocimiento de entidades nombradas (NER) de vocabulario abierto especializado en texto clínico en inglés, desarrollado por el autor de Hugging Face gitmodelmujtaba (Mujtaba Hussain). Se basa en la arquitectura GLiNER (Generalist and Lightweight Model for Named Entity Recognition) y ha sido ajustado sobre 75.491 menciones de entidades clínicas anotadas (gold) procedentes de narrativas de historia clínica electrónica (EHR) para la extracción de conceptos clínicos mapeables a SNOMED CT.

El modelo resuelve un problema clásico del procesamiento de lenguaje natural clínico: la extracción de entidades sin cabeceras de etiquetas fijas, permitiendo definir las etiquetas en tiempo de inferencia (zero-shot y open-vocabulary). Está pensado para ejecutarse en CPU (aproximadamente 120 ms por nota en CPU con AVX2), lo que lo hace relevante para entornos hospitalarios o de investigación con recursos de GPU limitados y para flujos de human-in-the-loop.

El repositorio ocupa 2,2 GB y se distribuye bajo licencia Apache 2.0, con la librería `gliner` como dependencia de ejecución. El modelo se acompaña de un ecosistema de recursos relacionados (un linker SapBERT, un Space de demostración y conjuntos de datos de guías clínicas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLiNER (span-based, bidireccional, open-vocabulary NER) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `gliner`), no disponible el detalle de ficheros |
| Tarea (pipeline) | token-classification |
| Tamaño del repositorio | 2,2 GB |
| Métricas declaradas | macro-IoU, F1, precision, recall |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER: un encoder de tipo transformer que representa tanto el texto como las etiquetas de entidad en un espacio compartido y puntúa spans candidatos de forma bidireccional. Esto permite el reconocimiento de entidades de vocabulario abierto, es decir, las etiquetas se proporcionan en el momento de la inferencia sin necesidad de reentrenar una cabeza de clasificación fija.

El ajuste se realizó sobre 75.491 menciones de entidades clínicas anotadas manualmente (gold) procedentes de narrativas de EHR, orientadas a la extracción clínica para SNOMED CT. La model card menciona un bucle cerrado de aprendizaje activo (active learning) con un motor de discrepancia basado en IoU de caracteres que resuelve el 78,8 % de los spans perdidos o con desplazamiento de límites a partir de la retroalimentación de clínicos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas de vocabulario abierto (open-vocabulary NER) en texto clínico en inglés.
- Extracción zero-shot: permite definir etiquetas arbitrarias en tiempo de inferencia sin reentrenamiento.
- Clases clínicas evaluadas: trastorno clínico, hallazgo clínico, procedimiento quirúrgico, estructura corporal, medicación y medición diagnóstica.
- Extracción de spans multi-palabra compuestos (p. ej., "acute biliary pancreatitis", "laparoscopic cholecystectomy").
- Capacidad de generalización zero-shot a abreviaturas de pacientes hospitalizados no vistas (p. ej., "SBP", "viral load", "d/c").
- Soporte de relation extraction (según las etiquetas del repositorio y la descripción del proyecto).
- Integración con un linker SapBERT para el mapeo de entidades a SNOMED CT, RxNorm y LOINC.
- Ejecución en CPU sin GPU (aproximadamente 120 ms por nota en CPU AVX2).
- Soporte de umbral de confianza configurable (`threshold`) en la API de predicción.

## Casos de uso

- Extracción de entidades clínicas en notas de EHR: el modelo identifica trastornos, procedimientos, hallazgos y medicaciones en narrativas clínicas en inglés, facilitando la codificación clínica asistida por humano con supervisión clínica.
- Codificación clínica asistida (human-in-the-loop): combinado con el linker SapBERT, mapea las entidades extraídas a SNOMED CT, RxNorm y LOINC para apoyar la codificación de diagnósticos y procedimientos.
- Aprendizaje activo con retroalimentación de clínicos: el motor de discrepancia basado en IoU de caracteres permite incorporar correcciones de clínicos y resolver spans perdidos o con límites incorrectos.
- Minería de guías clínicas: el modelo puede procesar documentos de guías clínicas para extraer conceptos clínicos y alimentar grafos de conocimiento o sistemas de Graph-RAG.
- Procesamiento por lotes en entornos sin GPU: al ejecutarse en CPU en torno a 120 ms por nota, es adecuado para pipelines de extracción en infraestructura hospitalaria con recursos limitados.
- Investigación en NLP biomédico: evaluación de extracción zero-shot de entidades clínicas y estudio de generalización a abreviaturas y vocabulario no visto.
- Construcción de conjuntos de datos etiquetados: generación de anotaciones preliminares para revisión humana en la creación de corpus clínicos anotados.

## Benchmarks y rendimiento

| Métrica | Resultado | Notas |
|---|---|---|
| Recall global | 86,52 % | Captura 854 de 987 menciones gold |
| Macro-IoU | 0,8412 | Límites de span en frases compuestas |
| Precision | 69,26 % | Alta sensibilidad para revisión clínica exploratoria |
| F1 | 76,93 % | Media armónica en 6 clases clínicas |
| Latencia de inferencia en CPU | ~120 ms | CPU multinúcleo AVX2, sin GPU |

Recall por clase clínica:

| Clase de entidad | Recall | Ejemplos representativos |
|---|---|---|
| clinical disorder | 91,62 % | acute biliary pancreatitis, severe pre-eclampsia, cholelithiasis |
| surgical procedure | 89,88 % | laparoscopic cholecystectomy, external cephalic version, cervical cerclage |
| clinical finding | 82,83 % | severe epigastric abdominal pain, reduced fetal movements, diaphoresis |
| body structure | 77,11 % | gallbladder, common bile duct, uterine scar, myocardium |
| medication y diagnostic measurement | open-vocab | Cefepime 2g IV, Lisinopril 20mg, serum CA-125, HbA1c, platelet count |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,2 GB, por lo que el modelo completo en precisión nativa requeriría del orden de esa magnitud de memoria, aunque no se detalla la precisión de los pesos.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU (AVX2 multinúcleo) con aproximadamente 120 ms por nota.
- Cabe en GPU de consumo: no disponible; el diseño prioriza la ejecución en CPU.
- Opciones de despliegue: librería `gliner` (PyTorch), con `GLiNER.from_pretrained(...)` y `model.predict_entities(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 120 ms por nota en CPU multinúcleo AVX2; no se proporciona throughput en GPU.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a otros modelos de NER clínico. Como referencia de categoría, el modelo se sitúa en la familia GLiNER (NER de vocabulario abierto), pero no se aportan datos de parámetros, contexto ni rendimiento de alternativas concretas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER-BioMed (este modelo) | no disponible | no disponible | Recall 86,52 %, F1 76,93 %, Macro-IoU 0,8412 | Apache 2.0 | Hugging Face |
| Alternativas de NER clínico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se declara soporte multilingüe.
- La precisión es moderada (69,26 %) con alta sensibilidad (86,52 %), lo que implica falsos positivos y requiere revisión humana.
- No es un dispositivo médico certificado; requiere supervisión clínica antes de cualquier decisión sobre pacientes.
- Diseñado para investigación en NLP biomédico, minería de guías clínicas y asistencia a la codificación con humano en el bucle.
- Riesgo de alucinación o de extracción incorrecta de spans en abreviaturas ambiguas o vocabulario no visto; la model card menciona generalización zero-shot a abreviaturas, pero no se cuantifica su fiabilidad.
- La longitud de contexto no está especificada, lo que limita conocer el tamaño máximo de nota procesable de una sola vez.
- No se detallan sesgos conocidos del modelo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el uso clínico directo queda fuera del alcance previsto por el autor.
- El número de descargas (38) y de likes (0) es bajo, lo que sugiere poca validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/gliner-snomed-biomed
- SapBERT Tri-Linker: https://huggingface.co/gitmodelmujtaba/sapbert-snomed-loinc-rxnorm
- Space de demostración (Clinical Tri-Linker): https://huggingface.co/spaces/gitmodelmujtaba/clinical-gliner-relec-rag
- Medical Guidelines KG v3.0: https://huggingface.co/spaces/gitmodelmujtaba/medical-guidelines-kg
- Medical Guidelines Parquet v3.0: https://huggingface.co/datasets/gitmodelmujtaba/medical-guidelines-raw
- Hallucination Eval Leaderboard: https://huggingface.co/spaces/gitmodelmujtaba/neuro-symbolic-eval-leaderboard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
