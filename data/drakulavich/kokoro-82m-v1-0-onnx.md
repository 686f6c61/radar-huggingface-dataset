# drakulavich/Kokoro-82M-v1.0-ONNX

## Resumen

Kokoro-82M-v1.0-ONNX es una exportación a formato ONNX del modelo de síntesis de voz (TTS) Kokoro-82M v1.0, desarrollado originalmente por el equipo de Kokoro (hexgrad). Este repositorio concreto es un espejo mantenido por el usuario drakulavich para el proyecto kesha-voice-kit, que fija las descargas a una revisión concreta para evitar que los cambios en el repositorio original rompan su flujo de trabajo. El modelo convierte texto en audio con una calidad notable para su tamaño.

Con tan solo 82 millones de parámetros, Kokoro se posiciona como un modelo TTS de frontera en su rango de tamaño, ofreciendo una alternativa ligera y de código abierto (licencia Apache 2.0) frente a soluciones propietarias como ElevenLabs o modelos más pesados como XTTS-v2 o Bark. Su formato ONNX permite ejecutarlo en navegador, en CPU y en dispositivos con recursos limitados mediante ONNX Runtime, lo que lo hace especialmente atractivo para aplicaciones en producción con requisitos de latencia bajos y despliegue sencillo.

El modelo trabaja con fonemas como entrada (no texto crudo), por lo que requiere un paso previo de conversión de texto a fonemas mediante herramientas como Misaki. La longitud máxima de contexto es de 512 tokens, con 510 útiles tras reservar los tokens de padding. El repositorio incluye múltiples voces predefinidas (americanas femeninas y masculinas, entre otras) y varias cuantizaciones del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal (texto/fonemas a audio); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 82 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (510 utiles tras reservar tokens de padding) |
| Tipos de cuantizacion | fp32, fp16, q8, q4, q4f16, uint8, uint8f16, q8f16 (variantes ONNX: model.onnx, model_fp16.onnx, model_quantized.onnx, model_q8f16.onnx, model_uint8.onnx, model_uint8f16.onnx, model_q4.onnx, model_q4f16.onnx) |
| Idiomas soportados | No disponibles en la informacion proporcionada; las voces incluidas son de nacionalidad americana |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (varias precisiones) y ficheros de voces .bin (float32, shape (1, 256)) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismos de atencion, capas, etc.). Se sabe que es un modelo TTS de 82 millones de parametros que opera sobre secuencias de IDs de fonemas (vocabulario mapeado en el config.json del repositorio original hexgrad/Kokoro-82M) y produce audio a 24 kHz. La entrada incluye un vector de estilo (`style`/`ref_s`) de dimension 256 que se selecciona en funcion de la longitud de la secuencia de tokens y determina la voz y prosodia, junto con un parametro `speed` para controlar la velocidad del habla.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El pipeline de inferencia requiere convertir el texto a fonemas (por ejemplo con Misaki) y mapearlos a IDs segun el config.json del modelo original, tras lo cual el modelo ONNX genera la onda de audio.

## Capacidades

- Sintesis de voz (texto a audio) a partir de fonemas, con salida a 24 kHz.
- Multiples voces predefinidas: voces femeninas americanas (af_heart, af_alloy, af_aoede, af_bella, af_jessica, af_kore, af_nicole, af_nova, af_river, af_sarah, af_sky) y al menos una voz masculina americana (am_adam, am_echo), con ficheros de estilo por voz.
- Control de velocidad del habla mediante el parametro `speed`.
- Seleccion de voz y estilo mediante vectores de estilo de 256 dimensiones indexados por longitud de secuencia.
- Ejecucion en JavaScript (via kokoro-js) y en Python (via onnxruntime).
- Cuantizacion configurable (fp32, fp16, q8, q4, q4f16, uint8, etc.) para adaptar el modelo a distintos presupuestos de memoria.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues documentadas en la informacion proporcionada.

## Casos de uso

