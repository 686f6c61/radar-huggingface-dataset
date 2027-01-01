# FarhadShabani/tinyasr-fa-onnx-int8

## Resumen

tinyasr-fa-onnx-int8 es una exportación cuantizada en INT8 a formato ONNX del modelo de reconocimiento automático del habla TinyASR de Telegram, especializada en persa (`fa`). Lo publica FarhadShabani como artefacto listo para inferencia local con ONNX Runtime, sin reentrenamiento adicional: parte de los pesos originales en float32 del checkpoint persa de TinyASR y aplica cuantización de 8 bits, reduciendo el tamaño resultante a 68 MB.

El modelo resuelve la transcripción de voz en persa en entornos donde no se dispone de GPU ni de servicios en la nube, ya que su tamaño permite ejecutarlo en CPU y en dispositivos con recursos limitados. Su relevancia práctica radica en que el pipeline es `automatic-speech-recognition`, la licencia Apache 2.0 permite uso comercial y el autor lo prepara específicamente para el proyecto Aria, una aplicación de transcripción local.

No se dispone de información pública sobre arquitectura interna, número de parámetros o longitud de contexto del modelo base en la documentación proporcionada; los datos disponibles se limitan al formato de exportación, la cuantización, el idioma y el tamaño del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TelegramMessenger/TinyASR, arquitectura no detallada en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | persa (`fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (5 ficheros que deben mantenerse en el mismo directorio) |

Otros datos del repositorio: pipeline `automatic-speech-recognition`, librería `onnx`, tamaño del repositorio 0,1 GB, tamaño del artefacto 68 MB, relación con el modelo base `quantized`.

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura del modelo base TinyASR (tipo de red, capas, mecanismo de atención ni datos de entrenamiento). Lo que sí consta es que esta versión es una exportación a ONNX con cuantización INT8 de los pesos originales en float32 del checkpoint persa de TelegramMessenger/TinyASR (referencia de commit `688bb321efd4609a4ff1378647faba0a6ce4e48e/checkpoints/float32/fa`), sin entrenamiento adicional.

El autor indica que la exportación incorpora ajustes para reducir palabras iniciales descartadas y comillas sueltas en la salida. No consta información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en persa (`fa`), con el pipeline `automatic-speech-recognition`.
- Inferencia local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Ejecución en CPU y en dispositivos con recursos limitados gracias al formato ONNX INT8 de 68 MB.
- Ajustes específicos para mitigar dos defectos de salida: pérdida de palabras al inicio de la transcripción y comillas sueltas.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; el modelo está etiquetado solo para persa.
- Modo de pensamiento, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción local de notas de voz en persa: el modelo convierte audio en texto íntegramente en el dispositivo, sin enviar grabaciones a servidores externos, lo que resulta adecuado para aplicaciones de mensajería con requisitos de privacidad.
- Subtitulado de reuniones y entrevistas en persa: con 68 MB en INT8 puede ejecutarse en CPU mientras se graba, permitiendo transcripciones en tiempo casi real en portátiles sin GPU.
- Integración en aplicaciones de escritorio y móviles: el formato ONNX Runtime está soportado en Windows, macOS, Linux, Android e iOS, lo que facilita empaquetar el modelo dentro de un cliente de mensajería o un asistente personal.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la inferencia en CPU con ONNX Runtime permite transcribir grandes volúmenes de grabaciones en infraestructura estándar.
- Accesibilidad para personas con discapacidad auditiva: la transcripción de audio en persa puede alimentar interfaces de texto en directo en aplicaciones educativas o de atención al público.
- Prototipado rápido de pipelines ASR: al ser un único artefacto ONNX de 68 MB descargable con `hf download`, sirve como base para experimentar con decodificación, puntuación o postprocesado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el artefacto INT8 de 68 MB ocupa menos de 1 GB de memoria, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles; el formato ONNX Runtime permite ejecución en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, CoreML), sin recomendaciones concretas del autor.
- Cabe en GPU de consumo: sí, por tamaño (68 MB), en cualquier GPU con soporte de ONNX Runtime, incluidas integradas.
- Opciones de despliegue: ONNX Runtime (principal), con APIs para Python, C++, C#, Java y JavaScript; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos ASR ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FarhadShabani/tinyasr-fa-onnx-int8 | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, ONNX |
| TelegramMessenger/TinyASR (base, checkpoint fa float32) | no disponible | no disponible | sin benchmarks publicados en la información disponible | Apache 2.0 | Hugging Face |
| Otras alternativas ASR en persa | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo base: esta versión es una cuantización INT8 del checkpoint float32 persa, por lo que reduce el tamaño a 68 MB a costa de la pérdida de precisión propia de la cuantización, e incorpora ajustes de postprocesado en la salida. No se dispone de datos para comparar con otros sistemas ASR en persa.

## Limitaciones y advertencias

- Solo soporta persa; no está etiquetado para otros idiomas.
- Al ser una cuantización INT8 de un modelo float32, puede degradar la precisión de transcripción respecto al original, aunque no se han publicado métricas (WER) que lo cuantifiquen.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario especializado; no hay información sobre el dominio de entrenamiento.
- El autor documenta defectos conocidos corregidos parcialmente: palabras iniciales descartadas y comillas sueltas; pueden persistir casos residuales.
- Requiere mantener los cinco ficheros del modelo en el mismo directorio; mover o renombrar ficheros puede romper la carga.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; el modelo base es de Telegram y debe conservarse la atribución correspondiente.
- No hay información sobre sesgos, latencia, consumo de memoria ni fiabilidad en producción; se recomienda validar con un conjunto propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarhadShabani/tinyasr-fa-onnx-int8
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint float32 persa del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/688bb321efd4609a4ff1378647faba0a6ce4e48e/checkpoints/float32/fa
- Proyecto Aria: https://github.com/Farhad-Shabani/aria
