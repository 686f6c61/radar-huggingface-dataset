# Astera-Labs/astera-pii-redactor-eu-small

## Resumen

astera-pii-redactor-eu-small es un modelo de clasificación de tokens (NER) especializado en la detección y redacción de información personal identificable (PII) y secretos, desarrollado por Astera-Labs. Está construido sobre una arquitectura ModernBERT con 35,6 millones de parámetros y se distribuye en formato ONNX cuantizado a int8, lo que permite inferencia en CPU sin dependencia de PyTorch. Su propósito es servir como capa de cumplimiento normativo (GDPR, HIPAA, PCI-DSS) en APIs, gateways MCP y pipelines de agentes de IA.

El modelo cubre 29 entidades tipadas (desde PERSON y EMAIL hasta CREDIT_CARD_CVV, PASSWORD e IP_ADDRESS) en seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés. Incorpora un vocabulario byte-fallback de 32.768 tokens sin token `<unk>`, lo que evita la pérdida de nombres propios europeos, diéresis, IBANs y claves de API durante la tokenización.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache-2.0 sin contaminación de corpus no comerciales, que lo hace apto para producción empresarial; por otro, su diseño "recall-first" con una red de seguridad determinista basada en validadores de checksum (Luhn, SEPA IBAN mod-97, EU VAT) que complementa la detección neuronal. El modelo se presenta como el punto medio de una familia de tres tamaños (nano, small, pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 35,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (QUInt8 ONNX); pesos safetensors disponibles |
| Idiomas soportados | en, de, fr, es, it, nl, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8) y safetensors |
| Tamano en disco | 34,4 MB (QUInt8 ONNX) |
| Pipeline | token-classification |
| Entidades soportadas | 29 (PERSON, EMAIL, IBAN, CREDIT_CARD, PASSWORD, IP_ADDRESS, etc.) |
| Vocabulario | 32.768 tokens, byte-fallback sin `<unk>` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT, una evolución del transformer encoder de BERT que incorpora mejoras como atención con rotación posicional (RoPE), activaciones GeGLU y capas de atención optimizadas para secuencias largas. Con 35,6 M de parámetros, se sitúa en el rango de los encoders compactos orientados a despliegue en CPU.

El entrenamiento se realizó exclusivamente sobre corpus comercialmente permisivos (CC-BY-4.0, Apache-2.0, CC0-1.0, MIT), sin contaminación de datasets CC-BY-NC, lo que garantiza trazabilidad legal para uso empresarial. La model card menciona un proceso de anotación orientado a 29 entidades canónicas mapeadas desde el dataset ai4privacy/pii-masking-300k. Como innovación destacable, el modelo combina la detección neuronal con una capa determinista de validadores de checksum (Luhn para tarjetas, mod-97 para IBAN SEPA, validación de VAT europeo y patrones de secretos), y soporta pseudonimización reversible mediante tokens como `<PERSON_1>` o `<BANK_ACCOUNT_1>`. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicó RLHF o DPO (no aplicable habitualmente en NER).

## Capacidades

- Detección y redacción de 29 entidades PII y secretos en texto multilingüe (en, de, fr, es, it, nl).
- Clasificación de tokens a nivel de span con tipado de entidad (typed span).
- Pseudonimización reversible: sustitución por tokens numerados restaurables (`<PERSON_1>`, `<BANK_ACCOUNT_1>`).
- Validación determinista de checksums: Luhn (tarjetas), SEPA IBAN mod-97, EU VAT y patrones de secretos.
- Políticas de redacción configurables en tiempo de ejecución (`exclude_entities`, `custom_patterns`).
- Soporte de fine-tuning para esquemas de PII personalizados por país o empresa en menos de 5 minutos, con re-exportación a QUInt8 ONNX.
- Inferencia sin PyTorch, únicamente con `onnxruntime` en CPU.
- Capacidad de procesar código fuente sin falsos positivos (0 % FPR en 250 funciones Python de MBPP).
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente discriminativo de token-classification.

## Casos de uso

- **Redacción de PII en APIs y gateways MCP**: el modelo se integra como capa previa al envío de prompts a LLMs de terceros, detectando y enmascarando datos personales antes de que salgan del perímetro de la organización. Su latencia de 10,4 ms en CPU lo hace viable en línea.
- **Cumplimiento GDPR en pipelines de datos**: procesamiento por lotes de logs, tickets de soporte y correos para anonimizar nombres, direcciones, IBANs y documentos de identidad antes del almacenamiento o análisis.
- **Cumplimiento HIPAA en el sector sanitario**: detección de identificadores médicos (MEDICAL_ID), fechas de nacimiento y datos de contacto en historiales clínicos antes de su uso en investigación o entrenamiento de modelos.
- **Cumplimiento PCI-DSS en pasarelas de pago**: identificación de números de tarjeta, CVV y cuentas bancarias en registros de transacciones, con validación Luhn y mod-97 para reducir falsos positivos.
- **Sanitización de código y repositorios**: eliminación de secretos (PASSWORD, SECRET, API keys) y datos de usuario embebidos en código fuente, con una tasa de falsos positivos del 0 % medida sobre funciones Python reales.
- **Anonimización previa a entrenamiento de modelos**: preparación de corpus de texto multilingüe para fine-tuning de LLMs sin exponer PII, con pseudonimización reversible para mantener la coherencia referencial.
- **Localización normativa por país**: adaptación mediante política en tiempo de ejecución o fine-tuning rápido a identificadores nacionales específicos (NIR francés, Steuer-ID alemán, IRD/NHI neozelandés) o a esquemas internos de la empresa.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Zero-Shot ai4privacy-300k (29 entidades) | Recall PII | 76,16 |
| Zero-Shot ai4privacy-300k (29 entidades) | F2 PII | 76,79 |
| Zero-Shot ai4privacy-300k (29 entidades) | F1 typed span | 68,59 |
| MBPP Test (250 funciones Python) | Tasa de falsos positivos en codigo | 0,00 % |

