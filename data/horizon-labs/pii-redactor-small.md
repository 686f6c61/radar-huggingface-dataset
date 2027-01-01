# Horizon-Labs/pii-redactor-small

## Resumen

PII Redactor Small es un modelo de clasificación de tokens (token classification) desarrollado por Horizon-Labs, especializado en detectar y redactar información personal identificable (PII) y secretos en texto libre. Está construido sobre jhu-clsp/mmBERT-small, un transformer de tipo ModernBERT multilingüe, y cuenta con aproximadamente 141 millones de parámetros, lo que lo hace adecuado para inferencia en CPU y en el borde (edge).

El modelo etiqueta 29 tipos de entidades, entre ellas nombres, datos de contacto, direcciones, identificadores gubernamentales, datos financieros, credenciales, claves de API e identificadores de red y dispositivo. Su propósito es redactar texto antes de que llegue a registros (logs), prompts de LLM, datos de entrenamiento o API de terceros, y se integra con herramientas como Presidio y LLM Guard.

Es relevante en el contexto actual de despliegue de agentes y modelos de lenguaje porque ofrece una alternativa permisiva (Apache-2.0, sin restricciones de acceso) y multilingüe (más de 30 idiomas) frente a los modelos propietarios o de licencia restrictiva habituales en tareas de anonimización, con soporte para ONNX y transformers.js en navegador y entornos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT (base: jhu-clsp/mmBERT-small) |
| Parametros totales | 140.664.251 (~141M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y ONNX) |
| Idiomas soportados | Multilingue: 30+ idiomas (en, de, fr, es, it, nl, pt, pl, cs, sk, sl, hr, sr, bg, ro, hu, el, da, sv, fi, et, lv, lt, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, ms, tl, th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js compatible) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo ModernBERT multilingüe derivado de jhu-clsp/mmBERT-small, con 141 millones de parámetros y adaptado a la tarea de clasificación de tokens (token-classification) para reconocimiento de entidades nombradas (NER) orientado a PII. La arquitectura se apoya en los mecanismos de atención y normalización de ModernBERT, que reducen el coste computacional frente a transformers clásicos y permiten procesar secuencias largas.

El entrenamiento se realizó sobre tres conjuntos de datos de licencia permisiva: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII y gretelai/gretel-pii-masking-en-v1. No se detallan en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO. El modelo etiqueta 29 tipos de entidades, incluidas credenciales y secretos (claves de API, tokens, cadenas de conexión y cookies de sesión), y se distribuye con un script `redact.py` que gestiona la tokenización, la fusión de sub-tokens y el procesamiento de documentos largos mediante ventanas solapadas.

## Capacidades

- Detección y redacción de 29 tipos de entidades PII: nombres, correos, teléfonos, direcciones, códigos postales, ubicaciones, identificadores nacionales, pasaportes, licencias de conducir, identificadores médicos, tarjetas de crédito, CVV, IBAN, cuentas bancarias, IP, MAC, URL, nombres de usuario, fechas, fechas de nacimiento, organizaciones, identificadores de dispositivo y de vehículo, entre otros.
- Detección de secretos y credenciales: claves de API, tokens, claves privadas, cadenas de conexión y cookies de sesión (etiqueta `SECRET`).
- Soporte multilingüe en más de 30 idiomas, con escrituras latinas y no latinas.
- Integración con Presidio (recognizer propio) y LLM Guard (scanner Anonymize).
- Compatibilidad con ONNX y transformers.js para despliegue en navegador y edge.
- Procesamiento de documentos largos mediante ventanas solapadas en `redact.py`.
- Capacidad de ejecución en CPU.

## Casos de uso

- Redacción de datos antes de enviar texto a un LLM: el modelo enmascara PII y secretos en los prompts de entrada, evitando que los datos personales lleguen a proveedores de modelo externos.
- Sanitización de registros (logs) de aplicaciones: se integra en el pipeline de logging para sustituir automáticamente correos, teléfonos, IP y credenciales antes de almacenar o exportar los registros.
- Protección de datos en pipelines de entrenamiento: se aplica sobre datasets crudos para eliminar datos personales antes de alimentar un modelo, cumpliendo con requisitos de privacidad.
- Atención al cliente automatizada: en procesos de análisis de conversaciones, el modelo detecta y redacta datos sensibles en transcripciones antes de su archivo o análisis.
- Detección de secretos en configuraciones y repositorios: identifica claves de API y cadenas de conexión en variables de entorno y ficheros de configuración.
- Cumplimiento normativo en flujos de datos de terceros: anonimiza la información personal antes de enviar datos a un proveedor API, con integración directa con Presidio o LLM Guard.

## Benchmarks y rendimiento

La model card indica que el modelo fue evaluado en cuatro benchmarks externos y en dos conjuntos de retención propios, comparándolo con modelos abiertos de PII, midiendo recall y precision de redacción. Sin embargo, la tabla de resultados no se ha proporcionado en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 600 MB - 1 GB en precisión completa (FP32/FP16), dado un modelo de 141M parámetros; en cuantizaciones ONNX es menor.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para mayor throughput, cualquier GPU consumer como RTX 3060, 4070 o 4090 es sobrada.
- Cabe en GPU consumer y en CPU: el modelo está diseñado para ejecutarse en CPU y en el borde, y mediante ONNX/transformers.js en navegador.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, transformers.js, Presidio y LLM Guard.
- Latencia y throughput estimados: no disponible; el autor destaca que es "CPU-friendly".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PII Redactor Small | 141M | No disponible | 30+ | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Modelos por defecto de Anonymize (LLM Guard) | No disponible | No disponible | No disponible | No disponible | LLM Guard |
| Detectores PII de Presidio | No disponible | No disponible | No disponible | No disponible | Presidio |

La model card menciona que se comparó frente a "los modelos abiertos de PII más usados", pero no se incluyen los nombres ni los resultados en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación y falsos positivos: al ser un detector de entidades, puede marcar texto no sensible como PII o pasar por alto variantes poco habituales.
- Sesgos conocidos: no se documentan sesgos específicos; el etiquetado de género y otros atributos sensibles (religión, condiciones de salud) no está incluido en esta versión.
- Limitaciones de idioma: aunque declara 30+ idiomas, el rendimiento puede variar y no se publican métricas por idioma.
- Aviso importante de versión (2026-12-31): con `tokenizers` 0.23.1 o 0.23.2, `redact.py` hasta la versión v1.1 solo escaneaba aproximadamente los primeros 8.000 tokens de un texto largo y devolvía el resto sin redactar y sin advertencia (bug tokenizers#2091; las versiones 0.22.2 y 0.23.3 están correctas). `redact.py` v1.1.1 divide las ventanas por sí mismo y funciona con todas las versiones; conviene revisar documentos largos redactados con esas dos versiones de la librería.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales.
- Caveats para producción: el pipeline estándar con `stride=` puede verse afectado por el bug anterior; para documentos largos se recomienda usar el script `redact.py` actualizado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Horizon-Labs/pii-redactor-small)
- [Demo en Spaces](https://huggingface.co/spaces/Horizon-Labs/pii-redactor)
- [Colección Agent I/O Guards](https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669)
- [Prompt Injection Guard](https://huggingface.co/Horizon-Labs/prompt-injection-guard-base)
- [Repositorio en GitHub](https://github.com/horizon-ai-labs/agent-io-guards)
- [Issue de tokenizers #2091](https://github.com/huggingface/tokenizers/issues/2091)
