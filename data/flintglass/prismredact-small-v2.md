# flintglass/PrismRedact-Small-v2

## Resumen

PrismRedact-Small-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII), información de salud protegida (PHI) y secretos técnicos (credenciales, cadenas de conexión, claves) en textos multilingües. Lo desarrolla el autor independiente flintglass y se distribuye bajo licencia Apache-2.0, lo que lo hace apto para despliegue comercial y empresarial sin restricciones de datos no comerciales.

El modelo parte del encoder jhu-clsp/mmBERT-small y cuenta con 140.651.161 parámetros totales. Está pensado para inferencia ultrarrápida en CPU y en el edge, con un contexto declarado de 8K tokens y soporte para más de 1.800 idiomas según el autor (con evaluación explícita en inglés, alemán, francés, español, italiano, neerlandés, portugués y sueco). Se publica en formato PyTorch (safetensors) y ONNX FP32 verificado.

Su relevancia actual reside en que la versión v2 se ha endurecido sobre un corpus sintético difícil (PrismRedact-Hard-Corpus) para reducir los falsos positivos ante distractores que se parecen a PII, un problema habitual en pipelines de redacción en producción. Según la model card, mejora el F1 de redacción de tokens de 90,19% a 98,52% y reduce la tasa de falsos positivos sobre distractores de 7,00% a 0,33% respecto a la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) para token classification |
| Parametros totales | 140.651.161 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (declarado en la model card) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX FP32 verificado y safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Multilingüe; evaluación explícita en en, de, fr, es, it, nl, pt, sv; el autor declara más de 1.800 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT en su variante small (mmBERT-small), adaptado a la tarea de token classification con una cabeza de etiquetado de secuencias. No es un modelo generativo: produce etiquetas por token (entidades PII, PHI y secretos) que después se usan para redactar o enmascarar el texto. Su tamaño reducido (140M parámetros) está orientado a latencia baja y despliegue en CPU.

El entrenamiento combina varios corpus: nvidia/Nemotron-PII (NVIDIA, CC BY 4.0, con obligación de atribución), gretelai/synthetic_pii_finance_multilingual (Apache-2.0) y, para la v2, flintglass/PrismRedact-Hard-Corpus (sintético, Apache-2.0). El autor declara explícitamente que no se ha usado ningún dato no comercial de ai4privacy. La innovación principal de la v2 es el endurecimiento frente a distractores que se parecen a PII pero no lo son, entrenado con plantillas y dominios disjuntos respecto al conjunto de test.

## Capacidades

- Detección y redacción de PII: nombres, correos, teléfonos, direcciones y documentos identificativos.
- Detección de PHI (información de salud protegida) en textos clínicos y administrativos.
- Detección de secretos técnicos: credenciales embebidas en URLs, cadenas de conexión a bases de datos, claves y tokens.
- Clasificación a nivel de token con agregación de entidades (pipeline token-classification de transformers con aggregation_strategy).
- Soporte multilingüe con evaluación en ocho idiomas europeos y cobertura declarada de más de 1.800 idiomas.
- Inferencia en CPU y edge gracias a su tamaño reducido y a la exportación ONNX.
- No es un modelo generativo: no produce texto, solo etiquetas de entidades.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (no aplica a esta tarea).

## Casos de uso

- Redacción de PII en pipelines de logging: el modelo se inserta como paso previo al almacenamiento de logs para enmascarar correos, nombres y teléfonos antes de que lleguen a sistemas de observabilidad, aprovechando su bajo coste en CPU.
- Cumplimiento de RGPD en atención al cliente: se aplica sobre transcripciones de conversaciones multi-turno (hasta 8K tokens) para anonimizar datos personales antes de analítica o archivado.
- Saneamiento de datos para entrenamiento de modelos: se usa para eliminar PII y secretos de corpus antes de reutilizarlos en fine-tuning, reduciendo el riesgo de fuga en modelos derivados.
- Detección de secretos en repositorios y CI/CD: se ejecuta sobre diffs y ficheros de configuración para bloquear commits que contengan credenciales o cadenas de conexión, gracias a su F1 de 96,45% en el benchmark DevSecrets.
- Anonimización de documentación clínica: redacta PHI en informes y notas antes de compartirlos con terceros o de usarlos en investigación, con una tasa de falsos positivos declarada del 0,0% en el conjunto DevSecrets.
- Preprocesado en sistemas RAG: limpia documentos recuperados antes de pasarlos al modelo generativo, evitando que PII acabe en el contexto del LLM o en las respuestas.
- Procesamiento en el edge o en dispositivos sin GPU: al ser un modelo de 140M parámetros con exportación ONNX, puede ejecutarse en entornos con recursos limitados donde un modelo mayor no cabría.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos held-out; el conjunto PrismRedact-Hard comparte pipeline sintético con el de entrenamiento, según advierte el propio autor):

