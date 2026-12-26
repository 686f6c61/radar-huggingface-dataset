# JustAidyn/gigaam-multilingual-v2-sherpa-onnx

## Resumen

Repositorio de distribución en formato sherpa-onnx del modelo de reconocimiento automático del habla GigaAM-Multilingual-v2, desarrollado originalmente por SaluteDevices (ai-sage) y convertido a ONNX por el usuario Gramjr. JustAidyn publica una copia sin modificaciones de los ficheros que la aplicación Windows NarraKey descarga cuando el usuario selecciona GigaAM como motor de transcripción.

Se trata de un modelo NeMo transducer (encoder-decoder con joiner) en precision int8, empaquetado para su uso con el runtime sherpa-onnx en CPU y dispositivos de borde. El modelo original cubre 21 idiomas; esta copia se emplea para kazajo (kk), ruso (ru) e inglés (en). El repositorio ocupa 0,8 GB e incluye encoder, decoder, joiner y vocabulario.

Su relevancia radica en que facilita la integración de un ASR multilingüe en aplicaciones de escritorio sin necesidad de GPU ni de dependencias de PyTorch, gracias a la cuantización int8 y al formato nemo_transducer de sherpa-onnx. No obstante, el propio autor aclara que no ha entrenado ni convertido el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer (encoder-decoder con joiner), tipo `nemo_transducer` en sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder.int8.onnx); decoder y joiner en ONNX sin cuantizar indicada |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles); el modelo base cubre 21 idiomas |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo transducer: un encoder que procesa las características acústicas, un decoder que modela el historial de tokens y un joiner que combina ambas representaciones para emitir tokens de transcripción. sherpa-onnx lo identifica con el tipo de modelo `nemo_transducer`.

No se dispone de información sobre el número de parámetros, los datos de entrenamiento (tokens, composición del dataset) ni si se aplicaron técnicas de RLHF o DPO. El proceso de conversión a ONNX y las mediciones asociadas se documentan en el repositorio de origen Gramjr/GigaAM-Multilingual-v2-sherpa-onnx con la revisión `6e65549410d0638bb58e03bdb19a282a0f5de644`. Los hashes SHA-256 de los cuatro ficheros están publicados en la model card.

## Capacidades

- Reconocimiento automático del habla (ASR) en kazajo, ruso e inglés.
- Transducción en streaming o por lotes según el runtime sherpa-onnx (no se detalla modo en la información disponible).
- Ejecución en CPU y dispositivos de borde gracias a la cuantización int8 del encoder.
- Uso directo con sherpa-onnx sin necesidad de PyTorch ni NeMo en tiempo de inferencia.
- El modelo base original cubre 21 idiomas, aunque esta copia se distribuye para tres.
- No se documentan capacidades de traducción, diarización, puntuación ni marcas de tiempo.

## Casos de uso

- Transcripción de voz en aplicaciones de escritorio Windows: NarraKey emplea estos ficheros para convertir dictado o audio del usuario a texto en kazajo, ruso e inglés mediante sherpa-onnx en CPU.
- Dictado por voz en editor de texto o IDE: el modelo int8 se integra en un pipeline local con sherpa-onnx para transcribir en tiempo real sin conexión a red.
- Transcripción de reuniones y notas de voz multilingües: el soporte simultáneo de kk, ru y en permite procesar grabaciones de equipos mixtos en una sola pasada.
- Subtitulado offline en contenido audiovisual: al ejecutarse en CPU, puede procesar lotes de audio en entornos sin GPU para generar transcripciones.
- Sistemas de reconocimiento en borde (edge) y dispositivos con recursos limitados: el encoder int8 de 778 MB y los ~15 MB de decoder y joiner permiten despliegues en equipos modestos.
- Automatización de atención al cliente con entrada de voz: integrado en un backend sherpa-onnx, transcribe consultas entrantes en ruso o kazajo para alimentar un sistema de tickets.
- Investigación en ASR multilingüe: sirve como baseline reproducible con pesos verificados por SHA-256 y licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder.int8.onnx ocupa 778.007.002 bytes (~742 MiB); decoder.onnx 8.442.691 bytes (~8 MiB); joiner.onnx 6.895.177 bytes (~6,6 MiB). En CPU el pico de memoria suele situarse por encima del tamaño de los pesos, pero no se han publicado mediciones concretas.
- GPU recomendadas: no disponible para este repositorio; al ser ONNX int8 es apto para ejecución en CPU.
- Cabe en GPU de consumo: no hay requisitos de GPU documentados; el despliegue previsto es en CPU mediante sherpa-onnx.
- Opciones de despliegue: sherpa-onnx (runtime objetivo declarado), uso de los ficheros ONNX directamente desde NarraKey; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR NeMo transducer.
- Latencia y throughput: no se han publicado mediciones en la información disponible; las mediciones de la conversión se encuentran en el repositorio de Gramjr.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2 (ai-sage) | NeMo transducer | 21 | MIT | original (no ONNX) | no disponible |
| Gramjr/GigaAM-Multilingual-v2-sherpa-onnx | NeMo transducer | 21 (según repo) | MIT | ONNX sherpa-onnx | 0,8 GB |
| JustAidyn/gigaam-multilingual-v2-sherpa-onnx (esta ficha) | NeMo transducer | kk, ru, en (uso declarado) | MIT | ONNX int8 | 0,8 GB |

No se dispone de información sobre alternativas ASR comparables con datos de rendimiento en esta búsqueda.

## Limitaciones y advertencias

- Esta copia no ha sido entrenada ni convertida por el autor: JustAidyn solo redistribuye ficheros; cualquier incidencia técnica debe referirse a ai-sage o Gramjr.
- El modelo base cubre 21 idiomas, pero esta integración está orientada a kk, ru y en; para otros idiomas no está validada.
- La cuantización int8 del encoder puede introducir degradación en la precisión de transcripción, no cuantificada en la información disponible.
- Licencia MIT: permite uso comercial con atribución y conservación del aviso de copyright.
- No hay benchmarks publicados en esta ficha; el rendimiento real depende del runtime sherpa-onnx y del hardware.
- Riesgo de alucinación o transcripciones erróneas en audio con ruido, acentos no representados o solapamiento de hablantes, no cuantificado.
- No se documentan sesgos específicos, pero al estar entrenado en datos del modelo base, hereda los de este.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- El tarball del repositorio ocupa 0,8 GB; verificar los SHA-256 publicados antes de su despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JustAidyn/gigaam-multilingual-v2-sherpa-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Conversión de origen: https://huggingface.co/Gramjr/GigaAM-Multilingual-v2-sherpa-onnx (revisión `6e65549410d0638bb58e03bdb19a282a0f5de644`)
