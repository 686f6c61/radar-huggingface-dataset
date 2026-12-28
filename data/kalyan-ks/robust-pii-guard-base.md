# kalyan-ks/Robust-PII-Guard-Base

## Resumen

Robust-PII-Guard-Base es un modelo de clasificacion de tokens (token classification, NER) especializado en deteccion y redaccion de informacion personal identificable (PII). Lo desarrolla el usuario kalyan-ks y esta afinado a partir del backbone dmis-lab/UltraBERT-150M, un transformer con 150 millones de parametros y una ventana de contexto de 32 000 tokens. Su proposito es actuar como guardrail de privacidad en pipelines de LLM y RAG, anonimizacion de datasets y redaccion de documentos empresariales.

El modelo se entrena sobre el corpus kalyan-ks/Robust-PII-Dataset: 48 000 instancias de entrenamiento en ingles (50 % estadounidenses y 50 % internacionales), con 65 dominios especializados y 33 tipos de documento. Cubre 39 categorias de PII (79 etiquetas BIO) que abarcan datos personales, de contacto, financieros, gubernamentales, clinicos y credenciales.

Su relevancia actual reside en dos factores. Primero, el autor declara un PII-Detect Score de 96,08 en un conjunto de test de 5 000 instancias, muy por encima de otros detectores de pesos abiertos citados en la model card (entre 43,60 y 65,91). Segundo, incorpora entrenamiento con senuelos (decoys) para controlar el sobremarcado: la tasa de falsos positivos es del 0,51 % en entidades senuelo y del 0,60 % en documentos limpios sin PII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone UltraBERT-150M) para clasificacion de tokens con etiquetado BIO |
| Parametros totales | 151 093 327 (metadatos del Hub) |
| Parametros activos | No es MoE, no aplica |
| Longitud de contexto | 32 000 tokens (segun la model card del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma "en" en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors; tamano del repositorio 0,6 GB |
| Pipeline | token-classification |
| Codigo personalizado | Si (tag custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 150 millones de parametros basado en dmis-lab/UltraBERT-150M, configurado como clasificador de tokens con 79 etiquetas BIO que representan 39 categorias de PII. La ventana de contexto heredada del backbone es de 32 000 tokens, lo que permite procesar documentos extensos, notas clinicas o registros tecnicos sin trocear en fragmentos pequenos.

El afinado se realiza sobre kalyan-ks/Robust-PII-Dataset, un corpus en ingles con 48 000 instancias de entrenamiento (50 % formatos estadounidenses y 50 % internacionales), 65 dominios especializados y 33 tipos de documento. El modelo se evalua con el test set de Robust PII Detect Bench (5 000 instancias). La innovacion tecnica destacada es el entrenamiento con senuelos (decoy-aware training): se incluyen de forma deliberada cadenas que se parecen a PII pero no lo son, tanto contextuales (numeros 1-800 de atencion telefonica, direcciones de oficina, correos con prefijo noreply@, precios) como estructurales (numeros de identificacion o tarjeta invalidos, codigos medicos, identificadores de pedido, versiones de software). El autor no documenta uso de RLHF, DPO ni datos de composicion adicionales; la informacion sobre la distribucion de tokens de entrenamiento no esta disponible.

## Capacidades

- Clasificacion de tokens con 79 etiquetas BIO correspondientes a 39 categorias de PII: ADDRESS, AGE, AMOUNT, BANK_ACCOUNT, BANK_ROUTING, BLOOD_TYPE, CUSTOMER_ID, DATE, DATE_OF_BIRTH, DEVICE_ID, DIGITAL_WALLET, DISABILITY_STATUS, DRIVERS_LICENSE, EDUCATIONAL_QUALIFICATION, EMAIL, ETHNICITY_RELIGION, GENDER, GEO_COORDINATES, HEALTH_PLAN_ID, INSTITUTIONAL_ID, IP_ADDRESS, LICENSE_PLATE, MAC_ADDRESS, MARITAL_STATUS, MEDICAL_INFORMATION, NATIONALITY, NATIONAL_ID, OCCUPATION, PASSPORT, PATIENT_ID y el resto de la lista de la model card.
- Deteccion de formatos estadounidenses e internacionales (SSN, NHS, NINO, SIN, IBAN, SWIFT/BIC, planes medicos tipo Medicare o NHS).
- Resistencia al sobremarcado: tasa de falsos positivos declarada del 0,51 % sobre entidades senuelo y del 0,60 % sobre documentos sin PII.
- Funcionamiento sobre texto plano, chats multi-turno, notas clinicas, formularios, tablas y registros tecnicos (JSON, SQL, logs de servidor).
- Uso como guardrail de privacidad en LLM y RAG, redaccion empresarial y anonimizacion de datasets.
- No se documenta soporte de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento; no aplica a un clasificador de tokens.

## Casos de uso

- Guardrail previo a llamadas a APIs externas: el modelo etiqueta las entidades PII del prompt del usuario y permite enmascararlas antes de enviarlo a un LLM de terceros, gracias a su cobertura de 39 categorias y a la baja tasa de falsos positivos sobre texto benigno.
- Redaccion de notas clinicas: detecta PATIENT_ID, MEDICAL_INFORMATION, BLOOD_TYPE, HEALTH_PLAN_ID, DATE_OF_BIRTH y datos de contacto para exportar historiales con fines de investigacion o analitica respetando el contexto de 32 000 tokens.
- Cumplimiento GDPR y HIPAA en pipelines de anonimizacion: se ejecuta en local sin coste por API, con integracion directa en el framework transformers, para depurar log o BBDD de produccion antes de compartirlas.
- Limpieza de datasets de entrenamiento: dado su rendimiento en documentos limpios (FPR del 0,60 %), permite enmascarar PII de corpus grandes sin eliminar informacion util, conservando identificadores de ticket o codigos de sistema.
- Redaccion de logs de servidor: con cobertura de IP_ADDRESS, MAC_ADDRESS, DEVICE_ID, EMAIL y credenciales, se usa para limpiar logs aplicados en JSON o SQL antes de archivarlos o enviarlos a un SIEM.
- Atencion al cliente automatizada: en chats multi-turno, detecta datos de contacto, financieros y de identificacion, y su entrenamiento con senuelos evita enmascarar numeros de telefono de atencion al cliente, numeros de pedido o precios que aparecen en la conversacion.
- Analisis de formularios y tablas: aplica el etiquetado BIO sobre documentos estructurados, lo que permite anonimizar formularios y tablas de onboarding sin destruir las columnas de valores agregados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test set de Robust PII Detect Bench (5 000 instancias de kalyan-ks/Robust-PII-Dataset). Todos los valores estan marcados como no verificados (verified: false).

| Metrica | Valor |
|---|---|
| PII-Detect Score (Overall) | 96,08 |
| Char-F2 | 97,88 |
| Strict F1 | 90,89 |
| Macro F1 | 89,13 |
| Decoy FPR (Entity) | 0,51 % |
| Clean Doc FPR | 0,60 % |

Comparacion con otros detectores citados por el autor en la model card (PII-Detect Score):

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Base | 96,08 |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| NVIDIA GLiNER-PII | 43,60 |

El autor tambien senala que este modelo retiene el 98,6 % del score de Robust-PII-Guard-Large con 2,5 veces menos parametros. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparativas oficiales de terceros.

## Requisitos de hardware

- Huella de pesos: 151,1 millones de parametros en fp32, aproximadamente 604 MB; el repositorio ocupa 0,6 GB.
- VRAM estimada para inferencia: en torno a 1 GB en fp32 con el backbone y tensores de activacion, y menos de 0,5 GB en fp16/bf16. Con lotes grandes y secuencias de 32k tokens, la memoria de activacion crece de forma notable por la atencion.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM, incluidas tarjetas consumer como RTX 3060, RTX 4060 o superiores; en entornos de servidor cabe en A100, H100, L40S y T4 sin problema, y puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con margen amplio, incluso en GPUs integradas si se usa cuantizacion o procesamiento por lotes pequenos.
- Opciones de despliegue: transformers con pipeline de token-classification y endpoints compatibles; el tag custom_code implica cargar el codigo remoto del repositorio o revisar su implementacion. Para servir como API se puede envolver en FastAPI o usar un servidor de inferencia compatible con modelos encoder. No se documenta soporte GGUF ni vLLM.
- Latencia y throughput estimados: no disponible. La model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PII-Detect Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Base | 150M (151 093 327) | 32 000 tokens | 96,08 | MIT | Hugging Face, transformers |
| openai/privacy-filter | No disponible | No disponible | 65,91 | No disponible | No disponible |
| cisco-ai/pii-scanner | No disponible | No disponible | 57,59 | No disponible | No disponible |
| perplexity-ai/PII-Tracer | No disponible | No disponible | 52,40 | No disponible | No disponible |
| NVIDIA GLiNER-PII | No disponible | No disponible | 43,60 | No disponible | No disponible |
| Robust-PII-Guard-Large | Aprox. 2,5 veces los parametros del Base | 32 000 tokens (no confirmado) | 97,55 aprox. (retiene el 98,6 % el Base) | MIT (no confirmado) | Hugging Face |

Los datos de los modelos comparados salvo Robust-PII-Guard-Base provienen de la model card del autor y no se han verificado de forma independiente. El unico modelo del que se dispone informacion completa de especificaciones es el propio Robust-PII-Guard-Base.

## Limitaciones y advertencias

- Idioma: el modelo solo cubre ingles; en la model card la etiqueta de idioma es "en". Para textos en castellano u otros idiomas no hay evidencia de rendimiento.
- Sesgos: los datos de entrenamiento son 50 % estadounidenses y 50 % internacionales, pero la informacion sobre la composicion demografica de los datos no esta disponible. El rendimiento en formatos nacionales poco representados puede variar.
- Alucinacion y etiquetado erroneo: al ser un clasificador de tokens, el riesgo no es la generacion de texto inventado, sino la asignacion incorrecta de etiquetas; el autor reporta un FPR del 0,51 % en entidades senuelo y del 0,60 % en documentos sin PII, pero esos datos no estan verificados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion. Conviene revisar la licencia del backbone dmis-lab/UltraBERT-150M, no disponible en la informacion proporcionada.
- Codigo personalizado: el tag custom_code requiere ejecutar codigo remoto del repositorio al cargarlo; conviene auditar los ficheros de modelado antes de usarlo en produccion.
- Metodologica: todos los benchmarks son autodeclarados por el autor y estan marcados como no verificados; las comparativas con los modelos competidores proceden tambien de la model card y no de evaluaciones independientes.
- Aspecto de seguridad: un modelo de clasificacion de tokens puede fallar con PII ofuscada, fragmentada entre turnos o en formatos no vistos durante el entrenamiento; se recomienda combinarlo con reglas deterministas o validacion adicional en tareas criticas de cumplimiento.
- Cobertura: la lista de 39 categorias de la model card aparece truncada en el material disponible (se corta en PATIENT_ID); conviene consultar la version original para ver las etiquetas restantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Base
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Backbone UltraBERT-150M: https://huggingface.co/dmis-lab/UltraBERT-150M
- Robust-PII-Guard-Large (variante de mayor tamano citada en la model card): no disponible en la informacion proporcionada
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada
