# Chargezen/Chargezen-EvidenceSpan-12M-ONNX

## Resumen

Chargezen-EvidenceSpan-12M-ONNX es un clasificador de texto en formato ONNX desarrollado por Chargezen, orientado a la verificacion de citas cientificas y al cribado PRISMA de revisiones sistematicas. El modelo evalua pares de afirmacion manuscrita y resumen citado para detectar citas mal interpretadas y afirmaciones estadisticamente inconsistentes, todo ello de forma local, sin llamadas a servicios en la nube.

Tecnicamente combina un tokenizador por hash determinista (DomainWordHashTokenizer, 4096 slots con 512 buckets FNV-1a de 32 bits compatibles con Math.imul de JavaScript) con una columna de hechos computados que incluye 8 senales deterministas basadas en la prueba GRIM de Brown y Heathers (2017), granularidad de medias enteras, porcentajes, saltos poblacionales de preclinico a clinico, saltos causales de observacional a ensayo aleatorizado y cambios de significacion de valores p. El codificador consta de convoluciones dilatadas y un Transformer pre-norm de 5 capas, con 9.911.461 parametros activos y 11.545.765 totales, exportado a ONNX INT8 dinamico de 18,06 MB.

Su relevancia inmediata radica en que permite a equipos de revision sistematica cribar miles de pares afirmacion-resumen en milisegundos sobre CPU o en navegador mediante WebAssembly, con un techo de falsos positivos calibrado mediante prediccion conforme dividida. La calibracion se realizo exclusivamente sobre el split de validacion (alpha = 0,05, q_hat = 0,7773) y el modelo reporta un 0,00% de falsos positivos empiricos en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones dilatadas + Transformer pre-norm de 5 capas con columna de hechos computados (hook GRIM y diseno de estudio) |
| Parametros totales | 11.545.765 |
| Parametros activos | 9.911.461 |
| Longitud de contexto | 160 tokens |
| Tipos de cuantizacion | INT8 dinamico (18,06 MB) y FP32 (44,09 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx), tokenizador en JSON, configuracion en config.json |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida compuesta por un extractor de caracteristicas basado en convoluciones dilatadas y un Transformer pre-norm de 5 capas. A la representacion textual se le concatena una columna de 8 senales deterministas denominada Computed-Facts Hook, que evalua la prueba GRIM de Brown y Heathers (2017) para detectar imposibilidades de redondeo en medias enteras, comprueba la granularidad de porcentajes y conteos, identifica saltos poblacionales de modelos preclinicos a clinicos, detecta inferencias causales improcedentes a partir de estudios observacionales y comprueba inversiones de significacion en valores p. Este diseno ataca limitaciones conocidas de clasificadores puramente lexicales como TF-IDF o bag-of-words, que confunden resumenes fieles de estudios nulos o en ratones con exageraciones traslacionales.

El entrenamiento se realizo sobre el corpus Chargezen/PrismaCiteAuditBench-2027, que integra datos de SciFact (CC-BY-4.0, 559 filas; Wadden et al., EMNLP 2020) y PeerReview-Bench (CC-BY-4.0, 207 filas), con agrupacion por doc_id y control de contaminacion entre splits. La calibracion se ejecuto con prediccion conforme dividida sobre el split de validacion (alpha = 0,05, q_hat = 0,777281 con n = 78 registros limpios), sin tocar el conjunto de test.

## Capacidades

- Clasificacion de pares afirmacion-resumen para auditoria de citas cientificas.
- Deteccion de inversiones de valores p e imposibilidades matematicas de redondeo (GRIM) en medias y porcentajes.
- Identificacion de saltos traslacionales de poblaciones preclinicas a clinicas y de inferencias causales a partir de estudios observacionales.
- Clasificacion binaria de fidelidad de citas con probabilidades calibradas (ECE = 0,0662).
- Umbral de decision calibrado mediante prediccion conforme con techo de falsos positivos controlado (FPR empirico 0,00% en test).
- Inferencia local en CPU mediante onnxruntime y en navegador mediante WebAssembly, sin salida de datos.
- No soporta vision, audio ni generacion de texto; es un modelo exclusivamente discriminativo de clasificacion.

## Casos de uso

- Cribado PRISMA en revisiones sistematicas: el modelo procesa pares afirmacion-resumen a 69,1 auditorias por segundo en un solo nucleo de CPU, filtrando automaticamente citas dudosas antes de la revision manual.
- Auditoria de citas en manuscritos no publicados: al ejecutarse integramente en local o navegador, permite revisar borradores confidenciales sin enviarlos a APIs de terceros.
- Verificacion de resultados en tablas abstractas: detecta medias tipo Likert o porcentajes imposibles por granularidad (por ejemplo, M = 4,23 con N = 7) mediante la prueba GRIM integrada.
- Control de exageraciones traslacionales en revisiones biomedicas: identifica resumenes que extrapolan hallazgos de modelos murinos a conclusiones clinicas sin respaldo.
- Despliegue en pipelines de CI editorial: el modelo, con 18 MB en INT8 y sin dependencias de GPU, puede integrarse en flujos automatizados de prepublicacion para marcar referencias inconsistentes.
- Herramienta interactiva en navegador para investigadores: la demo WebAssembly (Space Chargezen/PRISMA-Screener-and-GRIM-Citation-Auditor) permite ejecutar el cribado en local sin instalacion.
- Prefiltrado antes de modelos mayores: las citas marcadas pueden escalarse al modelo Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA o a revision humana en tablas de texto completo.

