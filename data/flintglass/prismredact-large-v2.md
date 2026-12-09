# flintglass/PrismRedact-Large-v2

## Resumen

PrismRedact-Large-v2 es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y secretos de credenciales en documentos empresariales. Lo desarrolla el autor independiente flintglass y se construye mediante fine-tuning sobre answerdotai/ModernBERT-large, un transformer encoder de 395.856.921 parámetros. Su función no es generar texto, sino etiquetar fragmentos sensibles dentro de un documento para poder enmascararlos antes de que entren en pipelines de agentes, RAG o registros.

La relevancia del modelo está en su especialización frente a distractores realistas: identificadores UUID, números de versión, IDs de pedido, fechas no sensibles o credenciales de prueba que se parecen a datos sensibles pero no lo son. Según la model card, en el conjunto PrismRedact-Hard (919 documentos, 3.314 distractores) alcanza un Token Redaction F1 del 98,86% y reduce la tasa de falsos positivos sobre distractores a un 0,27%, frente al 10,92% de la versión v1.

Se distribuye con licencia Apache-2.0, sin datos no comerciales de ai4privacy, en formatos PyTorch (safetensors) y ONNX FP32 verificado, con una ventana de contexto de 8K tokens heredada de ModernBERT. Está pensado para despliegue en CPU y para integrarse como paso previo de saneamiento en arquitecturas de agentes y recuperación aumentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), clasificación de tokens |
| Parametros totales | 395.856.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8K tokens (heredada de ModernBERT-large) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX FP32 verificado; no se documentan otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-large, un encoder transformer con atención de contexto largo que soporta hasta 8K tokens. Sobre esa base se aplica un fine-tuning para token-classification con etiquetas de PII, PHI y secretos. El entrenamiento combina el corpus flintglass/PrismRedact-Corpus, el corpus endurecido flintglass/PrismRedact-Hard-Corpus (sintético, Apache-2.0), gretelai/synthetic_pii_finance_multilingual (Apache-2.0) y nvidia/Nemotron-PII (CC BY 4.0, con obligación de atribución a NVIDIA).

La innovación principal es el endurecimiento frente a distractores: el corpus Hard-Corpus introduce documentos de DevOps, cumplimiento HIPAA y finanzas con UUIDs, números de versión, IDs de pedido, fechas no sensibles y credenciales ficticias para forzar al modelo a distinguir lo que parece sensible de lo que realmente lo es. La model card advierte que el conjunto de test PrismRedact-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (plantillas y dominios disjuntos, pero no un benchmark OOD humano independiente), lo que condiciona la interpretación de las métricas. No se documentan detalles de RLHF/DPO, número exacto de tokens de entrenamiento ni composición porcentual del dataset.

## Capacidades

- Detección y etiquetado de PII: nombres, correos, teléfonos, direcciones y documentos de identidad en texto inglés.
- Detección de PHI en documentos sanitarios (cumplimiento HIPAA).
- Detección de secretos y credenciales: claves API, tokens, contraseñas.
- Clasificación de tokens con agregación de spans para redacción (aggregation_strategy="simple").
- Resistencia a distractores tipo UUID, IDs de pedido, números de versión y fechas no sensibles.
- Procesamiento de documentos largos de hasta 8K tokens (LongDoc-8K).
- Inferencia en CPU mediante ONNX FP32 verificado.
- No soporta generación de texto, tool calling, agentes ni multimodalidad; es un modelo exclusivamente extractivo.

## Casos de uso

- Saneamiento previo a RAG: se ejecuta el modelo sobre cada documento antes de indexarlo en una base vectorial, enmascarando PII y credenciales para evitar que se filtren en las respuestas del sistema de recuperación.
- Cumplimiento HIPAA en pipelines clínicos: redacción de PHI en notas e informes antes de almacenarlos o compartirlos con terceros, aprovechando la ventana de 8K tokens para documentos completos.
- Protección de logs y trazas de agentes: paso de redacción sobre las trazas de conversación y las llamadas a herramientas antes de persistirlas, reduciendo el riesgo de exponer claves API o datos de usuario.
- Enmascarado en atención al cliente: preprocesado de tickets y correos para eliminar datos personales antes de que los revise un modelo generativo o un operador externo.
- Detección de secretos en repositorios y CI/CD: escaneo de artefactos de texto (configuraciones, volcados, documentación) para localizar credenciales antes de publicarlos, con baja tasa de falsos positivos sobre IDs y versiones.
- Anonimización de datasets para investigación: redacción por lotes de corpus en inglés antes de su publicación o compartición, con despliegue en CPU que abarata el procesamiento masivo.
- Auditoría de documentos financieros: identificación de datos personales y credenciales en extractos y registros de DevOps/finanzas, donde los distractores numéricos son frecuentes.

