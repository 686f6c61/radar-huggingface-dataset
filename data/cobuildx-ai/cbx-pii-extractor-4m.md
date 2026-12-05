# CobuildX-AI/cbx-pii-extractor-4M

## Resumen

cbx-pii-extractor-4M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos en inglés. Lo desarrolla CobuildX-AI y forma parte de una familia de cuatro tamaños (4M, 17M, 32M y 68M parámetros). Este es el miembro más pequeño y rápido: 4.060.709 parámetros, aproximadamente 16 MB, con una latencia declarada de unos 26 ms por cada 1.000 tokens en CPU y 5 ms en GPU.

El modelo deriva por finetuning de cbx-pii-extractor-17M (v0.2) y se ha reducido mediante poda de capas (conserva 4 de las 7 capas del 17M), recorte de vocabulario a 16.000 tokens y compresión de la tabla de embeddings. Se ha reentrenado con los mismos datos que la versión 17M y con destilación de conocimiento desde cbx-pii-extractor-68M. Devuelve la posición exacta (offsets de inicio y fin) de cada valor sensible etiquetado con una de 18 categorías.

Su relevancia actual radica en el equilibrio entre tamaño, velocidad y precisión: está pensado para despliegues de redacción de PII a gran escala, en CPU o en entornos con recursos limitados, donde un modelo de cientos de millones de parámetros resulta prohibitivo. La versión publicada es la v0.3 y está disponible en formato safetensors y ONNX bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT (mezcla de atención full y local), destilado del 17M con 4 de 7 capas |
| Parametros totales | 4.060.709 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens (pasada única; textos más largos se dividen automáticamente) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo ModernBERT con una mezcla de atención completa y atención local, heredada de la estructura del 17M. La reducción de tamaño se consigue conservando solo 4 de las 7 capas originales (capas 0, 2, 4 y 6), de modo que se mantiene la alternancia entre atención full y local. El vocabulario se recorta de 50.368 a 16.000 tokens, seleccionando los más frecuentes en los datos de entrenamiento; el texto fuera de vocabulario se segmenta en piezas más pequeñas. Además, la tabla de embeddings está comprimida: cada token se almacena como 112 números que se expanden a 256 mediante una matriz compartida. Esta compresión implica que la carga con `AutoModel` estándar no funciona y es necesario usar el `pii.py` incluido en el repositorio.

El entrenamiento parte de los mismos datos de la versión 17M v0.2 y combina supervisión con las etiquetas reales y con las predicciones de cbx-pii-extractor-68M (destilación de conocimiento). No se documentan en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo fases de RLHF o DPO (poco habituales en un modelo de NER). La innovación técnica principal es la combinación de poda de capas, recorte de vocabulario y compresión de embeddings para alcanzar un tamaño de 16 MB manteniendo un rendimiento competitivo en detección de PII.

## Capacidades

- Detección de PII en inglés con 18 etiquetas: PERSON, DATE_OF_BIRTH, EMAIL, PHONE, ADDRESS, BANK_ACCOUNT, PAYMENT_CARD, CUSTOMER_ID, NATIONAL_ID, PASSPORT, TAX_ID, DRIVERS_LICENSE, USERNAME, URL, IP_ADDRESS, SECRET, EMPLOYEE_ID y PATIENT_ID.
- Extracción de posiciones exactas (offsets de inicio y fin) de cada valor detectado, con la etiqueta asociada.
- Redacción automática de PII: sustituye cada valor por su etiqueta o por una plantilla personalizada.
- Filtrado por subconjunto de etiquetas: permite limitar la detección a categorías concretas (por ejemplo, solo PERSON y EMAIL).
- Procesamiento de textos largos: contexto de 7.999 tokens en una sola pasada, con división automática de textos más extensos.
- Manejo de variantes específicas: nombres en minúscula, iniciales, apodos, extensiones telefónicas, IBAN, menciones con `@` (incluyendo el símbolo) y menciones de Slack con `<@` y `>`.
- Inferencia en CPU y GPU, con soporte opcional de ONNX Runtime (versión 1.23 o superior) mediante el operador de atención fusionada `com.microsoft.MultiHeadAttention`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; es un modelo puramente extractivo de etiquetado de tokens.

## Casos de uso

- Redacción de PII en pipelines de datos: el modelo permite anonimizar documentos antes de enviarlos a sistemas de analítica o de entrenamiento, sustituyendo cada valor detectado por su etiqueta mediante `redact()`.
- Cumplimiento de RGPD en atención al cliente: integrado en el preprocesado de mensajes de chat, detecta nombres, correos, teléfonos y tarjetas en conversaciones multi-turno; su velocidad de 26 ms por 1.000 tokens en CPU permite procesar en tiempo real sin GPU.
- Enmascarado de logs y trazas: al ejecutarse en CPU con un consumo mínimo (16 MB), puede desplegarse como paso previo en la ingesta de logs para eliminar IPs, URLs con credenciales, tokens y secretos antes del almacenamiento.
- Protección de datos en herramientas internas: filtrado de campos sensibles (EMPLOYEE_ID, CUSTOMER_ID, NATIONAL_ID) en exportaciones y formularios, con la posibilidad de limitar la detección a las etiquetas relevantes para cada flujo.
- Preparación de datasets para investigación: detección y eliminación de PII en corpus de texto antes de su publicación o uso en entrenamiento de otros modelos, aprovechando el bajo coste computacional para volúmenes grandes.
- Redacción en entornos de borde o dispositivos con recursos limitados: al caber holgadamente en memoria y ejecutarse en CPU, es adecuado para aplicaciones de escritorio, extensiones de navegador o servicios serverless donde no hay GPU disponible.
- Cumplimiento en el sector sanitario: detección de PATIENT_ID, nombres y fechas de nacimiento en notas clínicas o registros médicos antes de su compartición entre sistemas.

