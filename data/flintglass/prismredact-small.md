# flintglass/PrismRedact-Small

## Resumen

Flintglass PrismRedact-Small es un modelo compacto de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y credenciales de desarrollador filtradas. Lo desarrolla el autor independiente flintglass y se construye sobre el modelo base jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT. Con 140.651.161 parámetros y una ventana de contexto nativa de 8.192 tokens, resuelve el problema de la redacción automática de datos sensibles en documentos largos, un escenario donde la mayoría de modelos públicos de PII quedan truncados a 512 tokens y colapsan en recall.

El modelo es relevante porque la mayoría de alternativas populares en Hugging Face (piiranha-v1, fine-tunes de ai4privacy) emplean licencias no comerciales y presentan tasas de falsos positivos muy elevadas sobre logs benignos. PrismRedact-Small se distribuye bajo Apache 2.0, soporta siete idiomas europeos más multilingüe y reporta un F1 medio de 0,9598 en cuatro benchmarks de redacción, con un 0,00 % de falsos positivos sobre documentos sin PII.

Está pensado como componente de preprocesado en pipelines de privacidad, moderación y cumplimiento (RGPD), así como para sanitizar logs, contratos, correos y payloads JSON antes de enviarlos a modelos generativos o almacenarlos. Su tamaño reducido permite inferencia en CPU y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.651.161 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 verificado; no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | en, es, sv, de, it, fr, nl, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, 538 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-small y adaptado a clasificación de tokens con 12 clases de entidad unificadas: PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID. La ventana de contexto nativa es de 8.192 tokens, lo que le permite procesar documentos completos sin truncar.

El entrenamiento se realizó exclusivamente sobre datos de licencia permisiva: nvidia/Nemotron-PII (CC BY 4.0, con atribución obligatoria a NVIDIA), gretelai/synthetic_pii_finance_multilingual (Apache 2.0) y corpus sintéticos propios de Flintglass (DevSecrets, LongDoc-8K y, para la versión v2, PrismRedact-Hard-Corpus). El autor declara explícitamente cero uso de datos no comerciales de ai4privacy. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; al tratarse de un modelo de clasificación de tokens, la optimización se orienta a la función de pérdida de etiquetado de spans más que a preferencias generativas. Se ofrecen exportaciones ONNX verificadas con concordancia exacta de tokens (1,0000) y una diferencia máxima de logits de 0,000153 frente a PyTorch.

## Capacidades

- Detección y redacción de PII, PHI y secretos de desarrollador en 12 clases de entidad unificadas.
- Procesamiento de documentos largos de hasta 8.192 tokens, con recall mantenido al 95 % de profundidad en documentos de 6.500 tokens.
- Clasificación de tokens a nivel de span (token-classification), con etiquetas de inicio y fin por entidad.
- Soporte multilingüe en inglés, español, sueco, alemán, italiano, francés y neerlandés.
- Detección de credenciales y secretos filtrados (CREDENTIAL) en logs de CI, payloads JSON y entornos MCP.
- Detección de identificadores de red (IP_NETWORK) y datos financieros y médicos.
- Inferencia en CPU mediante exportación ONNX (demo pública disponible).
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Sanitización de logs de ingeniería y CI/CD: el modelo detecta credenciales, IPs y correos dentro de logs largos sin generar falsos positivos sobre UUIDs ni identificadores benignos, gracias a su tasa de 0,00 % de FPR sobre DevSecrets.
- Cumplimiento del RGPD en pipelines de datos: redacta nombres, direcciones, teléfonos y documentos de identidad en contratos y correos antes de almacenarlos o enviarlos a terceros, con contexto de 8.192 tokens que evita truncar el documento.
- Preprocesado antes de enviar texto a un LLM generativo: elimina PII y PHI de prompts y payloads JSON para reducir riesgo de fuga de datos en aplicaciones de atención al cliente o asistentes internos.
- Anonimización de historiales clínicos: la clase MEDICAL_ID y la detección de PHI permiten enmascarar identificadores sanitarios en informes y registros antes de su análisis secundario.
- Moderación y auditoría de contenido en soporte multilingüe: cubre conversaciones en español, francés, alemán, italiano, neerlandés, sueco e inglés con F1 por idioma entre 0,6187 y 0,8192 en el benchmark Gretel.
- Detección de secretos en repositorios y entornos MCP: la clase CREDENTIAL alcanza F1 de 1,0 en DevSecrets, útil para escanear configuraciones y payloads de agentes antes de desplegarlos.
- Enmascarado en tiempo real en aplicaciones de bajo recurso: al ser un modelo de 140 M con exportación ONNX, puede ejecutarse en CPU en gateways o funciones serverless para redactar peticiones entrantes.

## Benchmarks y rendimiento

