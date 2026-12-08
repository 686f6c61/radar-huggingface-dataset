# CobuildX-AI/cbx-indic-pii-extractor-58M

## Resumen

cbx-indic-pii-extractor-58M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos de lenguas índicas. Lo desarrolla CobuildX-AI y se presenta como la variante intermedia de una familia de tres tamaños (17M, 36M y 58M), siendo esta la más precisa y la recomendada por defecto. El modelo parte del encoder multilingüe ModernBERT `jhu-clsp/mmBERT-small` y se ha afinado sobre datos sintéticos propios de PII india.

El modelo resuelve un problema concreto: identificar y localizar con precisión de carácter 27 tipos de entidades sensibles —desde nombres y teléfonos hasta Aadhaar, PAN, IFSC, UPI o números de tarjeta— en 12 lenguas índicas más el inglés indio, incluyendo texto en escritura nativa, romanizado y code-mixed. Con 57,6 millones de parámetros y una ventana de 8.192 tokens, está pensado para tareas de redacción y anonimización en pipelines de producción con requisitos de privacidad.

Su relevancia actual radica en la escasez de modelos especializados en PII para el contexto regulatorio indio (DPDP Act) y en su eficiencia: unos 37 ms por mensaje corto y 250 ms por documento de 2.000 caracteres en CPU de 8 hilos, con aproximadamente 13 ms en GPU. Se distribuye bajo licencia Apache 2.0 en formato safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuned desde jhu-clsp/mmBERT-small |
| Parametros totales | 57.570.871 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (pasada única; textos más largos se dividen automáticamente) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en (escritura nativa, romanizada y code-mixed) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx) |
| Vocabulario | 40.000 tokens (recortado desde 256.000) |
| Etiquetas | 27 clases de PII |
| Version actual | v0.3 (fijable con `--revision v0.3`) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para token classification sobre `jhu-clsp/mmBERT-small`. Una innovación destacable es el recorte del vocabulario de 256.000 a 40.000 tokens: se conservan todos los tokens de las escrituras índicas y del urdu, todos los bytes y caracteres individuales, todos los tokens usados en los datos de entrenamiento y los más frecuentes del resto. Según el autor, el recorte no altera la precisión y reduce el modelo a 2,4 veces menos parámetros que el fine-tuned completo. Por ello es imprescindible usar el tokenizer incluido en el repositorio y no el de mmBERT.

El entrenamiento se realizó sobre datos sintéticos propios de PII india. La evaluación se hace contra IndicPIIDetX v0.1 (CobuildX, DOI 10.57967/hf/11457), un conjunto de 10.035 documentos sintéticos en las mismas 13 lenguas y tres estilos de escritura, con cinco tipos de documento (chat y SMS, emails y cartas, formularios con ruido de escaneo, transcripciones de llamadas y prompts de chatbot), de los cuales 1.489 no contienen PII pero sí códigos de aspecto similar. No se documentan en la información disponible detalles sobre volumen de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de entidades PII con posición exacta de carácter (start/end) y una de 27 etiquetas.
- Detección de identificadores específicos de India: Aadhaar, PAN, IFSC, UPI ID, Voter ID (EPIC), Ration Card, Passport, Driving Licence, Vehicle Registration, GSTIN, TAN, ABHA, APAAR, PF UAN, ESIC, MRN/UHID.
- Reconocimiento de datos financieros: cuentas bancarias, tarjetas de pago (incluidas enmascaradas como `XXXX XXXX XXXX 1234`), importes monetarios con símbolo o palabra (`₹25,000`, `Rs. 500/-`, `२५ हज़ार रुपये`).
- Detección de secretos: OTP, MPIN, contraseñas y CVV bajo la etiqueta SECRET.
- Entidades de red y contacto: EMAIL, PHONE, URL, IP_ADDRESS (IPv4 e IPv6), USERNAME.
- Fechas: DATE_OF_BIRTH y DATE genérica en cualquier formato y escritura, con hora adjunta cuando la hay.
- Soporte multilingüe en 12 lenguas índicas más inglés indio, en escritura nativa, romanizada y texto code-mixed.
- Función de redacción (`redact()`) que sustituye cada valor por su etiqueta o por una plantilla personalizada.
- Filtrado por etiquetas en la extracción (`labels=[...]`).
- Preservación de máscaras: valores enmascarados se devuelven completos con su máscara.
- Procesamiento de textos largos mediante división automática a partir de 8.192 tokens.
- Inferencia en CPU y GPU, con ruta ONNX Runtime equivalente (verificada en 300 textos).
- No soporta tool calling, agentes ni multi-step reasoning: es un modelo de extracción, no generativo.

## Casos de uso

