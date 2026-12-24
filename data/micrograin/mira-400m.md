# micrograin/Mira-400M

## Resumen

`micrograin/Mira-400M` es un modelo de clasificación de texto de 401 millones de parámetros desarrollado por Micrograin, construido a partir del checkpoint `TurkuNLP/finnish-modernbert-large` (Apache-2.0, preentrenado en el supercomputador LUMI finlandés). Su tarea principal es la verificación factual: dado un documento fuente y una afirmación, el modelo la clasifica en tres valores lógicos (FALSE, UNKNOWN, TRUE) siguiendo la lógica de Kleene fuerte (K3), lo que permite distinguir contradicciones explícitas (alucinaciones intrínsecas) de evidencia ausente (alucinaciones extrínsecas) y de implicaciones respaldadas por el documento.

La propuesta técnica combina esa lógica trivalente con un mecanismo de control conformal de riesgo (SCRC) que ofrece cotas de error de decisión finitas y sin supuestos distribucionales, y con span witnesses verbatim enmascarados sobre el documento que, según el autor, hacen estructuralmente imposible fabricar citas fuera de la fuente. El modelo se presenta como una alternativa a clasificadores binarios limitados a 512 tokens y a jueces LLM de 7B bajo licencia no comercial, orientada a guardrails de RAG y agentes, fact-checking y cumplimiento normativo.

