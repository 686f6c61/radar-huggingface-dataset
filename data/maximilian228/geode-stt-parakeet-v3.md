# Maximilian228/Geode-STT-parakeet-v3

## Resumen

Geode-STT-parakeet-v3 es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx derivado de nvidia/parakeet-tdt-0.6b-v3, un modelo transducer (TDT, Token-and-Duration Transducer) de 0,6 mil millones de parametros desarrollado por NVIDIA. Lo publica el autor Maximilian228 como pack listo para su uso dentro de la aplicacion Android Geode, con inferencia completamente offline en el dispositivo.

El modelo resuelve la transcripcion de voz a texto multilingue en ocho idiomas europeos (ingles, aleman, espanol, frances, italiano, portugues, ruso y ucraniano) sin depender de la nube. Su relevancia practica radica en la cuantizacion selectiva aplicada: solo los pesos MatMul se convierten a int8 (QInt8), mientras convoluciones y LSTM permanecen en fp32, lo que segun el autor evita la perdida de precision que introduce la cuantizacion int8 estandar de sherpa-onnx (hasta 6 puntos de WER en algunos idiomas).

El repositorio ocupa 0,9 GB e incluye los tres grafos ONNX del transducer (encoder, decoder y joiner) mas el vocabulario `tokens.txt`. La licencia es CC-BY-4.0, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT) de NeMo, exportado a grafos ONNX (encoder, decoder, joiner) |
| Parametros totales | 0,6 mil millones (modelo base nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; no se especifica duracion maxima) |
| Tipos de cuantizacion | int8 en pesos MatMul (QInt8); convoluciones y LSTM en fp32 |
| Idiomas soportados | en, de, es, fr, it, pt, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transducer TDT (Token-and-Duration Transducer) de NVIDIA, una variante de arquitectura RNN-T que predice conjuntamente tokens y duraciones, lo que permite saltar frames durante la decodificacion y reducir la latencia. La conversion a sherpa-onnx genera tres grafos separados: encoder (procesa el audio), decoder (prediccion de tokens) y joiner (combina ambos). El encoder y el decoder incorporan capas LSTM y convolucionales que se mantienen en fp32.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio utilizados ni si hubo etapas de ajuste fino o RLHF en el modelo base. La innovacion tecnica destacable del pack es la cuantizacion selectiva: el autor reporta que la cuantizacion int8 estandar de sherpa-onnx (todos los operadores en QUInt8) degrada el WER hasta 6 puntos en estos idiomas (por ejemplo, aleman de 11,3 a 5,4 y ucraniano de 8,8 a 5,7), mientras que cuantizar solo los pesos MatMul mantiene la precision.

## Capacidades

- Transcripcion de voz a texto (ASR) offline en ocho idiomas europeos: en, de, es, fr, it, pt, ru, uk.
- Inferencia en dispositivo sin conexion a red, disenada para moviles Android.
- Decodificacion transducer con prediccion conjunta de token y duracion (TDT), que reduce pasos de decodificacion.
- Ejecucion en CPU, GPU o NPU en la aplicacion Geode (desde la version 0.10.12), con seleccion automatica del modo mas rapido.
- No dispone de soporte de tool calling, agentes, vision ni audio generativo: es un modelo exclusivamente de reconocimiento del habla.
- No se documentan capacidades de puntuacion o normalizacion de texto; las mediciones de WER se realizan eliminando mayusculas y puntuacion.

## Casos de uso

- Dictado por voz en aplicaciones Android: el pack se integra en Geode para entrada de voz en el chat, con inferencia offline y sin enviar audio a servidores externos.
- Transcripcion de notas de voz en el telefono: con un RTF de 0,183 en un Snapdragon 720G, un clip de 10 segundos se transcribe en menos de 2 segundos, adecuado para procesar grabaciones locales.
- Asistentes conversacionales sin conexion: la app Geode usa el reconocedor para conversacion manos libres y lectura de respuestas en voz alta, manteniendo el modelo en memoria solo mientras se usa.
- Subtitulado o transcripcion de reuniones multilingues en dispositivos de borde: al cubrir ocho idiomas europeos, un mismo pack sirve para usuarios de distintos paises sin descargar modelos separados.
- Integracion en pipelines de sherpa-onnx en servidores o dispositivos embebidos: los grafos ONNX son compatibles con la CLI y las APIs de sherpa-onnx v2.0.1, lo que permite desplegarlo en Linux, Android o Raspberry Pi.
- Evaluacion comparativa de cuantizacion: el pack sirve como referencia reproducible para medir el impacto de la cuantizacion selectiva int8 frente a la estandar en modelos transducer de NeMo.

