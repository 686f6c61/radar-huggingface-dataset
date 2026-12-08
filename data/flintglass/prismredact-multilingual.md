# flintglass/PrismRedact-Multilingual

## Resumen

PrismRedact-Multilingual es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y credenciales de desarrollador filtradas. Lo desarrolla flintglass y se construye sobre el modelo base jhu-clsp/mmBERT-base, un encoder moderno de tipo ModernBERT con 307 millones de parámetros totales. Su función es etiquetar entidades sensibles dentro de documentos para que un pipeline posterior pueda enmascararlas o eliminarlas.

El modelo resuelve tres problemas habituales en la categoría: la mayoría de alternativas populares en Hugging Face están licenciadas como no comerciales (CC-BY-NC o CC-BY-NC-ND), truncan la entrada a 512 tokens y presentan tasas de falsos positivos elevadas sobre logs benignos. PrismRedact-Multilingual se publica bajo Apache 2.0, opera con una ventana de contexto nativa de 8.192 tokens y declara un 0,00 % de falsos positivos sobre documentos sin PII en sus conjuntos de evaluación.

Con 12 clases de entidad unificadas (PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID) y cobertura declarada de más de 1.800 idiomas, está pensado para integrarse en sistemas de cumplimiento de privacidad, filtrado de logs y protección de datos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.549.465 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX per-channel QUInt8 (exportaciones verificadas); cuantizaciones GGUF no disponibles |
| Idiomas soportados | en, es, sv, de, it, fr, nl y multilingüe (cobertura declarada de más de 1.800 idiomas) |
| Licencia | Apache 2.0 (incluye datos upstream CC BY 4.0 de NVIDIA Nemotron-PII) |
| Formato de pesos | safetensors, ONNX (FP32 y QUInt8) |
| Tarea | token-classification |
| Tamano del repositorio | 2,8 GB |
| Descargas | 49 |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base y afinado para etiquetado de tokens con 12 clases de entidad. La ventana de contexto nativa de 8.192 tokens es la innovación principal frente a los baselines de 512 tokens: permite detectar entidades situadas al 95 % de profundidad en documentos largos sin truncar. El modelo se distribuye con exportaciones ONNX verificadas, incluida una versión FP32 con concordancia exacta de tokens de 1,0000 (diferencia máxima de logits de 0,000114 frente a PyTorch) y una versión QUInt8 por canal.

El entrenamiento se realizó exclusivamente sobre datos abiertos: nvidia/Nemotron-PII (CC BY 4.0), gretelai/synthetic_pii_finance_multilingual (Apache 2.0) y los corpus programáticos de flintglass PrismRedact-Hard-Corpus, DevSecrets y LongDoc-8K (Apache 2.0). El autor declara explícitamente que no se usaron datos no comerciales de ai4privacy. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Detección y clasificación de PII en 12 clases de entidad unificadas: PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID.
- Detección de PHI (información sanitaria protegida) mediante las clases MEDICAL_ID y DATE_DOB.
- Detección de credenciales de desarrollador filtradas (clase CREDENTIAL): claves, tokens y secretos en logs y payloads.
- Procesamiento de documentos largos con contexto nativo de 8.192 tokens, con recall estable en profundidades del 0 %, 25 %, 50 %, 75 % y 95 %.
- Soporte multilingüe con evaluación específica en inglés, español, sueco, alemán, italiano, francés y neerlandés.
- Capacidad de operar sobre payloads JSON y estructuras tipo MCP, según la model card.
- Inferencia en CPU mediante la demo pública y exportaciones ONNX.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de etiquetado.

## Casos de uso

- Redacción de PII en pipelines de cumplimiento RGPD: el modelo etiqueta entidades en documentos completos de hasta 8.192 tokens, lo que permite anonimizar contratos y correos sin truncar y evita fugas en la parte final del documento.
- Saneamiento de logs de aplicaciones y CI/CD: la clase CREDENTIAL y el 0,00 % de falsos positivos declarado sobre logs benignos permiten filtrar secretos sin bloquear trazas legítimas de ingeniería.
- Protección de datos en atención al cliente: se puede aplicar como paso previo a almacenar o enviar transcripciones y correos a sistemas externos, enmascarando nombres, teléfonos, direcciones e identificadores fiscales.
- Anonimización de historiales clínicos: las clases MEDICAL_ID y DATE_DOB permiten localizar identificadores sanitarios y fechas de nacimiento antes de compartir datos con terceros o para investigación.
- Cumplimiento en el sector financiero: la clase FINANCIAL y los identificadores gubernamentales (GOV_ID) permiten detectar datos bancarios y documentos de identidad en comunicaciones y formularios.
- Preprocesado de datasets para entrenamiento: el modelo puede actuar como filtro para eliminar PII de corpus antes de usarlos en el entrenamiento de otros modelos, aprovechando su licencia Apache 2.0 y su soporte multilingüe.
- Detección de secretos en repositorios y payloads de API: la clase IP_NETWORK y CREDENTIAL permiten revisar configuraciones y respuestas JSON en busca de direcciones internas y tokens expuestos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 7.600 documentos reservados. La métrica Redact Char F1 evalúa la redacción binaria sobre todos los caracteres no blancos del documento completo sin truncar; Strict Span F1 exige coincidencia exacta de inicio y fin de carácter y de la clase entre las 12 entidades.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII (3K) | Gretel 7-Lang (2.1K) | DevSecrets (1.5K, FPR) | LongDoc-8K (profundidad 95 %) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4 % FPR) | 0,1991 (3,8 %) | no disponible |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100 % FPR) | 0,1904 (5,2 %) | no disponible |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100 % FPR) | 0,2596 (8,1 %) | no disponible |
| flintglass/PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0 % FPR) | 0,9625 (95,5 %) | 0,8679 |
| flintglass/PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0 % FPR) | 0,9661 (95,6 %) | 0,8805 |
| flintglass/PrismRedact-Small (140M) | Apache 2.0 | 8.192 | 0,9598 | 0,9914 | 0,8814 | 0,9994 (0,0 % FPR) | 0,9672 (96,0 %) | 0,8898 |

