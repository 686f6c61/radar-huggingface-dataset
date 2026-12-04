# Horizon-Labs/pii-redactor-small

## Resumen

pii-redactor-small es un modelo de clasificación de tokens (token classification) especializado en detección y redacción de información personal identificable (PII) y secretos, desarrollado por Horizon-Labs. Se basa en mmBERT-small de JHU CLSP, un encoder de arquitectura ModernBERT de 141 millones de parámetros, y se distribuye con licencia Apache 2.0. Su función es actuar como barrera de privacidad antes de que el texto llegue a logs, prompts de LLM, datos de entrenamiento o APIs de terceros.

El modelo etiqueta 29 tipos de entidad que cubren nombres, datos de contacto, direcciones, identificadores gubernamentales, datos financieros, credenciales y claves de API, identificadores de red y dispositivo, entre otros. Soporta más de 30 idiomas, incluidos alfabetos latinos y no latinos, lo que lo convierte en una opción poco habitual dentro de su categoría, dominada por modelos casi exclusivamente en inglés.

Su relevancia actual radica en tres factores: es pequeño (141M) y apto para CPU, exportable a ONNX y transformers.js para ejecución en navegador y en el borde; su licencia es permisiva y sin restricciones de acceso; y se ha entrenado solo con datos de licencia permisiva. Está integrado con Presidio y LLM Guard mediante scripts incluidos en el repositorio, lo que facilita su adopción en pipelines de seguridad existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) sobre mmBERT-small |
| Parámetros totales | 140.664.251 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | más de 30: en, de, fr, es, it, nl, pt, pl, cs, sk, sl, hr, sr, bg, ro, hu, el, da, sv, fi, et, lv, lt, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, ms, tl, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, concretamente un ajuste fino de jhu-clsp/mmBERT-small, una variante multilingüe de la familia mmBERT. Se emplea como cabecera de clasificación de tokens con 29 etiquetas de entidad (esquema BIO implícito, típico de token classification). Al ser un encoder bidireccional y no un modelo generativo, no dispone de decodificación autoregresiva ni de modo de razonamiento; su salida es una secuencia de etiquetas por token que después se agrupa en spans.

El entrenamiento se realizó exclusivamente sobre datos de licencia permisiva, según declara el autor, usando tres conjuntos: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII y gretelai/gretel-pii-masking-en-v1. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo fases de ajuste con RLHF o DPO (poco habituales en modelos de token classification). El repositorio incluye el código de datos, entrenamiento y evaluación en github.com/horizon-ai-labs/agent-io-guards.

Como innovación destacable, el modelo se distribuye con utilidades de producción: `redact.py` fusiona subpalabras, recorta espacios y gestiona documentos largos con ventanas solapadas; `llm_guard_conf.py` mapea las etiquetas a entidades de Presidio y LLM Guard; y existe una exportación ONNX y compatibilidad con transformers.js para inferencia en navegador.

## Capacidades

- Detección de 29 tipos de entidad PII y secretos: PERSON, EMAIL, PHONE, STREET_ADDRESS, POSTCODE, LOCATION, ORGANIZATION, DATE, DATE_OF_BIRTH, AGE, NATIONAL_ID, PASSPORT, DRIVER_LICENSE, TAX_ID, MEDICAL_ID, LICENSE_NUMBER, CREDIT_CARD, CREDIT_CARD_CVV, BANK_ACCOUNT, ACCOUNT_ID, IBAN (cubierto vía BANK_ACCOUNT en los ejemplos), IP_ADDRESS, MAC_ADDRESS, DEVICE_ID, VEHICLE_ID, COORDINATE, URL, USERNAME, PASSWORD y SECRET.
- Detección de secretos en configuración: claves de API, tokens, claves privadas, cadenas de conexión y cookies de sesión bajo la etiqueta SECRET.
- Soporte multilingüe real en más de 30 idiomas, con alfabetos latino, cirílico, árabe, devanagari, han, hangul y tailandés, entre otros.
- Integración nativa con Presidio (reconocedor personalizado) y con el escáner Anonymize de LLM Guard, incluido mapeo de etiquetas y vault de reemplazo.
- Redacción con reemplazo por etiqueta (`[PERSON]`, `[EMAIL]`, etc.) y gestión de documentos largos mediante ventanas solapadas.
- Ejecución en CPU, en navegador (transformers.js) y en el borde mediante ONNX.
- No soporta tool calling ni function calling: es un modelo de extracción de entidades, no generativo.
- No soporta razonamiento multi-paso ni modo thinking; no es un modelo de agentes.
- No detecta atributos sensibles como género, religión o condiciones de salud en esta versión.

## Casos de uso

- Saneamiento de logs de aplicación: antes de escribir trazas en un sistema centralizado, el modelo etiqueta y enmascara correos, teléfonos, IPs, MACs, credenciales y cadenas de conexión, reduciendo la exposición de datos en herramientas de observabilidad.
- Protección de prompts hacia LLM de terceros: se intercala como paso previo al envío de texto a una API externa, sustituyendo PII por etiquetas y evitando que datos personales salgan del perímetro de la organización.
- Limpieza de datasets de entrenamiento: se aplica sobre corpus multilingües para eliminar nombres, direcciones, identificadores y secretos antes de publicar o reutilizar datos, con soporte para los más de 30 idiomas del modelo.
- Cumplimiento de RGPD en pipelines de datos: la redacción sistemática de identificadores directos (nombres, documentos, IBAN, matrículas) facilita la minimización de datos y el tratamiento de datos seudonimizados.
- Integración en gateways de seguridad con Presidio o LLM Guard: se registra como reconocedor o escáner Anonymize dentro de infraestructuras ya desplegadas, sustituyendo modelos por defecto con una alternativa permisiva y multilingüe.
- Redacción en el navegador: mediante transformers.js y ONNX, se puede ejecutar del lado del cliente en formularios, chats o herramientas internas, de modo que el texto sensible se enmascare antes de salir del dispositivo.
- Detección de secretos en repositorios y ficheros de configuración: la etiqueta SECRET permite localizar claves de API, tokens y cadenas de conexión en revisiones de código o en escaneos de configuración antes de un commit.
- Anonimización de transcripciones y correos corporativos: útil en hilos de correo empresarial, donde el modelo obtiene 0,76 de recall y 0,95 de precisión en TonicAI Privacy-Bench, para preparar comunicaciones antes de su archivado o análisis.

