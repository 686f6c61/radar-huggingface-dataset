# AndriiTretiakov/gigaam-v4

## Resumen

AndriiTretiakov/gigaam-v4 es una conversión no oficial a Core ML del modelo de reconocimiento automático del habla GigaAM v4, desarrollado originalmente por SberDevices (ai-sage). El paquete está pensado para ejecutar transcripción de voz en dispositivos Apple (iOS 16 o superior y macOS) sin conexión a la nube, aprovechando la aceleración de Neural Engine y GPU mediante el formato `.mlmodelc` que genera `coremltools`.

El modelo base reconoce voz en ruso e inglés y se distribuye bajo licencia MIT. Esta conversión concreta extrae el encoder cuantizado a int8 con entradas de 64 coeficientes mel y ventanas fijas de 30 segundos, dejando el decodificador en float32. El repositorio ocupa 0,2 GB y está compuesto por un archivo `gigaam-v4.zip` con todos los artefactos listos para integrarse en proyectos Xcode.

Su relevancia radica en permitir ASR de calidad sobre hardware Apple sin depender de servicios externos, algo crítico para aplicaciones de accesibilidad, notas de voz o dictado en entornos con privacidad estricta o sin red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GigaAM v4; la conversión usa encoder + red conjunta de decodificación en Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30 segundos (entrada `features` de forma [1, 64, 2999]) |
| Tipos de cuantizacion | Encoder en int8; decoder/prediction/joint en float32 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc`, `.bin`); empaquetado en ZIP |

## Arquitectura y entrenamiento

El modelo base GigaAM v4 es un sistema de reconocimiento automático del habla orientado a ruso e inglés, desarrollado por ai-sage (SberDevices). La conversión disponible extrae el encoder en formato Core ML con pesos cuantizados a int8, más un `decoder.bin` en float32 que contiene las redes de predicción y conjunta (joint network). La entrada esperada es un tensor de features mel [1, 64, 2999] con máscara `valid` [1, 2999], indicando sonido (1) o padding (0), y la salida es el tensor `encoded` [1, 750, 320].

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni innovaciones técnicas concretas del modelo base. La conversión toma la revisión `9fe3ebf50c9e0cce5eed60d546938632238b6a96` de los pesos originales y no introduce cambios arquitectónicos más allá de la cuantización del encoder a int8 y el empaquetado para Core ML.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés.
- Procesamiento offline en dispositivos Apple (iOS 16+, macOS) mediante Core ML.
- Entrada de audio segmentado en ventanas de 30 segundos con máscara de padding.
- Salida codificada (encoded) lista para ser alimentada por el decodificador con red conjunta incluida.
- Integración con Neural Engine y GPU de Apple para inferencia acelerada.
- No se reportan capacidades de traducción, diarización, detección de emociones ni tool calling.

## Casos de uso

- Dictado offline en apps de iOS: el modelo puede transcribir notas de voz localmente sin enviar audio a servidores, usando la ventana de 30 segundos para procesar fragmentos secuenciales de la grabación.
- Subtitulado en tiempo casi real de vídeos en macOS: la ventana fija de 30 s y el empaquetado Core ML permiten encadenar bloques de audio con solapamiento para generar transcripciones en ruso o inglés.
- Asistentes de voz para accesibilidad: usuarios con discapacidad motora pueden dictar comandos o texto en apps nativas, evitando latencia de red y problemas de privacidad.
- Transcripción de reuniones en entornos sin red: el modelo se ejecuta en el dispositivo, ideal para organismos con requisitos de confidencialidad que no pueden usar servicios en la nube.
- Aplicaciones de atención al cliente en iOS: transcripción de llamadas o mensajes de voz grabados por el usuario, con el encoder int8 para minimizar uso de memoria en dispositivos con 4-6 GB de RAM.
- Procesamiento por lotes en macOS para pipelines de datos: transcripción de archivos de audio almacenados usando Core ML con GPU o Neural Engine para acelerar el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo pesa 0,2 GB comprimido; el encoder int8 y decoder float32 ocupan una fracción de ese tamaño en memoria tras la carga. Estimación orientativa: menos de 1 GB de RAM en ejecución.
- Dispositivos compatibles: iPhone/iPad con iOS 16 o superior, Mac con macOS 13 o superior (requisito implícito de Core ML moderno).
- No requiere GPU de escritorio (A100, H100, RTX) puesto que está empaquetado para Core ML; en Mac se puede ejecutar sobre Neural Engine y GPU integrada Apple Silicon.
- No cabe en CUDA/ROCm sin reconvertir; requiere herramienta adicional para llevar el modelo a GGUF, ONNX u otro formato.
- Despliegue: inclusión directa del `.mlmodelc` en proyectos Xcode / Swift; interoperable con Core ML Tools, Vision y AVFoundation.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip (M1/M2/M3, A15/A16/A17, etc.) y del uso de Neural Engine vs CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v4 (esta conversion Core ML) | No disponible | Ventana 30 s | ru, en | MIT | Core ML |
| Whisper pequeño/medio (OpenAI) | 244M/769M | 30 s | 99 idiomas | MIT | PyTorch, GGUF, Core ML |
| Whisper large-v3 (OpenAI) | 1550M | 30 s | 99 idiomas | MIT | PyTorch, GGUF, Core ML |
| Vosk Russian small | ~40-50M | Streaming | ru | Apache 2.0 | ONNX/Kaldi |

El modelo de esta ficha se diferencia por ser una conversión optimizada para Apple con encoder int8, mientras que Whisper ofrece cobertura multilingüe amplia y Vosk se centra en streaming de bajo consumo. La comparación de rendimiento cuantitativo no está disponible.

## Limitaciones y advertencias

- Conversión no oficial: el autor no es el desarrollador original (SberDevices / ai-sage); el comportamiento puede diferir del modelo base publicado.
- Solo ruso e inglés; no se ha verificado calidad en otros idiomas.
- Ventana fija de 30 segundos; los audios más largos deben trocearse y ensamblarse manualmente, con riesgo de errores en los bordes y pérdida de palabras entre fragmentos.
- La cuantización int8 del encoder puede degradar ligeramente la precisión respecto a los pesos originales en float32/float16.
- Sin información sobre sesgos ni calidad medida en benchmarks; no hay garantía de exactitud en dominios específicos (acentos fuertes, ruido, jerga técnica).
- Requiere iOS 16+ o macOS moderno; no es utilizable en Linux ni Windows sin conversión adicional.
- La licencia MIT permite uso comercial, pero al derivar de un modelo base conviene revisar también las condiciones de `ai-sage/GigaAM-v4` en su repositorio original.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni evidencia pública de calidad de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/AndriiTretiakov/gigaam-v4
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Revisión de pesos usada: `9fe3ebf50c9e0cce5eed60d546938632238b6a96` (referenciada en la model card)
- SHA-256 del archivo `gigaam-v4.zip`: `bb5c6b283df6e663b4b085f6934916c4f029930acfba79041a99061045506683`
- Documentación de Core ML (Apple): no disponible en la búsqueda
