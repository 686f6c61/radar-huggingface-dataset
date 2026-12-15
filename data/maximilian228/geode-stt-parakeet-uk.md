# Maximilian228/Geode-STT-parakeet-uk

## Resumen

Geode-STT-parakeet-uk es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx, derivado del fine-tune ucraniano de Parakeet TDT 0.6B v3 de NVIDIA publicado por el usuario ihnatov-yuri. El modelo base es un transducer NeMo de aproximadamente 600 millones de parametros, adaptado al ucraniano y con soporte adicional de ingles, y convertido a ONNX con cuantizacion int8 selectiva para su uso en dispositivos moviles.

El paquete esta pensado para la aplicacion Android Geode, que lo utiliza como reconocedor de voz offline en el propio telefono. Su relevancia practica radica en que demuestra un flujo de conversion reproducible desde pesos NeMo a grafos sherpa-onnx con cuantizacion conservadora (int8 solo en las matrices de las capas MatMul, manteniendo convoluciones y LSTM en fp32), lo que evita la perdida de precision que el propio autor documenta con la cuantizacion int8 estandar de sherpa-onnx.

El repositorio ocupa 0.9 GB e incluye los tres componentes del transducer (encoder, decoder y joiner) en ONNX junto con el vocabulario. La licencia es CC-BY-4.0, heredada del modelo original de NVIDIA y del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer NeMo (Parakeet TDT v3): encoder, decoder y joiner |
| Parametros totales | Aproximadamente 0.6B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (QInt8) en pesos MatMul; convoluciones y LSTM en fp32 |
| Idiomas soportados | Ucraniano (uk) e ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT v3 de NVIDIA, un transducer (RNN-T) con token-and-duration transducer (TDT) para decodificacion conjunta de tokens y duraciones. El paquete incluye los tres grafos clasicos del transducer: encoder, decoder y joiner. La conversion a sherpa-onnx reescribe los pesos del fine-tune en el grafo Parakeet v3 de sherpa-onnx, igualando por valor las puertas LSTM y las convoluciones con BatchNorm plegado, y despues genera el grafo transducer de NeMo en sherpa-onnx.

La cuantizacion aplicada es int8 solo sobre los pesos MatMul (QInt8), dejando convoluciones y LSTM en fp32. El autor documenta que la cuantizacion int8 estandar de sherpa-onnx (todos los operadores, QUInt8) cuesta hasta 6 puntos de WER en estos idiomas (de 11.3 a 5.4 en aleman, de 8.8 a 5.7 en ucraniano), lo que justifica la estrategia selectiva. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el fine-tune.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ucraniano e ingles.
- Ejecucion offline en dispositivo, sin dependencia de servicios en la nube.
- Formato compatible con sherpa-onnx, lo que permite integracion en aplicaciones Android y otros entornos con runtime ONNX.
- Decodificacion transducer con TDT, que modela duraciones de token de forma conjunta.
- Uso en el motor propio de Geode (version 0.10.12 en adelante) con ejecucion en CPU, GPU o NPU cuando el DSP del telefono lo permite.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones Android: el paquete se integra en sherpa-onnx y permite transcribir voz a texto en el propio dispositivo, sin conexion, con un pico de memoria de aproximadamente 1071 MB en un Redmi Note 9 Pro.
- Asistentes conversacionales offline: Geode lo usa para la entrada de voz en el chat y para el modo manos libres, manteniendo el reconocedor en memoria solo mientras se usa.
- Transcripcion de notas de voz en ucraniano: con un WER medido del 4.51 % en FLEURS, es adecuado para dictado de notas y mensajes en ucraniano en entornos sin red.
- Subtitulado o transcripcion de reuniones en ingles: el WER del 5.55 % en FLEURS lo hace viable para transcripcion de audio en ingles en dispositivos moviles.
- Aplicaciones de accesibilidad: entrada de voz para usuarios con dificultades de tecleo, ejecutandose localmente y sin enviar audio a servidores externos.
- Procesamiento de audio en el borde (edge): integracion en pipelines ONNX en dispositivos con recursos limitados, con un RTF de 0.191 en un clip de 10 segundos y 4 hilos.
- Evaluacion y comparacion de cuantizaciones: el paquete sirve como referencia reproducible de conversion NeMo a sherpa-onnx con cuantizacion selectiva int8.

## Benchmarks y rendimiento

| Idioma | Metrica | Error % | Enunciados | Medido como |
|---|---|---|---|---|
| uk | WER | 4.51 | 30 | sherpa-onnx int8, archivos del paquete, CPU |
| en | WER | 5.55 | 30 | sherpa-onnx int8, archivos del paquete, CPU |

Mediciones en telefono (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Carga (s) | RTF (clip de 10 s) | RSS pico (VmHWM) MB |
|---|---|---|
| 5.0 | 0.191 | 1071 |

Los resultados de FLEURS se midieron sobre 30 enunciados por idioma, con normalizacion de mayusculas y puntuacion eliminadas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1071 MB de RSS pico en CPU segun la medicion del autor en un Snapdragon 720G.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU movil y, en Geode 0.10.12 o superior, puede ejecutarse en GPU o NPU del telefono cuando el DSP lo permite.
- Cabe en GPU de consumo: no disponible (no hay datos de ejecucion en GPU de escritorio).
- Opciones de despliegue: sherpa-onnx (CLI v2.0.1 y runtime), motor propio de Geode; formato ONNX estandar.
- Latencia y throughput: RTF de 0.191 en un clip de 10 s con 4 hilos en Snapdragon 720G; tiempo de carga de 5.0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-STT-parakeet-uk | ~0.6B | No disponible | WER 4.51 (uk), 5.55 (en) en FLEURS | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| ihnatov-yuri/parakeet-tdt-0.6b-v3-uk (modelo base) | ~0.6B | No disponible | No disponible en la informacion | CC-BY-4.0 | Hugging Face |
| Parakeet TDT 0.6B v3 (NVIDIA) | ~0.6B | No disponible | No disponible en la informacion | CC-BY-4.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Solo cubre ucraniano e ingles; no se documenta soporte para otros idiomas.
- Los benchmarks se midieron sobre 30 enunciados por idioma, una muestra pequena que no permite extrapolar el rendimiento a dominios acusticos diversos.
- El modelo esta orientado a ASR offline en movil; no incluye capacidades de generacion, razonamiento ni agentes.
- La cuantizacion int8 selectiva es una decision de diseno del paquete; usar la cuantizacion int8 estandar de sherpa-onnx degrada el WER segun el propio autor.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a NVIDIA (Parakeet TDT 0.6B v3), a ihnatov-yuri (fine-tune ucraniano) y al proyecto Geode (conversion).
- Riesgo de alucinacion en transcripcion: no se documentan tasas de insercion de texto en silencios o audio no vocal.
- El pico de memoria de aproximadamente 1071 MB puede ser restrictivo en dispositivos con poca RAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario fuera de la aplicacion Geode.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-parakeet-uk
- Modelo base (fine-tune ucraniano): https://huggingface.co/ihnatov-yuri/parakeet-tdt-0.6b-v3-uk
- Aplicacion Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
