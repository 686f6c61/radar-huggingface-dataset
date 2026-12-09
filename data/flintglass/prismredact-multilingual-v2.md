# flintglass/PrismRedact-Multilingual-v2

## Resumen

PrismRedact-Multilingual-v2 es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y secretos (claves, credenciales, identificadores) en entornos empresariales multilingües. Lo desarrolla el autor independiente flintglass y se distribuye con licencia Apache-2.0. Se construye mediante fine-tuning sobre `jhu-clsp/mmBERT-base`, un encoder transformer de tipo ModernBERT multilingüe, y cuenta con 307.549.465 parámetros (aproximadamente 307M).

El modelo resuelve el problema de redactar datos sensibles antes de que el texto llegue a sistemas de terceros (logs, pipelines RAG, LLM externos), con especial énfasis en reducir los falsos positivos sobre distractores que se parecen a PII pero no lo son. La versión v2 se endurece sobre el corpus sintético `PrismRedact-Hard-Corpus` y declara mejoras notables frente a v1: sube el Token Redaction F1 de 88,96% a 98,69% y reduce la tasa de falsos positivos sobre distractores de 9,05% a 0,27% en la suite de evaluación Hard.

Es relevante ahora porque combina ventana de contexto de 8K tokens, soporte declarado para más de 1.800 idiomas (herencia de mmBERT) y una licencia permisiva sin datos no comerciales, lo que lo hace apto para despliegue empresarial. Se publica en formato PyTorch (safetensors) y ONNX en FP32 verificado, con un espacio de demostración en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) para token-classification |
| Parametros totales | 307.549.465 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (declarado en la model card) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX FP32) |
| Idiomas soportados | Multilingüe; declarados: en, de, fr, es, it, nl, pt, sv (y herencia de mmBERT con más de 1.800 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 verificado) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (mmBERT-base) adaptado a clasificación de tokens, es decir, etiqueta cada token de la secuencia con una categoría de entidad sensible. No es un modelo generativo ni un MoE: la salida es un etiquetado BIO/secuencial por token, lo que lo hace adecuado para tareas de detección y redacción deterministas. La ventana de contexto de 8K permite procesar documentos largos en una sola pasada.

El entrenamiento parte de `jhu-clsp/mmBERT-base` y utiliza varios corpus: `flintglass/PrismRedact-Corpus`, `flintglass/PrismRedact-Hard-Corpus` (sintético, Apache-2.0), `gretelai/synthetic_pii_finance_multilingual` (Apache-2.0) y `nvidia/Nemotron-PII` (NVIDIA, CC BY 4.0). La model card indica explícitamente que no se emplearon datos no comerciales de `ai4privacy`. El autor declara que la evaluación Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (plantillas y dominios disjuntos), por lo que no constituye un benchmark OOD humano independiente; este es un caveat metodológico relevante. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a un modelo de clasificación).

## Capacidades

- Detección y redacción de PII: nombres, fechas de nacimiento, direcciones, identificadores, IBAN, números de pedido y similares.
- Detección de PHI (información sanitaria protegida) en contextos clínicos y administrativos.
- Detección de secretos y credenciales (secrets-detection) en texto.
- Clasificación de tokens multilingüe (en, de, fr, es, it, nl, pt, sv, con herencia de más de 1.800 idiomas de mmBERT).
- Procesamiento de documentos largos hasta 8K tokens (LongDoc-8K).
- Salida compatible con el pipeline `token-classification` de transformers y con ONNX para inferencia en CPU.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; se integra como componente de redacción en pipelines mayores.

## Casos de uso

- Redacción de logs de aplicaciones: el modelo etiqueta PII y secretos en líneas de log antes de enviarlas a sistemas de observabilidad, reduciendo el riesgo de fuga de credenciales y datos personales.
- Preprocesado para pipelines RAG: se redactan los documentos y consultas antes de indexarlos o enviarlos a un LLM externo, gracias a la ventana de 8K y a la baja tasa de falsos positivos sobre distractores.
- Cumplimiento RGPD en atención al cliente: se detectan y enmascaran nombres, IBAN y fechas de nacimiento en transcripciones y correos multiidioma antes de almacenarlos.
- Anonimización de datasets para investigación: se etiquetan entidades sensibles en corpus multilingües para publicar versiones redactadas, aprovechando el soporte de varios idiomas europeos.
- Detección de secretos en repositorios y documentación: identifica claves y credenciales en texto plano, integrándose en pipelines CI/CD como paso de pre-commit o escaneo.
- Enmascarado en entornos sanitarios: redacción de PHI en notas clínicas y formularios antes de compartirlos con terceros o almacenarlos en la nube.
- Despliegue en CPU para servicios de borde: la versión ONNX FP32 permite inferencia en CPU sin GPU, adecuada para microservicios de redacción de bajo coste.

