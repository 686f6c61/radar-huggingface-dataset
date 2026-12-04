# flintglass/PrismRedact-Small

## Resumen

PrismRedact-Small es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y credenciales de desarrollador filtradas. Lo desarrolla Flintglass y se construye sobre el modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 140,6 millones de parámetros. Su propósito es resolver un problema concreto del ecosistema open source: la mayoría de los modelos populares de PII en Hugging Face están limitados a 512 tokens de contexto y publicados bajo licencias no comerciales, lo que los hace inadecuados para su uso en producción.

La propuesta diferencial del modelo es triple: licencia Apache 2.0 totalmente comercial, ventana de contexto nativa de 8.192 tokens y un conjunto unificado de 12 clases de entidad que cubren tanto PII clásica como secretos de desarrollo (credenciales, claves de API, direcciones IP). Según la model card, alcanza un F1 medio de redacción de 0,9598 en cuatro benchmarks y mantiene una recall del 96,0% en documentos de 6.500 tokens con la entidad situada al 95% de profundidad, donde los modelos de 512 tokens caen por debajo del 8%.

El modelo está pensado para su integración en pipelines de saneamiento de datos, logs y documentos antes de enviarlos a sistemas externos o modelos de lenguaje, y se distribuye con exportaciones ONNX verificadas para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: jhu-clsp/mmBERT-small) |
| Parametros totales | 140.651.161 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX Per-Channel QUInt8 (exportaciones verificadas) |
| Idiomas soportados | Ingles, espanol, sueco, aleman, italiano, frances, neerlandes (multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y quantized) |
| Tarea | Token classification (NER / redaccion) |
| Tamano del repo | 1,3 GB |
| Tamano ONNX FP32 | 538 MB |
| Tamano ONNX QUInt8 | 418 MB |
| Descargas | 26 |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo se basa en mmBERT-small, un transformer encoder de la familia ModernBERT con 140,6 millones de parámetros y atención de contexto largo. ModernBERT incorpora mejoras sobre BERT clásico como rotary positional embeddings, atención alternada local/global y un preentrenamiento más eficiente, lo que permite ventanas de 8.192 tokens sin el coste cuadrático de los transformers encoder tradicionales. Sobre esta base, Flintglass aplica un ajuste fino para token classification con 12 clases de entidad unificadas.

El entrenamiento se realizó exclusivamente sobre datos comercialmente seguros: nvidia/Nemotron-PII (CC-BY-4.0), gretelai/synthetic_pii_finance_multilingual (Apache-2.0) y corpus programáticos propios de Flintglass (DevSecrets y LongDoc-8K, publicados en flintglass/PrismRedact-Corpus). La model card subraya que no se empleó ningún dato de ai4privacy, cuyas licencias son no comerciales. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no habituales en modelos encoder de clasificación).

## Capacidades

- Detección y redacción de PII en 12 clases unificadas: PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID.
- Detección de PHI (información sanitaria protegida) mediante la clase MEDICAL_ID y entidades asociadas.
- Detección de secretos de desarrollador: credenciales, claves de API (por ejemplo claves de estilo AWS), tokens y direcciones IP de red.
- Procesamiento de documentos largos de hasta 8.192 tokens en una sola pasada, con recall estable a lo largo de la profundidad del documento.
- Capacidad multilingüe en siete idiomas (inglés, español, sueco, alemán, italiano, francés y neerlandés).
- Inferencia en CPU viable gracias a las exportaciones ONNX (FP32 y QUInt8).
- Salida de spans con offsets de carácter, puntuación de confianza y clase de entidad, apta para pipelines de anonimización.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su función es exclusivamente de etiquetado de tokens.

## Casos de uso

- Saneamiento de logs antes de enviarlos a servicios externos: el modelo procesa lotes de logs de ingeniería y CI completos (hasta 8K tokens) y marca credenciales e IPs filtradas con una tasa de falsos positivos del 0,0% en los conjuntos DevSecrets y Nemotron-PII, lo que evita bloquear logs benignos con UUIDs.
- Redacción de contratos y correos largos: con contexto de 8.192 tokens detecta PII enterrada al 95% de profundidad en documentos de 6.500 tokens con recall del 96%, algo que los modelos de 512 tokens no logran.
- Cumplimiento de RGPD en pipelines de datos: se integra como paso previo a la ingesta de datos en almacenes o modelos, etiquetando nombres, direcciones, identificadores gubernamentales y datos financieros para su anonimización.
- Anonimización de historiales clínicos: la clase MEDICAL_ID y las entidades PERSON, DATE_DOB y ADDRESS permiten eliminar PHI de registros sanitarios antes de compartirlos con terceros.
- Protección de datos en aplicaciones multilingües: cubre siete idiomas europeos, útil para empresas con bases de clientes en España, Francia, Alemania, Italia, Países Bajos y Suecia.
- Detección de secretos en repositorios y payloads MCP/JSON: identifica claves de API y credenciales en cargas JSON y respuestas de herramientas, integrable como pre-commit hook o paso de CI.
- Enmascaramiento en tiempo real en CPU: la exportación ONNX QUInt8 (~89 ms de latencia en CPU) permite desplegar la redacción en entornos sin GPU, como funciones serverless o gateways de API.

## Benchmarks y rendimiento

