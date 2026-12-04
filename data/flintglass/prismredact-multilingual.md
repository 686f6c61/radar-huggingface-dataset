# flintglass/PrismRedact-Multilingual

## Resumen

Flintglass PrismRedact-Multilingual es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y credenciales de desarrollador filtradas. Lo desarrolla flintglass y se construye sobre el modelo base jhu-clsp/mmBERT-base, una arquitectura ModernBERT multilingüe con 307 millones de parámetros totales y una ventana de contexto nativa de 8.192 tokens. Su pipeline es token-classification y se distribuye con pesos en safetensors y exportaciones ONNX verificadas.

El modelo aborda tres problemas concretos de la oferta open source previa: la mayoría de los modelos populares de PII en Hugging Face usan licencias no comerciales (CC-BY-NC o CC-BY-NC-ND), truncan la entrada a 512 tokens y presentan tasas de falsos positivos muy elevadas sobre registros técnicos benignos. PrismRedact-Multilingual se publica bajo Apache 2.0, procesa documentos de hasta 8.192 tokens y reporta una tasa de falsos positivos del 0,00 % sobre registros de ingeniería sin PII en la evaluación del autor.

Es relevante ahora porque unifica en 12 clases de entidad de producción (PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID) la detección de datos personales, datos clínicos y secretos de desarrollo, con cobertura declarada de más de 1.800 idiomas y evaluación específica en siete lenguas europeas. El autor reporta un Avg 4-Bench Redact F1 de 0,9584 y un Strict 12-Entity Span F1 de 0,8805.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), base jhu-clsp/mmBERT-base |
| Parametros totales | 307.549.465 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX per-channel QUInt8 (exportaciones verificadas) |
| Idiomas soportados | en, es, sv, de, it, fr, nl y multilingue (cobertura declarada de 1.800+ idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y quantized) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base y adaptado a clasificación de tokens con 12 clases de entidad unificadas. La ventana de contexto nativa es de 8.192 tokens, lo que permite procesar documentos completos sin truncamiento, a diferencia de los baselines de 512 tokens. El repositorio ocupa 2,8 GB e incluye pesos en safetensors y exportaciones ONNX.

El autor declara que el entrenamiento se realizó exclusivamente con datos comercialmente seguros: nvidia/Nemotron-PII (CC-BY-4.0), gretelai/synthetic_pii_finance_multilingual (Apache-2.0) y los corpus programáticos DevSecrets y LongDoc-8K de flintglass (flintglass/PrismRedact-Corpus). Se indica explícitamente que no se usó ningún dato no comercial de ai4privacy. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. La innovación principal es la combinación de contexto largo nativo con un esquema de 12 entidades y una evaluación de needle-in-a-haystack a distintas profundidades del documento.

## Capacidades

- Detección y redacción de PII en texto: personas, correos, teléfonos, direcciones, fechas de nacimiento, identificadores gubernamentales, datos financieros, identificadores médicos, organizaciones y matrículas de vehículos.
- Detección de PHI (información sanitaria protegida) mediante la clase MEDICAL_ID y entidades asociadas.
- Detección de secretos de desarrollador: credenciales y claves de API (clase CREDENTIAL), direcciones IP y rangos de red (clase IP_NETWORK).
- Clasificación de tokens con etiquetado a nivel de span (inicio y fin exactos por carácter y clase de entidad).
- Procesamiento de documentos largos de hasta 8.192 tokens en una sola pasada, con recall declarado de aproximadamente el 95,6 % para PII situada al 95 % de profundidad en documentos de 6.500 tokens.
- Capacidades multilingües evaluadas en inglés, español, sueco, alemán, italiano, francés y neerlandés, con cobertura declarada de más de 1.800 idiomas.
- Exportaciones ONNX para inferencia en CPU y despliegue sin GPU.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Redacción de PII en pipelines de datos: el modelo puede aplicarse como paso previo al almacenamiento o al entrenamiento para eliminar correos, teléfonos y direcciones de documentos de hasta 8.192 tokens, evitando el truncamiento que degrada a los modelos de 512 tokens.
- Cumplimiento de RGPD en atención al cliente: integrado en el preprocesado de transcripciones y correos, permite anonimizar identificadores personales y financieros antes de que el texto llegue a sistemas de terceros o a registros de auditoría.
- Saneamiento de logs de ingeniería y CI/CD: con una tasa de falsos positivos declarada del 0,00 % sobre registros benignos, es adecuado para detectar claves de API y credenciales filtradas en logs de build sin bloquear pipelines por falsas alarmas.
- Protección de documentación clínica: la clase MEDICAL_ID y el contexto largo permiten procesar informes e historiales completos y redactar identificadores de paciente antes de compartir datos entre sistemas.
- Revisión de contratos y documentos legales: el recall del 95,6 % a profundidad del 95 % en documentos de 6.500 tokens lo hace apto para localizar PII enterrada en la parte final de contratos y correos extensos.
- Anonimización de datasets multilingües: con evaluación en siete lenguas europeas, sirve para preparar corpus de entrenamiento o de publicación en varios idiomas manteniendo una única taxonomía de 12 entidades.
- Filtrado de payloads JSON y MCP: la ventana de 8.192 tokens permite analizar payloads estructurados completos y redactar secretos e IPs antes de reenviarlos a servicios externos.
- Despliegue en CPU sin GPU: las exportaciones ONNX FP32 y QUInt8 permiten ejecutar la redacción en entornos sin acelerador, con una concordancia de tokens de 1,0000 y 0,9465 respectivamente frente a PyTorch.

## Benchmarks y rendimiento

