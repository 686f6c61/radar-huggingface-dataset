# aziz506/sawt-transcribe-2.0-nano

## Resumen

Sawt Transcribe 2.0 Nano es una distribucion lista para uso local del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario `aziz506`. Incluye pesos en safetensors (formato original PyTorch) y cuantizaciones GGUF Q4_K_M y Q8_0 para ejecucion sin Python mediante `transcribe.cpp` y la aplicacion de escritorio y Android Sawt Flow. El modelo base tiene 456.018.823 parametros y una arquitectura de la familia `cohere_asr_v2` orientada a transcripcion multilingue con deteccion automatica de idioma en 14 lenguas.

El interes practico de esta ficha radica en su enfoque en arabe saudita y del Golfo, con soporte de cambio de codigo arabe-ingles sin especificar el idioma de antemano, y en sus cifras de eficiencia en CPU: 6,48x tiempo real con 4 nucleos y 51,7 MB de RAM, y entre 42x y 72x en GPU. Con cuantizacion Q4_K_M el archivo pesa 335 MB, lo que permite ejecucion offline en equipos sin GPU dedicada y en dispositivos Android arm64.

El repositorio, creado el 24 de diciembre de 2026, acumula 1712 descargas y 0 likes, con un tamano total de 1,8 GB y licencia Apache 2.0. La documentacion del autor incluye mediciones de WER sobre un conjunto de referencia de 270 fragmentos saudies e ingleses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo de reconocimiento automatico del habla de la familia Cohere Transcribe 2.0) |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (335 MB) y Q8_0 (528 MB); pesos completos en safetensors |
| Idiomas soportados | 14: arabe (incluido saudita y del Golfo), ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, japones, coreano, chino, vietnamita y griego |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Libreria | transformers (etiqueta del Hub) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `CohereLabs/cohere-transcribe-2.0-nano`, dentro de la arquitectura `cohere_asr_v2`, con 456 millones de parametros. El autor no publica detalles sobre el tipo concreto de codificador o decodificador, la composicion del dataset de entrenamiento, el numero de horas de audio utilizadas ni si se aplicaron etapas de ajuste por refuerzo o preferencias. La informacion disponible se limita a la etiqueta de arquitectura, el recuento de parametros y la lista de idiomas.

El elemento tecnico distintivo que si documenta el autor es la deteccion automatica de idioma en modo `Auto`, que permite transcribir audio con mezcla de arabe y ingles sin configurar el idioma de forma manual, junto con marcas temporales por palabra con precision declarada de 10 ms, aptas para generar subtitulos SRT y VTT. El empaquetado GGUF procede del motor `transcribe.cpp` de handy-computer, lo que habilita inferencia sin dependencias de Python.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con deteccion automatica de idioma y modo `Auto`.
- Reconocimiento especifico de arabe saudita y dialectos del Golfo, con cambio de codigo arabe-ingles dentro de una misma locucion.
- Marcas temporales por palabra con precision declarada de 10 ms, orientadas a subtitulado SRT y VTT y a sincronizacion interactiva.
- Funcionamiento completamente offline tanto con pesos safetensors como con GGUF.
- Ejecucion en CPU sin GPU, con medicion de 6,48x tiempo real en 4 nucleos y 51,7 MB de RAM.
- Ejecucion acelerada en GPU con rango declarado de 42x a 72x tiempo real.
- Integracion en aplicacion de dictado por voz tipo Wispr Flow (Sawt Flow) en Windows, macOS, Linux y Android arm64.
- Soporte de atajos de escritorio (`Ctrl + Win`) y de boton flotante en Android con acciones de deshacer y copiar.

## Casos de uso

- Subtitulado de contenido audiovisual saudita: el modelo genera marcas temporales por palabra de 10 ms, lo que permite producir archivos SRT y VTT sincronizados sin postprocesado manual de alineacion.
- Dictado por voz en escritorio y movil: mediante Sawt Flow el usuario transcribe directamente en cualquier aplicacion activa con `Ctrl + Win` o el boton flotante, con opcion de deshacer y copiar, util para redaccion de correos y mensajes en entornos sin conexion.
- Transcripcion de reuniones y podcasts con mezcla arabe-ingles: el modo `Auto` evita fijar el idioma cuando los hablantes alternan entre arabe saudita e ingles; el autor reporta 34,50 % de WER en un conjunto de podcast saudita con cambio de codigo.
- Atencion al cliente en centros de llamadas del Golfo: el modelo procesa audio en arabe dialectal sin GPU dedicada y con 51,7 MB de RAM en CPU, lo que reduce el coste de infraestructura frente a alternativas que requieren aceleracion grafica.
- Despliegue en dispositivos Android offline: el APK arm64 integra el GGUF Q4_K_M de 335 MB, permitiendo dictado y transcripcion en campo, en vehiculos o en zonas con conectividad limitada.
- Pipelines de transcripcion por lotes en servidores sin GPU: con Q4_K_M y 6,48x tiempo real en 4 nucleos, un servidor modesto puede procesar horas de audio en minutos mediante `transcribe.cpp` o el backend de transformers.
- Transcripcion de reuniones multilingues corporativas: al cubrir 14 idiomas, incluidos frances, aleman, japones, coreano y chino, un mismo modelo sirve para actas de reuniones mixtas sin cambiar de pipeline.

