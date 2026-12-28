# kalyan-ks/Robust-PII-Guard-Small

## Resumen

Robust-PII-Guard-Small es un modelo de clasificación de tokens (token classification) especializado en detección y redacción de PII (Personally Identifiable Information), desarrollado por el usuario de Hugging Face kalyan-ks. Se basa en el backbone Ettin (arquitectura ModernBERT) de jhu-clsp/ettin-encoder-68m, con 68,4 millones de parámetros totales y una ventana de contexto de 8k tokens, lo que lo convierte en una opción ligera para inferencia local rápida.

El modelo surge para cubrir una necesidad habitual en pipelines de LLM y RAG: identificar datos personales, financieros, clínicos y credenciales en prompts, chunks recuperados y salidas antes de que lleguen a APIs externas o logs. Su principal rasgo diferencial frente a otros detectores es la resistencia a la sobre-redacción: además de PII, el entrenamiento incluye señuelos (decoy spans) contextuales y estructurales para evitar enmascarar texto benigno con apariencia de PII.

Con una licencia MIT y un tamaño de repositorio de 0,3 GB, el modelo es inmediatamente desplegable en entornos con pocos recursos. El autor reporta un PII-Detect Score de 91,55 y un Char-F2 de 95,05 en su propio conjunto de test, aunque estos datos no están verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder, Ettin (ModernBERT), fine-tune de jhu-clsp/ettin-encoder-68m |
| Parámetros totales | 68.447.823 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8k tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (entrenado con 50% US / 50% internacional) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT afinado para clasificación de tokens con etiquetado BIO. El backbone jhu-clsp/ettin-encoder-68m aporta una ventana de contexto de 8k tokens, muy superior a la de encoders clásicos como BERT, lo que permite procesar documentos largos, registros técnicos o conversaciones multi-turno sin truncar.

El entrenamiento se realizó sobre kalyan-ks/Robust-PII-Dataset, un corpus en inglés de 48.000 instancias de entrenamiento con una distribución equilibrada entre formatos de EE. UU. e internacionales, que cubre 65 dominios especializados y 33 tipos de documento. La innovación más destacable es el entrenamiento con señuelos (decoy-aware training): el modelo aprende a distinguir PII real de elementos de apariencia similar sin ser datos personales, como líneas 1-800, direcciones de oficina, correos noreply@, precios, números de tarjeta inválidos, códigos médicos, IDs de pedido o versiones de software. No se reporta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a un modelo encoder de clasificación.

El modelo cubre 39 categorías unificadas de PII y 79 etiquetas BIO, que abarcan identificadores personales, de contacto, financieros, gubernamentales, clínicos y credenciales.

## Capacidades