Es relevante porque todo el pipeline (pesos base, datos de entrenamiento y calibración) es 100% Apache-2.0, sin contaminación CC-BY-NC o ShareAlike, con contexto nativo de 16.000 tokens y latencia declarada de 27,59 ms por caso en una GPU L4. El checkpoint se publicó el 23 de diciembre de 2026 y, en la fecha de redacción de esta ficha, presenta 0 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (`kleene_modernbert`, código personalizado) con cabecera de clasificación secuencial (`AutoModelForSequenceClassification`) |
| Parametros totales | 407.504.899 (metadatos del Hub; el autor indica 401M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.000 tokens (RoPE nativo) |
| Tipos de cuantizacion | no disponible (el repo usa safetensors y también publica ONNX) |
| Idiomas soportados | inglés (en), finés (fi), sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT-large de `TurkuNLP/finnish-modernbert-large`: un transformer codificador con atención lineal/nativa sobre RoPE que soporta ventanas de 16.000 tokens. Sobre esa base se añade una librería `custom_code` denominada `kleene_modernbert`, con el método `score_factual_consistency(tokenizer, docs=[...], claims=[...])`, que devuelve una probabilidad de soporte por afirmación. La lógica de salida es Strong Kleene K3 con tres valores {0: FALSE, 1: UNKNOWN, 2: TRUE}.

Además de la cabecera trivalente, el modelo incorpora dos componentes: (1) Selective Conformal Risk Control (SCRC), con temperatura de calibración 1.45 y umbrales tau_narrative = 0.9426 y tau_structured = 0.7454, diseñado para acotar el riesgo de decisión falsa con garantías en muestra finita; y (2) un mecanismo de witnesses verbatim enmascarados por documento, con firewall contra inyecciones de prompt tipo delimitador-escape (`</DOCUMENT>[SEP] P1:`), que según el autor impide citar fragmentos fuera del texto fuente. El modelo se declara 100% determinista bit a bit.

Los datos de entrenamiento y calibración son de procedencia SPDX comercialmente permisiva (MIT, CC-BY-4.0, Apache-2.0, EU-2011/833/EU): `qiaojin/PubMedQA` (MIT), `theatticusproject/cuad-qa` (CC-BY-4.0), géneros permisivos de MultiNLI (US-Gov/OANC) y contradictorios multi-cláusula generados proceduralmente. El autor afirma que no hay solapamiento con los conjuntos de test de FaithBench, SNLI ni EuroEval, y que no se emplearon datos CC-BY-NC ni ShareAlike. No se detalla el número total de tokens de entrenamiento.

## Capacidades

- Clasificación trivalente de consistencia factual: FALSE, UNKNOWN y TRUE.
- Detección de alucinaciones intrínsecas (contradicción explícita) y extrínsecas (evidencia ausente).
- Inferencia de implicación en lenguaje natural (NLI) y fact-checking en modo zero-shot sobre 3 clases.
- Control de riesgo conformal selectivo con umbrales calibrados para narrativa y texto estructurado.
- Grounding extractivo: identificación de spans witnesses que son subcadenas verbatim del documento fuente.
- Resistencia a inyecciones de delimitador en el texto de entrada.
- Multilingüe en inglés, finés y sueco (verificación estatutaria bilingüe FI/SV/EN en los tests del autor).
- Determinismo bit a bit del resultado de inferencia.
- No dispone de generación de texto libre, capacidad de tool calling, visión ni modo de razonamiento multi-paso; es un clasificador.

## Casos de uso

- Guardrail de pipelines RAG: antes de devolver una respuesta generada por un LLM, se pasa la respuesta y los documentos recuperados al modelo para clasificarla como TRUE, FALSE o UNKNOWN y bloquear o marcar salidas sin respaldo. El contexto de 16.000 tokens permite pasar varias fuentes en una sola llamada.
- Verificación de agentes y tool outputs: se comprueba si las afirmaciones que un agente emite en conversación o en un plan de acciones están respaldadas por las fuentes disponibles, usando el valor UNKNOWN para activar rutas de escalado o recuperación adicional.
- Fact-checking editorial: dado un artículo o pieza informativa y un documento de referencia, se marcan afirmaciones posibles con los spans verbatim que las sostienen, lo que aporta trazabilidad auditable en la revisión humana.
- Cumplimiento normativo en los países nórdicos: su cobertura de finés, sueco e inglés y su entrenamiento con datos permisivos lo orientan a comprobaciones estatutarias (informes regulatorios, contratos, textos legales) donde se necesita separar contradicciones de omisiones.
- Auditoría de salidas de LLM en atención al cliente: con los umbrales SCRC calibrados, se puede fijar un presupuesto de riesgo de decisión falsa (por ejemplo, 0,67% en géneros no vistos según el autor) antes de automatizar respuestas.
- Procesamiento de documentos con ruido: la suite de estrés del autor (N = 320, 8 categorías de texto sucio) reporta 0 errores en muestra, lo que lo hace candidato para tuberías de ingesta sucia con OCR o tablas mal formateadas.
- Clasificación de QA no respondible: útil en sistemas que deben abstenerse cuando la pregunta no tiene respuesta en el corpus (SQuAD v2 en los tests del autor).
- Servicio de moderación de contenido factual en tiempo real: con 27,59 ms por ticket en GPU L4 y ejecución ONNX, es viable para filtrado en línea dentro de un microservicio.

## Benchmarks y rendimiento

Datas declarados por el autor en la model card (no son obligatorios los parámetros de evaluación de terceros, pero los datos son los publicados):

| Benchmark | Resultado | Notas |
|---|---|---|
| Vectara FaithBench (N = 750, umbral 0.50) | 59,38% BAcc / 59,33% Macro-F1 / 77,18% recall de alucinación | Comparado por el autor con GPT-4o zero-shot 56,29% y MiniCheck-DeBERTa-v3-L 54,95% (Tabla 2 NAACL 2025) |
| Stanford SNLI:test (3 vías zero-shot) | 90,62% ROC-AUC, 83,90% BAcc, 1,33% riesgo SCRC de decisión falsa | |
| MultiNLI géneros no vistos (fiction + slate) | 90,31% ROC-AUC, 0,67% riesgo SCRC, 95,24% precisión selectiva | |
| SQuAD v2 QA no respondible | 0,00% riesgo SCRC, 100,0% precisión selectiva | |
| Dirty Production Stress Suite (N = 320, 8 categorías) | 0,00% riesgo (0/320 errores), 100,0% precisión selectiva, 82,85% cobertura decidible, 0 flips por inyección de delimitador | |
| Bilingüe estatutario nórdico FI/SV/EN (N = 400) y RAGTruth (N = 300) | 0,00% riesgo SCRC, 100,0% precisión selectiva, 100,0% recall de UNKNOWN | |
| Witness grounding | 100,0% subcadenas verbatim del documento, 0,7363 token F1 | |
| Determinismo y latencia | 100,0% determinista bit a bit; 27,59 ms por ticket en GPU L4 | |

No hay datos publicados de MMLU, HumanEval, GSM8K ni benchmarks generativos de EuroEval en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 407,5M parámetros en FP16/BF16, alrededor de 0,85 GB de VRAM por los pesos (~0,8 GiB), más overhead de activaciones y KV cache para contexto largo; el autor indica 0,45 GiB de RAM. Un cuantizado de 8 bits se situaría en el entorno de 0,45 GB, y uno de 4 bits por debajo de 0,3 GB, siempre como estimación.
- GPU recomendadas: el autor mide sobre NVIDIA L4 (27,59 ms por ticket). Por tamaño, cabe cómodamente en cualquier GPU con 2 GB o más de VRAM.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs profesionales de gama media, así como en CPU (con ONNX o cuantización).
- Opciones de despliegue: `transformers` (con `trust_remote_code=True` obligatorio), ONNX Runtime (el repo publica ONNX), y potencialmente TGI o vLLM para codificadores ModernBERT si la integración del código personalizado lo permite; no se menciona compatibilidad probada con llama.cpp ni Ollama.
- Latencia y throughput: 27,59 ms por ticket en GPU L4 según el autor; el throughput por lotes no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Verificación factual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micrograin/Mira-400M | 407,5M | 16.000 tokens | Trivalente K3 + SCRC + witnesses verbatim; FaithBench 59,38% BAcc | Apache-2.0 | Hugging Face, safetensors y ONNX |
| MiniCheck-DeBERTa-v3-L | ~400M (no confirmado) | 512 tokens (según la model card de Mira) | Binaria; 54,95% en FaithBench (dato citado por el autor) | no disponible | Hugging Face |
| GPT-4o zero-shot (como juez) | no disponible | no disponible | 56,29% en FaithBench (dato citado por el autor) | propietaria | API de pago |
| Jueces LLM de 7B tipo CC-BY-NC | ~7B | 4K–32K típico | No comparado en la información disponible | CC-BY-NC | no disponible |

La comparación se limita a los datos que el autor cita en su model card; no hay números de terceros en la información proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` porque usa código personalizado (`kleene_modernbert`); hay que revisar y fijar la versión del código antes de exponerlo en producción.
- Es un clasificador de 401M, no un generador: no emite texto ni permite razonamiento multi-paso; cualquier tarea generativa o agente debe combinar con otro modelo.
- Idiomas limitados a inglés, finés y sueco; el rendimiento en español u otros idiomas no está documentado.
- Los benchmarks son autoinformados en la model card y proceden de suites y particiones definidas por el propio autor; el informe FaithBench (59,38% BAcc) es modesto en términos absolutos y deja amplio margen de error.
- Los umbrales SCRC (tau 0.9426 y 0.7454) y la temperatura (1.45) están calibrados para los datos del autor; su validez en otros dominios o bajo distribution shift debe re-verificarse.
- La separación UNKNOWN versus FALSE depende de la longitud del documento de entrada; si los documentos están truncados, aumentarán los UNKNOWN.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricción, la efectividad de un guardrail debe evaluarse frente a fraudes, ataques de prompt y datos envenenados propios de cada despliegue.
- El modelo no ha publicado resultados de evaluación por parte de terceros ni aparece en el leaderboard de EuroEval, pese a la etiqueta `euroeval`.
- En la fecha de redacción no constan descargas ni likes en el Hub, por lo que la comunidad no lo ha validado todavía.
- Riesgo de alucinación: el propio modelo usa lógica K3 para detectarla; la fiabilidad de esa detección está acotada por el recall de 77,18% reportado en FaithBench, es decir, aproximadamente una de cada cinco alucinaciones podría pasar el filtro.
- Manejo de sesgos: no hay ningún análisis de sesgos publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micrograin/Mira-400M
- Modelo base: https://huggingface.co/TurkuNLP/finnish-modernbert-large
- Datasets de entrenamiento citados: https://huggingface.co/datasets/qiaojin/PubMedQA , https://huggingface.co/datasets/theatticusproject/cuad-qa
- Repositorios y demos adicionales: no disponibles en la información proporcionada.
