# CobuildX-AI/cbx-pii-extractor-17M

## Resumen

cbx-pii-extractor-17M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos en inglés. Lo desarrolla CobuildX-AI y se presenta como la variante más ligera de una familia de tres modelos (17M, 32M y 68M parámetros), pensada específicamente para ejecutarse en CPU con baja latencia. Está afinado a partir del encoder jhu-clsp/ettin-encoder-17m, un transformer de tipo ModernBERT, y devuelve para cada valor detectado su posición exacta (inicio y fin) junto con una de 18 etiquetas posibles.

El modelo resuelve un problema muy concreto de cumplimiento y privacidad: localizar y redactar datos personales (nombres, correos, teléfonos, direcciones, números de cuenta, identificadores gubernamentales, secretos, etc.) en documentos de negocio, mensajes de chat y conversaciones multi-turno. Su relevancia actual radica en la combinación de tamaño mínimo (16,8 millones de parámetros, unos 0,1 GB de repositorio) con una precisión que, según la model card, compite con modelos hasta 35 veces más grandes.

La versión actual es la v0.3, que amplía el etiquetado de 12 a 18 categorías respecto a la v0.1 y mantiene la misma velocidad. La licencia es Apache 2.0 y el modelo solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), afinado desde jhu-clsp/ettin-encoder-17m |
| Parametros totales | 16.806.949 (16,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens en una sola pasada; textos más largos se dividen automáticamente |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, la arquitectura de la familia Ettin, del que hereda los 17M de parámetros. Se trata de un modelo de clasificación de tokens: recibe un texto y asigna una etiqueta BIO (o equivalente) a cada token, lo que permite extraer los spans exactos de PII con sus posiciones de inicio y fin. La tarea es de reconocimiento de entidades nombradas (NER) aplicada al dominio de privacidad.

La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que los benchmarks de evaluación (Privacy-Bench docs, Privacy-Bench messages y PII-TRACE) nunca se usaron para entrenar. La versión v0.2 introdujo mejoras específicas en chat y documentos de negocio: nombres en minúscula y solo con nombre de pila, menciones de Slack con formato `<@U02NORA>`, códigos de verificación, referencias de pólizas y cuentas, e identificadores de empleado en tablas. En la v0.3, el modelo PyTorch se inicializa en `meta` y los pesos se asignan en CPU antes de mover el modelo al dispositivo seleccionado, lo que reduce el pico de memoria en la carga. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo encoder de este tamaño.

## Capacidades

- Extracción de entidades PII con 18 etiquetas: PERSON, DATE_OF_BIRTH, EMAIL, PHONE, ADDRESS, BANK_ACCOUNT, PAYMENT_CARD, CUSTOMER_ID, NATIONAL_ID, PASSPORT, TAX_ID, DRIVERS_LICENSE, USERNAME, URL, IP_ADDRESS, SECRET, EMPLOYEE_ID y PATIENT_ID.
- Devuelve spans exactos con posición de inicio y fin, no solo la etiqueta.
- Redacción automática: el método `redact()` sustituye cada valor detectado por su etiqueta o por una plantilla personalizada.
- Filtrado por etiquetas: `extract(text, labels=[...])` permite limitar la extracción a un subconjunto de categorías.
- Procesamiento de textos largos mediante división automática a partir de los 7.999 tokens.
- Detección de PII en contextos de chat: menciones de Slack, nombres en minúscula, nombres de pila sueltos, códigos de verificación.
- Detección de secretos: contraseñas, PINs, códigos de acceso, claves de API y tokens.
- No soporta tool calling, agentes, visión ni audio; es un modelo puramente de extracción de entidades.

## Casos de uso

- Redacción de documentos antes de compartirlos: el modelo localiza nombres, correos y números de cuenta en páginas de Word o PDF y `redact()` los sustituye por etiquetas, lo que permite anonimizar contratos o informes antes de enviarlos a terceros.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al envío a un LLM externo, detecta identificadores gubernamentales, cuentas bancarias y direcciones para aplicar políticas de minimización de datos.
- Moderación y saneado de logs de chat: con 5.198 mensajes de chat en su benchmark, el modelo está ajustado para detectar menciones de Slack, nombres de pila y códigos de verificación en conversaciones multi-turno, lo que lo hace adecuado para limpiar transcripciones de soporte.
- Enmascarado en atención al cliente: al procesar tickets y correos entrantes, extrae CUSTOMER_ID, PHONE y EMAIL para tokenizar los datos antes de que el texto llegue a un agente o a un sistema de análisis.
- Detección de fugas de secretos en repositorios y documentación: la etiqueta SECRET cubre contraseñas, claves de API y tokens, por lo que puede usarse como escáner en pre-commit hooks o en revisiones de documentación técnica.
- Procesamiento en el borde o en CPU: con unos 37 ms por 1.000 tokens en CPU y 6 ms en GPU, es viable ejecutarlo en servidores sin GPU, en funciones serverless o en dispositivos con recursos limitados, donde modelos de 200M o 600M no caben.
- Anonimización de datasets de entrenamiento: al devolver spans exactos, permite eliminar o reemplazar PII de corpus en inglés antes de publicarlos o de usarlos para ajustar otros modelos.

## Benchmarks y rendimiento

Resultados de la model card: F1 de span con coincidencia exacta (inicio, fin y etiqueta correctos) sobre tres benchmarks públicos no usados en entrenamiento.

| Modelo | Tamaño | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | GPU, 1.000 tokens |
|---|---|---|---|---|---|
| cbx-pii-extractor-68M | 68M | 88,1% | 91,7% | 93,2% | 13 ms |
| cbx-pii-extractor-32M | 32M | 88,0% | 87,0% | 93,5% | 8 ms |
| cbx-pii-extractor-17M | 17M | 86,1% | 83,1% | 91,6% | 6 ms |
| PII-Tracer | 596M | 86,9% | 82,0% | 92,5% | 160 ms |
| GLiNER2-PII | 205M | 80,8% | 86,9% | 66,2% | 91 ms |
| Presidio (spaCy lg) | – | 82,4% | 85,8% | 64,7% | 85 ms (CPU) |

Detalles de los benchmarks: Privacy-Bench docs son 656 páginas anotadas manualmente de documentos de negocio (8.700 valores anotados en los tipos evaluados); Privacy-Bench messages son 5.198 mensajes de chat (6.594 valores); PII-TRACE son 500 conversaciones multi-turno del subconjunto público (2.442 valores). En PII-TRACE, la mayor parte de la brecha restante corresponde a fechas distintas de la fecha de nacimiento, que el modelo no etiqueta deliberadamente; sin fechas, el modelo alcanza 96,0% frente a 91,9% de PII-Tracer. En texto sin PII, el modelo marca 0,08 falsos positivos por cada 1.000 caracteres, frente a 1,6–3,6 de los otros modelos.

## Requisitos de hardware

- VRAM estimada: al tratarse de 16,8M de parámetros en safetensors, los pesos ocupan del orden de 67 MB en fp32 o 34 MB en fp16; la inferencia cabe holgadamente en cualquier GPU con 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está pensado para CPU, y en GPU se reportan 6 ms por 1.000 tokens. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o incluso en iGPU; también funciona sin GPU.
- CPU: 37 ms por 1.000 tokens según la model card, lo que lo convierte en la opción recomendada para despliegue en CPU dentro de la familia.
- Opciones de despliegue: el paquete incluye `pii.py` con la clase `PIIExtractor` y un `requirements.txt`; se instala con `huggingface_hub` y se ejecuta con PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, algo esperable en un modelo encoder de clasificación de tokens.
- Mediante el pipeline `token-classification` de Hugging Face Transformers puede cargarse directamente desde el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PII-TRACE | Privacy-Bench docs | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cbx-pii-extractor-17M | 16,8M | 7.999 tokens | 91,6% | 86,1% | Apache 2.0 | Hugging Face |
| cbx-pii-extractor-32M | 32M | No disponible | 93,5% | 88,0% | No disponible | Hugging Face |
| cbx-pii-extractor-68M | 68M | No disponible | 93,2% | 88,1% | No disponible | Hugging Face |
| PII-Tracer | 596M | No disponible | 92,5% | 86,9% | No disponible | No disponible |
| GLiNER2-PII | 205M | No disponible | 66,2% | 80,8% | No disponible | No disponible |
| Presidio (spaCy lg) | No disponible | No disponible | 64,7% | 82,4% | No disponible | No disponible |

El modelo de 17M es el más pequeño de la comparativa y, aun así, supera a PII-Tracer (596M) en Privacy-Bench docs y queda cerca en PII-TRACE, con una latencia 26 veces menor en GPU. Frente a GLiNER2-PII (205M) y Presidio, la ventaja en PII-TRACE es muy amplia. La contrapartida es que las variantes de 32M y 68M de la misma familia obtienen mejores resultados, especialmente en mensajes de chat.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- No etiqueta fechas distintas de la fecha de nacimiento, lo que explica parte de la brecha en PII-TRACE; si se necesitan fechas genéricas, hay que complementar con otro sistema.
- La ventana de contexto es de 7.999 tokens; los textos más largos se dividen automáticamente, lo que puede partir entidades en los límites de los fragmentos.
- La model card no detalla sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos o de dominio.
- Riesgo de alucinación bajo por ser un modelo extractivo, pero puede producir falsos positivos y falsos negativos; la propia model card reporta 0,08 falsos valores por 1.000 caracteres en texto sin PII.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base jhu-clsp/ettin-encoder-17m.
- Los nombres de las etiquetas cambiaron entre v0.1 y v0.2; hay que fijar la revisión (`--revision v0.3`) o aplicar el mapeo documentado para evitar incompatibilidades en producción.
- No es un modelo generativo: no redacta texto libre ni razona; solo extrae spans y sustituye valores mediante `redact()`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Variante de 32M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-32M
- Variante de 68M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Paper de referencia citado en los tags: arxiv:2507.11412
