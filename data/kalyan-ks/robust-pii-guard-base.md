# kalyan-ks/Robust-PII-Guard-Base

## Resumen

Robust-PII-Guard-Base es un modelo de token-classification especializado en la deteccion y redaccion de informacion personal identificable (PII) en texto en ingles. Lo desarrolla el usuario de Hugging Face kalyan-ks y esta construido sobre el backbone UltraBERT-150M de dmis-lab, con 151 millones de parametros y una ventana de contexto de 32k tokens. Su proposito es actuar como guardrail de privacidad en pipelines de LLM y RAG, redactando datos sensibles sin sobremascarar texto benigno que se parece a PII.

El modelo se ha afinado sobre el dataset kalyan-ks/Robust-PII-Dataset, un corpus en ingles de 48.000 instancias de entrenamiento repartidas al 50% entre formatos estadounidenses e internacionales, con 65 dominios especializados y 33 tipos de documento. Cubre 39 categorias unificadas de PII (79 etiquetas BIO) que abarcan identificadores personales, de contacto, financieros, gubernamentales, clinicos y de credenciales.

Su relevancia actual radica en el equilibrio entre deteccion y falsos positivos: declara un PII-Detect Score de 96,08 y tasas de falsos positivos del 0,51% en entidades senuelo y del 0,60% en documentos limpios, con un coste computacional bajo que permite inferencia local sin llamadas a API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (UltraBERT, backbone dmis-lab/UltraBERT-150M) para token-classification |
| Parametros totales | 151.093.327 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER / deteccion de PII) |
| Etiquetas | 39 categorias de PII unificadas (79 etiquetas BIO) |
| Requiere codigo custom | Si (custom_code) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo emplea el backbone UltraBERT-150M de dmis-lab, un transformer encoder de 150 millones de parametros con ventana de contexto de 32k tokens, adaptado como cabeza de token-classification para etiquetado BIO de entidades PII. La tarea se formula como deteccion de spans de PII con 79 etiquetas BIO que cubren 39 categorias (direccion, edad, importe, cuenta bancaria, fecha de nacimiento, email, coordenadas geograficas, direccion IP, MAC, identificador nacional, informacion medica, ocupacion, entre otras).

El entrenamiento se realizo mediante fine-tuning sobre kalyan-ks/Robust-PII-Dataset, con 48.000 instancias en ingles (50% formato US y 50% internacional), 65 dominios y 33 tipos de documento. La innovacion destacable es el entrenamiento "decoy-aware": junto a spans de PII reales se incluyen senuelos contextuales (numeros 1-800 de atencion telefonica, direcciones de oficina, correos noreply@, precios) y estructurales (numeros de tarjeta o ID invalidos, codigos medicos, IDs de pedido, versiones de software) para reducir el sobremascarado. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de entidades PII en texto en ingles con 39 categorias unificadas y 79 etiquetas BIO.
- Redaccion y enmascarado de datos personales, financieros, medicos y secretos.
- Resistencia al sobremascarado de falsos positivos (senuelos contextuales y estructurales).
- Robustez multimformato: texto plano, chats multi-turno, notas clinicas, formularios, tablas y logs tecnicos (JSON, SQL, logs de servidor).
- Cobertura de formatos estadounidenses e internacionales (SSN de EE. UU., NINO del Reino Unido, SIN de Canada, IBAN, etc.).
- Inferencia local rapida gracias al backbone de 150M parametros y contexto de 32k tokens.
- No se mencionan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM y RAG: el modelo detecta y enmascara PII en prompts de usuario, fragmentos RAG y salidas del modelo antes de que lleguen a APIs externas o logs; su contexto de 32k tokens permite procesar documentos extensos de una pasada.
- Redaccion de documentos clinicos: elimina informacion medica, identificadores de plan de salud y datos de nacimiento de notas clinicas, manteniendo intactos codigos y referencias internas.
- Anonimizacion de chats de soporte: procesa conversaciones multi-turno, redactando emails, telefonos y numeros de tarjeta sin alterar IDs de ticket ni codigos de sistema.
- Limpieza de logs tecnicos: identifica direcciones IP, MAC, correos y credenciales en JSON, SQL y logs de servidor, manteniendo versiones y codigos de error.
- Cumplimiento GDPR y HIPAA en analitica: purga PII de datasets de entrenamiento y pipelines analiticos en local, sin coste de API y con tasas de falsos positivos declaradas de 0,60% en documentos limpios.
- Redaccion de formularios y tablas empresariales: extrae y enmascara identificadores de cliente, cuentas bancarias y direcciones en formularios estructurados, preservando importes y referencias comerciales seguras.
- Filtrado previo en pipelines de datos para entrenamiento de modelos: reduce el riesgo de filtrar datos personales en corpus antes de usar esos datos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), evaluados sobre el conjunto de test del dataset Robust PII Detect Bench (5.000 instancias):

| Metrica | Valor |
|---|---|
| PII-Detect Score (Overall) | 96,08 |
| Char-F2 | 97,88 |
| Strict F1 | 90,89 |
| Macro F1 | 89,13 |
| Decoy FPR (Entity) | 0,51% |
| Clean Doc FPR | 0,60% |

Comparativa declarada por el autor frente a otros detectores de PII de pesos abiertos en la misma prueba (PII-Detect Score):

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Base | 96,08 |
| Robust-PII-Guard-Large | 97,44 (implícito, retiene 98,6% con 2,5x mas parametros) |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| Horizon-Labs/pii-redactor-small | 53,61 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| NVIDIA GLiNER-PII | 43,60 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 y alrededor de 0,3-0,4 GB en fp16/bf16 segun el tamano del repositorio (0,6 GB) y los 151M parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, L4, T4, RTX 4090, RTX 3090 y GPUs integradas de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier NVIDIA consumer moderna (RTX 2060 en adelante) y en memoria CPU para lotes pequenos.
- Opciones de despliegue: transformers (requiere custom_code), pipelines de Hugging Face, exportacion a ONNX o quantizacion a int8 para reducir latencia; vLLM, llama.cpp y Ollama no estan confirmados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la ventana de 32k tokens permite procesar documentos largos aunque el coste de atencion crece con la longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PII-Detect Score (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Base | 151M | 32k | 96,08 | MIT | Hugging Face |
| Robust-PII-Guard-Large | No disponible (2,5x mayor) | No disponible | ~97,44 | No disponible | Hugging Face (mismo autor) |
| openai/privacy-filter | No disponible | No disponible | 65,91 | No disponible | No disponible |
| cisco-ai/pii-scanner | No disponible | No disponible | 57,59 | No disponible | No disponible |
| NVIDIA GLiNER-PII | No disponible | No disponible | 43,60 | No disponible | No disponible |

Los datos de comparacion proceden de la model card del autor; los modelos de terceros no tienen verificacion independiente en la informacion disponible.

## Limitaciones y advertencias

- Entrenado unicamente en ingles (en); el rendimiento en otros idiomas no esta documentado y no debe asumirse.
- Las metricas declaradas en el model-index no estan verificadas (verified: false) y proceden del propio autor; conviene validar en el dominio concreto de despliegue.
- Aunque las tasas de falsos positivos son bajas (0,51% en senuelos, 0,60% en documentos limpios), existe riesgo de falso negativo en formatos de identificadores no representados en el dataset de entrenamiento.
- Requiere custom_code en transformers: no es un modelo de carga estandar sin confiar en el codigo remoto del repositorio.
- No es un modelo generativo ni un filtro de contenido semantico: no evalua sesgo, toxicidad ni alucinacion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias de cumplimiento normativo (GDPR, HIPAA); la responsabilidad legal de la redaccion recae en quien despliega el modelo.
- El tamano del dataset de test (5.000 instancias) y su procedencia del mismo autor que el modelo introducen riesgo de sobreajuste al benchmark; los resultados podrian no generalizar a dominios nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Base
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base UltraBERT-150M: https://huggingface.co/dmis-lab/UltraBERT-150M
