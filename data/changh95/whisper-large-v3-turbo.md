# changh95/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por OpenAI, del que changh95 publica un port de inferencia optimizado para hardware Tenstorrent p150. El modelo transcribe audio en 100 idiomas, detecta el idioma de la locucion y devuelve marcas de tiempo a nivel de segmento y de palabra. La arquitectura es la de Whisper large-v3 con el decodificador podado de 32 a 4 capas y reentrenado, lo que reduce el coste de decodificacion manteniendo la calidad del encoder.

El repositorio no contiene pesos nuevos: los pesos son los originales de OpenAI (descargados desde `openai/whisper-large-v3-turbo`, revision `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`), y lo que aporta el autor es el empaquetado para ejecutar el modelo sobre un chip Tenstorrent p150 mediante grafos tt-nn trazados y un megakernel de decodificacion. El interes practico esta en la latencia de decodificacion reportada: 0,85 ms por token en el perfil `turbo`, con un servidor HTTP compatible con la API de transcripciones de OpenAI.

El modelo tiene 809 M parametros, procesa ventanas de 30 s sobre un espectrograma log-mel de 128 bins y usa un vocabulario de 51866 tokens. La licencia es Apache 2.0. Es relevante para quienes despliegan ASR de baja latencia sobre aceleradores Tenstorrent en lugar de GPU convencionales, y como referencia de portabilidad de un modelo de OpenAI a un backend no CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper); encoder de 32 capas, decodificador de 4 capas |
| Parametros totales | 809 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (1500 frames de encoder, ancho 1280); audio mas largo mediante algoritmo secuencial de long-form |
| Tipos de cuantizacion | bfp8 (perfil `turbo`), bf16 (perfil `accurate`); no se documentan otras |
| Idiomas soportados | 100 idiomas (transcripcion y traduccion al ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos originales de OpenAI descargados en tiempo de ejecucion; streams de pesos empaquetados para el megakernel (0,17 GB en `turbo`, 0,32 GB en `accurate`); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Whisper. El encoder aplica dos convoluciones sobre un espectrograma log-mel de 128 bins de una ventana de 30 s, seguido de 32 capas transformer que producen 1500 frames de ancho 1280. El decodificador consta de 4 capas que atienden a los frames del encoder y generan tokens sobre un vocabulario de 51866 entradas; la capa de salida esta atada (tied) a la proyeccion de tokens. Respecto a large-v3, el decodificador se poda de 32 a 4 capas y se reentrena, lo que reduce el coste por token decodificado.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se recogen en la informacion disponible; la model card remite a la model card original de OpenAI y al paper 2212.04356. La innovacion tecnica del port es de despliegue: el encoder, las claves y valores de cross-attention y el prefill del prompt se ejecutan en el dispositivo como grafos tt-nn trazados, y cada token decodificado es un lanzamiento de un megakernel que reparte las 4 capas y la capa de salida atada en 40 cores (self-attention en 20 cores, cross-attention en 20 cores), con decodificacion greedy o muestreo y regla de parada en el dispositivo. La decodificacion de audio, el remuestreo, el log-mel y las reglas de timestamps se ejecutan en la CPU host. El paquete incluye la extraccion de caracteristicas de referencia y las reglas de decodificacion oficiales: tokens suprimidos, reglas de timestamp, identificacion de idioma, fallback de temperatura con umbrales de ratio de compresion, log-probabilidad y no-speech, y timestamps de palabra a partir de las cabezas de alineamiento.

## Capacidades

- Transcripcion de voz a texto en 100 idiomas, con deteccion automatica del idioma.
- Traduccion de audio al ingles mediante el endpoint `/v1/audio/translations` (task=translate).
- Marcas de tiempo a nivel de segmento y de palabra (response_format `verbose_json` con `timestamp_granularities[]=word`).
- Salida en formatos de texto y subtitulos (incluido `srt`).
- Streaming de salida mediante SSE (`stream=true`) y ruta de entrada en streaming para audio continuo.
- Procesamiento de audio en WAV, FLAC, OGG y MP3, a cualquier frecuencia de muestreo, mono o multicanal (los canales se promedian y se remuestrea a 16 kHz), o PCM crudo de 16 bits o float.
- Decodificacion greedy o con muestreo, con fallback de temperatura y umbrales de compresion, log-probabilidad y no-speech.
- No es un modelo de chat: expone su propio servidor HTTP, no una API de chat compatible con OpenAI.

## Casos de uso

- Transcripcion de ficheros y generacion de subtitulos: el modelo produce SRT y marcas de tiempo de segmento o de palabra, adecuado para pipelines de subtitulado que necesitan alineacion fina con el audio.
- Subtitulado con timestamps de palabra: util para sincronizacion de karaoke, busqueda dentro de audio o resaltado de la palabra activa en reproductores, gracias a las cabezas de alineamiento.
- Subtitulado en directo y captioning en vivo: la ruta de entrada en streaming y la salida SSE permiten emitir texto incremental sobre audio capturado en continuo, con la latencia de decodificacion de 0,85 ms por token en el perfil `turbo`.
- Interfaces de voz: transcripcion de comandos o dictado en 100 idiomas con deteccion automatica de idioma, integrable mediante el cliente Python de OpenAI apuntando a `http://localhost:20000/v1`.
- Traduccion de audio al ingles: el endpoint de traducciones cubre escenarios de transcripcion de reuniones o medios en otros idiomas con salida en ingles.
- Procesamiento por lotes de archivos largos: el algoritmo secuencial de long-form permite transcribir audio de duracion superior a 30 s encadenando ventanas.
- Despliegue sobre aceleradores Tenstorrent: caso de uso de portabilidad, para entornos que ya operan hardware p150 y quieren evitar GPU CUDA manteniendo un servidor compatible con la API de transcripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de latencia de decodificacion por perfil:

| Perfil | Precision de pesos | Latencia por token |
|---|---|---|
| `turbo` (por defecto) | bfp8 | 0,85 ms |
| `accurate` | bf16 | 1,1 ms |
| `ttnn` | bfp8 (decoder todo tt-nn) | 3,3-4,2 ms |

## Requisitos de hardware

- Hardware obligatorio: una Tarjeta Tenstorrent p150 (perfil de malla P150), un modelo de un solo dispositivo.
- Espacio en disco: aproximadamente 1,6 GB para el checkpoint descargado en la cache de Hugging Face, 0,17 GB (`turbo`) o 0,32 GB (`accurate`) para los streams de pesos empaquetados del megakernel y espacio adicional para la cache de kernels compilados y la imagen de contenedor.
- No se especifica VRAM ni memoria del dispositivo en la informacion disponible; el modelo se ejecuta sobre el acelerador p150, no sobre GPU.
- Requisitos de software: CLI de Tenstorrent (`uv tool install tenstorrent`) y Docker. Alternativa sin CLI: `tt-model serve changh95/whisper-large-v3-turbo`.
- Despliegue: servidor HTTP propio del modelo en el puerto 20000 (o el siguiente libre), con endpoints compatibles con la API de transcripciones y traducciones de OpenAI; la primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el backend es tt-nn sobre Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| whisper-large-v3-turbo (este port) | 809 M | ventana de 30 s | Apache 2.0 | Tenstorrent p150 |
| openai/whisper-large-v3-turbo (original) | 809 M | ventana de 30 s | Apache 2.0 | GPU CUDA / CPU |
| openai/whisper-large-v3 | 1550 M | ventana de 30 s | Apache 2.0 | GPU CUDA / CPU |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que no se puede contrastar calidad de transcripcion ni WER entre ellos.

## Limitaciones y advertencias

- Es un port de terceros: no esta afiliado ni respaldado por OpenAI; los pesos son los originales y los detalles de entrenamiento deben consultarse en la model card original.
- El servidor expone la API propia del modelo, no una API de chat compatible con OpenAI; solo los endpoints de transcripciones y traducciones siguen el esquema de OpenAI.
- La ventana nativa es de 30 s; el audio mas largo depende del algoritmo secuencial de long-form, con el coste asociado.
- Solo se documentan dos precisiones de pesos (bfp8 y bf16); no hay cuantizaciones de 4 u 8 bits.
- El modelo esta atado al hardware Tenstorrent p150; no hay indicacion de que funcione en GPU o CPU convencionales a traves de este paquete.
- Riesgo de alucinacion inherente a los modelos ASR de Whisper, mitigado parcialmente por los umbrales de compresion, log-probabilidad y no-speech del fallback de temperatura.
- No se detallan sesgos conocidos ni limitaciones por idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del hardware y del runtime de Tenstorrent para produccion.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper: https://arxiv.org/abs/2212.04356
- Codigo de referencia: https://github.com/openai/whisper
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
