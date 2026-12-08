# Astera-Labs/astera-pii-redactor-eu-pro

## Resumen

Astera PII Redactor EU Pro es un modelo de clasificación de tokens (NER) especializado en la detección y el enmascaramiento de información personal identificable (PII) y secretos en textos multilingües. Lo desarrolla Astera Labs y está diseñado para entornos empresariales que deben cumplir con GDPR, HIPAA y PCI-DSS, así como para pipelines de agentes de IA y servidores MCP que manipulan datos sensibles. Su propuesta diferencial es un enfoque "recall-first" (prioriza no dejar PII sin detectar) combinado con un despliegue sin PyTorch: se distribuye como ONNX cuantizado a int8 y funciona íntegramente en CPU.

El modelo se apoya en una arquitectura ModernBERT de aproximadamente 85,4 millones de parámetros, con un vocabulario byte-fallback de 32.768 tokens que evita el colapso a `<unk>` de nombres propios europeos, diéresis, IBANs o claves de API. Cubre 29 entidades (desde PERSON o EMAIL hasta CREDIT_CARD_CVV, IBAN, TAX_ID o SECRET) en seis idiomas europeos más multilingüe, y añade una capa híbrida de validadores deterministas (Luhn, mod-97 de IBAN SEPA, VAT europeo) que actúa como red de seguridad sobre la salida neuronal.