## Benchmarks y rendimiento

El autor publica dos mediciones de WER sobre un conjunto de referencia de 270 fragmentos saudies e ingleses, y cifras de velocidad de inferencia.

| Metrica | Valor | Condiciones |
|---|---|---|
| WER en podcast saudita con cambio de codigo | 34,50 % | Modo `Auto`, 270 fragmentos saudies e ingleses |
| WER en ingles limpio | 3,69 % | Modo `Auto` |
| Velocidad en CPU | 6,48x tiempo real | 4 nucleos, 51,7 MB de RAM |
| Velocidad en GPU | 42x a 72x tiempo real | GPU no especificada |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que por otra parte no aplican directamente a un modelo de ASR. Tampoco se ofrecen comparaciones con Whisper u otros sistemas en condiciones identicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Para orientacion, el GGUF Q4_K_M ocupa 335 MB y el Q8_0 528 MB en disco, y los pesos safetensors completos suman 1,8 GB en el repositorio.
- GPU recomendadas: no se especifica modelo; el autor solo indica un rango de 42x a 72x tiempo real en GPU sin detallar la tarjeta empleada.
- Ejecucion en CPU: confirmada como opcion principal; 6,48x tiempo real con 4 nucleos y 51,7 MB de RAM.
- Cabe en GPU de consumo: si, dado el tamano de 456 millones de parametros y los archivos GGUF de 335 y 528 MB, aunque no se citan tarjetas concretas como RTX 4090 ni similares.
- Opciones de despliegue: `transcribe.cpp`, aplicacion Sawt Flow (Windows, macOS, Linux y Android arm64) y la libreria transformers con pesos safetensors; se desconoce soporte para vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: 6,48x tiempo real en CPU de 4 nucleos; 42x a 72x en GPU; marcas temporales por palabra de 10 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sawt Transcribe 2.0 Nano | 456 M | no disponible | WER 3,69 % en ingles Auto; 34,50 % en podcast saudita con cambio de codigo | Apache 2.0 | safetensors y GGUF en Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Whisper (familia de OpenAI) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | citado solo como alternativa en las etiquetas del repositorio |
| Wispr Flow | no es un modelo publico comparable | no disponible | no disponible | no disponible | citado como alternativa comercial en las etiquetas |

La comparativa con Whisper y Wispr Flow se apoya unicamente en las etiquetas `whisper-alternative` y `wispr-flow-alternative` del repositorio; no se dispone de datos propios de esos sistemas para una comparacion cuantitativa. El repositorio base `CohereLabs/cohere-transcribe-2.0-nano` comparte pesos y licencia con esta distribucion, que anade cuantizaciones GGUF y aplicacion cliente.

## Limitaciones y advertencias

- Los benchmarks publicados son mediciones propias del autor sobre 270 fragmentos y no han sido replicados ni verificados de forma independiente.
- El WER del 34,50 % en podcast saudita con cambio de codigo indica una precision notablemente inferior a la del ingles limpio (3,69 %); conviene validar el modelo en el dominio concreto antes de usarlo en produccion.
- No se documenta longitud de contexto, tipo de arquitectura detallada, datos de entrenamiento ni sesgos conocidos.
- No se dispone de informacion sobre la robustez frente a acentos, ruido ambiental, audio telefónico de baja calidad o superposicion de hablantes.
- El modelo no realiza identificacion de hablantes ni diarizacion segun la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la distribucion no ofrece garantias ni soporte.
- Las cifras de velocidad en GPU (42x a 72x) no especifican hardware, por lo que no son directamente extrapolables.
- El soporte Android esta limitado a arm64 segun el nombre del paquete indicado (`SawtFlow-android-arm64.apk`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aziz506/sawt-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicacion Sawt Flow (descargas): https://github.com/aziz-506/sawt-studio/releases
- Repositorio de Sawt Studio: https://github.com/aziz-506/sawt-studio
- Demo interactivo en Spaces: https://huggingface.co/spaces/aziz506/sawt-studio
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
