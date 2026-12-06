# AAU-NLP/Cal-BERT-SL1000

## Resumen

Cal-BERT-SL1000 es un modelo de etiquetado de secuencias (token classification) basado en BERT, desarrollado por el grupo AAU-NLP (Universidad de Aalborg) y afinado sobre el conjunto de datos HiFi-KPI. Su tarea es extraer indicadores clave de rendimiento (KPI) financieros a partir de informes de resultados presentados ante la SEC (formularios 10-K y 10-Q), apoyándose en la taxonomía de cálculo de iXBRL. El modelo identifica entidades situadas un nivel por encima en la jerarquía de cálculo (n=1), como `revenueAbstract`, `earnings` o ratios financieros.

El modelo parte de `google-bert/bert-base-uncased` y se entrena con las 1.000 etiquetas más frecuentes del dataset HiFi-KPI. Con 109,6 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a extracción estructurada de información financiera, no a generación de texto libre.

Su relevancia radica en que aborda un problema real: la taxonomía iXBRL es muy fina y compleja, lo que limita la transferibilidad de los KPI etiquetados entre empresas. Cal-BERT-SL1000 ofrece una vía basada en codificadores para normalizar y extraer estos indicadores de forma automática, complementando a los LLM, que según el paper obtienen resultados notablemente inferiores en extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) |
| Parametros totales | 109.661.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT-base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cal-BERT-SL1000 es un modelo BERT-base (`bert-base-uncased`) adaptado a token classification mediante una cabeza de etiquetado de secuencias. Se afina sobre el dataset HiFi-KPI, un corpus a gran escala de 1,65 millones de párrafos y 198.000 etiquetas únicas organizadas jerárquicamente y vinculadas a taxonomías iXBRL. En concreto, este checkpoint se entrena con las 1.000 etiquetas más frecuentes con n=1 en la taxonomía de cálculo.

El modelo se presenta en el artículo "HiFi-KPI: A Dataset for Hierarchical KPI Extraction from Earnings Filings" (Aavang et al.). El paper describe tres tareas evaluadas sobre el dataset: clasificación de KPI, extracción de KPI y extracción estructurada de KPI. Los baselines sobre HiFi-KPI-Lite (subconjunto curado de 2.500 instancias) muestran que los modelos basados en encoder superan 0,906 de macro-F1 en clasificación, mientras que los LLM alcanzan 0,440 de F1 en extracción estructurada. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO (no aplicable en un modelo de etiquetado).

## Capacidades

- Etiquetado de secuencias (token classification) para reconocimiento de entidades financieras.
- Extracción de KPI financieros de informes SEC 10-K y 10-Q.
- Identificación de entidades de la taxonomía de cálculo iXBRL de nivel n=1 (`revenueAbstract`, `earnings`, ratios financieros).
- Análisis y parseo de documentos financieros estructurados.
- Extracción de información financiera (financial-information-extraction).
- Soporte monolingüe en inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo discriminativo, no generativo).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción automatizada de KPI en pipelines de análisis financiero: el modelo procesa párrafos de informes 10-K y 10-Q y devuelve etiquetas de entidades KPI, lo que permite alimentar bases de datos financieras sin intervención manual.
- Normalización de datos iXBRL entre empresas: al identificar entidades de la taxonomía de cálculo, facilita la comparación de indicadores entre compañías con etiquetados heterogéneos.
- Enriquecimiento de plataformas de datos financieros: integrado como paso de preprocesamiento, etiqueta los párrafos extraídos de filings para su indexación y búsqueda semántica.
- Detección de ratios y métricas clave en informes trimestrales: útil para equipos de análisis que necesitan localizar rápidamente `earnings`, `revenueAbstract` u otros KPI en documentos extensos.
- Automatización de procesos de compliance y reporting: el etiquetado de KPI ayuda a verificar que los informes contienen las métricas exigidas por los reguladores.
- Investigación en NLP financiero: sirve como baseline de referencia para comparar enfoques de extracción estructurada frente a LLM, dado su rendimiento superior en clasificación (macro-F1 > 0,906).
- Preprocesamiento para modelos generativos: los KPI extraídos pueden servir como contexto estructurado que alimente a un LLM en tareas posteriores de resumen o respuesta a preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de Cal-BERT-SL1000 en la información disponible. El paper asociado reporta que los modelos basados en encoder superan 0,906 de macro-F1 en clasificación sobre HiFi-KPI-Lite y que los LLM alcanzan 0,440 de F1 en extracción estructurada, pero no se desglosan métricas concretas de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en fp32 (109,6 M de parámetros); menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica (no es generativo), ONNX Runtime, TGI no aplica; puede servirse con FastAPI o TorchServe. Compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder pequeño, se espera latencia baja en GPU y throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cal-BERT-SL1000 | 109,6 M | no disponible (BERT-base) | Token classification / KPI financiero | Apache 2.0 | Hugging Face |
| BERT-base-uncased (base) | 110 M | 512 tokens | Representaciones generales | Apache 2.0 | Hugging Face |
| LLM genéricos (p. ej. familia GPT/Llama) | miles de millones | variable | Extracción estructurada (F1 0,440 en HiFi-KPI-Lite) | variable | variable |

No se dispone de datos de benchmarks comparativos directos entre Cal-BERT-SL1000 y alternativas específicas de extracción de KPI financiero en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no soporta otros idiomas.
- Especializado en la taxonomía iXBRL y en las 1.000 etiquetas más frecuentes con n=1; no cubre etiquetas poco frecuentes ni niveles jerárquicos distintos.
- El análisis cualitativo del paper indica que los errores de extracción se relacionan principalmente con fechas, lo que puede afectar a KPI dependientes de periodos.
- Riesgo de alucinación bajo en sentido generativo (es un modelo discriminativo), pero puede producir etiquetados incorrectos en párrafos ambiguos o fuera de dominio.
- No es un modelo generativo: no puede redactar texto, razonar ni mantener conversaciones.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del dataset HiFi-KPI para usos derivados.
- Su rendimiento depende de la calidad del preprocesamiento de los documentos (segmentación en párrafos y extracción de texto de los filings).
- No se han publicado métricas detalladas de este checkpoint concreto, por lo que la evaluación en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AAU-NLP/Cal-BERT-SL1000
- Dataset HiFi-KPI: https://huggingface.co/datasets/AAU-NLP/HiFi-KPI
- Paper (Hugging Face): https://huggingface.co/papers/2502.15411
- Repositorio oficial de código: https://github.com/aaunlp/HiFi-KPI
- Paper en ACL Anthology: https://aclanthology.org/2026.lrec-1.30/
- DOI del paper: https://doi.org/10.63317/2nbsp7zzfb3g
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
