# flintglass/PrismRedact-Multilingual-v2

## Resumen

PrismRedact-Multilingual-v2 es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y secretos técnicos (claves, credenciales, IBAN, etc.). Lo desarrolla flintglass y se presenta como un modelo de pesos abiertos orientado a despliegues empresariales con licencia Apache-2.0. Es la segunda versión de la familia PrismRedact, endurecida sobre un corpus sintético de casos difíciles.

Arquitectura: derivado por fine-tuning de `jhu-clsp/mmBERT-base`, un encoder transformer moderno de tipo ModernBERT multilingüe. El modelo tiene 307.549.465 parámetros (aproximadamente 307M), lo que lo sitúa en la gama media de encoders y permite inferencia en CPU. La ventana de contexto declarada es de 8K tokens, lo que le permite procesar documentos largos en una sola pasada.

La relevancia actual radica en su enfoque en la reducción de falsos positivos sobre distractores «lookalike» (cadenas que parecen PII pero no lo son) y en su cobertura multilingüe (más de 1.800 idiomas según declara el autor, con soporte explícito de en, de, fr, es, it, nl, pt y sv). Se distribuye con pesos en safetensors y un ONNX FP32 verificado, pensado para pipelines de redacción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.549.465 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens |
| Tipos de cuantizacion | No disponible (se distribuye safetensors y ONNX FP32 verificado) |
| Idiomas soportados | Multilingüe; soporte explícito de en, de, fr, es, it, nl, pt, sv; el autor declara cobertura de más de 1.800 idiomas |
| Licencia | Apache-2.0 (modelo); base MIT (`jhu-clsp/mmBERT-base`) |
| Formato de pesos | safetensors y ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, obtenido por fine-tuning supervisado de `jhu-clsp/mmBERT-base` para la tarea de token-classification (etiquetado BIO de entidades PII/PHI/secretos). No es un modelo generativo: produce etiquetas por token, lo que lo hace adecuado para redacción determinista y de baja latencia.

El entrenamiento combina varios conjuntos de datos: `nvidia/Nemotron-PII` (NVIDIA, CC BY 4.0), `gretelai/synthetic_pii_finance_multilingual` (Apache-2.0) y, para la v2, `flintglass/PrismRedact-Hard-Corpus` (sintético, Apache-2.0). El autor declara explícitamente cero uso de datos no comerciales de `ai4privacy`. La innovación principal de la v2 es el endurecimiento frente a distractores «lookalike» mediante el corpus Hard, que reduce drásticamente los falsos positivos sobre cadenas que se parecen a PII sin serlo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica habitualmente a token-classification).

## Capacidades

- Detección y redacción de PII: nombres, fechas de nacimiento, direcciones, identificadores, IBAN, números de pedido, etc.
- Detección de PHI (información sanitaria protegida) en documentos clínicos.
- Detección de secretos técnicos: claves, credenciales y cadenas sensibles en código y logs.
- Etiquetado a nivel de token con estrategia de agregación (`aggregation_strategy="simple"`) para devolver spans.
- Procesamiento multilingüe con soporte explícito de en, de, fr, es, it, nl, pt y sv.
- Manejo de documentos largos hasta 8K tokens en una sola pasada (LongDoc-8K).
- Robustez frente a distractores «lookalike» (cadenas que imitan PII sin serlo).
- No soporta tool calling ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Redacción de PII en atención al cliente: el modelo etiqueta nombres, IBAN y fechas en transcripciones y tickets antes de almacenarlos o enviarlos a un LLM, gracias a su ventana de 8K tokens y a su baja tasa de falsos positivos sobre distractores.
- Cumplimiento RGPD en pipelines de datos: se inserta como paso de preprocesado que anonimiza registros antes de ingerirlos en almacenes analíticos, con licencia Apache-2.0 apta para uso comercial.
- Desidentificación de historiales clínicos: detecta PHI (nombres de pacientes, fechas, identificadores) en documentos sanitarios multilingües, con FPR declarado del 0,0% en LongDoc-8K.
- Detección de secretos en logs y repositorios: identifica claves y credenciales en texto de logs o código antes de enviarlos a sistemas de observabilidad, reduciendo fugas accidentales.
- Enmascarado previo a inferencia con LLM: actúa como filtro de entrada que redacta PII antes de enviar prompts a modelos generativos de terceros, mitigando riesgos de privacidad.
- Procesamiento de documentos financieros multilingües: etiqueta IBAN, números de cuenta y datos de titulares en extractos y contratos en varios idiomas europeos.
- Despliegue en CPU para entornos con restricciones de hardware: al ser un encoder de 307M con ONNX FP32 verificado, puede ejecutarse en servidores sin GPU para redacción en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (8.519 documentos held-out):