Es relevante ahora porque la mayoría de soluciones de redacción de PII disponibles son pesadas, dependen de GPU o arrastran licencias no comerciales. Este modelo ofrece pesos Apache-2.0 entrenados exclusivamente con corpus permisivos (CC-BY-4.0, Apache-2.0, CC0-1.0, MIT), sin contaminación CC-BY-NC, y una latencia de aproximadamente 19 ms por secuencia de 64 tokens en CPU estándar, lo que lo hace apto para despliegues de cumplimiento en producción sin infraestructura especializada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a ONNX |
| Parámetros totales | 85,4 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QUInt8 (int8) para ONNX; pesos safetensors en el repo |
| Idiomas soportados | en, de, fr, es, it, nl, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8) y safetensors |
| Pipeline | token-classification |
| Entidades soportadas | 29 (ACCOUNT_ID, AGE, BANK_ACCOUNT, COORDINATE, CREDIT_CARD, CREDIT_CARD_CVV, DATE, DATE_OF_BIRTH, DEVICE_ID, DRIVER_LICENSE, EMAIL, IP_ADDRESS, LICENSE_NUMBER, LOCATION, MAC_ADDRESS, MEDICAL_ID, NATIONAL_ID, ORGANIZATION, PASSPORT, PASSWORD, PERSON, PHONE, POSTCODE, SECRET, STREET_ADDRESS, TAX_ID, URL, USERNAME, VEHICLE_ID) |
| Tamaño en disco (QUInt8 ONNX) | 82,0 MB |
| Tamaño del repo | 0,2 GB |
| Librería | onnxruntime (sin dependencia de PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer con atención de contexto largo y mejoras de eficiencia respecto a BERT clásico, adaptado aquí a la tarea de token-classification para etiquetado de spans de PII. La innovación principal no está en la arquitectura sino en el vocabulario: un vocabulario byte-fallback de 32.768 tokens que garantiza que ningún carácter o secuencia (diéresis, caracteres no latinos, cadenas de API keys) se colapse a `<unk>`, algo crítico para no perder señales de PII en textos reales europeos.

El entrenamiento se realizó exclusivamente sobre corpus de licencia comercialmente permisiva (CC-BY-4.0, Apache-2.0, CC0-1.0, MIT), sin contaminación CC-BY-NC, según declara el autor. Sobre la salida neuronal se superpone una capa híbrida de validadores deterministas: checksum de Luhn para tarjetas, mod-97 de SEPA para IBAN, validación de VAT europeo y validadores de secretos, además de pseudonimización reversible con tokens del estilo `<PERSON_1>` o `<BANK_ACCOUNT_1>`. El número exacto de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Detección y clasificación de 29 tipos de entidades PII y secretos en texto.
- Redacción y pseudonimización reversible mediante tokens numerados (`<PERSON_1>`, `<BANK_ACCOUNT_1>`).
- Validación determinista de tarjetas (Luhn), IBAN (mod-97) y VAT europeo como red de seguridad.
- Soporte multilingüe en inglés, alemán, francés, español, italiano y neerlandés, más modo multilingüe.
- Políticas de redacción configurables en tiempo de ejecución (`exclude_entities`, `custom_patterns`) sin reentrenar.
- Fine-tuning rápido (menos de 5 minutos según el autor) para esquemas de PII propios de país o empresa.
- Inferencia en CPU pura mediante onnxruntime, sin PyTorch.
- Vocabulario byte-fallback que preserva caracteres y cadenas no latinas sin colapsar a `<unk>`.
- Capacidad de detección de secretos: PASSWORD, SECRET, API keys, DEVICE_ID, MAC_ADDRESS.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su función es exclusivamente de etiquetado.

## Casos de uso

- Cumplimiento GDPR en atención al cliente: el modelo detecta y pseudonimiza nombres, emails, IBANs y direcciones en transcripciones de soporte antes de almacenarlas o enviarlas a terceros, con validación de IBAN por mod-97 para reducir falsos positivos.
- Sanitización previa a LLMs y agentes de IA: como paso previo a enviar prompts a un modelo generativo o a un servidor MCP, el redactor elimina PII y secretos del contexto, evitando fugas a proveedores externos.
- Cumplimiento HIPAA en el sector salud: detección de MEDICAL_ID, DATE_OF_BIRTH, PERSON y datos clínicos en registros antes de su compartición entre sistemas o para entrenamiento.
- Cumplimiento PCI-DSS en pagos: identificación de CREDIT_CARD, CREDIT_CARD_CVV y BANK_ACCOUNT con validación Luhn, apto para enmascarar datos de tarjeta en logs y bases de datos.
- Redacción de logs y trazas de aplicaciones: integración en pipelines de observabilidad para eliminar IP_ADDRESS, MAC_ADDRESS, USERNAME, PASSWORD y SECRET de los logs antes de su indexación, con una tasa de falsos positivos declarada del 0 % sobre código Python real.
- Localización normativa por país: uso de `custom_patterns` y `exclude_entities` para adaptar la política a identificadores nacionales (Steuer-ID alemán, NIR francés, IRD/NHI neozelandés) sin reentrenar.
- Fine-tuning para esquemas internos: entrenamiento rápido sobre un corpus JSONL propio para añadir clases de entidad específicas de la empresa (por ejemplo, INTERNAL_CASE_ID) y reexportación a ONNX QUInt8.
- Procesamiento por lotes en CPU a escala: al funcionar sin GPU y con ~19 ms por secuencia de 64 tokens, es viable para redactar grandes volúmenes de documentos en servidores estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| ai4privacy-300k (zero-shot, 29 entidades mapeadas) | Recall de PII | 78,87 % |
| ai4privacy-300k (zero-shot) | F2 de PII | 77,70 % |
| ai4privacy-300k (zero-shot) | F1 de span tipado | 65,03 % |
| MBPP Test (250 funciones Python reales) | Tasa de falsos positivos en código | 0,00 % (0/250) |

Comparativa de familia declarada por el autor:

| Modelo | Tamaño (QUInt8) | Parámetros | Latencia CPU (L64) | Recall PII multilingüe | F2 / F1 tipado zero-shot | FPR en código Python | Pruebas empresariales |
|---|---|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 82,0 MB | 85,4 M | ~19 ms | 97,3 % (95,2 % crítico) | 77,7 % / 65,0 % | 0,00 % (0/250) | 37/37 (0 FP señuelo) |
| astera-pii-redactor-eu-small | 34,4 MB | 35,6 M | 10,4 ms | 96,9 % (94,9 % crítico) | 76,8 % / 68,6 % | 0,00 % (0/250) | 35/37 (0 FP señuelo) |
| astera-pii-redactor-eu-nano | 10,5 MB | 10,8 M | 3,53 ms | 95,7 % (94,0 % crítico) | 65,8 % / 61,4 % | 0,00 % (0/250) | 35/37 (0 FP señuelo) |
| iiiorg/piiranha-v1 (NC-ND) | 1.120 MB | 280 M | ~180 ms | no disponible | 64,7 % / no disponible | 3,20 % (8/250) | 25/37 (1 FP señuelo) |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU con onnxruntime.
- Memoria RAM: el artefacto QUInt8 ocupa 82,0 MB en disco, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no aplica; opcionalmente puede ejecutarse en GPU vía onnxruntime, pero no es el objetivo de diseño.
- Cabe en cualquier CPU de consumo; no necesita GPU dedicada. También es viable en entornos con recursos limitados.
- Opciones de despliegue: onnxruntime (principal), paquete `astera_pii` del repositorio GitHub, y exportación a ONNX QUInt8 para integración en servicios propios.
- Latencia declarada por el autor: ~19 ms por secuencia de 64 tokens en CPU estándar (frente a ~180 ms del baseline piiranha-v1 de 1.120 MB).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Licencia | Latencia CPU (L64) | F2 zero-shot | FPR en código |
|---|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 85,4 M | 82,0 MB | Apache-2.0 | ~19 ms | 77,7 % | 0,00 % |
| astera-pii-redactor-eu-small | 35,6 M | 34,4 MB | Apache-2.0 | 10,4 ms | 76,8 % | 0,00 % |
| astera-pii-redactor-eu-nano | 10,8 M | 10,5 MB | Apache-2.0 | 3,53 ms | 65,8 % | 0,00 % |
| iiiorg/piiranha-v1 | 280 M | 1.120 MB | CC-BY-NC-ND | ~180 ms | 64,7 % | 3,20 % |

La ventaja principal frente a piiranha-v1 es la licencia Apache-2.0 (frente a NC-ND, que restringe el uso comercial), un tamaño mucho menor y una tasa de falsos positivos en código declarada de cero. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de etiquetado de tokens: no genera texto, no razona y no soporta tool calling ni agentes.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El recall zero-shot del 78,87 % en ai4privacy-300k implica que una parte no desdeñable de PII puede no detectarse en dominios no vistos; para producción conviene complementar con validadores y revisión.
- Los seis idiomas cubiertos son europeos; el rendimiento en otras lenguas o en textos con mezcla de idiomas no está documentado.
- La longitud de contexto no está especificada; textos largos requerirán segmentación.
- Aunque la licencia es Apache-2.0 y el autor declara ausencia de contaminación CC-BY-NC, la procedencia exacta del corpus de entrenamiento no se detalla más allá de las licencias citadas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; el propio autor ofrece validadores deterministas para mitigar los primeros.
- La capa de pseudonimización reversible implica que el mapa de restauración debe protegerse, ya que permite reconstruir la PII original.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-pro
- Repositorio GitHub: https://github.com/Astera-Labs/astera-pii-redactor-eu
- Notebook de localización y fine-tuning: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Script de fine-tuning: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/scripts/finetune_custom_pii.py
- Modelo small: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-small
- Modelo nano: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-nano
- Perfil del autor: https://huggingface.co/Astera-Labs
- Dataset de evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
