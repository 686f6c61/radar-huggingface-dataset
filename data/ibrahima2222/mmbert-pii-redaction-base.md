# ibrahima2222/mmbert-pii-redaction-base

## Resumen

mmbert-pii-redaction-base es un modelo de clasificacion de tokens (token classification) para deteccion y redaccion de informacion personal identificable (PII), informacion sanitaria protegida (PHI) y secretos de desarrollo (DevSecOps). Lo desarrolla el usuario de Hugging Face ibrahima2222 y se construye sobre el backbone multilingue jhu-clsp/mmBERT-base (arquitectura ModernBERT, 307.564.845 parametros). Su proposito es sustituir a detectores de PII heredados limitados a 256 tokens y con licencias no comerciales, ofreciendo una alternativa Apache-2.0 con contexto nativo de 8.192 tokens.

El modelo cubre 22 clases canonicas de entidades (45 etiquetas BIO), incluyendo identificadores de HIPAA Safe Harbor, datos personales del GDPR, credenciales financieras, PHI clinica (MEDICAL_ID, DATE_OF_BIRTH, AGE) y secretos de desarrollador (API_KEY, PASSWORD, IP_ADDRESS). Se distribuye en formato PyTorch transformers y con exportaciones ONNX en FP32 e INT8, ademas de ser compatible con transformers.js.

Es relevante porque se entrena exclusivamente con datasets de licencia permisiva (CC-BY-4.0 y Apache-2.0), lo que permite uso comercial sin restricciones NC/ND, y porque su ventana de 8.192 tokens con RoPE es 32 veces mayor que las bases mDeBERTa de 256 tokens, lo que facilita el procesamiento de documentos largos de multiples parrafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (backbone mmBERT-base) |
| Parametros totales | 307.564.845 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX cuantizado) |
| Idiomas soportados | multilingue: en, ja, de, fr, es, it, nl, sv, bg, cs, da, el, et, fi, hr, hu, lt, lv, pl, pt, ro, sk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT del backbone jhu-clsp/mmBERT-base, un transformer codificador multilingue con atencion por ventana deslizante y posiciones rotatorias (RoPE), lo que le permite soportar contextos de 8.192 tokens. La tarea es token classification con esquema BIO de 45 etiquetas sobre 22 clases canonicas de entidades. Se entreno con documentos largos de varios parrafos de hasta 1.024 tokens y se evaluo con ventanas deslizantes de hasta 2.048 tokens.

Los datos de entrenamiento provienen de cuatro datasets de licencia permisiva: nvidia/Nemotron-PII, nvidia/Nemotron-PII-Japan, gretelai/gretel-pii-masking-en-v1 y gretelai/synthetic_pii_finance_multilingual. La evaluacion se realizo estrictamente sobre datos retenidos, con 112.571 hashes de documentos unicos auditados para garantizar cero solapamiento entre entrenamiento y test. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no aplicable en un modelo de clasificacion de tokens). El codigo de entrenamiento y evaluacion es reproducible y esta publicado en el repositorio ibusnowden/cookbook.

## Capacidades

- Deteccion de PII y PHI en 22 clases canonicas: PERSON, LOCATION, ORGANIZATION, EMAIL, PHONE, URL, DATE_TIME, DATE_OF_BIRTH, AGE, STREET_ADDRESS, CREDIT_CARD, BANK_ACCOUNT, ACCOUNT_ID, MEDICAL_ID, entre otras.
- Deteccion de secretos de desarrollador: API_KEY, PASSWORD, IP_ADDRESS.
- Clasificacion de tokens con esquema BIO (45 etiquetas) mediante AutoModelForTokenClassification.
- Ventana de contexto nativa de 8.192 tokens para documentos largos de multiples parrafos.
- Capacidades multilingues explicitas en 8 idiomas (en, ja, de, fr, es, it, nl, sv) con transferencia zero-shot a 22 idiomas europeos de dominio clinico.
- Exportaciones ONNX FP32 e INT8 y compatibilidad con transformers.js para despliegue en navegador.
- Integracion con el pipeline estandar de transformers sin dependencias personalizadas.