Evaluación de 4 benchmarks sobre 7.600 documentos reservados (datos de la model card):

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII (3K) | Gretel 7-Lang (2.1K) | DevSecrets (FPR) | LongDoc-8K (Depth 95% recall) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4% FPR) | 0,1991 (3,8%) | — |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100% FPR) | 0,1904 (5,2%) | — |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100% FPR) | 0,2596 (8,1%) | — |
| flintglass/PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0% FPR) | 0,9625 (95,5%) | 0,8679 |
| flintglass/PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0% FPR) | 0,9661 (95,6%) | 0,8805 |
| flintglass/PrismRedact-Small (140M) | Apache 2.0 | 8.192 | 0,9598 | 0,9914 | 0,8814 | 0,9994 (0,0% FPR) | 0,9672 (96,0%) | 0,8898 |

Recall de aguja en pajar según profundidad (LongDoc-8K-PII, de 600 a 6.500 tokens):

| Modelo | Depth 0% | Depth 25% | Depth 50% | Depth 75% | Depth 95% |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 (512 tok) | 30,9% | 9,7% | 7,2% | 5,5% | 3,8% |
| lakshyakh93/deberta_finetuned_pii (512 tok) | 67,1% | 24,0% | 14,8% | 12,2% | 8,1% |
| flintglass/PrismRedact-Small (8.192 tok) | 95,6% | 96,1% | 96,9% | 95,3% | 96,0% |

F1 por idioma (Gretel-PII / LongDoc-8K): neerlandés 0,664 / 0,7496; inglés 0,8192 / 0,9271; francés 0,7321 / 0,8262; alemán 0,7149 / 0,7889; italiano 0,6187 / 0,7476; español 0,6752 / 0,8835; sueco 0,7153 / 0,8551.

F1 por entidad en Nemotron-PII: EMAIL e IP_NETWORK 0,9963; PHONE 0,9931; MEDICAL_ID y PERSON 0,9938; FINANCIAL 0,985; VEHICLE_ID 0,9821; ADDRESS 0,9686; DATE_DOB 0,9628; ORG 0,9556; GOV_ID 0,9446; CREDENTIAL 0,9264. En DevSecrets, PHONE cae a 0,4876.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (538 MB de pesos ONNX) y en torno a 0,5 GB en QUInt8 (418 MB); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU; para alto throughput se recomiendan GPUs de inferencia como T4, L4, A10G o RTX 4090, aunque el cuello de botella será el tokenizador y la longitud de secuencia, no la memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1650, RTX 3060, etc.).
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, y exportaciones compatibles con endpoints. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas para modelos generativos; este es un encoder de clasificación).
- Latencia: ~89 ms por inferencia en CPU con ONNX QUInt8 según la model card. No se publica throughput para GPU.
- Precisión de las exportaciones: ONNX FP32 con 1,0000 de coincidencia exacta de tokens respecto a PyTorch (diferencia máxima de logits 0,000153); ONNX QUInt8 con 0,9365 de coincidencia de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg F1 redaccion | Licencia | Formato |
|---|---:|---:|---:|---|---|
| flintglass/PrismRedact-Small | 140M | 8.192 | 0,9598 | Apache 2.0 | safetensors, ONNX |
| iiiorg/piiranha-v1 | no disponible | 512 | 0,4350 | CC-BY-NC-ND | no disponible |
| Isotonic/distilbert_ai4privacy_v2 | no disponible | 512 | 0,4899 | CC-BY-NC | no disponible |
| lakshyakh93/deberta_finetuned_pii | no disponible | 512 | 0,5047 | MIT | no disponible |
| flintglass/PrismRedact-Multilingual | 307M | 8.192 | 0,9584 | Apache 2.0 | safetensors, ONNX |
| flintglass/PrismRedact-Large | 395M | 8.192 | 0,9540 | Apache 2.0 | safetensors, ONNX |

La diferencia principal frente a los baselines públicos es la combinación de licencia comercial, contexto largo y ausencia de falsos positivos en logs benignos. Dentro de la propia familia PrismRedact, la variante Small supera ligeramente a Multilingual y Large en F1 medio con menos parámetros.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado de tokens, no generativo: no produce texto redactado por sí mismo; el enmascaramiento debe implementarse en el pipeline que consume los spans.
- La clase PHONE en DevSecrets obtiene un F1 de solo 0,4876, muy inferior al resto de entidades; conviene revisar la detección de teléfonos en logs de desarrollo.
- El rendimiento por idioma es desigual: el italiano (0,6187 en Gretel-PII) y el neerlandés (0,664) quedan por debajo del inglés (0,8192) y del español (0,6752 en Gretel, aunque 0,8835 en LongDoc-8K).
- No se publican datos sobre sesgos demográficos ni sobre el comportamiento con nombres de determinadas regiones; la detección de PERSON puede degradarse con nombres poco representados en el corpus de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; la model card reporta 0,0% de FPR en los conjuntos evaluados, aunque esto no garantiza el mismo comportamiento en dominios no vistos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se entrenó sobre Nemotron-PII (CC-BY-4.0) y Gretel (Apache-2.0); conviene verificar las obligaciones de atribución de esos datasets en despliegues comerciales.
- El contexto máximo es de 8.192 tokens; documentos más largos requieren fragmentación, lo que puede romper entidades que crucen los límites de los fragmentos.
- El modelo tiene solo 26 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada; los benchmarks son los reportados por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Small
- Variante Large: https://huggingface.co/flintglass/PrismRedact-Large
- Variante Multilingual: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Baseline piiranha-v1: https://huggingface.co/iiiorg/piiranha-v1
