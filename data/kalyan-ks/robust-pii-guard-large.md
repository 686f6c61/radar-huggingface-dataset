# kalyan-ks/Robust-PII-Guard-Large

## Resumen

Robust-PII-Guard-Large es un modelo de clasificación de tokens (NER) especializado en detectar y redactar información personal identificable (PII) en textos en inglés. Lo desarrolla el usuario de Hugging Face kalyan-ks y está afinado a partir de dmis-lab/UltraBERT-380M, un backbone de 377,6 millones de parámetros con una ventana de contexto de 32.000 tokens. Su pipeline es `token-classification` y su propósito es actuar como guardrail de privacidad en entornos de producción donde el texto no puede salir hacia servicios externos sin depuración previa.

El punto diferencial que declara el autor es su resistencia a la sobrerredacción: está entrenado con "decoys" contextuales y estructurales (números de teléfono de ayuda, direcciones de oficina, correos `noreply@`, importes, identificadores de pedido, versiones de software) para no enmascarar falsos positivos. Cubre 39 categorías unificadas de PII mapeadas a 79 etiquetas BIO, abarcando identificadores personales, de contacto, financieros, gubernamentales, clínicos y credenciales, en formatos estadounidenses e internacionales.

Es relevante ahora porque el autor declara el primer puesto en su propio banco de pruebas (Robust PII Detect Bench, 5.000 instancias de test) con una puntuación PII-Detect de 97,40, frente a detectores open-weights como openai/privacy-filter (65,91) o cisco-ai/pii-scanner (57,59). Licencia MIT, 119 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltraBERT (transformer encoder, backbone dmis-lab/UltraBERT-380M), cabeza de token-classification BIO con `custom_code` |
| Parametros totales | 377.618.511 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (según el autor, heredada del backbone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,0 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con backbone UltraBERT-380M de dmis-lab, sobre el que se añade una cabeza de clasificación de tokens que predice 79 etiquetas BIO correspondientes a 39 categorías unificadas de PII. Requiere código personalizado (`custom_code`) para cargarse con `transformers`, y se publica con `endpoints_compatible` en el Hub.

El entrenamiento se realiza por fine-tuning sobre el dataset kalyan-ks/Robust-PII-Dataset: 48.000 instancias de entrenamiento en inglés, con una composición declarada del 50 % estadounidense y 50 % internacional, que abarca 65 dominios especializados y 33 tipos de documento. La innovación técnica destacada es el entrenamiento "decoy-aware": los spans de PII se presentan junto a señuelos contextuales (líneas de ayuda 1-800, direcciones de oficina, correos `noreply@`, precios) y estructurales (números de identificación o tarjeta inválidos, códigos médicos, IDs de pedido, versiones de software) para reducir falsos positivos. No se indica en la información disponible si hubo etapas de RLHF, DPO o preentrenamiento adicional.

## Capacidades

- Detección de 39 categorías de PII en 79 etiquetas BIO, incluyendo `NATIONAL_ID`, `PASSPORT`, `DRIVERS_LICENSE`, `BANK_ACCOUNT`, `BANK_ROUTING`, `PATIENT_ID`, `HEALTH_PLAN_ID`, `MEDICAL_INFORMATION`, `IP_ADDRESS`, `MAC_ADDRESS`, `DEVICE_ID`, `GEO_COORDINATES`, `DIGITAL_WALLET`, `LICENSE_PLATE`, `EMAIL`, `ADDRESS` y atributos sensibles como `ETHNICITY_RELIGION`, `DISABILITY_STATUS`, `MARITAL_STATUS`, `NATIONALITY`, `GENDER`, `AGE`, `OCCUPATION` y `EDUCATIONAL_QUALIFICATION`.
- Soporte de formatos variados: texto plano, chats multi-turno, notas clínicas, formularios, tablas y logs técnicos (JSON, SQL, logs de servidor).
- Resistencia a sobrerredacción declarada: 0,20 % de FPR sobre entidades señuelo y 0,00 % de FPR sobre los 500 documentos limpios sin PII del conjunto de test.
- No es un modelo generativo: no genera texto ni mantiene conversación; es un componente de extracción de spans que se inserta en pipelines.
- No se declara soporte de tool calling, agentes, razonamiento multietapa, visión ni audio. No dispone de modo "thinking".
- Capacidad multilingüe: no disponible (entrenado y etiquetado para inglés).

## Casos de uso

- Guardrail de privacidad en pipelines LLM y RAG: el modelo se ejecuta antes de enviar prompts o fragmentos recuperados a una API externa y sustituye por marcadores los spans detectados, evitando filtraciones de datos personales a proveedores terceros.
- Redacción de notas clínicas: en entornos sanitarios, se usa para eliminar nombres, identificadores de paciente (MRN), planes de salud y diagnósticos antes de almacenar o compartir registros, apoyándose en las categorías `PATIENT_ID`, `HEALTH_PLAN_ID` y `MEDICAL_INFORMATION`.
- Anonimización de logs de soporte y chats: el modelo funciona sobre chats multi-turno, formularios y logs JSON/SQL con contexto de hasta 32.000 tokens, lo que permite procesar conversaciones completas y registros estructurados en una pasada.
- Cumplimiento GDPR/HIPAA en local: al ser un modelo abierto de 380M con licencia MIT, puede desplegarse en infraestructura propia para depurar datasets de entrenamiento o pipelines analíticos sin coste de API y sin enviar datos fuera de la organización.
- Filtrado de datos antes de entrenar modelos: se puede aplicar sobre corpus masivos para retirar PII de entrenamiento y reducir el riesgo de que un modelo downstream la memorice.
- Detección en registros de red y sistemas: las categorías `IP_ADDRESS`, `MAC_ADDRESS`, `DEVICE_ID` y `GEO_COORDINATES` permiten limpiar logs de servidor, ficheros de configuración y trazas antes de compartirlos con terceros.
- Redacción de formularios y documentos con tablas: el modelo se ha entrenado también en tablas y documentos formales, lo que permite integrarlo en procesos de digitalización documental con automatización de compliance.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test "Robust PII Detect Bench Test Set" (5.000 instancias, `kalyan-ks/Robust-PII-Dataset`, `verified: false`):

| Métrica | Valor |
|---|---|
| PII-Detect Score (Overall) | 97,40 |
| Char-F2 | 98,84 |
| Strict F1 | 93,57 |
| Macro F1 | 91,73 |
| Decoy FPR (Entity) | 0,20 |
| Clean Doc FPR | 0,00 |

Comparativa declarada por el autor con otros detectores open-weights en el mismo banco de pruebas:

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Large | 97,40 |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| Horizon-Labs/pii-redactor-small | 53,61 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| NVIDIA/GLiNER-PII | 43,60 |

Estos números provienen del propio autor y no están verificados por un tercero; el banco de pruebas también es suyo, por lo que la comparativa debe interpretarse como indicativa.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 1,5 GB de pesos (377,6 M × 4 bytes) más activaciones; en bf16/fp16, alrededor de 750 MB.
- El repo ocupa 3,0 GB, probablemente incluyendo pesos y otros artefactos; conviene revisar los ficheros concretos antes de descargar.
- GPU recomendadas: encaja sin problemas en GPUs de consumo como RTX 4090, RTX 3090 o incluso tarjetas de 8 GB en fp16 con batch moderado. Para alto throughput se usan A100/H100 con batches grandes aprovechando la ventana de 32.000 tokens.
- Cabe en consumer GPU: sí, con cuantización fp16/bf16 en cualquier tarjeta de 8 GB o superior; en CPU también es viable con llama.cpp o similar, aunque no se especifican exportaciones GGUF oficiales (no disponible).
- Opciones de despliegue: `transformers` con `custom_code`, endpoints compatibles del Hub, y servido mediante TGI o vLLM suele ser posible al ser un transformer estándar, aunque no se declara soporte explícito; llama.cpp/Ollama no tienen confirmación (no disponible).
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño del batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | PII-Detect Score declarado |
|---|---|---|---|---|
| Robust-PII-Guard-Large | 377,6 M | 32.000 | MIT | 97,40 |
| openai/privacy-filter | no disponible | no disponible | no disponible | 65,91 |
| cisco-ai/pii-scanner | no disponible | no disponible | no disponible | 57,59 |
| NVIDIA/GLiNER-PII | no disponible | no disponible | no disponible | 43,60 |

Los datos de parámetros, contexto y licencia de los modelos comparables no aparecen en la información proporcionada. Las comparativas de score provienen únicamente del autor.

## Limitaciones y advertencias

- Los benchmarks son autoinformados y no verificados; el banco de pruebas es obra del mismo autor, por lo que el margen de +31 a +45 puntos frente a alternativas debe tomarse con cautela hasta que se replique externamente.
- Idioma único inglés: no se declara soporte multilingüe, por lo que su uso en textos en castellano u otras lenguas puede degradar la detección.
- Riesgo de falsos negativos en formatos o jurisdicciones no cubiertas: aunque hay 65 dominios y 33 tipos de documento, no se detalla el reparto de ejemplos por categoría.
- La evaluación Clean Doc FPR de 0,00 % se basa en 500 documentos del propio conjunto de test; en producción el espacio de documentos puede ser más heterogéneo.
- La licencia MIT permite uso comercial, modificación y redistribución, pero conviene revisar las condiciones del backbone UltraBERT-380M (no se detallan en la información disponible).
- Requiere `custom_code` y confianza remota en `transformers`, lo que introduce una dependencia de código del autor en producción.
- No se han publicado datos de sesgos ni de evaluación demográfica; los atributos sensibles (`ETHNICITY_RELIGION`, `DISABILITY_STATUS`, etc.) pueden presentar disparidades de rendimiento no documentadas.
- No es un modelo generativo y no gestiona coherencia semántica ni reescritura de texto: cualquier redacción debe implementarse como sustitución de spans sobre las etiquetas predictivas.
- Aunque el repo indica `endpoints_compatible`, el uso en endpoints gestionados depende de que la plataforma admita modelos con `custom_code`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Large
- Dataset de entrenamiento y test: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Backbone base: https://huggingface.co/dmis-lab/UltraBERT-380M