Evaluación de 4 benchmarks sobre 7.600 documentos reservados, según la model card del autor. Redact Char F1 mide la redacción binaria sobre todos los caracteres no blancos del documento completo sin truncar; Zero-PII FPR mide la fracción de 500 registros benignos sin PII marcados erróneamente; Strict Span F1 exige coincidencia exacta de inicio, fin y clase de entidad.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII | Gretel 7-Lang | DevSecrets (FPR) | LongDoc-8K (recall a 95 %) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4 % FPR) | 0,1991 (3,8 %) | no disponible |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100,0 % FPR) | 0,1904 (5,2 %) | no disponible |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100,0 % FPR) | 0,2596 (8,1 %) | no disponible |
| flintglass/PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0 % FPR) | 0,9625 (95,5 %) | 0,8679 |
| flintglass/PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0 % FPR) | 0,9661 (95,6 %) | 0,8805 |
| flintglass/PrismRedact-Small (140M) | Apache 2.0 | 8.192 | 0,9598 | 0,9914 | 0,8814 | 0,9994 (0,0 % FPR) | 0,9672 (96,0 %) | 0,8898 |

Recall de needle-in-a-haystack en LongDoc-8K-PII (documentos de 600 a 6.500 tokens):

| Modelo | Profundidad 0 % | 25 % | 50 % | 75 % | Profundidad 95 % |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | 30,9 % | 9,7 % | 7,2 % | 5,5 % | 3,8 % |
| lakshyakh93/deberta_finetuned_pii | 67,1 % | 24,0 % | 14,8 % | 12,2 % | 8,1 % |
| flintglass/PrismRedact-Multilingual | 95,7 % | 95,9 % | 96,5 % | 95,5 % | 95,6 % |

Strict Span F1 por entidad (Nemotron-PII y DevSecrets):

| Clase de entidad | Nemotron-PII | DevSecrets |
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

Strict Span F1 por idioma (Gretel-PII y LongDoc-8K):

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

- Inferencia en FP32: el peso del modelo es de aproximadamente 1,2 GB en ONNX FP32 y de unos 1,2 GB en safetensors; con overhead de activaciones, se estima en torno a 2-3 GB de VRAM para lotes pequeños, aunque la model card no publica cifras exactas de VRAM.
- Cuantización QUInt8: la exportación ONNX cuantizada ocupa 860 MB, lo que permite ejecución en CPU con huella de memoria reducida.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM debería acomodar el modelo en FP32; para lotes grandes o inferencia de alto throughput se recomiendan A100, H100 o RTX 4090. La model card no detalla configuraciones de GPU específicas.
- Cabe en GPU consumer: sí, por tamaño (307M de parámetros) y por las exportaciones ONNX; el autor destaca la demo ejecutable en CPU.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime (FP32 o QUInt8) y despliegue compatible con endpoints. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo aporta la concordancia de tokens frente a PyTorch (1,0000 en ONNX FP32 y 0,9465 en QUInt8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Avg 4-Bench Redact F1 | Strict 12-Class Span F1 | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| flintglass/PrismRedact-Multilingual | 307M | 8.192 | Apache 2.0 | 0,9584 | 0,8805 | Hugging Face, ONNX |
| flintglass/PrismRedact-Large | 395M | 8.192 | Apache 2.0 | 0,9540 | 0,8679 | Hugging Face |
| flintglass/PrismRedact-Small | 140M | 8.192 | Apache 2.0 | 0,9598 | 0,8898 | Hugging Face |
| iiiorg/piiranha-v1 | no disponible | 512 | CC-BY-NC-ND | 0,4350 | no disponible | Hugging Face (236K descargas/mes) |
| lakshyakh93/deberta_finetuned_pii | no disponible | 512 | MIT | 0,5047 | no disponible | Hugging Face |

Dentro de la propia familia PrismRedact, la variante Multilingual de 307M queda entre la Small (140M) y la Large (395M): la Small obtiene métricas ligeramente superiores en esta evaluación concreta, mientras que la Multilingual ofrece un equilibrio entre tamaño y cobertura de idiomas. Frente a los baselines públicos de 512 tokens, la diferencia en contexto (8.192 frente a 512) y en licencia (Apache 2.0 frente a CC-BY-NC o CC-BY-NC-ND) es el principal diferenciador.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenar con datasets sintéticos (Nemotron-PII, Gretel) y corpus programáticos, la distribución puede no reflejar la PII real de todos los dominios.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto, pero puede producir falsos positivos y falsos negativos en la detección; la clase PHONE en DevSecrets obtiene un Strict Span F1 de 0,4876, muy inferior al resto.
- Limitaciones de contexto: aunque la ventana es de 8.192 tokens, los documentos que la superen requerirán segmentación y podrían perder recall en los límites entre fragmentos.
- Limitaciones de idioma: el rendimiento varía notablemente por lengua; el italiano obtiene 0,5964 y el neerlandés 0,6529 en Gretel-PII, frente a 0,7835 del inglés. La cobertura de 1.800+ idiomas es una declaración del autor y no está respaldada por evaluación pública en esta información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (CC-BY-4.0 de Nemotron-PII y Apache-2.0 de Gretel) si se redistribuyen derivados.
- Caveat para producción: los benchmarks proceden de la evaluación del propio autor sobre datasets que incluyen corpus programáticos propios (DevSecrets, LongDoc-8K), por lo que conviene validar el modelo con datos internos antes de desplegarlo. La cuantización QUInt8 reduce la concordancia de tokens a 0,9465; para máxima precisión se recomienda ONNX FP32.
- El modelo tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Variante Large: https://huggingface.co/flintglass/PrismRedact-Large
- Variante Small: https://huggingface.co/flintglass/PrismRedact-Small
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Baseline piiranha-v1: https://huggingface.co/iiiorg/piiranha-v1