## Casos de uso

- Redaccion de PII en atencion al cliente: el modelo detecta nombres, direcciones, telefonos, correos e identificadores en conversaciones multi-turno y transcripciones, gracias a su ventana de 8.192 tokens que permite procesar hilos completos sin trocear el contexto.
- Cumplimiento GDPR en el backoffice: uso en pipelines de ingesta de documentos para anonimizar datos personales antes de almacenarlos o enviarlos a procesos analiticos, con 22 clases de entidades ajustadas al reglamento.
- Desidentificacion de documentacion clinica: procesamiento de cartas clinicas e informes medicos en 22 idiomas europeos con deteccion de MEDICAL_ID, DATE_OF_BIRTH y AGE, evaluado de forma zero-shot en un benchmark clinico multilingue (Free City: F1 caracter de 0.8233).
- Proteccion de registros sanitarios HIPAA: deteccion de los identificadores del Safe Harbor en textos de historia clinica para su redaccion antes de compartir entre sistemas o con terceros.
- Seguridad en pipelines de desarrollo: analisis de logs, mensajes de error y configuraciones para detectar API keys, contrasenas e IPs antes de almacenar o exponer esos datos en sistemas de observabilidad.
- Despliegue en el navegador con transformers.js: la exportacion ONNX cuantizada (641,2 MB, 133,3 ms por 128 tokens en CPU de 4 nucleos) permite ejecutar la redaccion de PII en el cliente sin enviar datos sensibles al servidor.
- Enriquecimiento de datos financieros: deteccion de tarjetas de credito, cuentas bancarias e IBAN en documentos financieros multilingues, con F1 caracter de 0.8912 en el split multilingue de Gretel Finance.

## Benchmarks y rendimiento

| Benchmark retenido | mmbert-pii-small (141M) | mmbert-pii-base (307M) | iiiorg/piiranha-v1 (280M, NC) |
|---|---|---|---|
| Nemotron-PII EN test (1.500) | 0,9864 (R=0,9833) / 0,9701 | 0,9858 (R=0,9838) / 0,9637 | 0,5298 (R=0,3626) |
| Gretel PII EN test (1.500) | 0,9955 (R=0,9982) / 0,9726 | 0,9954 (R=0,9983) / 0,9588 | 0,7010 (R=0,5466) |
| Gretel Finance Multi test (1.500) | 0,8953 (R=0,8678) / 0,8318 | 0,8912 (R=0,8666) / 0,8086 | 0,4814 (R=0,3359) |
| Nemotron-PII Japan test (1.500) | 0,9984 (R=0,9975) / 0,9977 | 0,9983 (R=0,9975) / 0,9975 | 0,5491 (R=0,3790) |
| Clinical De-ID 22 idiomas zero-shot (1.980) | 0,7528 (R=0,6626) | 0,8233 (R=0,7429) | 0,5849 (R=0,4201) |
| Media macro (5 benchmarks) | 0,9257 | 0,9388 | 0,5692 |

Desglose por idioma en gretelai/synthetic_pii_finance_multilingual test:

| Idioma | Docs | Char F1 | Recall | piiranha-v1 Char F1 |
|---|---:|---:|---:|---:|
| de | 130 | 0,8842 | 0,8482 | 0,5036 |
| en | 812 | 0,9081 | 0,8922 | 0,4768 |
| es | 95 | 0,8785 | 0,8307 | 0,4462 |
| fr | 106 | 0,8955 | 0,8907 | 0,5345 |
| it | 103 | 0,8696 | 0,8559 | 0,5034 |
| nl | 123 | 0,8238 | 0,7556 | 0,4442 |
| sv | 131 | 0,8735 | 0,8468 | 0,4977 |

