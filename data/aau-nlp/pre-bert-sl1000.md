# AAU-NLP/Pre-BERT-SL1000

## Resumen

Pre-BERT-SL1000 es un modelo de etiquetado de secuencias (token classification) basado en BERT y especializado en la extraccion de indicadores clave de rendimiento (KPI) financieros a partir de informes de resultados presentados ante la SEC (formularios 10-K y 10-Q). Lo desarrolla el grupo AAU-NLP (Aalborg University) y se presenta en el articulo "HiFi-KPI: A Dataset for Hierarchical KPI Extraction from Earnings Filings" (LREC 2026, arXiv:2502.15411).

El modelo parte de `google-bert/bert-base-uncased` y se ajusta fino sobre el dataset HiFi-KPI, en concreto sobre las 1.000 etiquetas mas frecuentes de la taxonomia de presentacion iXBRL con profundidad n=1. Su tarea es identificar entidades de nivel superior en la jerarquia (por ejemplo revenueAbstract, earnings o ratios financieros) dentro de parrafos de informes financieros, aprovechando el marcado iXBRL que la SEC exige a las empresas cotizadas.

Es relevante porque aborda un problema practico de extraccion de informacion financiera estructurada: la taxonomia iXBRL es muy fina y dificil de transferir entre empresas, y los LLM generativos rinden mal en extraccion estructurada (F1 de 0,440 segun el paper), mientras que los modelos encoder como este superan el 0,906 de macro-F1 en clasificacion. Con 109,7 millones de parametros y licencia Apache 2.0, es un componente ligero y desplegable para pipelines de parsing financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, tipo bidireccional) con cabeza de token classification |
| Parametros totales | 109.661.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased, 512 tokens como maximo tipico; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion a int8/int4 posible via herramientas externas, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, aproximadamente 110M de parametros) inicializado desde `google-bert/bert-base-uncased` y ajustado fino para token classification. La cabeza de salida predice etiquetas BIO sobre tokens, mapeando cada mencion a una de las 1.000 etiquetas mas frecuentes de la taxonomia de presentacion iXBRL del dataset HiFi-KPI, restringidas al nivel n=1 de la jerarquia (entidades un nivel por encima de la taxonomia de presentacion, como revenueAbstract, earnings o ratios).