Evaluación sobre 7.600 documentos retenidos. Redact Char F1 mide la redacción binaria sobre todos los caracteres no blancos del documento completo; Strict Span F1 exige coincidencia exacta de inicio y fin de carácter y de clase de entidad.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII (3K) | Gretel 7-Lang (2,1K) | DevSecrets (1,5K, FPR) | LongDoc-8K (1K, prof. 95 %) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4 % FPR) | 0,1991 (3,8 %) | no disponible |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100 % FPR) | 0,1904 (5,2 %) | no disponible |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100 % FPR) | 0,2596 (8,1 %) | no disponible |
| flintglass/PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0 % FPR) | 0,9625 (95,5 %) | 0,8679 |
| flintglass/PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0 % FPR) | 0,9661 (95,6 %) | 0,8805 |
| flintglass/PrismRedact-Small (140M) | Apache 2.0 | 8.192 | 0,9598 | 0,9914 | 0,8814 | 0,9994 (0,0 % FPR) | 0,9672 (96,0 %) | 0,8898 |

Recall por profundidad en LongDoc-8K-PII (600 a 6.500 tokens):

| Modelo | Prof. 0 % | Prof. 25 % | Prof. 50 % | Prof. 75 % | Prof. 95 % |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | 30,9 % | 9,7 % | 7,2 % | 5,5 % | 3,8 % |
| lakshyakh93/deberta_finetuned_pii | 67,1 % | 24,0 % | 14,8 % | 12,2 % | 8,1 % |
| PrismRedact-Small | 95,6 % | 96,1 % | 96,9 % | 95,3 % | 96,0 % |

F1 estricto por entidad en PrismRedact-Small: ADDRESS 0,9686; CREDENTIAL 0,9264 (Nemotron) y 1,0 (DevSecrets); DATE_DOB 0,9628; EMAIL 0,9963; FINANCIAL 0,985; GOV_ID 0,9446; IP_NETWORK 0,9963; MEDICAL_ID 0,9938; ORG 0,9556; PERSON 0,9938; PHONE 0,9931 (Nemotron) y 0,4876 (DevSecrets); VEHICLE_ID 0,9821.

F1 de span por idioma: neerlandés 0,664 (Gretel) y 0,7496 (LongDoc); inglés 0,8192 y 0,9271; francés 0,7321 y 0,8262; alemán 0,7149 y 0,7889; italiano 0,6187 y 0,7476; español 0,6752 y 0,8835; sueco 0,7153 y 0,8551.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP32 ocupa aproximadamente 0,56 GB de pesos; en FP16 alrededor de 0,28 GB. Con overhead de activaciones y contexto de 8.192 tokens, el consumo realista ronda 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, L40S o RTX 4090 ofrecen throughput muy alto pero están sobredimensionadas para un encoder de 140 M.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 o superiores; también en iGPU y CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (exportación verificada), vLLM no aplica de forma nativa a token-classification, pero sí Text Embeddings Inference o servidores ONNX genéricos; llama.cpp y Ollama no son la vía habitual para este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas en la información disponible; la demo pública indica que funciona en CPU, y el tamaño del modelo sugiere decenas de milisegundos por documento corto en CPU moderna y varios cientos de documentos por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Avg 4-Bench Redact F1 | FPR en DevSecrets | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| PrismRedact-Small | 140M | 8.192 | Apache 2.0 | 0,9598 | 0,0 % | Hugging Face, ONNX |
| PrismRedact-Multilingual | 307M | 8.192 | Apache 2.0 | 0,9584 | 0,0 % | Hugging Face |
| PrismRedact-Large | 395M | 8.192 | Apache 2.0 | 0,9540 | 0,0 % | Hugging Face |
| iiiorg/piiranha-v1 | 236K descargas/mes | 512 | CC-BY-NC-ND | 0,4350 | 47,4 % | Hugging Face |
| lakshyakh93/deberta_finetuned_pii | no disponible | 512 | MIT | 0,5047 | 100 % | Hugging Face |

Frente a las alternativas de 512 tokens, PrismRedact-Small ofrece más contexto, licencia comercial y mejor F1; dentro de la propia familia Flintglass, la variante Small supera ligeramente a Multilingual y Large en el promedio de cuatro benchmarks, a costa de menor capacidad en idiomas distintos del inglés.

## Limitaciones y advertencias

- El benchmark PrismRedact-Hard comparte el mismo pipeline sintético que el conjunto de entrenamiento (plantillas y dominios disjuntos, pero no un benchmark humano independiente), según advierte el propio autor; los resultados pueden no generalizar a datos reales fuera de distribución.
- El rendimiento por idioma es desigual: italiano (0,6187) y neerlandés (0,664) quedan muy por debajo del inglés (0,8192) en el benchmark Gretel.
- La clase PHONE cae a F1 0,4876 en DevSecrets, lo que sugiere confusión con formatos de credenciales o identificadores numéricos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos y positivos en la detección de spans; la clase ORG puede marcar organizaciones legítimas como PII según la política de redacción.
- La licencia Apache 2.0 permite uso comercial, pero la atribución a NVIDIA Nemotron-PII (CC BY 4.0) es obligatoria según la model card.
- No es un modelo generativo: no soporta tool calling ni razonamiento; debe integrarse en un pipeline con lógica de enmascarado posterior.
- No se detallan sesgos demográficos ni evaluación de equidad en la información disponible; conviene auditar el comportamiento sobre nombres y direcciones de grupos subrepresentados.
- La ventana de 8.192 tokens puede seguir siendo insuficiente para documentos muy largos; requiere fragmentación con solapamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano Large: https://huggingface.co/flintglass/PrismRedact-Large
- Modelo hermano Multilingual: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII financiero multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
