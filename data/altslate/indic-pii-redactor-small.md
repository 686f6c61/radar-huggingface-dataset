# altslate/indic-pii-redactor-small

## Resumen

Indic PII Redactor (small) es un modelo de clasificación de tokens de 141 millones de parámetros desarrollado por altslate, especializado en detectar datos personales de origen indio en textos en inglés, hindi e hinglish (mezcla de hindi y inglés escrita en alfabeto latino). Su propósito es permitir la redacción (enmascarado) de información sensible antes de registrar textos, enviarlos a sistemas de analítica o pasarlos a un modelo de lenguaje de gran tamaño, un paso previo crítico para cumplir con normativas de privacidad en productos dirigidos al mercado indio.

El modelo se construye sobre jhu-clsp/mmBERT-small y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y variantes ONNX (fp32 e int8) para despliegue en navegador o entornos con recursos limitados. Detecta 16 categorías de entidades, incluyendo identificadores específicos de la India como Aadhaar, PAN, GSTIN, IFSC, UPI, Voter ID, pasaporte, permiso de conducir y matrículas de vehículo, además de nombres, direcciones, teléfonos, correos y fechas de nacimiento.

Su relevancia actual radica en que la mayoría de los modelos de detección de PII están centrados en contextos occidentales y no cubren identificadores indios ni texto en hinglish o escritura devanagari. Este modelo cubre esa laguna con un tamaño reducido que permite inferencia en CPU y en el navegador, y con métricas de recall y precisión publicadas sobre un conjunto de test retenido de 1.954 mensajes realistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clasificación de tokens |
| Parámetros totales | 140.654.241 (~141M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32, int8 dinámica (per-channel) vía ONNX |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish (mezcla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32: 563 MB; int8: 142 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-small, un modelo multilingüe de la familia mmBERT. Se entrena como clasificador de tokens (token-classification) con 16 etiquetas de entidad, usando el esquema B-/I- para delimitar entidades de múltiples tokens. El repositorio ocupa 2,6 GB e incluye pesos en safetensors y exportaciones ONNX para onnxruntime y transformers.js.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición exacta del dataset, uso de RLHF o DPO). La model card indica que el modelo se seleccionó sobre splits de desarrollo separados y que el conjunto de test retenido (1.954 mensajes: 654 en hindi, 655 en hinglish, 645 en inglés, 267 sin PII) se ejecutó una sola vez para esta revisión. Los mensajes realistas fueron generados por Qwen3.8-27B en torno a valores de PII ficticios, cubriendo escenarios como chats bancarios, KYC, contratos de alquiler, siniestros de seguros y WhatsApp. El modelo está entrenado explícitamente para no marcar números que se parecen a identificadores pero no lo son: IDs de pedido, números de transacción y UTR, PNR, OTP, líneas de ayuda, números de seguimiento y números de póliza.

## Capacidades

- Detección de 16 tipos de entidades: AADHAAR, PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH.
- Reconocimiento de formatos indios específicos: Aadhaar de 12 dígitos con cualquier agrupación y formas enmascaradas, VID de 16 dígitos, PAN en mayúsculas, minúsculas y con espacios, Voter ID en formato antiguo, matrículas BH-series y en devanagari.
- Procesamiento de texto en inglés, hindi (devanagari) e hinglish (hindi romanizado).
- Distinción entre PII real y números que se le parecen (IDs de pedido, UTR, PNR, OTP, líneas de ayuda, números de póliza).
- Salida a nivel de token con etiquetas B-/I-, compatible con `pipeline("token-classification")` de transformers y con `@huggingface/transformers` en JavaScript.
- Exportación ONNX para inferencia en CPU y en navegador sin servidor.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Redacción previa a logging: interceptar mensajes de usuario antes de escribirlos en logs o sistemas de observabilidad, sustituyendo Aadhaar, PAN, teléfonos y correos por etiquetas como `[AADHAAR]` o `[PHONE]`, de modo que los registros queden libres de datos personales sin perder estructura.
- Saneamiento previo a LLM: filtrar el texto de entrada a un modelo generativo para que no reciba identificadores indios; el modelo es lo bastante pequeño (141M) para ejecutarse en la misma instancia que el LLM sin competir por GPU.
- Cumplimiento en atención al cliente: en chats bancarios o de telecomunicaciones, detectar y enmascarar datos sensibles en transcripciones multi-turno antes de almacenarlas o enviarlas a analítica, apoyándose en el bajo índice de falsos positivos sobre mensajes sin PII (1,9%).
- KYC y onboarding: procesar formularios y mensajes de verificación de identidad para extraer y redactar Aadhaar, PAN, pasaporte y permiso de conducir antes de que el texto salga del perímetro de confianza.
- Redacción de capturas de pantalla en el navegador: combinado con OCR abierto (PP-OCRv5, latino y devanagari) en el Space indic-screenshot-redactor, cubre datos personales en imágenes renderizadas; con este modelo small la cobertura es del 90% en alfabeto latino y del 56% en devanagari.
- Procesamiento de pedidos y devoluciones: en flujos de comercio electrónico con UPI, detectar handles UPI y números de cuenta en mensajes de soporte sin confundirlos con IDs de pedido o números UTR, gracias al entrenamiento explícito contra esos falsos positivos.
- Anonimización de datasets para investigación: etiquetar y enmascarar PII en corpus de mensajes en hindi, inglés y hinglish antes de publicarlos o compartirlos con terceros.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de 1.954 mensajes (654 hindi, 655 hinglish, 645 inglés; 267 sin PII). La recall y precisión de redacción se miden sobre caracteres de PII; los falsos positivos sin PII indican el porcentaje de mensajes sin PII en los que el modelo redacta algo.

| Modelo | Parámetros | Recall | Precisión | Falsos positivos sin PII | Recall en hindi |
|---|---|---|---|---|---|
| altslate/indic-pii-redactor-small (esta revisión) | 141M | 0,969 | 0,995 | 1,9% | 0,936 |
| altslate/indic-pii-redactor-small (revisión anterior) | 141M | 0,995 | 0,995 | 2,6% | 0,991 |
| Horizon-Labs/pii-redactor-small | 141M | 0,936 | 0,954 | 83% | 0,936 |
| Horizon-Labs/pii-redactor-base | 308M | 0,945 | 0,949 | 94% | 0,938 |
| urchade/gliner_multi_pii-v1 (umbral 0,5) | ~280M | 0,830 | 0,908 | 44% | 0,626 |

Rendimiento por runtime sobre el split de desarrollo de 500 mensajes:

| Runtime | Recall | Precisión | Falsos positivos sin PII |
|---|---|---|---|
| PyTorch | 0,974 | 0,995 | 0% |
| ONNX fp32 | 0,974 | 0,995 | 0% |
| ONNX int8 | 0,956 | 0,996 | 0% |

La cuantización int8 pierde aproximadamente 2 puntos de recall; se recomienda fp32 cuando la recall es prioritaria.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los pesos (563 MB en ONNX fp32) y aproximadamente 142 MB en int8; el consumo real depende de la longitud de secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, aunque su tamaño hace que la CPU sea una opción viable.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js en Node o navegador, y servidores de inferencia compatibles con el pipeline de token-classification (por ejemplo, TGI o vLLM, aunque no se documentan configuraciones específicas).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Recall (test) | Falsos positivos sin PII | Licencia |
|---|---|---|---|---|---|---|
| altslate/indic-pii-redactor-small | 141M | en, hi, hinglish | No disponible | 0,969 | 1,9% | Apache 2.0 |
| altslate/indic-pii-redactor-base | 307M | 9 idiomas indios | No disponible | No disponible | No disponible | No disponible |
| Horizon-Labs/pii-redactor-small | 141M | No disponible | No disponible | 0,936 | 83% | No disponible |
| Horizon-Labs/pii-redactor-base | 308M | No disponible | No disponible | 0,945 | 94% | No disponible |
| urchade/gliner_multi_pii-v1 | ~280M | Multilingüe | No disponible | 0,830 | 44% | No disponible |

La ventaja diferencial frente a las alternativas es la combinación de cobertura de identificadores indios, bajo índice de falsos positivos sobre mensajes sin PII y un tamaño que permite despliegue en CPU y navegador. La versión base de altslate amplía la cobertura a marathi, bengalí, tamil, telugu, gujarati y kannada, con dígitos en escritura nativa.

## Limitaciones y advertencias

- La revisión actual es más débil en texto devanagari leído por OCR: cobertura del 56% frente al 90% en alfabeto latino, según la model card. Para flujos con OCR en devanagari se recomienda la versión base.
- La recall en hindi (0,936) es inferior a la recall global (0,969); los textos en devanagari pueden requerir revisión adicional.
- La cuantización int8 reduce la recall en unos 2 puntos; en producción con requisitos estrictos de privacidad conviene usar fp32.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos (PII no detectada) y de falsos positivos (redactar texto que no es PII); el 1,9% de falsos positivos sobre mensajes sin PII implica que una pequeña fracción de textos limpios se verá alterada.
- El modelo está entrenado sobre datos generados por Qwen3.8-27B en torno a PII ficticia; su comportamiento en dominios muy alejados de los escenarios cubiertos (chats bancarios, KYC, alquiler, seguros, WhatsApp) no está documentado.
- No se especifican sesgos demográficos ni de género en la información disponible; la detección de nombres y direcciones puede verse afectada por la distribución del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar el cumplimiento de la normativa india de protección de datos (DPDP Act) antes de desplegarlo en producción.
- No se documentan la longitud máxima de contexto ni el comportamiento con secuencias largas; conviene validar con textos del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-small
- Versión base (307M, 9 idiomas): https://huggingface.co/altslate/indic-pii-redactor-base
- Space de redacción de capturas de pantalla: https://huggingface.co/spaces/altslate/indic-screenshot-redactor
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo comparable Horizon-Labs/pii-redactor-small: https://huggingface.co/Horizon-Labs/pii-redactor-small
- Modelo comparable Horizon-Labs/pii-redactor-base: https://huggingface.co/Horizon-Labs/pii-redactor-base
- Modelo comparable urchade/gliner_multi_pii-v1: https://huggingface.co/urchade/gliner_multi_pii-v1