El entrenamiento se realiza sobre el corpus HiFi-KPI, que comprende 1,65 millones de parrafos y 198.000 etiquetas unicas organizadas jerarquicamente y vinculadas a taxonomias iXBRL. El modelo se entrena especificamente con n=1 y las etiquetas de presentacion, centrandose en la identificacion de entidades. No se documentan en la informacion disponible detalles sobre numero exacto de tokens de entrenamiento, composicion del dataset, ni el uso de RLHF o DPO (no aplicables a un encoder de este tipo). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Etiquetado de secuencias (token classification) para reconocimiento de entidades financieras en texto de informes SEC (10-K y 10-Q).
- Extraccion de KPIs financieros de nivel superior segun la taxonomia de presentacion iXBRL (revenueAbstract, earnings, ratios financieros, etc.).
- Parsing de documentos financieros con reconocimiento de entidades sobre parrafos de iXBRL.
- Extraccion estructurada de informacion financiera (financial-information-extraction).
- Soporte de tool calling / function calling: no disponible (es un encoder de clasificacion, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: no dispone de modo thinking, vision ni audio; su unica funcion es el etiquetado de tokens.

## Casos de uso

- Extraccion de KPIs en pipelines de analisis financiero: el modelo procesa parrafos de informes 10-K y 10-Q y asigna etiquetas de la taxonomia iXBRL, permitiendo poblar bases de datos de indicadores de forma automatica a partir de documentos presentados ante la SEC.
- Normalizacion entre empresas: al identificar entidades de nivel superior (revenueAbstract, earnings), facilita la comparacion de KPIs entre companias que usan etiquetas iXBRL distintas y muy granulares, mitigando el problema de transferencia entre taxonomias.
- Enriquecimiento de datasets financieros: se puede usar para pre-etiquetar grandes volumenes de parrafos (HiFi-KPI contiene 1,65M) y generar anotaciones candidatas que luego se revisan manualmente, dado su bajo coste de inferencia (110M de parametros).
- Alimentacion de sistemas de extraccion estructurada: como primer paso de un pipeline que combine este encoder con un modulo posterior de extraccion de valores y fechas; el paper senala que los errores de extraccion se relacionan principalmente con fechas, por lo que el encoder se encarga de la identificacion de entidades.
- Analisis de ratios y metricas en research cuantitativo: extraer menciones de ratios financieros y earnings de informes trimestrales para construir senales o features en modelos de inversion a corto plazo (el abstract del paper menciona retornos a corto plazo para stakeholders).
- Procesamiento por lotes en entornos con recursos limitados: al ser un modelo de 0,4 GB y 110M de parametros, cabe en CPU y en GPUs de consumo, lo que permite ejecutarlo sobre miles de documentos sin infraestructura de gran escala.
- Auditoria y control de calidad de informes iXBRL: detectar si los parrafos de un informe contienen las entidades KPI esperadas y marcar secciones sin etiquetar para revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de este checkpoint en la informacion disponible. El paper asociado reporta cifras agregadas del dataset HiFi-KPI-Lite: los modelos basados en encoder superan 0,906 de macro-F1 en clasificacion, mientras que los LLM alcanzan 0,440 de F1 en extraccion estructurada. No se detallan en la informacion proporcionada los resultados individuales de Pre-BERT-SL1000 en MMLU, HumanEval, GSM8K ni otras tareas, por lo que no se presentan numeros no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (109,7M de parametros), alrededor de 0,25 GB en fp16 y menos de 0,15 GB en int8. Cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 y H100. Tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas (e incluso en iGPU con suficiente memoria compartida).
- Opciones de despliegue: transformers (pipeline de token-classification), vLLM no aplica (no es generativo), TGI no aplica, llama.cpp/Ollama no aplican directamente (formato BERT); se puede servir con FastAPI + transformers, ONNX Runtime o TorchServe.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pre-BERT-SL1000 (este) | 109,7M | no disponible (BERT-base, 512 tipico) | Token classification de KPIs financieros iXBRL | apache-2.0 | Hugging Face |
| bert-base-uncased (base) | 110M | 512 | Modelo generico de lenguaje (encoder) | apache-2.0 | Hugging Face |
| Modelos encoder del paper HiFi-KPI | no disponible | no disponible | Clasificacion/extraccion de KPIs | no disponible | no disponible |
| LLM generativos evaluados en HiFi-KPI-Lite | no disponible | no disponible | Extraccion estructurada de KPIs (F1 0,440) | no disponible | no disponible |

La comparativa cuantitativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; el paper unicamente contrasta encoders frente a LLM en el dataset HiFi-KPI-Lite sin detallar arquitecturas ni tamanos de los LLM evaluados.

## Limitaciones y advertencias

- Solo admite ingles; no es util para informes financieros en otros idiomas.
- Esta restringido a las 1.000 etiquetas mas frecuentes de la taxonomia de presentacion con n=1; etiquetas poco frecuentes o de niveles jerarquicos distintos no estan cubiertas.
- Los errores de extraccion se relacionan principalmente con fechas, segun el analisis cualitativo del paper; conviene validar los campos temporales en produccion.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que debe integrarse en pipelines con modulos adicionales para extraccion estructurada completa.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos/negativos en el etiquetado de entidades; se recomienda umbral de confianza y revision humana en dominios regulados.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre informes SEC, puede heredar sesgos de las empresas cotizadas estadounidenses y de sus practicas de reporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe citar el paper y el dataset segun indica el autor.
- Para produccion, verificar la compatibilidad del tokenizador y la longitud maxima de secuencia (heredada de BERT-base) al procesar parrafos largos; puede requerir troceado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AAU-NLP/Pre-BERT-SL1000
- Dataset HiFi-KPI: https://huggingface.co/datasets/AAU-NLP/HiFi-KPI
- Paper (Hugging Face papers): https://huggingface.co/papers/2502.15411
- Paper (ACL Anthology, LREC 2026): https://aclanthology.org/2026.lrec-1.30/
- Repositorio de codigo: https://github.com/aaunlp/HiFi-KPI
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
