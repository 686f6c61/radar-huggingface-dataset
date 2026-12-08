# Astera-Labs/astera-pii-redactor-eu-nano

## Resumen

astera-pii-redactor-eu-nano es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) y secretos, desarrollado por Astera-Labs. Resuelve un problema concreto de cumplimiento normativo: enmascarar datos sensibles en textos multilingües conforme a GDPR, HIPAA y PCI-DSS sin depender de PyTorch ni de GPU, ejecutándose en CPU estándar mediante ONNX Runtime.

El modelo es la variante más pequeña de una familia de tres (nano, small y pro) y está construido sobre una arquitectura ModernBERT con 10,8 millones de parámetros y un vocabulario byte-fallback de 8.192 tokens, lo que evita el colapso a `<unk>` de nombres propios europeos, diéresis, IBANs o claves de API. Su peso en disco es de 10,5 MB en formato QUInt8 ONNX, con una latencia declarada de 3,53 ms para secuencias de 64 tokens.

Su relevancia actual radica en el despliegue en entornos de borde, navegador y pipelines de logs de alto volumen, donde el coste por inferencia y la ausencia de GPU son restricciones críticas. Combina detección neuronal con validadores deterministas (Luhn, SEPA IBAN mod-97, EU VAT) y ofrece pseudonimización reversible mediante tokens como `<PERSON_1>` o `<BANK_ACCOUNT_1>`, además de permitir ajuste fino en menos de cinco minutos sobre esquemas propios de país o empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a ONNX |
| Parametros totales | 10,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se reportan latencias con L64) |
| Tipos de cuantizacion | QUInt8 (ONNX), INT8 |
| Idiomas soportados | en, de, fr, es, it, nl, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |
| Tamano en disco | 10,5 MB (QUInt8 ONNX) |
| Tarea | token-classification (NER) |
| Entidades soportadas | 29 tipos de PII y secretos |
| Libreria | onnxruntime (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT, un encoder transformer optimizado para eficiencia en CPU, con 10,8 millones de parámetros y un vocabulario byte-fallback de 8.192 tokens. Este vocabulario está diseñado para no colapsar a `<unk>` términos europeos como diéresis, nombres propios, IBANs o claves de API, lo que es crítico en tareas de redacción multilingüe.

El entrenamiento se realizó exclusivamente sobre corpus comercialmente permisivos (CC-BY-4.0, Apache-2.0, CC0-1.0, MIT), sin contaminación de licencias CC-BY-NC, según declara el autor. El modelo combina detección neuronal con una capa de validadores deterministas (checksum Luhn para tarjetas, SEPA IBAN mod-97, EU VAT y validadores de secretos), lo que constituye una red de seguridad híbrida. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Detección y redacción de 29 entidades PII y secretos: `ACCOUNT_ID`, `AGE`, `BANK_ACCOUNT`, `COORDINATE`, `CREDIT_CARD`, `CREDIT_CARD_CVV`, `DATE`, `DATE_OF_BIRTH`, `DEVICE_ID`, `DRIVER_LICENSE`, `EMAIL`, `IP_ADDRESS`, `LICENSE_NUMBER`, `LOCATION`, `MAC_ADDRESS`, `MEDICAL_ID`, `NATIONAL_ID`, `ORGANIZATION`, `PASSPORT`, `PASSWORD`, `PERSON`, `PHONE`, `POSTCODE`, `SECRET`, `STREET_ADDRESS`, `TAX_ID`, `URL`, `USERNAME`, `VEHICLE_ID`.
- Pseudonimización reversible mediante tokens numerados (`<PERSON_1>`, `<BANK_ACCOUNT_1>`) con mapa de restauración.
- Validación determinista de checksums: Luhn para tarjetas, SEPA IBAN mod-97, EU VAT y validadores de secretos.
- Políticas de redacción en tiempo de ejecución: exclusión de entidades (`exclude_entities`) y patrones personalizados (`custom_patterns`).
- Capacidades multilingües en inglés, alemán, francés, español, italiano y neerlandés.
- Ajuste fino personalizado sobre esquemas propios de país o empresa en menos de cinco minutos, con re-exportación a QUInt8 ONNX.
- Ejecución sin PyTorch, únicamente con onnxruntime en CPU.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Redacción de PII en pipelines de logs de alto volumen: el modelo procesa secuencias de 64 tokens en 3,53 ms en CPU, lo que permite enmascarar datos sensibles en tiempo real antes de que los logs se almacenen o se envíen a sistemas externos.
- Cumplimiento GDPR en atención al cliente: se integra en el preprocesamiento de conversaciones multi-turno para anonimizar nombres, correos, teléfonos e IBANs antes de que el texto llegue a un LLM o a un sistema de ticketing.
- Cumplimiento HIPAA en el sector sanitario: detecta `MEDICAL_ID`, `DATE_OF_BIRTH`, `PERSON` y `STREET_ADDRESS` en historiales clínicos, permitiendo pseudonimizar registros antes de compartirlos con proveedores externos.
- Cumplimiento PCI-DSS en pasarelas de pago: identifica `CREDIT_CARD`, `CREDIT_CARD_CVV` y `BANK_ACCOUNT` con validación Luhn e IBAN mod-97, reduciendo falsos positivos en datos financieros.
- Despliegue en navegador y entornos de borde: al ser un modelo ONNX de 10,5 MB sin PyTorch, puede ejecutarse en el cliente para redactar formularios o textos antes de enviarlos al servidor, sin coste de GPU.
- Protección de secretos en repositorios de código: con una tasa de falsos positivos declarada del 0% en 250 funciones Python reales (MBPP), es adecuado para escanear código en busca de `PASSWORD`, `SECRET`, `API keys` y `URLs` sin bloquear falsamente código legítimo.
- Cumplimiento para agentes de IA y MCP: redacta PII en las entradas y salidas de herramientas de agentes antes de que se registren o se transmitan a terceros, alineándose con los requisitos de compliance de despliegues empresariales.
- Localización por país o empresa: mediante ajuste fino en menos de cinco minutos o políticas en tiempo de ejecución, se adapta a identificadores nacionales como el NIR francés, la Steuer-ID alemana o identificadores internos de casos.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados de forma independiente) son los siguientes:

| Benchmark | Metrica | Valor |
|---|---|---|
| Zero-Shot ai4privacy-300k (29 entidades mapeadas) | Recall de PII | 63,42 |
| Zero-Shot ai4privacy-300k (29 entidades mapeadas) | F2 de PII | 65,8 |
| Zero-Shot ai4privacy-300k (29 entidades mapeadas) | F1 de span tipado | 61,36 |
| MBPP Test (250 funciones Python reales) | Tasa de falsos positivos en codigo | 0,00 % |

Comparativa declarada por el autor dentro de la familia:

| Modelo | Tamano en disco (QUInt8 ONNX) | Parametros | Latencia CPU (L64) | Recall PII multilingue | F2 / F1 tipado zero-shot | FPR en codigo Python |
|---|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 82,0 MB | 85,4 M | ~19 ms | 97,3 % (95,2 % critico) | 77,7 % / 65,0 % | 0,00 % (0/250) |
| astera-pii-redactor-eu-small | 34,4 MB | 35,6 M | 10,4 ms | 96,9 % (94,9 % critico) | 76,8 % / 68,6 % | 0,00 % (0/250) |
| astera-pii-redactor-eu-nano | 10,5 MB | 10,8 M | 3,53 ms | 95,7 % (94,0 % critico) | 65,8 % / 61,4 % | 0,00 % (0/250) |
| iiiorg/piiranha-v1 (baseline, NC-ND) | 1.120 MB | 280 M | ~180 ms | no disponible | 64,7 % / no disponible | 3,20 % (8/250) |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU mediante onnxruntime, sin necesidad de GPU.
- GPU recomendadas: no aplica; el modelo no requiere GPU. En caso de usarse, cualquier GPU con soporte ONNX Runtime serviría, pero no es el escenario previsto.
- Cabe en cualquier CPU consumer moderna; el peso es de 10,5 MB en QUInt8 ONNX.
- Opciones de despliegue: onnxruntime (principal), integración mediante el paquete `astera_pii` (`pip install git+https://github.com/Astera-Labs/astera-pii-redactor-eu.git`), exportación a otros runtimes ONNX.
- Latencia declarada: 3,53 ms para secuencias de 64 tokens en CPU.
- Throughput: no disponible de forma explícita, pero la latencia por secuencia de 64 tokens permite estimar un procesamiento de alto volumen en pipelines de logs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall PII | F2 zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| astera-pii-redactor-eu-nano | 10,8 M | no disponible | 95,7 % (declarado) | 65,8 % | Apache-2.0 | Hugging Face |
| astera-pii-redactor-eu-small | 35,6 M | no disponible | 96,9 % (declarado) | 76,8 % | Apache-2.0 | Hugging Face |
| astera-pii-redactor-eu-pro | 85,4 M | no disponible | 97,3 % (declarado) | 77,7 % | Apache-2.0 | Hugging Face |
| iiiorg/piiranha-v1 | 280 M | no disponible | no disponible | 64,7 % | NC-ND | Hugging Face |

La comparativa se limita a los datos declarados por el autor. El modelo nano sacrifica recall y F2 frente a sus hermanos small y pro a cambio de un tamano 3-8 veces menor y una latencia 3-5 veces inferior. Frente al baseline piiranha-v1, ofrece un tamano 100 veces menor, licencia Apache-2.0 comercialmente permisiva y una tasa de falsos positivos en código del 0% frente al 3,20% del baseline.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El recall zero-shot en ai4privacy-300k es del 63,42 %, lo que implica que aproximadamente un tercio de las entidades PII no se detectan en ese conjunto; para producción con requisitos estrictos de compliance conviene evaluar con datos propios o considerar las variantes small o pro.
- El F1 de span tipado zero-shot es del 61,36 %, inferior al de las variantes mayores de la familia.
- No se especifican la longitud de contexto ni el número de tokens de entrenamiento, lo que limita la evaluación de su comportamiento en documentos largos.
- Aunque soporta seis idiomas europeos, no se declaran métricas por idioma, por lo que el rendimiento puede variar entre ellos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos negativos (PII no detectada) y de falsos positivos en dominios no representados en el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que los pesos se entrenaron solo con corpus permisivos; no se aporta auditoría independiente de dicha procedencia más allá del `AI_BOM.json` incluido.
- El modelo está pensado para redacción de PII, no para generación; no debe usarse como sustituto de un LLM en tareas de razonamiento o conversación.
- La fecha de creación del repositorio (2026-12-08) y el número de descargas (0) indican que el modelo es muy reciente y carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-nano
- Repositorio GitHub: https://github.com/Astera-Labs/astera-pii-redactor-eu
- Notebook de localización y ajuste fino: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Script de ajuste fino personalizado: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/scripts/finetune_custom_pii.py
- Variante small: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-small
- Variante pro: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-pro
- Baseline piiranha-v1: https://huggingface.co/iiiorg/piiranha-v1
- Dataset ai4privacy/pii-masking-300k: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