## Benchmarks y rendimiento

Datos publicados en la model card (no verificados de forma independiente):

| Benchmark | Metrica | PrismRedact-Large-v2 | PrismRedact-Large (v1) |
|---|---|---:|---:|
| PrismRedact-Hard (919 docs, 3.314 distractores) | Token Redaction F1 | 98,86% | 82,13% |
| PrismRedact-Hard | Precision | 98,95% | 84,94% |
| PrismRedact-Hard | Recall | 98,77% | 79,50% |
| PrismRedact-Hard | FPR sobre distractores | 0,27% (9/3.314) | 10,92% (362/3.314) |
| Nemotron (held-out) | Span F1 | 97,14% | 97,29% |
| Gretel Multi (held-out) | Span F1 | 63,69% | 64,32% |
| DevSecrets (held-out) | Span F1 (FPR) | 96,45% (0,0%) | 96,42% (0,0%) |
| LongDoc-8K (held-out) | Span F1 (FPR) | 88,83% (0,0%) | 89,13% (25,0%) |
| Media de 4 benchmarks | Char F1 | 95,32% | 95,40% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,6 GB solo para pesos (395,9 M de parámetros); con activaciones y overhead, aproximadamente 2-3 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) y también en CPU, dado el tamaño y el soporte ONNX.
- GPU recomendadas para alto throughput: A100, H100, L4 o T4 para servir por lotes; para uso interactivo basta una GPU de gama media.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime, y servidores de inferencia compatibles con modelos de clasificación (por ejemplo, TGI o vLLM si soportan token-classification; no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada. La ventana de 8K tokens implica coste cuadrático en atención para documentos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Idiomas |
|---|---:|---|---|---|---|
| PrismRedact-Large-v2 | 395,9 M | 8K | PII/PHI/secretos | Apache-2.0 | en |
| PrismRedact-Multilingual-v2 (mismo autor) | 307 M | no disponible | PII/PHI/secretos | no disponible en la información | 1.800+ |
| PrismRedact-Small-v2 (mismo autor) | 140 M | no disponible | PII/PHI/secretos | no disponible en la información | 1.800+ |
| PrismRedact-Large (v1, mismo autor) | 395,9 M | 8K | PII/PHI/secretos | Apache-2.0 | en |

No se dispone en la información proporcionada de comparativas con modelos de terceros (por ejemplo, detectores PII genéricos o Presidio). Los datos de rendimiento de los modelos hermanos no se detallan en esta ficha.

## Limitaciones y advertencias

- Solo soporta inglés; no debe usarse con texto en castellano u otros idiomas sin validación previa.
- El benchmark PrismRedact-Hard es sintético y comparte pipeline generador con el entrenamiento, por lo que las métricas pueden sobreestimar el rendimiento en datos reales.
- El Span F1 en Gretel Multi es del 63,69%, muy inferior al resto: el rendimiento en dominios financieros multilingües o con formatos distintos puede degradarse.
- Riesgo de falsos negativos en formatos de PII no representados en el corpus; conviene complementar con reglas o revisión humana en entornos regulados.
- La atribución a NVIDIA Nemotron-PII (CC BY 4.0) es obligatoria al redistribuir o derivar el modelo.
- Es un modelo extractivo: no genera texto ni razona; su salida son etiquetas de tokens que deben agregarse a spans para la redacción.
- Aunque la licencia es Apache-2.0 y no usa datos no comerciales de ai4privacy, la model card no detalla la composición completa del dataset, lo que limita la auditoría de sesgos.
- Con solo 30 descargas y 0 likes en el momento de la consulta, la validación por la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano multilingüe: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Modelo hermano pequeño: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset NVIDIA Nemotron-PII (atribución CC BY 4.0): https://huggingface.co/datasets/nvidia/Nemotron-PII
