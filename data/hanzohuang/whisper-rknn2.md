# HanzoHuang/Whisper-RKNN2

## Resumen

Whisper-RKNN2 es una exportación del modelo openai/whisper-base a formato RKNN2, preparada por HanzoHuang para ejecutar reconocimiento automático de voz (ASR) sobre los NPU de los SoC Rockchip RK3576 y RK3588. El paquete incluye los grafos `encoder.rknn` y `decoder.rknn` compilados con RKNN Toolkit2 2.3.2 y pensados para RKNN Runtime 2.3.2, junto con los ficheros auxiliares `mel_80_filters.txt` y `vocab_zh.txt`.

El modelo hereda la arquitectura encoder-decoder Transformer de Whisper Base de OpenAI (alrededor de 74 millones de parámetros, ventana de audio de 30 segundos en el modelo original) y se distribuye como un bundle de unos 200 MiB específico para cada placa. Su relevancia práctica está en habilitar transcripción local en inglés y mandarín sobre hardware embebido ARM64 con NPU, sin GPU ni conexión a la nube, mediante el servicio RK Speech, que acepta peticiones de hasta 20 segundos en WAV PCM de 8 a 48 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base de OpenAI), exportado a RKNN2 para NPU Rockchip |
| Parametros totales | no disponible en la ficha; el modelo base openai/whisper-base ronda 74 millones de parámetros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de audio de hasta 20 segundos por petición en RK Speech (modelo base Whisper: ventana de 30 segundos) |
| Tipos de cuantizacion | no disponible (grafos RKNN precompilados; no se detalla el esquema de cuantización) |
| Idiomas soportados | inglés y mandarín (`en`, `zh`); el idioma se fija explícitamente en la petición, con inglés por defecto |
| Licencia | MIT (Whisper) y Apache 2.0 para la exportación de Rockchip Model Zoo |
| Formato de pesos | RKNN (`.rknn` para encoder y decoder) |

## Arquitectura y entrenamiento

Se trata de un ASR encoder-decoder de tipo Transformer: el encoder procesa el espectrograma mel y el decoder genera tokens de transcripción de forma autorregresiva usando un token de idioma explícito. La exportación se apoya en el flujo de conversión del Rockchip Model Zoo (commit `837db8e992815ff8647eadb709f07067f4bc3a71`, Apache 2.0) y se compila con RKNN Toolkit2 2.3.2 para ejecutarse con RKNN Runtime 2.3.2 en los NPU de RK3576 y RK3588.

No se publican detalles sobre datos de entrenamiento propios, ajuste fino ni técnicas de optimización posteriores; el groso del comportamiento proviene del modelo original de OpenAI. La innovación de esta ficha no está en el entrenamiento, sino en el empaquetado para inferencia en NPU: se separan encoder y decoder en grafos RKNN, se mantienen los ficheros `mel_80_filters.txt` y `vocab_zh.txt` junto a los grafos (incluso en inglés) y se ofrecen bundles independientes por SoC (203.9 MiB para RK3576 y 196.0 MiB para RK3588), que no son intercambiables aunque compartan nombres de fichero.

## Capacidades

- Transcripción de voz a texto en inglés y mandarín con un token de idioma explícito.
- Entrada de audio WAV PCM de 16 bits (mono o estéreo) a 8-48 kHz; el servicio mezcla estéreo a mono y remuestrea a 16 kHz.
- Peticiones de hasta 20 segundos por llamada; el endpoint devuelve JSON con el campo `text` y sin marcas de tiempo.
- Interfaz HTTP compatible con `/v1/audio/transcriptions` y endpoint de salud `/healthz`, además de interfaz web en el navegador.
- Ejecución 100% local en NPU Rockchip, sin GPU dedicada ni dependencia de nube.
- No soporta traducción, diarización ni detección automática de idioma (el idioma se indica manualmente).
- No dispone de tool calling, capacidades de agente ni razonamiento multimodal.

## Casos de uso