## Benchmarks y rendimiento

Los resultados se expresan como recall / precisión de redacción (proporción de caracteres que deben enmascararse y que se enmascaran, y proporción de caracteres enmascarados que son realmente PII). Ninguno de los modelos comparados se entrenó con estos benchmarks y la comparación ignora los tipos de entidad, midiendo solo el efecto de redacción. Todos los modelos se ejecutaron con el mismo pipeline de token classification de transformers, con un máximo de 600 documentos por benchmark.

| Benchmark | pii-redactor-small (141M) | base mmBERT-small (308M) | OpenAI Privacy Filter (1.5B) | gravitee bert-small | OpenMed PII Small 44M |
|---|---|---|---|---|---|
| RedactionBench (formularios, cartas, programas; spans obligatorios) | 0,23 / 0,74 | 0,19 / 0,74 | 0,10 / 0,85 | 0,07 / 0,76 | 0,12 / 0,76 |
| TonicAI Privacy-Bench (hilos de correo corporativo) | 0,76 / 0,95 | 0,81 / 0,94 | 0,78 / 0,96 | 0,88 / 0,76 | 0,86 / 0,82 |
| TAB: sentencias del TEDH (identificadores DIRECT) | 0,60 / 0,84 | 0,74 / 0,88 | 0,38 / no disponible | no disponible | no disponible |

El autor declara además dos conjuntos de evaluación propios retenidos, pero no se incluyen sus cifras en la información disponible. El modelo no es el mejor en todos los benchmarks: destaca en precisión sobre RedactionBench y en equilibrio recall/precisión en TonicAI, pero queda por debajo del base de 308M en recall en TAB y TonicAI.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,56 GB solo para pesos (141M × 4 bytes), más activaciones y overhead; en la práctica, menos de 2 GB en total.
- En fp16: alrededor de 0,28 GB de pesos; en int8, unos 0,14 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, una RTX 4090, L4, A10G o A100 ofrecen latencias muy bajas, aunque el cuello de botella será el preprocesado y la longitud del documento.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU y en navegador.
- Opciones de despliegue: pipeline de token classification de transformers, ONNX Runtime, transformers.js (navegador y edge), integración con Presidio AnalyzerEngine y con el escáner Anonymize de LLM Guard. No se documenta soporte específico de vLLM o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Horizon-Labs/pii-redactor-small | 141M | no disponible | más de 30 | Apache 2.0 | 0,76 / 0,95 en TonicAI; 0,60 / 0,84 en TAB |
| jhu-clsp/mmBERT-small (base) | 308M | no disponible | multilingüe | no disponible en la información | 0,81 / 0,94 en TonicAI; 0,74 / 0,88 en TAB |
| OpenAI Privacy Filter | 1,5B | no disponible | no disponible | no disponible en la información | 0,78 / 0,96 en TonicAI; 0,10 / 0,85 en RedactionBench |
| gravitee bert-small | no disponible | no disponible | no disponible | no disponible en la información | 0,88 / 0,76 en TonicAI |
| OpenMed PII Small | 44M | no disponible | no disponible | no disponible en la información | 0,86 / 0,82 en TonicAI |

El modelo base de 308M supera al pequeño en recall en dos de los tres benchmarks externos, a costa de duplicar parámetros. OpenAI Privacy Filter, con 1,5B, obtiene la mejor precisión en RedactionBench pero un recall muy bajo. gravitee bert-small y OpenMed PII Small logran mayor recall en TonicAI pero con precisiones notablemente inferiores. La ventaja de pii-redactor-small es la combinación de tamaño reducido, multilingüismo amplio y licencia Apache 2.0 sin restricciones.

## Limitaciones y advertencias

- Recall moderado en documentos formales y judiciales: 0,23 en RedactionBench y 0,60 en TAB (identificadores directos). No debe usarse como única barrera de privacidad en entornos de alto riesgo sin una capa de validación adicional.
- Sesgos conocidos: no se documentan en la información proporcionada; al entrenarse con datasets de PII mayoritariamente en inglés (gretelai es en inglés), el rendimiento puede ser desigual entre idiomas pese a la cobertura declarada.
- Riesgo de falsos negativos: los identificadores poco estructurados o con formatos locales pueden no detectarse; los falsos positivos enmascaran texto legítimo y degradan la utilidad del dato redactado.
- No detecta atributos sensibles como género, religión o condiciones de salud, lo que limita su uso para anonimización completa en dominios sanitarios o de recursos humanos.
- La etiqueta ORGANIZATION se refiere solo a empleadores o empresas vinculadas a una persona, no a organizaciones en general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo derivado.
- En producción, la ventana de contexto no está documentada; para documentos largos debe usarse el script de ventanas solapadas incluido en el repositorio, con el coste computacional asociado.
- No es un modelo generativo: no puede explicar sus decisiones ni justificar por qué una entidad fue etiquetada; la auditoría debe hacerse sobre los spans devueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/pii-redactor-small
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/pii-redactor
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Prompt Injection Guard: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Código fuente (datos, entrenamiento, evaluación): https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
