# deerfieldgreen/psychic-doodle-spacy-risk-tags-cpu-0.1

## Resumen

psychic-doodle-spacy-risk-tags-cpu-0.1 es un modelo de reconocimiento de entidades y clasificación de texto desarrollado por el usuario deerfieldgreen, empaquetado como pipeline de spaCy (spaCy 3.8.x). Su tarea es analizar un párrafo de la sección de factores de riesgo (Item 1A) de un informe 10-K presentado ante la SEC y devolver, por un lado, etiquetas multiclase a nivel de documento indicando qué tipos de riesgo aparecen y, por otro, tramos de texto (`SpanCategorizer`) que marcan las frases relevantes aunque se solapen.

El modelo está orientado a un caso muy concreto del procesamiento de documentos financieros en inglés: extraer de forma estructurada riesgos corporativos (proveedores, regulación, competencia, ciberseguridad, litigios, deuda, etc.) a partir de texto largo y denso. Se entrenó sobre el corpus `eloukas/edgar-corpus` mediante etiquetado automático generado por dos modelos (Mistral 5 Nano como proponente y `baseten/mammoth-1` como verificador), sin anotación humana.

Es relevante porque demuestra un enfoque de bajo coste (etiquetado con LLM + filtrado por consenso) para crear anotadores especializados que corren en CPU a 0,013 segundos por párrafo (medido en un Apple M3 Pro), lo que permite procesar miles de informes 10-K sin GPU. Su tamaño de repositorio es de 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (modelo de vectores de palabras para clasificación de tipos de riesgo + componente de span categorization para frases); no es un transformer |
| Parametros totales | No disponible (empaquetado spaCy de aproximadamente 0,4 GB en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa texto por párrafos, sin ventana de contexto explícita documentada |
| Tipos de cuantizacion | No aplica; el modelo se distribuye como pipeline spaCy en CPU, sin variantes GGUF ni cuantizaciones publicadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pipeline spaCy cargable con `spacy.load` (repositorio descargado vía `snapshot_download` de Hugging Face) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal de tipo transformer de gran escala, sino un pipeline de spaCy 3.8.x con dos componentes principales: un clasificador de texto multiclase (`doc.cats`) que asigna probabilidades a diez tipos de riesgo, y un componente de `SpanCategorizer` (`doc.spans["sc"]`) que etiqueta frases con las categorías `COMPANY`, `PRODUCT`, `COUNTRY`, `REGULATION`, `RISK_EVENT` e `IMPACT`. La model card indica que esta variante utiliza vectores de palabras y está pensada para ejecución en CPU; no se detallan el número de capas, dimensiones de embeddings ni hiperparámetros de entrenamiento.

El entrenamiento se realizó sobre `eloukas/edgar-corpus`. Las etiquetas se generaron sin anotación humana: Mistral 5 Nano propuso tipos de riesgo y frases para 2.497 párrafos, y `baseten/mammoth-1` verificó cada propuesta, conservándose únicamente las coincidencias positivas. Cuando ambos modelos discrepaban sobre un tipo de riesgo, ese ejemplo se descartó del entrenamiento. La partición de conjuntos se hizo por empresa, de modo que no hubiera solapamiento de formulaciones repetidas entre entrenamiento y evaluación.

## Capacidades

- Clasificación multiclase de tipos de riesgo en párrafos de 10-K: proveedores y socios, regulación, competencia, ciberseguridad y datos, economía y exterior, patentes y litigios, personas, deuda y liquidez, tenencia de acciones y desastres y enfermedades.
- Etiquetado de frases mediante span categorization, con categorías `COMPANY`, `PRODUCT`, `COUNTRY`, `REGULATION`, `RISK_EVENT` e `IMPACT`, incluyendo soporte para tramos solapados.
- Inferencia rápida en CPU (0,013 segundos por párrafo en un Apple M3 Pro), apta para procesamiento masivo de documentos.
- Procesamiento de texto en inglés exclusivamente.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente. Es un anotador discriminativo de intención estrecha.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de factores de riesgo en informes 10-K: procesar el Item 1A de un filing y obtener automáticamente la lista de tipos de riesgo presentes en cada párrafo para construir índices o resúmenes estructurados. El pipeline está diseñado exactamente para este flujo.
- Clasificación por lotes de corpus SEC: con 0,013 segundos por párrafo en CPU, se pueden procesar decenas de miles de párrafos de centenares de empresas sin coste de GPU, lo que permite pipelines de vigilancia documental continuos.
- Extracción de menciones de países, reguladores y eventos de riesgo: los spans `COUNTRY`, `REGULATION` y `RISK_EVENT` permiten vincular un riesgo declarado a una jurisdicción o a un tipo de evento concreto, útil para análisis de exposición geográfica y regulatoria.
- Primer filtro en pipelines de extracción más complejos: usar el clasificador de tipos de riesgo como etapa previa para enrutar solo los párrafos relevantes hacia modelos generativos de mayor coste, reduciendo el gasto computacional.
- Análisis longitudinal de disclosures: aplicar el modelo a la misma empresa en varios ejercicios (el entrenamiento cubre formulaciones de 2012 a 2020) para detectar nuevos tipos de riesgo o cambios en las frases señaladas entre años.
- Investigación sobre etiquetado débil: servir como referencia reproducible de un pipeline de anotación automática con verificación por consenso, útil para estudios metodológicos sobre calidad de etiquetas generadas por LLM.
- Prototipado de herramientas de cumplimiento y due diligence: integración en cuadros de mando internos que resuman riesgos por secciones sin requerir infraestructura de GPU.

## Benchmarks y rendimiento

La model card advierte explícitamente que las cifras miden **acuerdo con un juez externo (un modelo de IA)** y no precisión frente a anotación humana. La evaluación se hizo sobre 300 párrafos de Apple, Nvidia, Tesla y Meta no vistos en entrenamiento: macro-F1 para tipos de riesgo y micro-F1 para frases.

| Modelo | Tipos de riesgo (macro-F1) | Frases (micro-F1) |
|---|---|---|
| Este modelo (vectores de palabras, CPU) | 0,725 | 0,428 |
| Transformer para tipos + vectores de palabras para frases | 0,770 | 0,428 |
| Laya sin entrenar (línea base) | 0,587 | 0,342 |

| Comprobación | Ganancia sobre línea base (rango 95%) | Resultado |
|---|---|---|
| Tipos de riesgo | +0,138 (+0,086 a +0,188) | Pasa |
| Frases | +0,086 (+0,043 a +0,122) | Pasa |

Acuerdo por tipo de riesgo (F1):

| Tipo de riesgo | F1 |
|---|---|
| Suppliers and partners | 0,628 |
| Regulation | 0,755 |
| Competition | 0,643 |
| Cyber and data | 0,692 |
| Economy and abroad | 0,697 |
| Patents and lawsuits | 0,772 |
| People | 0,786 |
| Debt and cash | 0,486 |
| Owning the shares | 0,907 |
| Disasters and disease | 0,880 |

Acuerdo por categoría de frase (F1):

| Frase | F1 |
|---|---|
| COMPANY | 0,000 |
| PRODUCT | 0,000 |
| COUNTRY | 0,660 |
| REGULATION | 0,000 |
| RISK_EVENT | 0,457 |
| IMPACT | 0,587 |

Velocidad declarada: 0,013 segundos por párrafo en un Apple M3 Pro (CPU). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no cubre esas tareas.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no se requiere GPU.
- Repositorio de aproximadamente 0,4 GB en disco, mayoritariamente pesos de spaCy y vectores de palabras.
- Dependencias: `spacy>=3.8.14,<3.9` y `huggingface_hub`.
- Cabe en cualquier máquina portátil; el rendimiento medido es de 0,013 s por párrafo en un Apple M3 Pro.
- Despliegue mediante `spacy.load(snapshot_download(...))`; no aplican opciones como vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- No se han publicado mediciones de memoria RAM pico ni de throughput con batching; el tamaño de 0,4 GB sugiere un consumo de RAM moderado, pero no hay dato oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Tipos de riesgo (macro-F1) | Frases (micro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psychic-doodle-spacy-risk-tags-cpu-0.1 (este modelo) | spaCy, vectores de palabras, CPU | 0,725 | 0,428 | Apache 2.0 | Hugging Face |
| Variante transformer para tipos + word vectors para frases (misma autora) | spaCy híbrido | 0,770 | 0,428 | No disponible en la información | No disponible en la información |
| Laya sin entrenar | spaCy base | 0,587 | 0,342 | No disponible en la información | No disponible en la información |

No se dispone de datos de otros modelos públicos de extracción de tipos de riesgo en 10-K comparables en las fuentes consultadas.

## Limitaciones y advertencias

- Las métricas son de acuerdo con un juez LLM, no de precisión frente a anotación humana. No existe conjunto de referencia anotado por personas.
- Los dos etiquetadores automáticos (Mistral 5 Nano y `baseten/mammoth-1`) pueden compartir puntos ciegos y el modelo aprende ese sesgo.
- Una frase que Mistral nunca propuso en el proceso de anotación queda sin etiquetar; el catálogo de frases es, por tanto, cerrado al conjunto que generó el anotador.
- Las categorías `COMPANY`, `PRODUCT` y `REGULATION` obtienen F1 de 0,000 en la evaluación, por lo que no son utilizables de forma fiable en producción.
- El tipo de riesgo "Debt and cash" logra un F1 bajo (0,486) respecto al resto de categorías.
- Cobertura limitada a informes 10-K en inglés presentados entre 2012 y 2020; el dominio fuera de ese rango temporal (y fuera de inglés) no está validado.
- El modelo no ha sido evaluado en documentos distintos de los 10-K y los cinco años cubiertos.
- Aunque la licencia es Apache 2.0, la model card recalca que es un proyecto de aprendizaje y que no constituye asesoramiento financiero.
- No se han publicado análisis de sesgos, seguridad ni robustez frente a texto adversario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deerfieldgreen/psychic-doodle-spacy-risk-tags-cpu-0.1
- Dataset de entrenamiento: `eloukas/edgar-corpus` en Hugging Face (identificador citado en la model card; no se ha incluido URL directa en la información disponible)
- No se proporcionan otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
