# harvadeeplabs/Solo-1

## Resumen
Solo-1 es un modelo de mejora de voz (speech enhancement) de banda completa desarrollado por Asimov Super Intelligence y publicado bajo el identificador `harvadeeplabs/Solo-1`. Resuelve dos problemas clasicos de las grabaciones de voz: la supresion de ruido de fondo y la dereverberacion de sala, integrando ademas un mastering de sonoridad conforme a ITU-R BS.1770-4 y un limitador de pico real. Con 12,1 millones de parametros, esta disenado para ejecutarse en el propio dispositivo (edge-native) sin enviar audio a la nube.

La arquitectura es una TCN (red convolucional temporal) sin estado, con dos ramas: una rama ERB que estima mascaras de ganancia espectral en 32 bandas logaritmicas de 4,8 a 24 kHz, y una rama de deep filtering que aplica un filtro FIR complejo de 5 taps sobre 96 bins complejos de 0 a 4,8 kHz. Procesa ventanas de 200 frames (2,0 s) con un lookahead de 2 frames, lo que la hace determinista y apta para aceleracion en NPU/ANE.

Su relevancia actual radica en la distribucion multiplataforma: incluye pesos en ONNX, TFLite y Core ML, con SDK en Python, C++, Rust, Go y C#, ademas de un formato nativo `.soloker` en fp16 para kernels de hardware. La licencia Apache-2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN 1D depthwise-separable sin estado, dual-branch (ERB + deep filtering) con STFT de Vorbis |
| Parametros totales | 12,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 200 frames, 2,0 s, con lookahead de 2 frames) |
| Tipos de cuantizacion | no disponible de forma explicita; el formato nativo `.soloker` usa fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, Core ML y `.soloker` v1 (fp16) |

## Arquitectura y entrenamiento
Solo-1 sigue un pipeline de tres etapas. En la primera, un remuestreador polifasico de banda completa y una STFT de Vorbis (N=960, hop=480, 481 bins) convierten la entrada mono o estereo a representacion espectral. En la segunda, una TCN 1D depthwise-separable sin estado de 12,1 M de parametros procesa ventanas de 200 frames y produce dos salidas: una mascara de ganancia espectral ERB para los bins 96 a 480 y un filtro FIR complejo de 5 taps para los bins 0 a 95 (rango 0 a 4,8 kHz). La tercera etapa reconstruye con iSTFT y overlap-add, aplica mastering K-weighted segun ITU-R BS.1770-4 y un limitador de pico real con sobremuestreo 4x y techo de -1,0 dBFS.

La ausencia de estados recurrentes es la innovacion tecnica clave: sustituye el estado secuencial por bloques TCN paralelizables, lo que permite inferencia determinista y despliegue en aceleradores como Apple Neural Engine o NPU de Android. El modelo ofrece dos variantes: `solo-1-direct` (aislamiento vocal puro, por defecto) y `solo-1-organic` (preserva aire de sala, respiracion y calidez humana). Incluye tres perfiles de mastering: `INTIMATE` (-16 LUFS), `PRESENCE` (-14 LUFS) y `CINEMA` (-23 LUFS), y un modo `ChannelMode.PRESERVE` que procesa ambos canales con ganancia y envolvente de limitador compartidas para mantener la imagen estereo.

No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni si se empleo RLHF o fine-tuning supervisado.

## Capacidades
- Supresion de ruido de fondo (zumbidos, teclados, ventiladores) en audio de voz.
- Dereverberacion de sala para eliminar eco.
- Mejora de voz de banda completa (hasta 24 kHz) con reconstruccion de fase y magnitud.
- Mastering de sonoridad integrado con perfiles LUFS predefinidos.
- Limitacion de pico real con sobremuestreo 4x y techo configurable a -1,0 dBFS.
- Preservacion de imagen estereo mediante procesado conjunto de canales.
- Inferencia en dispositivo (edge) sin dependencia de la nube.
- Integracion en multiples lenguajes y plataformas: Python, Swift (Core ML), Kotlin (TFLite), JavaScript/TypeScript (WASM/WebGPU), C/C++, Rust, Go y C#.
- Soporte de hardware: Apple ANE, NPU Android, ARM64 Linux, Raspberry Pi y Jetson.
- No dispone de capacidades de generacion de texto, vision, tool calling ni razonamiento multi-paso: es un modelo exclusivamente audio-a-audio.