Recall por profundidad en LongDoc-8K-PII (documentos de 600 a 6.500 tokens):

| Modelo | Prof. 0 % | Prof. 25 % | Prof. 50 % | Prof. 75 % | Prof. 95 % |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 (512 tok) | 30,9 % | 9,7 % | 7,2 % | 5,5 % | 3,8 % |
| lakshyakh93/deberta_finetuned_pii (512 tok) | 67,1 % | 24,0 % | 14,8 % | 12,2 % | 8,1 % |
| PrismRedact-Multilingual (8.192 tok) | 95,7 % | 95,9 % | 96,5 % | 95,5 % | 95,6 % |

Strict Span F1 por entidad (Nemotron-PII y DevSecrets) y por idioma (Gretel-PII y LongDoc-8K):

| Entidad | Nemotron-PII | DevSecrets |
|---|---:|---:|
| ADDRESS | 0,9614 | no disponible |
| CREDENTIAL | 0,9314 | 1,0 |
| DATE_DOB | 0,9613 | no disponible |
| EMAIL | 0,9960 | 1,0 |
| FINANCIAL | 0,9819 | no disponible |
| GOV_ID | 0,9336 | no disponible |
| IP_NETWORK | 0,9897 | 1,0 |
| MEDICAL_ID | 0,9930 | no disponible |
| ORG | 0,9526 | 1,0 |
| PERSON | 0,9919 | 1,0 |
| PHONE | 0,9888 | 0,4876 |
| VEHICLE_ID | 0,9865 | no disponible |

| Idioma | Gretel-PII | LongDoc-8K |
|---|---:|---:|
| Neerlandés | 0,6529 | 0,6909 |
| Inglés | 0,7835 | 0,9179 |
| Francés | 0,6991 | 0,8169 |
| Alemán | 0,6749 | 0,7654 |
| Italiano | 0,5964 | 0,7636 |
| Español | 0,6626 | 0,8949 |
| Sueco | 0,7022 | 0,8359 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 307 millones de parámetros, por lo que en FP16 requiere aproximadamente 0,6 GB de pesos; con overhead de activaciones y contexto de 8.192 tokens conviene reservar entre 1,5 y 3 GB de VRAM.
- La exportación ONNX FP32 ocupa 1,2 GB en disco; la versión QUInt8 reduce el tamaño y permite inferencia en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4) es suficiente; para lotes grandes o alto throughput se recomienda A10, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en todas las RTX modernas y en muchas integradas mediante ONNX Runtime en CPU.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime (FP32 o QUInt8), y servidores de inferencia compatibles con token-classification como TGI o vLLM. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Avg 4-Bench Redact F1 | Disponibilidad |
|---|---:|---:|---|---:|---|
| PrismRedact-Multilingual | 307M | 8.192 | Apache 2.0 | 0,9584 | Hugging Face, ONNX |
| iiiorg/piiranha-v1 | no disponible | 512 | CC-BY-NC-ND | 0,4350 | Hugging Face |
| Isotonic/distilbert_ai4privacy_v2 | no disponible | 512 | CC-BY-NC | 0,4899 | Hugging Face |
| lakshyakh93/deberta_finetuned_pii | no disponible | 512 | MIT | 0,5047 | Hugging Face |

Frente a los baselines de 512 tokens, la diferencia principal es la ventana de contexto y la licencia permisiva. Los tres modelos comparados limitan el uso comercial (salvo el de licencia MIT) y colapsan en recall cuando la entidad está al final de un documento largo. PrismRedact-Multilingual mantiene un recall superior al 95 % en todas las profundidades evaluadas.

## Limitaciones y advertencias

- La evaluación de PrismRedact-Hard comparte el mismo pipeline sintético que el split de entrenamiento (plantillas y dominios disjuntos), por lo que no constituye un benchmark OOD redactado por humanos; los resultados pueden ser optimistas frente a datos reales.
- La atribución CC BY 4.0 de nvidia/Nemotron-PII es obligatoria: aunque el modelo se distribuye bajo Apache 2.0, el uso debe acreditar a NVIDIA Nemotron-PII.
- El rendimiento por idioma es desigual: el F1 estricto en Gretel-PII cae a 0,5964 en italiano y 0,6529 en neerlandés, muy por debajo del inglés (0,7835).
- La clase PHONE muestra un F1 de 0,4876 en DevSecrets, lo que indica confusión con cadenas numéricas en contextos de credenciales.
- La cobertura declarada de más de 1.800 idiomas no está respaldada por evaluación por idioma en la información disponible; solo siete idiomas tienen métricas.
- Riesgo de alucinación de entidades: como todo modelo de etiquetado, puede marcar falsos positivos en texto ambiguo, aunque el autor declara 0,00 % de FPR sobre sus conjuntos benignos.
- No se documentan sesgos demográficos ni evaluaciones de equidad.
- No hay datos de latencia ni throughput en producción, lo que dificulta dimensionar despliegues de alto volumen.
- Es un modelo exclusivamente de etiquetado: no genera texto ni soporta tool calling, por lo que debe integrarse en un pipeline con lógica de enmascarado posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano Large: https://huggingface.co/flintglass/PrismRedact-Large
- Modelo hermano Small: https://huggingface.co/flintglass/PrismRedact-Small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Corpus PrismRedact: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