- Asistentes de voz embebidos en inglés o mandarín: sobre una placa RK3588 se puede desplegar en local un endpoint HTTP compatible con el formato de transcripción de la API de OpenAI y consumirlo desde una aplicación de voz sin salida a internet.
- Subtitulado de notas de voz cortas en dispositivos IoT: el límite de 20 segundos encaja con mensajes breves de interfaz, donde el modelo transcribe directamente en la NPU con un consumo energético bajo.
- Transcripción de mandarín en dispositivos industriales o de seguridad: gracias a la licencia MIT y a la ejecución totalmente local, el modelo puede procesar audio que no debe salir del entorno, configurando `language=zh`.
- Prototipos y demos con contenedores Docker: las imágenes `ghcr.io/hanzo-huang/rk-speech/whisper-base:rk3576` y `:rk3588` permiten levantar la transcripción en minutos y exponerla en `127.0.0.1:8081`.
- Integración en pipelines de datos de voz de bajo coste: el servicio expone una API estándar que permite lanzar peticiones mediante `curl` y almacenar el JSON resultante en un sistema de gestión de datos.
- Evaluación de soluciones ASR embebidas: el modelo sirve como base para comparar en hardware real la latencia y el uso de NPU frente a soluciones basadas en CPU o GPU en periferia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las comprobaciones del autor son funcionales (arranque, acceso por navegador y API, transcripción en inglés y mandarín y cumplimiento del límite de 20 segundos); no se informa de WER ni de factor de tiempo real (RTF).

## Requisitos de hardware

- NPU Rockchip RK3576 o RK3588; los bundles no son intercambiables entre SoC aunque compartan nombre de fichero.
- Bundle de 203.9 MiB (RK3576) o 196.0 MiB (RK3588) más los ficheros auxiliares `mel_80_filters.txt` y `vocab_zh.txt`.
- No requiere GPU dedicada; la ejecución se apoya en los nodos `/dev/dri` del dispositivo, con contenedor en modo privilegiado.
- El modelo base Whisper Base (~74 millones de parámetros) podría ejecutarse en GPU de consumo en otras cuantizaciones (por ejemplo, GGUF con llama.cpp), pero esta ficha no aporta paquetes ni cifras para ese escenario.
- Despliegue: imágenes Docker de RK Speech; para compilar desde código fuente se usa el selector `whisper/base` con el `--soc` correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-RKNN2 (esta ficha) | ~74 M (base) | Hasta 20 s en RK Speech (base: 30 s) | En, zh | MIT + Apache 2.0 (exportación) | Hugging Face, imágenes Docker de RK Speech |
| openai/whisper-base | 74 M | 30 s | Multilingüe | MIT | Hugging Face, PyTorch/Transformers |
| Rockchip Model Zoo (exportaciones Whisper) | Depende del modelo | 30 s | Multilingüe | Apache 2.0 (exportación) | Repositorio de Rockchip |
| Otros ASR locales para ARM (p. ej. Vosk) | Tamaños variables | No disponible | Varios | No disponible en esta ficha | No disponible en esta ficha |

## Limitaciones y advertencias

- El idioma no se detecta automáticamente: si se deja `language=en` por defecto con audio en mandarín, la salida será incorrecta; hay que fijar `language=zh`.
- El endpoint no devuelve marcas de tiempo, lo que limita el uso para subtitulado con sincronización fina.
- No hay datos publicados de WER ni de rendimiento; las pruebas del autor son meramente funcionales.
- La API no tiene autenticación y las instrucciones recomiendan enlazarla solo a `127.0.0.1`; exponerla en red requiere medidas adicionales.
- Los bundles son específicos del SoC: usar el grafo de RK3576 en RK3588 o viceversa no está soportado.
- El contenedor exige acceso privilegiado a los dispositivos `/dev/dri`, con implicaciones de seguridad.
- La ventana de 20 segundos obliga a segmentar previamente audios más largos.
- El modelo base de OpenAI mantiene los sesgos típicos de Whisper: posibles alucinaciones en silencios o ruido y menor precisión en acentos o dominios ruidosos.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/Whisper-RKNN2
- Repositorio RK Speech: https://github.com/Hanzo-Huang/rk-speech
- Guía de compilación de RK Speech: https://github.com/Hanzo-Huang/rk-speech#build-another-model
- Documentación de comprobaciones RK3576: https://github.com/Hanzo-Huang/rk-speech/blob/main/docs/models.md
- README de RK3588: https://huggingface.co/HanzoHuang/Whisper-RKNN2/tree/main/rk3588/base/multilingual
- Rockchip Model Zoo: https://github.com/airockchip/rknn_model_zoo/tree/837db8e992815ff8647eadb709f07067f4bc3a71
- Repositorio original de Whisper: https://github.com/openai/whisper
- Modelo base: https://huggingface.co/openai/whisper-base
