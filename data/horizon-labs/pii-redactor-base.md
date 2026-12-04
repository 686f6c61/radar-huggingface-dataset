# Horizon-Labs/pii-redactor-base

## Resumen

PII Redactor Base es un modelo de clasificación de tokens (token classification) especializado en la detección y el enmascarado de información personal identificable (PII) y secretos técnicos en texto. Lo desarrolla Horizon-Labs y se distribuye con licencia Apache-2.0. Su función es actuar como capa de saneamiento previa a registros, prompts de LLM, conjuntos de datos de entrenamiento o llamadas a APIs de terceros, de modo que los datos sensibles no salgan del perímetro controlado.

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT multilingüe, y cuenta con 307.575.611 parámetros totales (unos 308M), lo que lo sitúa en el rango de modelos ligeros ejecutables en CPU. Etiqueta 29 tipos de entidad que cubren nombres, datos de contacto, direcciones, identificadores gubernamentales, datos financieros, credenciales y claves de API, identificadores de red y de dispositivo, entre otros. Declara soporte para más de 30 idiomas con alfabetos latinos y no latinos.

Su relevancia actual radica en tres factores: la licencia permisiva y el acceso sin restricciones (ungated), el entrenamiento exclusivo con datos de licencia permisiva, y la disponibilidad de pesos en safetensors y ONNX, lo que permite desplegarlo tanto en servidores como en el navegador mediante transformers.js. La model card incluye una evaluación comparativa en cuatro benchmarks externos frente a modelos de PII de uso común, con resultados que no siempre son los mejores, algo que el propio autor declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.575.611 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | multilingual, en, de, fr, es, it, nl, pt, pl, cs, sk, sl, hr, sr, bg, ro, hu, el, da, sv, fi, et, lv, lt, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, ms, tl, th (30+ idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base y adaptado mediante fine-tuning supervisado a una tarea de token classification con 29 etiquetas de entidad. No emplea arquitecturas MoE, SSM ni híbridas: es un encoder denso orientado a la extracción de spans, con una cabeza de clasificación por token. El repositorio ocupa 3,1 GB e incluye pesos en safetensors y una exportación ONNX para inferencia en navegador y en el borde.

El entrenamiento se realizó sobre tres conjuntos de datos declarados: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII y gretelai/gretel-pii-masking-en-v1. La model card indica que solo se usaron datos con licencia permisiva. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de una tarea de etiquetado, lo esperable es entrenamiento supervisado, pero este dato no se confirma. El autor publica el código de datos, entrenamiento y evaluación en el repositorio github.com/horizon-ai-labs/agent-io-guards.

## Capacidades

- Detección de PII en 29 tipos de entidad: ACCOUNT_ID, AGE, BANK_ACCOUNT, COORDINATE, CREDIT_CARD, CREDIT_CARD_CVV, DATE, DATE_OF_BIRTH, DEVICE_ID, DRIVER_LICENSE, EMAIL, IP_ADDRESS, LICENSE_NUMBER, LOCATION, MAC_ADDRESS, MEDICAL_ID, NATIONAL_ID, ORGANIZATION, PASSPORT, PASSWORD, PERSON, PHONE, POSTCODE, SECRET, STREET_ADDRESS, TAX_ID, URL, USERNAME y VEHICLE_ID.
- Detección de secretos técnicos bajo la etiqueta SECRET: claves de API, tokens, claves privadas, cadenas de conexión y cookies de sesión.
- Enmascarado de texto mediante el script redact.py incluido en el repositorio, que fusiona subpalabras, recorta espacios y procesa documentos largos con ventanas solapadas.
- Integración con Presidio mediante un recognizer registrable en AnalyzerEngine.
- Integración con LLM Guard como scanner Anonymize, con un mapeo de etiquetas a entidades de Presidio y LLM Guard en llm_guard_conf.py.
- Capacidad multilingüe en más de 30 idiomas, con alfabetos latinos y no latinos (incluye árabe, hindi, chino, japonés, coreano, vietnamita, tailandés).
- Ejecución en navegador y en el borde mediante ONNX y transformers.js.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Saneamiento de logs de aplicación: el modelo se ejecuta sobre cada línea o bloque de log antes de escribirlo en el sistema de observabilidad, sustituyendo correos, teléfonos, IPs, credenciales y cadenas de conexión por etiquetas. Su tamaño de 308M permite procesar en CPU con latencia baja.
- Filtrado previo de prompts hacia LLM de terceros: se aplica como paso anterior a la llamada a una API externa para enmascarar PII y secretos del contexto del usuario, reduciendo la exposición de datos en proveedores no controlados.
- Anonimización de datasets de entrenamiento: se recorre el corpus token a token y se sustituyen las entidades detectadas antes de publicar o compartir el dataset, con la ventaja de que el modelo se entrenó solo con datos de licencia permisiva.
- Cumplimiento de privacidad en pipelines de datos: integrado como scanner de LLM Guard o recognizer de Presidio, permite añadir una capa de detección multilingüe a flujos existentes de cumplimiento de RGPD sin cambiar la arquitectura del pipeline.
- Redacción de documentos legales y judiciales: la evaluación en el benchmark TAB (sentencias del TEDH) muestra recall de 0,74 y precisión de 0,88 sobre identificadores directos, lo que lo hace utilizable para preprocesar expedientes antes de su publicación o compartición.
- Detección de fugas de secretos en repositorios y configuraciones: la etiqueta SECRET cubre claves de API, tokens y cadenas de conexión, por lo que puede integrarse en hooks de pre-commit o en escaneos de CI para bloquear commits con credenciales.
- Enmascarado en el navegador: gracias a la exportación ONNX y a transformers.js, puede ejecutarse del lado del cliente para redactar formularios o texto antes de enviarlo al servidor, sin que el dato sensible abandone el dispositivo.

## Benchmarks y rendimiento

La model card reporta recall y precisión de redacción (proporción de caracteres obligatorios enmascarados y proporción de caracteres enmascarados que son PII) en benchmarks externos sobre los que ninguno de los modelos comparados fue entrenado. Todos los modelos se ejecutaron con el mismo pipeline de token-classification de transformers, con un máximo de 600 documentos por benchmark. La comparación ignora los tipos de entidad porque cada modelo usa su propio conjunto de etiquetas.

| Benchmark | Este modelo | small (141M) | OpenAI Privacy Filter (1.5B) | gravitee bert-small | OpenMed PII Small 44M |
|---|---|---|---|---|---|
| RedactionBench (formularios, cartas, programas; spans obligatorios) | 0,19 / 0,74 | 0,23 / 0,74 | 0,10 / 0,85 | 0,07 / 0,76 | 0,12 / 0,76 |
| TonicAI Privacy-Bench (hilos de correo corporativo) | 0,81 / 0,94 | 0,76 / 0,95 | 0,78 / 0,96 | 0,88 / 0,76 | 0,86 / 0,82 |
| TAB: sentencias del TEDH (identificadores DIRECT) | 0,74 / 0,88 | 0,60 / 0,84 | 0,38 / 0,97 | no disponible | no disponible |

El autor declara explícitamente que el modelo no es el mejor en todos los benchmarks. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas, ya que el modelo no las cubre.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 308M parámetros, los pesos en fp32 ocupan aproximadamente 1,2 GB y en fp16 unos 0,6 GB; la memoria adicional depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 ofrece un margen amplio y permite lotes grandes, aunque el modelo no las necesita.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Ejecución en CPU: viable y prevista por el autor, que describe el modelo como CPU-friendly.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, transformers.js en navegador, integración con Presidio y con LLM Guard. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación de tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PII Redactor Base (este modelo) | 308M | no disponible | Apache-2.0 | Token classification multilingüe, 29 entidades | Hugging Face, ONNX, transformers.js |
| PII Redactor small | 141M | no disponible | no disponible | Token classification, variante reducida del mismo autor | Hugging Face |
| OpenAI Privacy Filter | 1,5B | no disponible | no disponible | Detección de PII | Uso a través de la API o del modelo publicado |
| gravitee bert-small | no disponible | no disponible | no disponible | Detección de PII basada en BERT small | Hugging Face |
| OpenMed PII Small | 44M | no disponible | no disponible | Detección de PII en ámbito médico | Hugging Face |

En los benchmarks externos, este modelo obtiene el mejor recall en TonicAI Privacy-Bench (0,81) y en TAB (0,74), mientras que en RedactionBench queda por detrás de la variante small (0,19 frente a 0,23) y del filtro de OpenAI en precisión (0,74 frente a 0,85). La comparación de parámetros, contexto y licencia de los modelos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no es el mejor en todos los benchmarks; en RedactionBench el recall es bajo (0,19), por lo que no debe asumirse una cobertura completa de PII en documentos de estilo formulario.
- Los atributos sensibles como género, religión o condiciones de salud no se etiquetan en esta versión.
- La etiqueta ORGANIZATION se limita a empleadores o empresas vinculadas a una persona; no cubre organizaciones en sentido genérico.
- Riesgo de falsos negativos en formatos de PII no representados en los datos de entrenamiento, con la consiguiente fuga de datos si se usa como única capa de protección.
- Riesgo de falsos positivos que enmascaren texto legítimo y degraden la calidad de logs o prompts.
- No se especifica la longitud máxima de contexto soportada, lo que obliga a validar el comportamiento con documentos largos antes de desplegarlo en producción.
- El rendimiento varía de forma notable entre idiomas y dominios; la evaluación publicada se centra en inglés y en unos pocos benchmarks, por lo que el rendimiento en los 30 idiomas declarados no está cuantificado.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el cumplimiento normativo (RGPD u otras regulaciones) es responsabilidad del integrador; el modelo es una herramienta de apoyo, no una garantía legal.
- No debe usarse para decisiones automatizadas sobre personas ni como sustituto de una revisión humana en contextos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/pii-redactor-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/pii-redactor
- Colección Agent I/O Guards: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Prompt Injection Guard: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Código fuente (datos, entrenamiento, evaluación): https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