## Benchmarks y rendimiento

Datos publicados en la model card (conjuntos held-out sintéticos, 8.519 documentos):

| Modelo | Token Redaction F1 (Hard) | Precision (Hard) | Recall (Hard) | FPR distractores (Hard) |
|---|---:|---:|---:|---:|
| PrismRedact-Multilingual-v2 | 98,69% | 98,94% | 98,43% | 0,27% (9/3.314) |
| PrismRedact-Multilingual (v1) | 88,96% | 86,50% | 91,56% | 9,05% (300/3.314) |

| Modelo | Nemotron Span F1 | Gretel Multi Span F1 | DevSecrets Span F1 (FPR) | LongDoc-8K Span F1 (FPR) | Avg 4-Bench Char F1 |
|---|---:|---:|---:|---:|---:|
| PrismRedact-Multilingual-v2 | 97,47% | 67,99% | 96,45% (0,0%) | 90,05% (0,0%) | 95,84% |
| PrismRedact-Multilingual (v1) | 97,57% | 68,18% | 96,45% (0,0%) | 89,99% (0,0%) | 95,84% |

Nota: el autor advierte que la suite Hard comparte pipeline generador sintético con el entrenamiento, por lo que los resultados no equivalen a un benchmark OOD humano independiente.

## Requisitos de hardware

- VRAM estimada: con 307M parámetros, en FP32 ocupa aproximadamente 1,2 GB de pesos; en FP16 aproximadamente 0,6 GB; la inferencia requiere además memoria para activaciones y contexto (8K tokens), típicamente 2-4 GB en total en FP16.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, A10, L4, A100, H100). Para lotes grandes o 8K de contexto, se recomienda L4/A10 o superior.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y similares; también en CPU mediante ONNX FP32.
- Opciones de despliegue: `transformers` (pipeline token-classification), ONNX Runtime (FP32 verificado), y potencialmente TGI o vLLM para token-classification (no confirmado en la información disponible); llama.cpp/Ollama no son el formato habitual para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el espacio de demostración funciona en CPU, lo que sugiere latencias manejables para documentos individuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| PrismRedact-Multilingual-v2 | 307M | 8K | Apache-2.0 | PII/PHI/secretos multilingüe | Hugging Face, ONNX |
| PrismRedact-Large-v2 (hermano) | 395M | no disponible | Apache-2.0 | PII/PHI/secretos | Hugging Face |
| PrismRedact-Small-v2 (hermano) | 140M | no disponible | Apache-2.0 | PII/PHI/secretos | Hugging Face |
| PrismRedact-Multilingual (v1) | no disponible | no disponible | Apache-2.0 | PII/PHI/secretos | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de terceros (por ejemplo, detectores PII genéricos basados en BERT o Presidio); indicar "no disponible".

## Limitaciones y advertencias

- La evaluación Hard se basa en datos sintéticos generados por el mismo pipeline que el entrenamiento (plantillas y dominios disjuntos), por lo que puede sobreestimar el rendimiento en datos reales; no es un benchmark OOD humano independiente.
- El rendimiento en el benchmark Gretel Multi es bajo (Span F1 67,99%), lo que indica dificultades en ese dominio financiero multilingüe concreto.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos/negativos en la etiquetación; la FPR en distractores es baja (0,27%) pero no nula.
- Sesgos potenciales derivados de los corpus sintéticos (Nemotron-PII, Gretel) y de la distribución de plantillas; puede no cubrir formatos de PII específicos de países o sectores no representados.
- Aunque se declaran más de 1.800 idiomas por herencia de mmBERT, el entrenamiento específico se centra en en, de, fr, es, it, nl, pt, sv; el rendimiento en otros idiomas no está validado.
- Licencia Apache-2.0 permite uso comercial, pero la atribución a NVIDIA Nemotron-PII (CC BY 4.0) es obligatoria según la model card.
- No es un modelo generativo: no sustituye a un LLM para tareas de razonamiento o generación; debe integrarse como componente de redacción.
- El repositorio es pequeño en adopción (33 descargas, 0 likes en el momento de la consulta), lo que implica menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano Large-v2: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Modelo hermano Small-v2: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Colección Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