## Benchmarks y rendimiento

Resultados en el split de test retenido de group_id disjunto de PrismaCiteAuditBench-2027 (258 filas):

| Modelo | Accuracy | Macro-F1 | Balanced Acc | AUROC | AUPRC | ECE (10 bins) | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|
| TF-IDF (1-2g) + L2 LogisticRegression (C=1.0) | 88,37% | 0,8641 | 0,8657 | 0,9501 | 0,9847 | 0,1793 | 0,2103 |
| EvidenceSpan-12M-ONNX (FP32, 44,09 MB) | 87,98% | 0,8708 | 0,8745 | no disponible | no disponible | no disponible | no disponible |
| EvidenceSpan-12M-ONNX (INT8, 18,06 MB) | 87,98% | 0,8708 | 0,8745 | 0,9721 | 0,9912 | 0,0662 | 0,1227 |

- La cuantizacion INT8 dinamica coincide con las predicciones top-1 de FP32 en el 100,00% de los ejemplos de test.
- Calibracion conforme dividida (solo negativos de validacion, alpha = 0,05): q_hat = 0,777281 (n = 78); FPR empirico en test = 0,00%, TPR = 86,53%.
- Latencia en Apple M5 Pro con onnxruntime y un solo hilo: p50 = 13,884 ms, p95 = 18,411 ms, p99 = 27,578 ms (69,1 auditorias/s en flujo unico).
- Frente al baseline TF-IDF + LogisticRegression, mejora en Macro-F1, Balanced Accuracy, AUROC y ECE, empatando en accuracy dentro del ruido de bootstrap (95% CI: [-5,04%, +4,26%]; McNemar exacto p = 1,000e+00).

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el modelo INT8 ocupa 18,06 MB y el FP32 44,09 MB, por lo que cabe en cualquier equipo convencional.
- No requiere GPU; todas las mediciones de latencia publicadas corresponden a ejecucion en CPU de un solo hilo.
- Opciones de despliegue: onnxruntime (Python y C++), WebAssembly para navegador y entornos edge; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un modelo generativo.
- Latencia y throughput en Apple M5 Pro, un hilo: p50 13,884 ms, p95 18,411 ms, p99 27,578 ms; 69,1 auditorias por segundo.
- No disponible la latencia estimada en otras plataformas (x86, ARM Neptune, etc.).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy / Macro-F1 | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chargezen-EvidenceSpan-12M-ONNX (INT8) | 11,55M totales / 9,91M activos | 160 tokens | 87,98% / 0,8708 | 0,0662 | Apache-2.0 | ONNX en Hugging Face |
| TF-IDF (1-2g) + L2 LogisticRegression | no aplica (lineal) | dependiente del vocabulario | 88,37% / 0,8641 | 0,1793 | no disponible | baseline interno |
| Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA | 4B (LoRA) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado por el autor) |

## Limitaciones y advertencias

- Ventana de contexto de solo 160 tokens: el modelo evalua evidencia a nivel de resumen, no texto completo.
- Las mediciones continuas de laboratorio (mg/dL, mmHg) se excluyen por diseno de las comprobaciones GRIM enteras, por lo que no detecta errores en esos valores.
- Las citas marcadas deben escalarse al modelo Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA o a inspeccion humana de tablas a texto completo antes de concluir.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- El conjunto de test tiene solo 258 filas y los resultados frente al baseline lineal estan dentro del ruido estadistico en accuracy; la diferencia principal es la calibracion y detectar instancias GRIM.
- El modelo es discriminativo y no genera texto ni explicaciones; la interpretabilidad de las marcas depende de la columna de hechos externalizada.
- Riesgo de sesgo y alucinacion no cuantificado en la informacion disponible; aunque no genera texto, la clasificacion puede presentar sesgos derivados de SciFact, PeerReview-Bench y controles Traslacionales sinteticos.
- Licencia Apache-2.0 permite uso comercial; sin embargo, los corpus fuente tienen atribucion CC-BY-4.0 que debe respetarse en redistribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-EvidenceSpan-12M-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/PrismaCiteAuditBench-2027
- Modelo complementario de auditoria: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA
- Demo en Space: https://huggingface.co/spaces/Chargezen/PRISMA-Screener-and-GRIM-Citation-Auditor
- SciFact: https://huggingface.co/datasets/allenai/scifact
- Referencia GRIM: Brown, N. J. L. y Heathers, J. A. J. (2017), "The GRIM Test: A Simple Technique Detects Numerous Anomalies in the Reporting of Results in Psychology" (no disponible enlace en la informacion)