- Lectura de articulos y noticias en voz alta: el modelo convierte texto a fonemas con Misaki y genera audio a 24 kHz; su tamano de 82M permite ejecutarlo en CPU o en el navegador con kokoro-js, ideal para funciones de "escuchar articulo" en webs y apps.
- Asistentes de voz en aplicaciones de escritorio: integrar el modelo ONNX con ONNX Runtime en una app de escritorio para respuestas habladas de baja latencia, aprovechando las cuantizaciones q8 o q4 para reducir el uso de memoria.
- Generacion de audiolibros y narraciones: usar distintas voces (af_heart, af_bella, am_adam, etc.) para narrar capitulos por lotes; la ventana de 512 tokens obliga a trocear el texto en fragmentos, lo que es adecuado para narracion por parrafos.
- Accesibilidad en interfaces web: sintetizar respuestas de chatbots o mensajes de interfaz en el cliente con kokoro-js (WASM/WebGPU), sin enviar texto a servidores externos, usando la cuantizacion q8 o q4.
- Prototipado de productos de voz: al ser Apache 2.0 y ejecutable en Python con onnxruntime, sirve para validar ideas de productos TTS (IVR, avisos, podcasts generados) antes de invertir en modelos comerciales.
- Sistemas embebidos y edge computing: con 82M de parametros y cuantizacion uint8/q4, el modelo cabe en dispositivos con poca RAM; se puede desplegar en Raspberry Pi o similar para avisos hablados locales sin conexion.
- Pruebas de doblaje y previsualizacion: generar borradores de locucion con varias voces para elegir tono y velocidad antes de una grabacion profesional, ajustando el parametro `speed`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo tiene 82M de parametros; en fp32 ocupa aproximadamente 328 MB de pesos, en fp16 unos 164 MB, en q8 unos 82 MB y en q4 unos 41 MB (estimacion basada en el numero de parametros; no confirmada en la informacion proporcionada). A esto hay que sumar el consumo de ONNX Runtime y los buffers de audio.
- GPU recomendadas: no se especifican en la informacion; al ser un modelo pequeno y en formato ONNX, es adecuado para ejecucion en CPU y en GPUs consumer (RTX 3060, RTX 4090, etc.) mediante ONNX Runtime con proveedor CUDA o DirectML.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU y en navegador (kokoro-js).
- Opciones de despliegue: ONNX Runtime (Python), kokoro-js (JavaScript/NPM, con soporte de cuantizaciones fp32, fp16, q8, q4, q4f16), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-v1.0-ONNX (este) | 82M | 512 tokens (510 utiles) | Apache 2.0 | ONNX (multiples cuantizaciones) | TTS ligero, ejecutable en navegador y CPU; requiere texto a fonemas previo |
| XTTS-v2 (Coqui) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible | TTS multilingue con clonacion de voz; comparativa no basada en datos de esta busqueda |
| Bark (Suno) | No disponible en la informacion | No disponible | No disponible | No disponible | TTS generativo con expresividad; comparativa no basada en datos de esta busqueda |

Nota: los datos de XTTS-v2 y Bark no provienen de la informacion proporcionada en esta busqueda y deben verificarse antes de usarse; la comparativa se ofrece solo como orientacion de categoria.

## Limitaciones y advertencias

- El modelo no procesa texto directamente: requiere un paso previo de conversion a fonemas (Misaki u equivalente) y el mapeo de fonemas a IDs segun el config.json del modelo original; un pipeline incorrecto produce audio defectuoso.
- Longitud maxima de 512 tokens (510 utiles): textos largos deben trocearse, lo que puede introducir cortes en la prosodia entre fragmentos.
- El repositorio es un espejo de terceros (drakulavich) con solo los ficheros que usa kesha-voice-kit; puede no contener el conjunto completo de artefactos del repositorio original onnx-community/Kokoro-82M-v1.0-ONNX.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay benchmarks publicados en la informacion disponible.
- Idiomas soportados no documentados; las voces incluidas son americanas, por lo que la calidad en otros idiomas o acentos no esta garantizada.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos; el espejo mantiene la licencia del original.
- El repo figura con 0 descargas y 0 likes y un tamano de 0.0 GB en los metadatos, lo que sugiere que los metadatos pueden estar incompletos; verificar la integridad de los ficheros antes de usarlo en produccion.
- Para produccion, fijar la revision concreta (como hace el autor con 1939ad2a8e416c0acfeecc08a694d14ef25f2231) para evitar cambios inesperados en el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/Kokoro-82M-v1.0-ONNX
- Repositorio original (upstream): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de referencia: https://github.com/drakulavich/kesha-voice-kit/issues/1740
- Modelo Kokoro-82M original (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Config del modelo original (mapeo de fonemas a IDs): https://huggingface.co/hexgrad/Kokoro-82M/blob/785407d1adfa7ae8fbef8ffd85f34ca127da3039/config.json
- Libreria kokoro-js (NPM): https://npmjs.com/package/kokoro-js
- Misaki (texto a fonemas): https://github.com/hexgrad/misaki
