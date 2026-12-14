# GarvinBhati/s1-extract-v2

## Resumen

s1-extract-v2 es un ajuste fino de Qwen3.5-9B especializado en extracción de información estructurada: recibe un contexto (documento, correo, transcripción), una pregunta y un esquema JSON, y devuelve directamente un único objeto JSON válido, sin texto de razonamiento. Lo desarrolla GarvinBhati y se publica bajo licencia Apache 2.0. Esta versión v2 es la variante cuantizada a FP8 del modelo original s1-extract, pensada para reducir latencia en entradas largas.

El modelo conserva los 8.953.803.264 parámetros del checkpoint base, pero se exportó en modo solo texto: se eliminaron el codificador de visión y la cabeza de predicción multi-token del Qwen3.5 original. La ventana de contexto configurada es de 262.144 tokens, aunque el autor solo ha validado entradas de hasta aproximadamente 127.000 tokens.

Su relevancia es acotada y muy específica: fue construido en un día para el Interfaze System One Extraction Challenge (Lossfunk, Bengaluru, 13 de diciembre de 2026) y no está pensado como asistente de propósito general. Resulta útil como referencia de cómo un LoRA pequeño sobre un modelo denso de ~9B puede especializarse en salida JSON estricta para pipelines de extracción documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, exportado solo texto; sin visión ni cabeza MTP) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; probado hasta ~127K |
| Tipos de cuantizacion | FP8 (compressed-tensors): pesos E4M3 por canal, activaciones dinámicas por token; `lm_head` en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. El ajuste se realizó mediante LoRA de rango 32 y alpha 64 sobre 2.500 ejemplos sintéticos de extracción: facturas, extractos bancarios, nóminas, correos, pedidos, llamadas de soporte y transcripciones de reuniones. Las respuestas del conjunto de entrenamiento se calcularon por código (totales, recuentos, diferencias de fechas), y el modelo se entrenó para responder directamente con el objeto JSON, sin texto de razonamiento previo. La pérdida se aplicó solo sobre los tokens de respuesta, una época, tasa de aprendizaje 1e-4, batch efectivo 16 y secuencias de hasta 24K tokens.

Tras el entrenamiento, el adaptador se fusionó con el modelo base y el checkpoint se exportó en modo solo texto, eliminando el codificador de visión y la cabeza de predicción multi-token, lo que deja los 8.953.803.264 parámetros finales. Posteriormente se cuantizó a FP8 sin entrenamiento adicional. La plantilla de chat desactiva el modo de razonamiento salvo que la petición incluya `enable_thinking: true`, y el autor recomienda temperatura 0.

## Capacidades

- Extracción de información estructurada: genera un único objeto JSON que cumple un esquema proporcionado por el usuario a partir de un contexto textual.
- Cálculo de valores derivados: totales, recuentos y diferencias de fechas, aprendidos de respuestas generadas por código durante el entrenamiento.
- Procesamiento de documentos largos: ventana configurada de 262.144 tokens, validada hasta ~127K.
- Salida directa sin razonamiento: responde con el JSON y nada más, lo que simplifica el parseo en producción.
- Compatibilidad con tooling de servicio: funciona con vLLM y con la API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional mediante `enable_thinking: true` en la petición.
- Sin capacidades multimodales: el codificador de visión fue eliminado en la exportación.

## Casos de uso

- Extracción de datos de facturas: enviar el texto de la factura junto con un esquema JSON (número, fecha, emisor, base imponible, IVA, total) y obtener el objeto listo para insertar en un ERP; el modelo fue entrenado específicamente con este tipo de documento.
- Procesamiento de extractos bancarios: extraer movimientos, saldos y fechas en un array JSON, aprovechando la ventana de contexto larga para documentos de decenas de miles de tokens.
- Digitalización de nóminas: obtener salario bruto, retenciones y periodos de liquidación con un esquema fijo, útil en pipelines de RR. HH. que necesitan salida tipada.
- Triaje de correos: clasificar y extraer campos (remitente, asunto, importe, fecha límite) de correos largos o hilos completos en una sola llamada gracias al contexto extendido.
- Análisis de transcripciones de llamadas de soporte: extraer motivos de contacto, resoluciones y datos del cliente; es el caso más débil según el autor, por lo que conviene validar la salida.
- Enriquecimiento de pedidos y tickets: convertir texto libre de pedidos o incidencias en JSON conforme a un esquema, integrándolo en un servicio vLLM con temperatura 0 para resultados deterministas.
- Preprocesado para pipelines RAG o ETL: normalizar documentos heterogéneos a JSON antes de indexarlos, reduciendo la necesidad de parsers ad hoc por formato.