## Casos de uso
- Grabacion de podcast en entornos domésticos: el modelo elimina ruido de ventiladores, teclados y eco de habitacion antes de publicar, gracias a la rama ERB y al deep filtering en el rango vocal.
- Llamadas y videoconferencias: puede integrarse en apps de comunicacion para limpiar la voz del usuario en tiempo real, aprovechando la ventana de 2,0 s con lookahead de 2 frames y el despliegue en Core ML/TFLite.
- Creacion de contenido en movil: un SDK Swift o Kotlin permite procesar grabaciones en el propio dispositivo con los perfiles `INTIMATE` o `PRESENCE` para publicar audio con sonoridad normalizada.
- Transcripcion ASR previa: la mejora de voz reduce el ruido y la reverberacion antes de pasar el audio a un sistema de reconocimiento de habla, lo que mejora la precision en entornos adversos.
- Produccion musical y doblaje: la variante `solo-1-organic` preserva el aire de sala cuando este forma parte de la estetica, y el modo `ChannelMode.PRESERVE` mantiene la imagen estereo en mezclas.
- Dispositivos embebidos y edge: con 12,1 M de parametros y formatos `.soloker` fp16, puede ejecutarse en Raspberry Pi, Jetson o NPU Android para aplicaciones de audio sin conexion.
- Sistemas de atencion al cliente con grabacion de llamadas: el mastering a -23 LUFS (`CINEMA`) y el limitador a -1,0 dBFS facilitan el cumplimiento de normativas de sonoridad en archivos de calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 12,1 M de parametros en fp16 el modelo ocupa aproximadamente 24 MB de pesos, mas buffers de STFT y mastering.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU, NPU y ANE mas que a GPU dedicada.
- Cabe en GPU consumer: si, dado el tamano reducido, aunque no se especifican requisitos concretos.
- Opciones de despliegue: ONNX Runtime (incluido `onnxruntime-web` con WASM/WebGPU y `onnxruntime-node`), TFLite con XNNPACK/NNAPI, Core ML con Apple Neural Engine, y kernels nativos `.soloker` v1 en fp16.
- Latencia y throughput estimados: no disponible; el SDK reporta un factor de tiempo real (`realtime_factor`) por archivo procesado, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solo-1 | 12,1 M | 200 frames (2,0 s) | Mejora de voz, dereverberacion, mastering | Apache-2.0 | ONNX, TFLite, Core ML, `.soloker` |
| DeepFilterNet | no disponible | no disponible | Mejora de voz con deep filtering | no disponible | no disponible |
| Modelos ERB-mask genericos | no disponible | no disponible | Supresion de ruido espectral | no disponible | no disponible |

La model card menciona DeepFilterNet como tag, lo que sugiere una relacion conceptual con esa familia de modelos de deep filtering, pero no se proporcionan datos comparativos de rendimiento ni de parametros de las alternativas.

## Limitaciones y advertencias
- El modelo esta orientado exclusivamente a audio de voz en ingles; no se documenta soporte multilingue ni para otros idiomas.
- No se han publicado benchmarks objetivos (PESQ, STOI, DNSMOS u otros), por lo que el rendimiento real frente a alternativas no puede verificarse con datos.
- Al ser un modelo de mejora de voz, puede introducir artefactos o distorsion en senales muy degradadas o en voces no humanas (musica, cantos).
- La variante `solo-1-direct` elimina agresivamente el fondo, lo que puede borrar sonidos deseados; para esos casos debe usarse `solo-1-organic`.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero no se documentan clausulas adicionales sobre datos de entrenamiento ni sobre responsabilidad.
- No se especifican requisitos de hardware minimos ni cifras de latencia, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/harvadeeplabs/Solo-1
- Repositorio GitHub: https://github.com/harvatechs/Solo-1
- Guia de integraciones: docs/INTEGRATIONS.md (referenciada en la model card)
- Guia de desarrollador: docs/DEVELOPER_GUIDE.md (referenciada en la model card)