Rendimiento por entidad en nvidia/Nemotron-PII held-out test (relaxed F1): PERSON 0,9851; LOCATION 0,9636; EMAIL 0,9945; ORGANIZATION 0,9669; URL 0,9973; BANK_ACCOUNT 0,9733; MEDICAL_ID 0,9312; PHONE 0,9915; ACCOUNT_ID 0,9725; DATE_OF_BIRTH 0,9728; STREET_ADDRESS 0,9882; CREDIT_CARD 0,9915; DATE_TIME 0,9130.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 1,3 GB solo de pesos; en ONNX INT8, los pesos ocupan 641,2 MB, por lo que cabe holgadamente en GPUs de consumo con entorno a 1-2 GB de memoria adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; para el modelo base en FP32 encajan RTX 4090, A100, H100 y GPUs de consumo como RTX 3060 en adelante.
- Cabe en consumer GPU: si, en GPU de consumo de gama media y en CPU para uso por lotes reducidos o en el navegador via transformers.js.
- Opciones de despliegue: pipeline de transformers (AutoModelForTokenClassification), ONNX Runtime, transformers.js y despliegue en endpoint de Hugging Face (endpoints_compatible).
- Latencia y throughput: segun la model card, ONNX FP32 tarda 124,98 ms por 128 tokens en CPU de 4 nucleos; ONNX INT8 tarda 133,3 ms por 128 tokens en el mismo entorno, con un 99,66 % de acuerdo de tokens respecto al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave |
|---|---:|---:|---|---|
| mmbert-pii-redaction-base | 307M | 8.192 | Apache-2.0 | Media macro 0,9388 en 5 benchmarks |
| mmbert-pii-redaction-small | 141M | no disponible | no disponible | Media macro 0,9257 |
| iiiorg/piiranha-v1-detect-personal-information | 280M | 256 | NC (no comercial) | Media macro 0,5692 |

mmbert-pii-redaction-base es la alternativa de mayor rendimiento de esta terna, con contexto 32 veces mayor y licencia comercial frente a piiranha-v1. La variante small ofrece una huella de 141M parametros con una ligera caida de rendimiento y puede valorarse cuando las restricciones de memoria son severas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, aunque el entrenamiento con datasets sinteticos y generados puede reflejar sesgos de distribucion geografica y de idioma propios de las fuentes.
- Riesgo de alucinacion: al ser un modelo de etiquetado de secuencias, no "alucina" texto, pero puede generar falsos positivos al etiquetar como PII cadenas que no lo sean; en contrapartida, las metricas de recall en el conjunto Nemotron-PII EN rondan 0,98, pero en dominios clinicos zero-shot la recall baja a 0,74 aproximadamente.
- Limitacion de contexto: aunque el contexto nativo es de 8.192 tokens, el entrenamiento se hizo con documentos de hasta 1.024 tokens y la evaluacion con ventanas de hasta 2.048, por lo que el comportamiento en el extremo superior del contexto puede no estar plenamente validado.
- Cobertura de idiomas: los 22 idiomas europeos de ambito clinico se evaluan solo en transferencia zero-shot, con menor rendimiento (F1 0,8233 en ninguno-idioma); para otros dominios o idiomas fuera de los explicitamente entrenados, el rendimiento no esta garantizado.
- Licencia: Apache-2.0 permisiva, sin restricciones NC ni ND. No se indican restricciones adicionales de uso comercial.
- Advertencia de produccion: la model card no documenta de forma exhaustiva metricas ni licencias de todos los componentes auxiliares; se recomienda verificar el repositorio de entrenamiento (ibusnowden/cookbook) antes de un despliegue regulado. Ademas, el modelo base tiene un tamano de repo de 2,5 GB y solo 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de entrenamiento: https://github.com/ibusnowden/cookbook
- Variante small: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel Finance Multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Benchmark de desidentificacion clinica multilingue: https://huggingface.co/datasets/LukasKunhardt/multilingual-clinical-deid-benchmark
- Comparativa citada: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