## Benchmarks y rendimiento

Resultados de exact-match span F1 (un valor cuenta solo si inicio, fin y etiqueta son correctos) en tres benchmarks públicos no usados en entrenamiento:

| Modelo | Tamano | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | GPU, 1.000 tokens | CPU, 1.000 tokens |
|---|---|---|---|---|---|---|
| cbx-pii-extractor-68M | 68M | 88,1% | 91,7% | 93,2% | 13 ms | 229 ms |
| cbx-pii-extractor-32M | 32M | 88,0% | 87,0% | 93,5% | 8 ms | 78 ms |
| cbx-pii-extractor-17M | 17M | 86,1% | 83,1% | 91,6% | 6 ms | 37 ms |
| cbx-pii-extractor-4M | 4M | 82,0% | 74,3% | 87,7% | 5 ms | 26 ms |
| PII-Tracer | 596M | 86,9% | 82,0% | 92,5% | 160 ms | no disponible |
| GLiNER2-PII | 205M | 80,8% | 86,9% | 66,2% | 91 ms | no disponible |
| Presidio (spaCy lg) | no disponible | 82,4% | 85,8% | 64,7% | no disponible | 85 ms |

Datos adicionales aportados por el autor:

- Privacy-Bench docs: 656 páginas de documentos de negocio anotadas manualmente.
- Privacy-Bench messages: 5.198 mensajes de chat.
- PII-TRACE: 500 conversaciones; es el benchmark propio de PII-Tracer. La mayor parte de la brecha restante corresponde a fechas distintas de la fecha de nacimiento, que el modelo no etiqueta deliberadamente; sin fechas, el modelo obtiene 92,1% frente al 91,9% de PII-Tracer.
- Sobre texto sin PII, el modelo marca 0,08 valores falsos por cada 1.000 caracteres, frente a 1,6–3,6 de los otros modelos comparados.
- En ONNX Runtime sobre CPU, para textos cortos es más rápido que PyTorch: 2,4 ms frente a 3,8 ms para 128 tokens con 8 hilos, y aproximadamente igual para 1.000 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo pesa aproximadamente 16 MB en safetensors, por lo que cabe en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta 5 ms por 1.000 tokens en GPU. No se especifican modelos concretos, pero por el tamaño no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (e incluso en iGPU) y en CPU sin problema.
- Opciones de despliegue: PyTorch mediante el `PIIExtractor` de `pii.py` (no funciona con `AutoModel` estándar por la compresión de embeddings); ONNX Runtime 1.23 o superior con el operador `com.microsoft.MultiHeadAttention`; el resto de runtimes ONNX pueden no cargar el modelo.
- Latencia y throughput: 26 ms por 1.000 tokens en CPU y 5 ms en GPU (PyTorch); en ONNX Runtime, 2,4 ms para 128 tokens en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| cbx-pii-extractor-4M | 4M | 7.999 tokens | 82,0% | 74,3% | 87,7% | Apache 2.0 | Hugging Face (safetensors, ONNX) |
| cbx-pii-extractor-17M | 17M | no disponible | 86,1% | 83,1% | 91,6% | Apache 2.0 | Hugging Face |
| PII-Tracer | 596M | no disponible | 86,9% | 82,0% | 92,5% | no disponible | no disponible |
| GLiNER2-PII | 205M | no disponible | 80,8% | 86,9% | 66,2% | no disponible | no disponible |
| Presidio (spaCy lg) | no disponible | no disponible | 82,4% | 85,8% | 64,7% | no disponible | no disponible |

El modelo de 4M es entre 4 y 150 veces más pequeño que las alternativas y entre 5 y 32 veces más rápido en GPU que PII-Tracer y GLiNER2-PII, a costa de una precisión inferior en mensajes de chat (74,3% frente a 82,0–86,9%). En documentos y en PII-TRACE se mantiene competitivo con Presidio y GLiNER2-PII pese a su tamaño mucho menor.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- La precisión en mensajes de chat es notablemente inferior a la de los modelos mayores de la familia (74,3% frente a 83,1% del 17M y 91,7% del 68M); la mayor parte de la pérdida se concentra en nombres dentro de mensajes.
- No etiqueta fechas distintas de la fecha de nacimiento de forma deliberada; esto reduce la puntuación en PII-TRACE pero evita falsos positivos en fechas genéricas.
- Riesgo de alucinación de spans: aunque la tasa de falsos positivos sobre texto sin PII es baja (0,08 por 1.000 caracteres), el modelo puede marcar valores incorrectos o perder entidades en textos con formatos atípicos.
- La carga con `AutoModel` estándar no funciona debido a la compresión de la tabla de embeddings; es obligatorio usar el `pii.py` del repositorio o el modelo ONNX.
- El modelo ONNX usa el operador fusionado `com.microsoft.MultiHeadAttention`; otros runtimes ONNX pueden no cargarlo.
- Para fijar la versión es necesario usar `--revision v0.3`; el autor advierte de que la versión actual es la v0.3.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las implicaciones de privacidad del tratamiento de datos personales en cada jurisdicción.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso; su único cometido es el etiquetado de tokens.
- En producción, conviene validar el rendimiento con datos propios, ya que los benchmarks publicados son de dominios concretos (documentos de negocio, chat y conversaciones) y pueden no reflejar la distribución real de cada aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-4M
- Modelo base (17M): https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Versión 32M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-32M
- Versión 68M: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-68M
- Paper de referencia (arXiv 2507.11412): https://arxiv.org/abs/2507.11412