| Modelo | Token Redaction F1 (Hard) | Precision (Hard) | Recall (Hard) | Lookalike Distractor FPR |
|---|---:|---:|---:|---:|
| PrismRedact-Multilingual-v2 | 98,69% | 98,94% | 98,43% | 0,27% (9/3.314) |
| PrismRedact-Multilingual (v1) | 88,96% | 86,50% | 91,56% | 9,05% (300/3.314) |

| Modelo | Nemotron Span F1 | Gretel Multi Span F1 | DevSecrets Span F1 (FPR) | LongDoc-8K Span F1 (FPR) | Avg 4-Bench Char F1 |
|---|---:|---:|---:|---:|---:|
| PrismRedact-Multilingual-v2 | 97,47% | 67,99% | 96,45% (0,0%) | 90,05% (0,0%) | 95,84% |
| PrismRedact-Multilingual (v1) | 97,57% | 68,18% | 96,45% (0,0%) | 89,99% (0,0%) | 95,84% |

Advertencia del autor: el conjunto de test de `PrismRedact-Hard` comparte el mismo pipeline generador sintético que el split de entrenamiento (plantillas y dominios disjuntos, pero no es un benchmark OOD independiente escrito por humanos).

## Requisitos de hardware

- VRAM estimada para inferencia: un encoder de 307M en FP32 ocupa aproximadamente 1,2 GB de pesos; en FP16 alrededor de 0,6 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, cualquier GPU moderna (RTX 3060 en adelante, A10, L4, A100, H100) es más que suficiente.
- Cabe en consumer GPU: sí, en todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de token-classification), ONNX Runtime (pesos ONNX FP32 verificados), y servidores de inferencia compatibles con endpoints (el modelo está marcado como `endpoints_compatible`). No se documentan despliegues específicos con vLLM, llama.cpp o Ollama (no aplican a token-classification).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRedact-Multilingual-v2 | 307M | 8K | Token-classification PII/PHI/secretos | Apache-2.0 | Hugging Face |
| PrismRedact-Large-v2 | 395M | No disponible | Token-classification PII/PHI/secretos | Apache-2.0 (según familia) | Hugging Face |
| PrismRedact-Small-v2 | 140M | No disponible | Token-classification PII/PHI/secretos | Apache-2.0 (según familia) | Hugging Face |
| `jhu-clsp/mmBERT-base` (base) | No disponible | No disponible | Encoder multilingüe general | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El benchmark `PrismRedact-Hard` no es un conjunto OOD independiente: comparte pipeline generador sintético con el entrenamiento, por lo que las métricas pueden sobreestimar el rendimiento en datos reales.
- El Span F1 en Gretel Multi es notablemente inferior (67,99%) frente al resto de suites, lo que sugiere menor robustez en ese dominio financiero multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la etiquetación; el FPR declarado es bajo pero no nulo (0,27% en Hard).
- Cobertura idiomática: aunque se declaran más de 1.800 idiomas, el soporte explícito y evaluado se limita a en, de, fr, es, it, nl, pt y sv; el rendimiento en otros idiomas no está verificado.
- Licencia: Apache-2.0 para el modelo y scripts, con atribución obligatoria a NVIDIA Nemotron-PII (CC BY 4.0) y preservación del aviso MIT de `jhu-clsp/mmBERT-base`. Es apta para uso comercial.
- Es un modelo de etiquetado, no generativo: no debe usarse para generación de texto, razonamiento ni tool calling.
- El modelo tiene pocas descargas (40) y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Multilingual-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset Hard Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Hard-Corpus
- Dataset Corpus: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Modelo hermano Large-v2: https://huggingface.co/flintglass/PrismRedact-Large-v2
- Modelo hermano Small-v2: https://huggingface.co/flintglass/PrismRedact-Small-v2
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Colección Prism Open Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset Nemotron-PII (atribución CC BY 4.0): https://huggingface.co/datasets/nvidia/Nemotron-PII