- Clasificación de tokens con etiquetado BIO sobre 39 categorías de PII (79 etiquetas BIO): ADDRESS, AGE, AMOUNT, BANK_ACCOUNT, BANK_ROUTING, BLOOD_TYPE, CUSTOMER_ID, DATE, DATE_OF_BIRTH, DEVICE_ID, DIGITAL_WALLET, DISABILITY_STATUS, DRIVERS_LICENSE, EDUCATIONAL_QUALIFICATION, EMAIL, ETHNICITY_RELIGION, GENDER, GEO_COORDINATES, HEALTH_PLAN_ID, INSTITUTIONAL_ID, IP_ADDRESS, LICENSE_PLATE, MAC_ADDRESS, MARITAL_STATUS, MEDICAL_INFORMATION, NATIONALITY, NATIONAL_ID, PASSPORT, OCCUPATION, entre otras.
- Detección de PII en formatos US e internacionales (SSN, NINO, SIN, IBAN, etc.).
- Resistencia a la sobre-redacción mediante entrenamiento con señuelos contextuales y estructurales.
- Funcionamiento sobre texto plano, chats multi-turno, notas clínicas, formularios, tablas y logs técnicos (JSON, SQL, logs de servidor).
- Compatible con el pipeline token-classification de transformers y con endpoints compatibles de Hugging Face.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni modalidades de visión o audio, al ser un encoder puro de clasificación.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM y RAG: el modelo se inserta antes de enviar prompts o chunks recuperados a APIs externas, enmascarando entidades PII con sus etiquetas BIO; la ventana de 8k tokens permite procesar chunks largos sin fragmentar en exceso.
- Redacción de documentos y logs empresariales: elimina datos personales en notas clínicas, chats de soporte, formularios y logs JSON/SQL manteniendo intactos IDs de tickets, códigos de sistema y otra información de negocio, gracias al entrenamiento con señuelos.
- Anonimización de datasets para cumplimiento GDPR y HIPAA: se ejecuta en local sin coste de API, procesando lotes de registros para entrenamiento o analítica con una tasa de falsos positivos baja en documentos limpios (1,40% de FPR en 500 documentos sin PII).
- Enmascarado previo a envío de datos a terceros: integrado en flujos ETL, sustituye valores detectados (correos, IBAN, números de identidad) antes de exportar a almacenes analíticos o herramientas SaaS.
- Moderación de contenido en aplicaciones conversacionales: detecta datos personales o clínicos que los usuarios comparten en chats y avisa o redacta antes de almacenar la conversación.
- Procesamiento de documentación sanitaria: identifica MEDICAL_INFORMATION, HEALTH_PLAN_ID, BLOOD_TYPE y otros identificadores en notas clínicas para mantener historiales anonimizados.
- Redacción de información en logs de infraestructura: reconoce IP_ADDRESS, MAC_ADDRESS y DEVICE_ID en logs de servidor antes de agregarlos a sistemas de monitorización.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test "Robust PII Detect Bench Test Set" (kalyan-ks/Robust-PII-Dataset, split test, 5.000 instancias). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| PII-Detect Score (overall) | 91,55 |
| Char-F2 | 95,05 |
| Strict F1 | 81,74 |
| Macro F1 | 77,32 |
| Decoy FPR (entity) | 1,24 |
| Clean Doc FPR | 1,40 |

El autor compara además su PII-Detect Score con otros detectores en el mismo benchmark:

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Small | 91,55 |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| ettin-68m-nemotron-pii | 51,19 |
| NVIDIA GLiNER-PII | 43,60 |

Estas comparativas proceden de la model card del autor y deben interpretarse con cautela hasta disponer de replicación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos (68,4M × 4 bytes), más overhead de activaciones y tokenizador; en práctica, menos de 1 GB para lotes pequeños.
- En fp16/bf16: aproximadamente 0,14 GB de pesos.
- Cabe sin problema en cualquier GPU consumer (GTX 1060 6GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia offline con latencias aceptables.
- Opciones de despliegue: transformers (pipeline token-classification), endpoints compatibles de Hugging Face y servidores de inferencia basados en transformers; no se mencionan integraciones específicas con vLLM, Ollama o llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño de 68M parámetros y la ventana de 8k tokens sugiere inferencia muy rápida en GPU consumer.

## Comparativa con modelos similares

| Modelo | Backbone / parámetros | Contexto | PII-Detect Score (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Small | Ettin, 68M | 8k | 91,55 | MIT | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | 65,91 | no disponible | no disponible |
| cisco-ai/pii-scanner | no disponible | no disponible | 57,59 | no disponible | no disponible |
| ettin-68m-nemotron-pii | Ettin, 68M | 8k | 51,19 | no disponible | no disponible |
| NVIDIA GLiNER-PII | no disponible | no disponible | 43,60 | no disponible | no disponible |

La comparativa de puntuaciones procede exclusivamente de la model card del autor; la de parámetros, contexto y licencia de los modelos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks son auto-declarados por el autor y no están verificados; el benchmark utilizado es de su propio dataset, lo que puede introducir sesgo de dominio.
- El modelo solo está entrenado en inglés; su rendimiento en otros idiomas, incluido el castellano, no está documentado.
- Al ser un modelo de clasificación de secuencias, puede producir falsos positivos (1,24% en señuelos y 1,40% en documentos limpios según el autor) y falsos negativos en entidades PII fuera de las 39 categorías cubiertas.
- No genera texto ni mantiene razonamiento; es un componente de guardrail y no un modelo conversacional.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el usuario debe verificar el cumplimiento normativo (GDPR, HIPAA) de su propio flujo.
- No hay información sobre sesgos demográficos ni sobre el rendimiento fuera del dominio del dataset de entrenamiento.
- El número de descargas (33) y likes (0) es muy bajo; el ecosistema y el soporte de la comunidad son limitados en el momento de esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
