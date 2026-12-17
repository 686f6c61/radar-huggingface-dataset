# ChertaS2/RippleScribe-GigaAM-Multilingual-v2

## Resumen

RippleScribe-GigaAM-Multilingual-v2 es un paquete de conversiones comunitarias del modelo de reconocimiento automatico del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por Giga (ai-sage) y publicado en Hugging Face bajo el identificador ChertaS2/RippleScribe-GigaAM-Multilingual-v2. No se trata de un fine-tuning: son exportaciones de los pesos originales a dos formatos de ejecucion local (GGUF y MLX) para transcripcion offline, sin reentrenamiento ni datos nuevos de voz.

El modelo base es un sistema ASR de arquitectura encoder-predictor con decodificacion RNN-T (transducer), con 776 millones de parametros y soporte para 23 idiomas, incluyendo un preset bilingue ruso-ingles. La relevancia de esta conversion radica en que permite ejecutar el modelo en Apple Silicon mediante MLX y en entornos con transcribe.cpp mediante GGUF, con cuantizacion Q8_0, eliminando la dependencia de servicios en la nube y facilitando el despliegue local en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-predictor con decodificacion RNN-T (transducer) |
| Parametros totales | 776.083.099 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (maximo 25 segundos de audio por llamada en MLX) |
| Tipos de cuantizacion | Q8_0 (GGUF); cuantizacion 8-bit group-64 en capas lineales del encoder (MLX) |
| Idiomas soportados | 23: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt, mas preset ru-en |
| Licencia | MIT |
| Formato de pesos | GGUF (827.548.832 bytes) y MLX pack (857.774.388 bytes) |

## Arquitectura y entrenamiento

El modelo base GigaAM Multilingual v2 emplea una arquitectura de tipo transducer RNN-T compuesta por un encoder de audio que procesa PCM mono a 16 kHz y un predictor que genera tokens de forma autorregresiva con estados ocultos y de celda (dimension 320). La decodificacion es greedy RNN-T: se avanza en blank y se actualiza el predictor en tokens no blank, respetando el limite de simbolos por paso definido en los metadatos. El acondicionamiento por idioma se realiza mediante embeddings de idioma; el preset ruso-ingles usa la media aritmetica de los embeddings originales de ruso e ingles.

Ambas exportaciones son de contexto completo, no checkpoints nativos de streaming. La conversion a MLX se realizo desde los pesos originales (no por recuantizacion desde GGUF) y utiliza cuantizacion 8-bit group-64 en las capas lineales elegibles del encoder, manteniendo en punto flotante el acondicionamiento de idioma y la decodificacion RNN-T. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 23 idiomas.
- Deteccion automatica de idioma (slot Auto) y seleccion manual de idioma.
- Preset bilingue ruso-ingles (ru-en) para habla con code-switching.
- Procesamiento de audio mono a 16 kHz en formato PCM.
- Decodificacion RNN-T greedy con limite de simbolos configurable.
- Ejecucion offline en Apple Silicon (MLX) y en transcribe.cpp (GGUF).
- No realiza traduccion, identificacion de hablante ni correccion gramatical.

## Casos de uso

- Transcripcion offline en macOS: usar el paquete MLX con `mlx.core.import_function` para transcribir clips de hasta 25 segundos en Apple Silicon sin conexion a internet, aprovechando la cuantizacion 8-bit del encoder para reducir memoria.
- Subtitulado de contenido en ruso e ingles: emplear el preset `ru-en` para videos con habla mixta, pasando `--language ru-en` al CLI de transcribe.cpp.
- Procesamiento por lotes en servidores Linux: integrar el GGUF Q8_0 en pipelines con transcribe.cpp para transcribir archivos WAV de 16 kHz en entornos sin GPU dedicada.
- Aplicaciones de accesibilidad: transcripcion local de audio en tiempo casi real (por bloques de 25 segundos) para generar subtitulos en aplicaciones de escritorio.
- Archivado y busqueda de audio: transcribir grabaciones historicas en cualquiera de los 23 idiomas soportados y almacenar el texto para indexacion y busqueda.
- Prototipado de asistentes de voz: usar la API de funcion exportada en MLX (encoder, predictor, score) para construir decodificadores personalizados o experimentar con estrategias de decodificacion alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones sinteticas pequenas no constituyen un benchmark de precision sobre habla bilingue espontanea y que otros idiomas y hardware no han sido evaluados exhaustivamente.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,8 GB para los pesos en Q8_0 (GGUF) o MLX pack; el consumo real depende del runtime y del buffer de audio.
- GPU recomendadas: Apple Silicon (MLX 0.32.5, funciones exportadas); para GGUF, cualquier CPU o GPU soportada por transcribe.cpp v0.6.0.
- Cabe en GPU de consumo: si, en equipos Apple Silicon y en GPUs con al menos 1-2 GB de memoria libre; no se especifican modelos concretos de GPU NVIDIA.
- Opciones de despliegue: transcribe.cpp v0.6.0 (GGUF) y MLX 0.32.5 (Apple Silicon). No es compatible con MLX-LM ni se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La serializacion de funciones MLX es experimental y puede no funcionar con otras versiones del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RippleScribe-GigaAM-Multilingual-v2 | 776 M | 25 s por llamada (MLX) | 23 + preset ru-en | MIT | GGUF y MLX |
| GigaAM Multilingual v2 (base) | 776 M | No disponible | 23 | MIT | Pesos originales |
| gigaam-multilingual-v2-ruen-e2e-rnnt-gguf (egorsok) | No disponible | No disponible | RU-EN | No disponible | GGUF |

La comparativa se limita a variantes del mismo modelo base, ya que no se proporcionan datos de otros sistemas ASR comparables en la informacion disponible.

## Limitaciones y advertencias

- Son exportaciones de contexto completo, no checkpoints nativos de streaming; la transcripcion en tiempo real requiere trocear el audio.
- La tarea es transcripcion, no traduccion, identificacion de hablante ni correccion gramatical.
- El acondicionamiento de idioma puede omitir nombres propios, alterar terminaciones gramaticales, transliterar terminos o reconocer mal abreviaturas.
- El preset `ru-en` usa la media de embeddings de idioma, no una instruccion de traduccion ni una proporcion requerida de palabras habladas.
- La serializacion de funciones MLX es experimental y puede fallar con versiones distintas de 0.32.5.
- El GGUF no es una aplicacion de escritorio para Windows o Linux; requiere un runtime compatible (transcribe.cpp v0.6.0).
- Otros idiomas y hardware no han sido evaluados exhaustivamente; se recomienda verificacion manual de textos importantes.
- Licencia MIT, permisiva para uso comercial, pero sin aval implicito del autor original (Giga).

## Enlaces

- Hugging Face: https://huggingface.co/ChertaS2/RippleScribe-GigaAM-Multilingual-v2
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8
- transcribe.cpp v0.6.0: https://github.com/handy-computer/transcribe.cpp/tree/v0.6.0
- transcribe.cpp (conversion): https://github.com/handy-computer/transcribe.cpp/tree/fcdf11ce393741db1bf7a84c9d3b6d74c6684866
- mlx-gigaam: https://github.com/vanch007/mlx-gigaam/tree/9ec63aa9f06b3228aac4fc4a1ab75a9e4cbddb41
- Apple MLX: https://github.com/ml-explore/mlx
- Conversion comunitaria previa RU-EN: https://huggingface.co/egorsok/gigaam-multilingual-v2-ruen-e2e-rnnt-gguf