## Benchmarks y rendimiento

| Conjunto | Precision en valores | Texto / Imagen / Audio | Global |
|---|---:|---|---:|
| Practice (130 casos, harness propio, H100) | 61,7 | 80,1 / 62,2 / 45,0 | 74,65 |

Notas de medición según el autor: 130 casos públicos de práctica del dataset `interfaze-ai/system-one-extraction`, evaluados con el evaluador SOB; columnas ponderadas como el leaderboard del reto (texto 0,148; imagen 0,668; audio 0,184); la columna global es una estimación local de la métrica Overall de siete componentes del leaderboard; vLLM 0.35, temperatura 0, `max_tokens` 2048, razonamiento desactivado, una petición a la vez en una RTX PRO 6000 salvo donde se indique. El autor advierte que diferencias de ~1 punto están dentro del ruido y que el conjunto de práctica es más fácil que el oculto del reto, especialmente en llamadas y reuniones.

Latencia en entradas largas (RTX PRO 6000): aproximadamente 8,35 s por petición de ~127K tokens en FP8 frente a 10,98 s en bf16 (1,31x más rápido), y unos 6,8 s a ~105K tokens.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 (~9 GB) más caché KV para contexto largo, se necesitan del orden de 20-40 GB para ventanas de 32K-128K; el cálculo exacto de caché KV no está disponible en la información proporcionada.
- GPU recomendadas: RTX PRO 6000 (usada por el autor para las mediciones), H100 (usada para el harness de evaluación), A100 80 GB para contextos máximos.
- GPU de consumo: los pesos FP8 caben en tarjetas de 16-24 GB (RTX 4090, RTX 5090) para contextos moderados; contextos de ~127K requieren más memoria por la caché KV.
- Despliegue: vLLM (`vllm serve GarvinBhati/s1-extract-v2 --max-model-len 131072`), con endpoint compatible con OpenAI; el formato compressed-tensors es compatible con transformers y vLLM. Soporte en llama.cpp u Ollama no disponible.
- Latencia y throughput: ~8,35 s por petición de ~127K tokens y ~6,8 s a ~105K en RTX PRO 6000, una petición a la vez; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1-extract-v2 (este) | 8,95B | 262.144 configurados, ~127K probados | Extracción JSON, solo texto, FP8 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible en la información proporcionada | Propósito general, multimodal original | no disponible en la información proporcionada | Hugging Face |
| s1-extract (v1) | 8,95B | igual que v2 | Extracción JSON, pesos sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible contrastar rendimiento numéricamente.

## Limitaciones y advertencias

- Modelo de un solo día de desarrollo para un reto concreto; no es un asistente de propósito general y su uso fuera de extracción estructurada no está validado.
- Punto más débil: transcripciones largas de llamadas y reuniones (precisión de 45,0 en audio en el conjunto de práctica).
- Riesgo de errores en valores calculados (totales, recuentos, diferencias de fechas) y en la completitud de arrays; el autor recomienda verificarlos antes de confiar en la salida.
- Contextos probados solo hasta ~127K tokens; entradas más largas están sin validar pese a la configuración de 262.144.
- Idiomas soportados no declarados; el comportamiento multilingüe no está documentado.
- Sesgos conocidos no documentados en la información disponible.
- Riesgo de alucinación en campos ausentes del contexto: al forzar salida JSON según esquema, puede rellenar valores no presentes; conviene validar contra el esquema y el documento fuente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-9B; conviene revisar las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-extract-v2
- Modelo original (v1): https://huggingface.co/GarvinBhati/s1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Evaluador SOB: https://github.com/InterfazeAI/sob