## Benchmarks y rendimiento

Resultados de WER en el conjunto de test FLEURS (normalizado: sin mayusculas ni puntuacion), medidos con sherpa-onnx int8 sobre CPU, 30 enunciados por idioma:

| Idioma | Metrica | Error % | Enunciados |
|---|---|---|---|
| en | WER | 5,4 | 30 |
| de | WER | 5,43 | 30 |
| es | WER | 3,07 | 30 |
| fr | WER | 6,0 | 30 |
| it | WER | 2,05 | 30 |
| pt | WER | 5,15 | 30 |
| ru | WER | 7,79 | 30 |
| uk | WER | 5,69 | 30 |

Rendimiento en movil (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4,6 s |
| RTF (clip de 10 s) | 0,183 |
| RSS pico (VmHWM) | 1076 MB |

## Requisitos de hardware

- VRAM/RAM: aproximadamente 1,1 GB de RSS pico en CPU movil con los grafos int8; en GPU se requiere al menos 1-2 GB de memoria dedicada para cargar los tres grafos.
- GPU recomendadas: no se especifican; al ser un modelo de 0,6B en ONNX, funciona en cualquier GPU consumer (RTX 3060 o superior) y en aceleradores moviles (NPU/DSP de Snapdragon).
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU de moviles de gama media (Snapdragon 720G medido).
- Opciones de despliegue: sherpa-onnx (CLI y APIs para Android, Linux y embebidos), motor propio de Geode (CPU/GPU/NPU), y cualquier runtime compatible con ONNX Runtime.
- Latencia y throughput: RTF de 0,183 en Snapdragon 720G con 4 hilos, es decir, aproximadamente 5,5 veces mas rapido que tiempo real en ese dispositivo; no se publican datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Geode-STT-parakeet-v3 | 0,6B | 8 (en, de, es, fr, it, pt, ru, uk) | CC-BY-4.0 | ONNX int8 (sherpa-onnx) | Cuantizacion selectiva MatMul int8; WER 2-8% en FLEURS |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | 25 europeos | CC-BY-4.0 | NeMo (.nemo) | Modelo base sin cuantizar; requiere NeMo o conversion |
| Whisper small (OpenAI) | 244M | ~99 | MIT | safetensors, GGUF, ONNX | Mas idiomas pero mayor WER en varios europeos; no es transducer |
| Whisper medium (OpenAI) | 769M | ~99 | MIT | safetensors, GGUF, ONNX | Mayor tamano y latencia; cobertura multilingue mas amplia |

## Limitaciones y advertencias

- Solo cubre ocho idiomas; no soporta el resto de los 25 idiomas europeos del modelo base de NVIDIA.
- Los WER reportados se miden sobre solo 30 enunciados por idioma en FLEURS, una muestra pequena que puede no reflejar el rendimiento en dominios reales (ruido, acentos, jerga).
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a audio ruidoso o solapamiento de hablantes.
- Riesgo de alucinacion en ASR: como todo modelo transducer, puede generar transcripciones plausibles en audio ininteligible; no se reportan mecanismos de deteccion de silencio o confianza.
- La licencia CC-BY-4.0 exige atribucion a NVIDIA y al proyecto Geode; es compatible con uso comercial siempre que se mantenga la atribucion.
- El pack esta orientado a sherpa-onnx; usarlo fuera de ese runtime requiere adaptar los grafos ONNX y el vocabulario.
- El modelo se mantiene en memoria solo mientras se usa en Geode; en produccion hay que gestionar la carga y descarga para no exceder limites de memoria en moviles.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-parakeet-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Proyecto Geode: https://geode.tifu.xyz
- Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