- Redacción de PII en atención al cliente: el modelo permite anonimizar conversaciones multi-turno con contexto de 8.192 tokens antes de almacenarlas o enviarlas a sistemas de analítica, cubriendo nombres, teléfonos y correos en varias lenguas índicas.
- Cumplimiento de la DPDP Act india: integración en pipelines de ingesta para detectar Aadhaar, PAN, Voter ID y otros identificadores regulados y aplicar políticas de retención o borrado.
- Enmascarado de documentos financieros: detección de cuentas bancarias, IFSC, UPI ID, tarjetas y GSTIN en extractos, formularios y comprobantes antes de su compartición con terceros.
- Procesamiento de transcripciones de call centers: los cinco tipos de documento del benchmark incluyen transcripciones de llamadas, por lo que el modelo está entrenado para localizar PII en habla transcrita, incluyendo OTP y datos bancarios dictados.
- Anonimización de datasets para investigación: redacción previa de PII en corpus multilingües (12 lenguas índicas) antes de publicarlos o usarlos en entrenamiento de otros modelos.
- Detección en formularios con ruido de escaneo: el modelo se ha evaluado sobre formularios con ruido, lo que lo hace apto para pipelines OCR posteriores donde los datos llegan con artefactos.
- Filtrado de secretos en logs y prompts: la etiqueta SECRET permite bloquear OTP, MPIN, contraseñas y CVV antes de que se registren en sistemas de observabilidad.
- Despliegue en edge o entornos sin GPU: con 57,6M de parámetros y ~37 ms por mensaje en CPU de 8 hilos, es viable en servidores modestos o en la propia infraestructura del cliente.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks (F1, precisión, recall por etiqueta) en la información disponible. La model card menciona que el modelo se evalúa contra IndicPIIDetX v0.1 y que un modelo profesor interno, no publicado, obtiene puntuaciones superiores a las variantes 36M y 17M, pero no se incluyen cifras concretas en el material proporcionado.

Datos de latencia declarados por el autor:

| Escenario | Hardware | Latencia |
|---|---|---|
| Mensaje corto | CPU 8 hilos | ~37 ms |
| Documento de 2.000 caracteres | CPU 8 hilos | ~250 ms |
| Inferencia general | GPU | ~13 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,6M de parámetros en fp32 el peso ronda los 230 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente; el modelo usa GPU si está disponible y cae a CPU en caso contrario.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) e incluso en iGPU o CPU.
- Despliegue: PyTorch (clase `PIIExtractor` de `pii.py`), ONNX Runtime 1.23 o superior (usa el operador fusionado `com.microsoft.MultiHeadAttention`, por lo que otros runtimes ONNX pueden no cargarlo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un encoder de clasificación, no un modelo generativo.
- Latencia y throughput: ~37 ms por mensaje corto y ~250 ms por documento de 2.000 caracteres en CPU de 8 hilos; ~13 ms en GPU.
- Almacenamiento: repositorio de 0,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| cbx-indic-pii-extractor-58M | 57,6M | 8.192 | 12 índicas + en | Apache 2.0 | Variante recomendada de la familia; la más precisa de las publicadas |
| cbx-indic-pii-extractor-36M | no disponible | no disponible | mismas 13 | Apache 2.0 | Variante más pequeña de la misma familia, menor precisión según el autor |
| cbx-indic-pii-extractor-17M | no disponible | no disponible | mismas 13 | Apache 2.0 | Variante mínima de la misma familia |
| Modelo profesor interno (no publicado) | no disponible | no disponible | mismas 13 | no disponible | Puntúa por encima de las variantes 36M y 17M; no se distribuye |

No se dispone en la información proporcionada de comparativas con modelos de PII de otros autores (por ejemplo, detectores genéricos multilingües tipo XLM-R o modelos específicos de Presidio). Por tanto, la comparación con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- Es un modelo de extracción, no generativo: no razona, no responde preguntas ni ejecuta tool calling.
- Entrenado principalmente sobre datos sintéticos; el rendimiento en dominios reales muy distintos (por ejemplo, jerga regional no representada) puede degradarse.
- Riesgo de falsos positivos y negativos en códigos de aspecto similar: el benchmark incluye explícitamente 1.489 documentos sin PII con códigos parecidos, lo que indica que el autor lo considera un caso difícil.
- No etiqueta códigos que no son datos personales (pedidos, facturas, tickets, SKU, números de seguimiento, líneas de ayuda públicas); si el pipeline necesita esos identificadores, hay que complementarlo.
- Una ciudad o un estado por sí solos no se etiquetan como ADDRESS; solo direcciones postales con PIN o PIN aislado.
- Contexto limitado a 8.192 tokens en pasada única; textos más largos se dividen automáticamente, lo que puede romper entidades a caballo entre fragmentos.
- El tokenizer debe ser el del repositorio (vocabulario de 40.000), no el de mmBERT; usar el original puede alterar resultados.
- La ruta ONNX usa un operador específico de ONNX Runtime (`com.microsoft.MultiHeadAttention`); otros runtimes pueden no cargarla.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de exactitud ni auditorías externas; para producción con datos regulados conviene validar con un conjunto propio.
- No se documentan sesgos específicos por lengua, región o género en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Variante 36M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-36M
- Variante 17M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-17M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- DOI de IndicPIIDetX: https://doi.org/10.57967/hf/11457
