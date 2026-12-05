# flintglass/PrismRedact-Large-v2

## Resumen

PrismRedact-Large-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII), información de salud protegida (PHI) y secretos (credenciales, claves de API, etc.) en documentos empresariales. Lo desarrolla el autor independiente flintglass y se construye sobre answerdotai/ModernBERT-large, una arquitectura transformer encoder-only de tipo BERT modernizado, con 395.856.921 parámetros totales.

El modelo resuelve un problema concreto en producción: la redacción automática de datos sensibles en corpus de DevOps, finanzas y salud (HIPAA) sin depender de datos con licencia no comercial. Según la model card, se ha endurecido sobre un corpus con distractores deliberados (UUIDs, números de versión, IDs de pedido, fechas no sensibles y credenciales ficticias) para reducir los falsos positivos en entornos reales.

Es relevante ahora porque la versión v1 obtenía una tasa de falsos positivos del 10,92% sobre distractores tipo lookalike, mientras que la v2 la reduce al 0,27% manteniendo una F1 de redacción a nivel de token del 98,86% en su suite de evaluación OOD. Todo el pipeline se publica bajo licencia Apache-2.0 y sin datos de ai4privacy de uso no comercial, lo que lo hace apto para despliegue empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT-large) |
| Parametros totales | 395.856.921 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (según la model card, suite LongDoc-8K) |
| Tipos de cuantizacion | no disponible (se publica PyTorch y ONNX FP32 verificado) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un transformer encoder-only con atención bidireccional y mejoras propias de ModernBERT (rotary positional embeddings, atención local/global alternada y capas sin sesgo), adaptado aquí a la tarea de token classification para etiquetado de entidades sensibles. La cabeza de clasificación produce etiquetas por token que, agregadas, delimitan los spans de PII, PHI y secretos.

El entrenamiento se realiza sobre dos datasets propios: flintglass/PrismRedact-Corpus y flintglass/PrismRedact-Hard-Corpus, este último compuesto por documentos empresariales de DevOps, HIPAA y finanzas repletos de distractores tipo lookalike. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a token classification). La model card destaca el endurecimiento frente a falsos positivos como principal innovación respecto a v1, con una reducción de la FPR sobre distractores de 40× y la eliminación de la FPR en documentos sin PII de la suite LongDoc-8K (del 25,0% al 0,00%).

## Capacidades

- Detección y redacción de PII (nombres, correos, teléfonos, direcciones, identificadores) en texto en inglés.
- Detección de PHI para entornos sanitarios (HIPAA).
- Detección de secretos y credenciales (claves de API, tokens, contraseñas).
- Clasificación de tokens con agregación de spans (pipeline token-classification con aggregation_strategy simple).
- Procesamiento de documentos largos de hasta 8K tokens (suite LongDoc-8K).
- Resistencia a distractores lookalike (UUIDs, versiones, IDs de pedido, fechas no sensibles).
- Inferencia en CPU vía ONNX FP32 verificado, además de PyTorch.
- No soporta tool calling, agentes, visión, audio ni modo thinking: es un modelo de etiquetado, no generativo.

## Casos de uso

- Redacción automática de documentos legales y contratos: el modelo etiqueta nombres, correos y direcciones en textos en inglés antes de archivarlos o compartirlos, con una ventana de 8K tokens que cubre contratos extensos en una sola pasada.
- Cumplimiento HIPAA en historiales clínicos: detección de PHI en notas clínicas y registros sanitarios para anonimizar antes de análisis o compartición con terceros.
- Saneamiento de logs de DevOps: eliminación de claves de API, tokens y credenciales en logs de CI/CD y pipelines, aprovechando su baja FPR (0,0%) en documentos sin secretos para evitar enmascarar datos legítimos.
- Anonimización de datasets para entrenamiento de modelos: preprocesado de corpus de clientes antes de usarlos en fine-tuning, gracias a la licencia Apache-2.0 y a la ausencia de datos no comerciales.
- Filtrado de PII en atención al cliente: redacción de conversaciones y tickets multi-turno antes de almacenarlos en sistemas de ticketing o analytics.
- Enmascaramiento en pipelines RAG: limpieza de documentos indexados en bases vectoriales para evitar que datos sensibles se recuperen y se filtren en respuestas generadas.
- Detección de fugas de secretos en repositorios: integración como paso de pre-commit o CI para bloquear commits que contengan credenciales, con inferencia en CPU vía ONNX.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos held-out:

