# flintglass/PrismRedact-Multilingual-v2

## Resumen

PrismRedact-Multilingual-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y secretos técnicos (claves, credenciales, identificadores bancarios) en documentos empresariales multilingües. Lo desarrolla el autor independiente flintglass y se distribuye bajo licencia Apache-2.0, lo que lo hace apto para despliegue comercial sin las restricciones de datos no comerciales que afectan a otros modelos del mismo nicho.

El modelo parte del encoder jhu-clsp/mmBERT-base y cuenta con 307.549.465 parámetros totales, una arquitectura transformer tipo encoder (ModernBERT) con ventana de contexto de hasta 8.000 tokens (según la evaluación LongDoc-8K). Está afinado sobre dos corpus propios, PrismRedact-Corpus y PrismRedact-Hard-Corpus, este último diseñado específicamente para reducir falsos positivos ante distractores que se parecen a datos sensibles pero no lo son.

Su relevancia actual radica en dos factores: por un lado, la garantía de que no se ha entrenado con datos no comerciales de ai4privacy, lo que elimina un riesgo legal habitual en herramientas de redacción; por el otro, la mejora declarada frente a su versión anterior en la suite OOD PrismRedact-Hard, con un aumento de +9,73 puntos de F1 de redacción por token y una reducción de 33 veces en la tasa de falsos positivos sobre distractores. Se ofrece en PyTorch y en ONNX FP32 verificado, lo que facilita su despliegue en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parámetros totales | 307.549.465 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens (evaluado en LongDoc-8K) |
| Tipos de cuantización | no disponible (se distribuye ONNX FP32 verificado y safetensors; no se documentan cuantizaciones INT8/INT4) |
| Idiomas soportados | multilingüe; en, de, fr, es, it, nl, pt, sv (la model card menciona cobertura de 1.800+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base y adaptado a la tarea de token classification con una cabeza de etiquetado secuencial. Al tratarse de un encoder bidireccional y no de un modelo generativo, su salida es un conjunto de etiquetas por token (entidades PII/PHI/secretos), lo que lo hace adecuado para pipelines de redacción deterministas y de baja latencia. El contexto de 8.000 tokens permite procesar documentos largos sin truncar en la mayoría de casos empresariales.

El entrenamiento se realizó sobre dos conjuntos propios: PrismRedact-Corpus y PrismRedact-Hard-Corpus. Este último incorpora 3.314 distractores tipo lookalike (cadenas que imitan identificadores sensibles sin serlo) en 919 documentos empresariales, y es la base de la mejora reportada frente a la versión v1. La model card no detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en token classification). Sí se afirma explícitamente que no se emplearon datos no comerciales de ai4privacy.

## Capacidades

- Detección de PII: nombres, fechas de nacimiento, direcciones, números de documento, IBAN y otros identificadores personales.
- Detección de PHI: información sanitaria protegida en documentos clínicos y administrativos.
- Detección de secretos: claves de API, credenciales, tokens y cadenas de configuración sensibles.
- Redacción a nivel de span: etiquetado por token con agregación simple para producir spans continuos.
- Multilingüe: entrenado y evaluado en inglés, alemán, francés, español, italiano, neerlandés, portugués y sueco; la model card declara cobertura amplia de idiomas.
- Procesamiento de documentos largos: ventana de 8.000 tokens validada en la suite LongDoc-8K.
- Resistencia a distractores: tasa de falsos positivos del 0,27 % sobre 3.314 lookalikes en la suite Hard.
- Integración con transformers pipeline de token-classification y con ONNX para inferencia en CPU.
- No soporta tool calling, agentes ni generación de texto: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción de documentos clínicos: el modelo etiqueta PHI (nombres de pacientes, fechas de nacimiento, identificadores) en historiales antes de compartirlos con terceros o de usarlos en analítica, gracias a su contexto de 8.000 tokens y a la baja tasa de falsos positivos sobre distractores.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al envío a modelos generativos, permite anonimizar PII de forma automática en textos multilingües de la UE.
- Protección de secretos en repositorios y logs: detección de claves de API y credenciales en volcados de logs o documentación técnica antes de su publicación o indexación.
- Anonimización de corpus para entrenamiento: limpieza de datasets internos multilingües (español, francés, alemán, etc.) antes de usarlos para fine-tuning de otros modelos.
- Enmascarado en atención al cliente: redacción de conversaciones multi-turno y tickets que contienen IBAN, direcciones o datos personales, con despliegue en CPU vía ONNX para no depender de GPU.
- Preprocesado en pipelines RAG: filtrado de PII y secretos en documentos recuperados antes de pasarlos a un LLM generativo, reduciendo el riesgo de fuga en las respuestas.
- Auditoría de documentación empresarial: escaneo por lotes de contratos, facturas y expedientes para localizar identificadores sensibles y generar informes de exposición.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre conjuntos held-out.