Datos adicionales de la comparativa de familia publicada por el autor:

| Modelo | Recall PII multilingue | F2 zero-shot | F1 typed | FPR codigo | Latencia CPU (L64) |
|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 97,3 % | 77,7 % | 65,0 % | 0,00 % | ~19 ms |
| **astera-pii-redactor-eu-small** | **96,9 %** | **76,8 %** | **68,6 %** | **0,00 %** | **10,4 ms** |
| astera-pii-redactor-eu-nano | 95,7 % | 65,8 % | 61,4 % | 0,00 % | 3,53 ms |
| iiiorg/piiranha-v1 (baseline) | no disponible | 64,7 % | no disponible | 3,20 % | ~180 ms |

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo está diseñado para inferencia en CPU con `onnxruntime`. El peso en disco es de 34,4 MB (QUInt8 ONNX).
- **RAM**: no especificada en la información disponible; por el tamaño del modelo, el consumo es mínimo (del orden de decenas de MB).
- **GPU recomendadas**: no aplica; el modelo no necesita GPU. Puede ejecutarse en cualquier CPU moderna.
- **GPU consumer**: no requiere; funciona en CPU de portátiles y servidores estándar.
- **Opciones de despliegue**: `onnxruntime` (vía el paquete `astera_pii`), sin dependencia de PyTorch, vLLM, llama.cpp ni Ollama (no aplicables a un encoder de clasificación).
- **Latencia**: 10,4 ms por secuencia de longitud 64 en CPU (dato del autor).
- **Throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano disco | Contexto | Recall PII | F1 typed | FPR codigo | Licencia |
|---|---|---|---|---|---|---|---|
| **astera-pii-redactor-eu-small** | 35,6 M | 34,4 MB | no disponible | 96,9 % | 68,6 % | 0,00 % | Apache-2.0 |
| astera-pii-redactor-eu-pro | 85,4 M | 82,0 MB | no disponible | 97,3 % | 65,0 % | 0,00 % | Apache-2.0 |
| astera-pii-redactor-eu-nano | 10,8 M | 10,5 MB | no disponible | 95,7 % | 61,4 % | 0,00 % | Apache-2.0 |
| iiiorg/piiranha-v1 | 280 M | 1.120 MB | no disponible | no disponible | no disponible | 3,20 % | NC-ND |

El modelo small ofrece el mejor equilibrio velocidad-precisión de la familia: frente al pro, pierde 0,4 puntos de recall pero es casi el doble de rápido y menos de la mitad de pesado; frente al nano, gana 1,2 puntos de recall a costa de triplicar la latencia (aún por debajo de 11 ms). Frente al baseline piiranha-v1, es 8 veces más pequeño, 17 veces más rápido y con licencia comercialmente permisiva (frente a NC-ND).

## Limitaciones y advertencias

- **Riesgo de alucinación**: al ser un modelo discriminativo de NER, no genera texto, pero puede producir falsos positivos en spans ambiguos (por ejemplo, nombres propios que coinciden con topónimos) y falsos negativos en entidades poco representadas.
- **Recall no perfecto**: el recall PII declarado es del 96,9 % (94,9 % en entidades críticas), lo que implica que aproximadamente 1 de cada 30 entidades podría no detectarse. No debe usarse como única barrera de cumplimiento en entornos de alto riesgo.
- **Sesgos**: no se documentan análisis de sesgo por idioma, género o etnia; el rendimiento puede variar entre los seis idiomas soportados y frente a variedades dialectales.
- **Contexto**: la longitud máxima de contexto no se especifica en la información disponible, lo que impide garantizar el comportamiento en documentos muy largos sin troceado previo.
- **Idiomas**: cobertura limitada a en, de, fr, es, it y nl; no se garantiza funcionamiento en otras lenguas europeas (p. ej., portugués, polaco, griego).
- **Licencia**: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el autor declara entrenamiento solo con corpus permisivos, extremo no verificado de forma independiente.
- **Benchmarks no verificados**: todos los resultados proceden de la model card del autor y están marcados como `verified: false`; no se han replicado de forma independiente.
- **Dependencia de checksums**: la red de seguridad determinista solo cubre formatos validables (Luhn, IBAN SEPA, VAT); identificadores nacionales no estándar requieren fine-tuning o patrones personalizados.
- **Producción**: conviene combinar el modelo con validadores adicionales y revisión humana en flujos de alto riesgo, y monitorizar la deriva de falsos negativos por idioma y dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-small
- Modelo pro: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-pro
- Modelo nano: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-nano
- Repositorio GitHub: https://github.com/Astera-Labs/astera-pii-redactor-eu
- Notebook de localización y fine-tuning: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Script de fine-tuning: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/scripts/finetune_custom_pii.py
- Perfil del autor en Hugging Face: https://huggingface.co/Astera-Labs
- Dataset de referencia: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Baseline piiranha-v1: https://huggingface.co/iiiorg/piiranha-v1
