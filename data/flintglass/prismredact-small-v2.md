# flintglass/PrismRedact-Small-v2

## Resumen

PrismRedact-Small-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII), información de salud protegida (PHI) y secretos (credenciales, cadenas de conexión, claves) en textos multilingües. Lo desarrolla el autor independiente flintglass y se distribuye bajo licencia Apache-2.0. Se construye sobre el modelo base jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a multilingüismo, del que hereda la arquitectura transformer encoder-only.

El modelo resuelve un problema concreto de producción: la redacción fiable de datos sensibles antes de enviar texto a pipelines de agentes, RAG o registros, minimizando los falsos positivos sobre cadenas que se parecen a datos sensibles pero no lo son (distractores lookalike). La versión v2 se endurece sobre un corpus específico (PrismRedact-Hard-Corpus) y, según la model card, eleva el F1 de redacción a nivel de token del 90,19 % al 98,52 % en un conjunto de evaluación fuera de distribución, al tiempo que reduce la tasa de falsos positivos sobre distractores de un 7,00 % a un 0,33 %.

Con 140.651.161 parámetros, formato safetensors y ONNX, y una ventana de contexto de 8K tokens según la model card, está pensado para inferencia rápida en CPU y edge. Su relevancia actual radica en que ofrece una alternativa comercialmente segura (sin datos no comerciales de ai4privacy, según el autor) para una tarea crítica de cumplimiento y privacidad, con despliegue ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.651.161 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (según model card) |
| Tipos de cuantizacion | no disponible (se distribuye safetensors y ONNX FP32 verificado) |
| Idiomas soportados | multilingüe; en, de, fr, es, it, nl, pt, sv (y según el autor, cobertura amplia de lenguas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-small y afinado para token classification (etiquetado BIO de entidades sensibles). Al ser un encoder bidireccional, no genera texto: produce etiquetas por token, lo que lo hace adecuado para tareas de extracción y redacción de alta velocidad y bajo coste computacional. La ventana de 8K tokens permite procesar documentos largos en una sola pasada.

El entrenamiento se realizó sobre dos corpus propios del autor: flintglass/PrismRedact-Corpus y flintglass/PrismRedact-Hard-Corpus. Este último incorpora documentos empresariales con distractores lookalike (cadenas que imitan PII o secretos sin serlo), lo que explica la mejora en precisión de la v2. La model card indica que no se emplearon datos no comerciales de ai4privacy. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable en un encoder de etiquetado).

## Capacidades

- Detección y redacción de PII: nombres, correos, teléfonos, direcciones y documentos identificativos.
- Detección de PHI (información de salud protegida).
- Detección de secretos: credenciales embebidas en URLs, cadenas de conexión a bases de datos, claves y tokens.
- Etiquetado a nivel de token con agregación de entidades (pipeline token-classification con aggregation_strategy).
- Soporte multilingüe en al menos en, de, fr, es, it, nl, pt y sv.
- Procesamiento de documentos largos hasta 8K tokens.
- Inferencia rápida en CPU y despliegue en edge (ONNX FP32 verificado).
- No soporta generación de texto, tool calling ni razonamiento multi-step: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción previa a pipelines RAG: el modelo etiqueta y enmascara PII y secretos en los documentos antes de indexarlos, evitando que datos sensibles lleguen al almacén vectorial o al LLM.
- Cumplimiento de privacidad en registros: se aplica sobre logs de aplicaciones para eliminar credenciales y datos personales antes de su almacenamiento o envío a sistemas de observabilidad.
- Saneamiento de datos para entrenamiento: filtra PII y secretos en corpus recopilados antes de usarlos en ajuste fino, reduciendo riesgo legal.
- Atención al cliente automatizada: preprocesa transcripciones y tickets para enmascarar datos del cliente antes de pasarlos a un modelo generativo o a un agente.
- Protección de secretos en repositorios y documentación: detecta cadenas de conexión y claves embebidas en texto extraído de código o wikis internas.
- Despliegue en edge o entornos con CPU: al ser un encoder de 140M, puede ejecutarse en servidores sin GPU para redacción en tiempo real en pasarelas de datos.
- Anonimización de documentos multilingües: procesa contratos o informes en varios idiomas europeos con una sola pasada de 8K tokens.

## Benchmarks y rendimiento

Datos publicados en la model card (conjuntos held-out):

| Modelo | Token Redaction F1 (Hard) | Precision | Recall | FPR distractores lookalike |
|---|---:|---:|---:|---:|
| PrismRedact-Small-v2 | 98,52 % | 98,83 % | 98,22 % | 0,33 % (11/3.314) |
| PrismRedact-Small (v1) | 90,19 % | 87,62 % | 92,92 % | 7,00 % (232/3.314) |

| Modelo | Nemotron Span F1 | Gretel Multi Span F1 (FPR) | DevSecrets Span F1 (FPR) | LongDoc-8K Span F1 | Avg 4-Bench Char F1 |
|---|---:|---:|---:|---:|---:|
| PrismRedact-Small-v2 | 97,63 % | 70,30 % (14,9 %) | 96,45 % (0,0 %) | 90,53 % | 95,92 % |
| PrismRedact-Small (v1) | 97,86 % | 70,57 % (15,6 %) | 96,45 % (0,0 %) | 91,02 % | 95,98 % |

Los resultados son los reportados por el autor; no se dispone de verificación independiente en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: un encoder de 140M en FP32 ocupa aproximadamente 0,56 GB de pesos; en FP16 unos 0,28 GB. La inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; puede usar cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU para lotes pequeños.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime (pesos ONNX incluidos), y servidores de inferencia compatibles con endpoints.
- Latencia y throughput: no se publican cifras concretas; la model card lo describe como redactor "ultra-rápido" para edge, pero no se aportan medidas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRedact-Small-v2 | 140M | 8K | PII/PHI/secretos (token classification) | Apache-2.0 | Hugging Face |
| PrismRedact-Multilingual-v2 (mismo autor) | 307M | no disponible | PII/PHI/secretos | Apache-2.0 | Hugging Face |
| PrismRedact-Large-v2 (mismo autor) | 395M | no disponible | PII/PHI/secretos | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-small (base) | ~140M | no disponible | encoder multilingüe general | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado; no genera texto ni razona, por lo que no sustituye a un LLM.
- Los resultados de benchmarks son los reportados por el autor; no hay validación independiente en la información disponible.
- El rendimiento en Gretel Multi Span F1 (70,30 %) es notablemente inferior al de otros conjuntos, lo que sugiere menor robustez en ciertos dominios o formatos.
- Riesgo de falsos negativos y positivos en dominios no cubiertos por los corpus de entrenamiento; conviene validar sobre datos propios.
- La cobertura de idiomas se limita a los indicados (en, de, fr, es, it, nl, pt, sv); el rendimiento en otras lenguas no está documentado.
- Aunque la licencia es Apache-2.0 y el autor declara ausencia de datos no comerciales de ai4privacy, la procedencia exacta de los corpus de entrenamiento no se detalla en la información disponible.
- No se documentan sesgos específicos ni evaluaciones de equidad.
- En producción, debe combinarse con revisión humana o capas de validación para datos de alto riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano Multilingual-v2: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Modelo hermano Large-v2: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