| Modelo | Token Redaction F1 (Hard) | Precision (Hard) | Recall (Hard) | FPR distractores (Hard) |
|---|---:|---:|---:|---:|
| PrismRedact-Small-v2 | 98,52% | 98,83% | 98,22% | 0,33% (11/3.314) |
| PrismRedact-Small (v1) | 90,19% | 87,62% | 92,92% | 7,00% (232/3.314) |

| Modelo | Nemotron Span F1 | Gretel Multi Span F1 (FPR) | DevSecrets Span F1 (FPR) | LongDoc-8K Span F1 | Avg 4-Bench Char F1 |
|---|---:|---:|---:|---:|---:|
| PrismRedact-Small-v2 | 97,63% | 70,30% (14,9%) | 96,45% (0,0%) | 90,53% | 95,92% |
| PrismRedact-Small (v1) | 97,86% | 70,57% (15,6%) | 96,45% (0,0%) | 91,02% | 95,98% |

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 0,56 GB (140M parámetros × 4 bytes); en FP16, unos 0,28 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para alto throughput, una RTX 4090, A100 o H100 ofrecen margen de sobra, pero no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre (GTX 1050, RTX 3060, etc.).
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime (exportación FP32 verificada), y servidores compatibles con endpoints de Hugging Face. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput: no se publican cifras concretas de latencia o throughput en la información disponible; el autor lo describe como el redactor PII de edge más rápido de su categoría, sin cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRedact-Small-v2 | 140M | 8K | Redacción PII/PHI/secretos | Apache-2.0 | Hugging Face |
| PrismRedact-Multilingual-v2 | 307M | no disponible | Redacción PII/PHI/secretos | Apache-2.0 (según colección del autor) | Hugging Face |
| PrismRedact-Large-v2 | 395M | no disponible | Redacción PII/PHI/secretos | Apache-2.0 (según colección del autor) | Hugging Face |
| PrismRedact-Small (v1) | 140M | 8K | Redacción PII/PHI/secretos | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de terceros de la misma categoría (por ejemplo, detectores PII de otras familias); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- El conjunto de evaluación PrismRedact-Hard comparte el pipeline sintético de generación con el split de entrenamiento; no es un benchmark OOD independiente escrito por humanos, según advierte el propio autor.
- El F1 en el benchmark Gretel Multilingual es notablemente inferior (70,30%) y la tasa de falsos positivos en ese conjunto es del 14,9%, lo que indica margen de mejora en escenarios multilingües de finanzas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos negativos (PII no detectada) y falsos positivos (texto legítimo redactado de más) en dominios no cubiertos por el entrenamiento.
- La cobertura de más de 1.800 idiomas es una declaración del autor; la evaluación publicada solo cubre ocho idiomas europeos.
- El entrenamiento incluye nvidia/Nemotron-PII bajo CC BY 4.0, que exige atribución a NVIDIA; debe conservarse ese crédito en despliegues que redistribuyan el modelo o sus derivados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los datos sintéticos y las obligaciones de atribución antes de un despliegue empresarial.
- Al ser un modelo de etiquetado, requiere un paso posterior de enmascarado o sustitución; la calidad final de la redacción depende de cómo se implemente ese postprocesado.
- No se documentan cuantizaciones oficiales ni cifras de latencia, por lo que el rendimiento real en producción debe medirse in situ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Dataset PrismRedact-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset PrismRedact-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano PrismRedact-Multilingual-v2: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Modelo hermano PrismRedact-Large-v2: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