| Modelo | Token Redaction F1 (Hard) | Precision | Recall | Lookalike FPR |
|---|---:|---:|---:|---:|
| PrismRedact-Large-v2 | 98,86% | 98,95% | 98,77% | 0,27% (9/3.314) |
| PrismRedact-Large (v1) | 82,13% | 84,94% | 79,50% | 10,92% (362/3.314) |

| Modelo | Nemotron Span F1 | Gretel Multi Span F1 | DevSecrets Span F1 (FPR) | LongDoc-8K Span F1 (FPR) | Avg 4-Bench Char F1 |
|---|---:|---:|---:|---:|---:|
| PrismRedact-Large-v2 | 97,14% | 63,69% | 96,45% (0,0%) | 88,83% (0,0%) | 95,32% |
| PrismRedact-Large (v1) | 97,29% | 64,32% | 96,42% (0,0%) | 89,13% (25,0%) | 95,40% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,6 GB para los 395M parámetros, más overhead de activaciones según longitud de secuencia.
- En FP16 la huella de pesos baja a unos 0,8 GB; en cuantizaciones de 8 bits o 4 bits, a 0,4 GB o 0,2 GB respectivamente (no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, L4, T4 y RTX 4090 son sobradas para este tamaño.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, ya que se ofrece ONNX FP32 verificado y un Space de demo en CPU.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime, y servidores compatibles con endpoints (vLLM y TGI no son el foco habitual para encoder-only, pero el tag endpoints_compatible indica compatibilidad con la infraestructura de Hugging Face).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| PrismRedact-Large-v2 | 395M | 8K | Apache-2.0 | PII/PHI/secretos, encoder ModernBERT | Hugging Face |
| PrismRedact-Multilingual-v2 | 307M | no disponible | no disponible | PII multilingüe (1.800+ idiomas) | Hugging Face |
| PrismRedact-Small-v2 | 140M | no disponible | no disponible | PII multilingüe (1.800+ idiomas) | Hugging Face |
| PrismRedact-Large (v1) | 395M | 8K | Apache-2.0 | PII/PHI/secretos | Hugging Face |

Los modelos hermanos de la familia PrismRedact son las alternativas más directas: la variante Small-v2 (140M) y la Multilingual-v2 (307M) priorizan cobertura de idiomas y menor coste computacional, mientras que Large-v2 prioriza precisión en inglés y resistencia a distractores en documentos empresariales largos.

## Limitaciones y advertencias

- Solo soporta inglés; no cubre otros idiomas pese a que existan variantes multilingües en la familia.
- Es un modelo de etiquetado, no generativo: no responde preguntas ni razona; su salida son spans clasificados.
- Riesgo de falsos negativos en dominios no representados en el corpus de entrenamiento (por ejemplo, jerga sectorial muy específica).
- La F1 en Gretel Multi Span es notablemente inferior (63,69%), lo que sugiere menor robustez en ese tipo de datos frente a otras suites.
- Aunque la FPR es muy baja (0,27% en distractores), no es cero: en producción conviene combinar con reglas deterministas para credenciales.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre cumplimiento normativo (HIPAA, RGPD); la responsabilidad recae en el integrador.
- No se publican datos sobre sesgos demográficos ni evaluaciones de equidad; el rendimiento puede variar según la distribución de nombres y formatos.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación aún muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo hermano multilingüe: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Modelo hermano pequeño: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