Suite OOD PrismRedact-Hard (919 documentos, 3.314 distractores lookalike):

| Modelo | Token Redaction F1 | Precision | Recall | FPR en distractores |
|---|---:|---:|---:|---:|
| PrismRedact-Multilingual-v2 | 98,69 % | 98,94 % | 98,43 % | 0,27 % (9/3.314) |
| PrismRedact-Multilingual (v1) | 88,96 % | 86,50 % | 91,56 % | 9,05 % (300/3.314) |

Suite original de 4 benchmarks (7.600 documentos held-out):

| Modelo | Nemotron Span F1 | Gretel Multi Span F1 | DevSecrets Span F1 (FPR) | LongDoc-8K Span F1 (FPR) | Media Char F1 |
|---|---:|---:|---:|---:|---:|
| PrismRedact-Multilingual-v2 | 97,47 % | 67,99 % | 96,45 % (0,0 %) | 90,05 % (0,0 %) | 95,84 % |
| PrismRedact-Multilingual (v1) | 97,57 % | 68,18 % | 96,45 % (0,0 %) | 89,99 % (0,0 %) | 95,84 % |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de token classification.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,3 GB solo para pesos (307,5 M de parámetros × 4 bytes), más el overhead de activaciones; con 8.000 tokens de contexto conviene reservar 2-4 GB.
- En FP16/BF16: aproximadamente 0,7 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias salvo para lotes muy grandes.
- Inferencia en CPU: viable gracias al ONNX FP32 verificado; el espacio de demostración del autor se ejecuta en CPU.
- Opciones de despliegue: transformers pipeline de token-classification, ONNX Runtime, y servidores de inferencia compatibles con endpoints (el tag endpoints_compatible está presente). No se documenta soporte específico de vLLM, llama.cpp o Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| PrismRedact-Multilingual-v2 | 307,5 M | 8.000 | Apache-2.0 | PII/PHI/secretos multilingüe |
| PrismRedact-Large-v2 (mismo autor) | 395 M | no disponible | Apache-2.0 | PII/PHI/secretos multilingüe |
| PrismRedact-Small-v2 (mismo autor) | 140 M | no disponible | Apache-2.0 | PII/PHI/secretos multilingüe |
| PrismRedact-Multilingual (v1) | no disponible | no disponible | Apache-2.0 | PII/PHI/secretos multilingüe |

No se dispone en la información proporcionada de datos de benchmarks de modelos de terceros comparables (por ejemplo, detectores PII genéricos basados en BERT), por lo que la comparativa cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; conviene reproducirlos en el dominio propio antes de confiar en producción.
- El rendimiento en Gretel Multi Span F1 es notablemente inferior (67,99 %) al del resto de suites, lo que sugiere dificultades con ciertos formatos o tipos de entidad de ese conjunto.
- La cobertura de idiomas declarada (1.800+) no está respaldada por evaluaciones por idioma en la información disponible; la evaluación reportada se centra en los ocho idiomas listados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección; la tasa de FPR en distractores es baja pero no nula (0,27 %).
- Es un modelo discriminativo: no genera texto, no soporta tool calling ni razonamiento multi-paso; debe combinarse con otras herramientas en pipelines de agentes.
- Aunque la licencia Apache-2.0 permite uso comercial, el autor no detalla auditorías de sesgo ni evaluaciones de equidad entre grupos demográficos.
- No se documentan cuantizaciones oficiales distintas de ONNX FP32, lo que limita optimizaciones de despliegue en entornos con restricciones de memoria muy estrictas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su adopción y validación por la comunidad son aún inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano Large-v2: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Modelo hermano Small-v2: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
