# mazrean/Haas-ja-v1.0-dialogue-onnx-int8

## Resumen

Haas-ja-v1.0-dialogue ONNX int8 es una conversion no oficial del modelo de reconocimiento automatico del habla (ASR) en japones `dena-ai/Haas-ja-v1.0-dialogue`, desarrollado por DeNA Co., Ltd. a partir de `third-intelligence/Haas-ja-v1.0`. El original es un modelo NeMo de tipo transducer (arquitectura encoder-decoder con joiner) optimizado para transcribir dialogo conversacional en japones, y esta version lo convierte a formato ONNX con cuantizacion int8 para facilitar su ejecucion en CPU sin GPU.

El modelo resuelve la transcripcion de voz a texto en japones en entornos de produccion con recursos limitados: al estar en ONNX int8, reduce el peso del repositorio a aproximadamente 628 MB y se integra con `sherpa-onnx` (verificado con la version 2.0.4) mediante una API de decodificacion offline por streaming de un solo audio. Es relevante ahora porque permite desplegar ASR japones de calidad conversacional en dispositivos modestos, servidores sin GPU o aplicaciones embebidas, con una licencia permisiva Apache-2.0.

La conversion la realizo el usuario `mazrean`, no esta respaldada por DeNA ni por Third Intelligence, y no se ha entrenado ni ajustado ningun peso durante el proceso; los cambios se documentan en el archivo NOTICE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer (encoder, decoder y joiner), convertida a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor no ha verificado audio de mas de 30 segundos |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder.weights`, `decoder.onnx`, `joiner.onnx`), vocabulario en `tokens.txt` y `bpe.vocab` |

## Arquitectura y entrenamiento

El modelo base es un transducer de NeMo: un codificador que procesa el espectrograma de entrada, un decodificador que modela secuencias de tokens y un joiner que combina ambos para emitir token a token. La version publicada aqui sustituye los componentes originales por ficheros ONNX cuantizados a int8, pensados para inferencia offline con `sherpa-onnx` en CPU. El repositorio incluye ademas `bpe.vocab` (requerido solo si se usan palabras clave o hotwords) y sumas SHA256 de todos los ficheros.

No se ha realizado ningun entrenamiento ni ajuste en esta conversion. El autor documenta que, antes de la cuantizacion a int8, la diferencia frente a NeMo en la salida del codificador fue de aproximadamente 1 millon-esima sobre tres audios de FLEURS, y que la diferencia en tasa de error de caracteres tras int8 queda dentro del rango de variacion aleatoria en las muestras medidas. El modelo base `Haas-ja-v1.0` fue desarrollado por Third Intelligence y ajustado por DeNA para dialogo; los datos de entrenamiento concretos y el proceso de ajuste no se detallan en la model card de esta conversion.

## Capacidades

- Reconocimiento automatico del habla en japones (ASR offline) sobre audio de 16 kHz, mono, float32 en rango -1 a 1.
- Decodificacion por transducer con encoder, decoder y joiner ONNX.
- Soporte de hotwords mediante el vocabulario `bpe.vocab`.
- Inferencia en CPU sin necesidad de GPU gracias a la cuantizacion int8.
- Integracion directa con la libreria `sherpa-onnx` 2.0.4 (`OfflineRecognizer.from_transducer`).
- No hay soporte de vision, generacion de texto libre, tool calling ni capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en japones: al estar especializado en dialogo, se puede usar para convertir grabaciones de turnos de voz en texto para analitica o controles de calidad en servidores sin GPU.
- Subtitulado offline de contenido en japones: procesando audios de menos de 30 segundos por fragmento, el modelo puede alimentar un pipeline de subtitulos sin depender de servicios en la nube.
- Asistentes de voz locales en dispositivos: la cuantizacion int8 y el bajo peso (628 MB) permiten ejecutar el reconocedor en equipos modestos o embebidos dentro de una aplicacion de voz.
- Archivado y busqueda de notas de voz: transcripcion de audios cortos de 16 kHz para indexar contenido y hacer busqueda textual.
- Transcripcion para accesibilidad en aplicaciones moviles o de escritorio: el modelo se puede integrar como libreria ONNX en una app que solo disponga de CPU.
- Evaluacion comparativa de fontaneria de ASR japones: util como punto de partida para medir WER/CER en corpus propios y comparar con versiones en fp32 o con otros recognitores.
- Integracion en sistemas de kiosco o recepcion automatica con hotwords para nombres de lugares o marcas del dominio, cargando `bpe.vocab`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos comparaciones cualitativas con la version NeMo original: una diferencia de aproximadamente 1/1.000.000 en la salida del codificador antes de int8 sobre tres audios de FLEURS, y una variacion en tasa de error de caracteres tras int8 dentro del rango aleatorio en las muestras medidas, sin cifras concretas.

## Requisitos de hardware

- Peso del repositorio: aproximadamente 628 MB en ficheros ONNX int8, apto para CPU.
- VRAM estimada para inferencia: no disponible (el modelo esta orientado a CPU; el autor no publica consumo de memoria GPU).
- GPU recomendadas: no disponible; no es necesario GPU ya que la conversión busca ejecucion en CPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: `sherpa-onnx` 2.0.4 (`OfflineRecognizer.from_transducer`) o ONNX Runtime directo, abriendo `encoder.onnx` por ruta de fichero.
- Latencia y throughput: no disponibles; el autor especifica que el modelo no soporta procesamiento por lotes (solo un audio por decodificacion) y que no se ha verificado audio de mas de 30 segundos.
- Recomendaciones de uso: anadir 0,3-0,5 segundos de silencio antes y despues de respuestas cortas para reducir transcripciones vacias; las respuestas breves en voz baja pueden seguir quedando vacias.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Haas-ja-v1.0-dialogue ONNX int8 (esta ficha) | NeMo transducer ONNX int8 | audio de 16 kHz; >30 s no verificado | Apache-2.0 | Hugging Face, sherpa-onnx |
| dena-ai/Haas-ja-v1.0-dialogue (original) | NeMo transducer (fp32) | audio de 16 kHz; sin datos adicionales | Apache-2.0 | Hugging Face |
| third-intelligence/Haas-ja-v1.0 | no disponible en la informacion | no disponible | Apache-2.0 segun la model card de la conversion | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables (por ejemplo, ASR japones de Whisper o similares) con datos de parametros, contexto y rendimiento que permitan una comparacion numerica rigurosa.

## Limitaciones y advertencias

- Conversion no oficial: no ha sido creada, verificada ni respaldada por DeNA ni por Third Intelligence.
- Solo procesa un audio por decodificacion; no soporta procesamiento por lotes.
- No se ha verificado el comportamiento con audios de mas de 30 segundos.
- Las respuestas cortas pueden transcribirse como texto vacio; se recomienda anadir silencio al inicio y al final (0,3-0,5 s).
- Las respuestas cortas en voz baja pueden seguir vaciandose incluso con el silencio anadido.
- Solo soporta japones; no esta preparado para otros idiomas.
- El proceso de cuantizacion int8 introduce variacion en la tasa de error de caracteres, aunque el autor la describe dentro del rango aleatorio en su medicion.
- No se publican datos de parametros totales, contexto maximo oficial, sesgos ni evaluacion en corpus amplios.
- Para uso comercial aplica la Apache-2.0: se permite, pero conviene revisar el NOTICE para atribuciones del modelo base y datos de entrenamiento.
- El modelo es exclusivamente ASR; no debe esperarse generacion de texto, razonamiento ni soporte de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mazrean/Haas-ja-v1.0-dialogue-onnx-int8
- Modelo base: https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue
- Modelo origen de Third Intelligence: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Libreria `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx
- Licencia Apache-2.0: se incluye en el repositorio (LICENSE); NOTICE con atribuciones y cambios de la conversion en el mismo repositorio.
