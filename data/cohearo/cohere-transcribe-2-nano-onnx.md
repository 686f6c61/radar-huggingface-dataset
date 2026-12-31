# cohearo/cohere-transcribe-2-nano-onnx

## Resumen

`cohearo/cohere-transcribe-2-nano-onnx` es un espejo sin modificaciones de los ficheros ONNX del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs y convertido a ONNX por el usuario istupakov. El repositorio existe únicamente para que la aplicacion Cohearo pueda descargar unas versiones concretas (fijadas por hash) de los ficheros, ya que la revision original del repositorio ONNX de istupakov dejo de servirse. No aporta cambios propios: los ficheros son identicos byte a byte a la revision `f9ea5867af8688f80787dc1eac46125de7d4d30b`.

El modelo resuelve la tarea de transcripcion de voz a texto en local mediante inferencia con ONNX Runtime, con variantes en fp16 e int8 para encoder y decoder. Al tratarse de una variante "nano", el objetivo es el despliegue en dispositivos con recursos limitados (CPU, portatiles, movil o edge). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de este repositorio es de disponibilidad y reproducibilidad: preserva artefactos que de otro modo no estarian accesibles, con hashes SHA-256 publicados para verificar integridad. No se dispone de informacion sobre arquitectura interna, tamano de parametros ni contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR encoder-decoder en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 e int8 (ficheros `encoder-model.fp16.onnx`, `encoder-model.int8.onnx`, `decoder-model.fp16.onnx`, `decoder-model.int8.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (junto con `config.json`, `vocab.txt` y `alignment.json`) |

Otros datos del repositorio: tamano aproximado de 1,4 GB, libreria `onnx-asr`, pipeline `automatic-speech-recognition`, 0 descargas y 0 likes en el momento de la consulta. Modelo base: `CohereLabs/cohere-transcribe-2.0-nano`.

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2.0 Nano, un sistema de reconocimiento automatico del habla de Cohere Labs. La informacion disponible no detalla la arquitectura interna (tipo de encoder, tipo de decoder, numero de capas ni dimensiones), el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineamiento como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica mas alla de la exportacion a ONNX.

Lo unico verificable en este repositorio es la exportacion: el conversor istupakov genero cuatro grafos ONNX (encoder y decoder, cada uno en fp16 e int8), acompanados de `config.json`, `vocab.txt` y `alignment.json`. Este ultimo sugiere la existencia de un mecanismo de alineamiento temporal (timestamps a nivel de token o palabra), aunque la model card no lo describe. Los ficheros de este espejo son identicos byte a byte a la revision indicada y se publican sus hashes SHA-256 para verificacion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Inferencia local con ONNX Runtime a traves de la libreria `onnx-asr`.
- Ejecucion con pesos en fp16 (mayor precision) o int8 (menor huella de memoria y aceleracion en CPU).
- Posible soporte de alineamiento temporal gracias al fichero `alignment.json` incluido (no confirmado en la documentacion).
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes, vision o audio adicional: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: la aplicacion Cohearo descarga estos ficheros fijados por hash para transcribir audio en el dispositivo del usuario sin enviar datos a la nube, gracias a la variante ONNX y a la cuantizacion int8.
- Subtitulado y generacion de actas: integracion del encoder-decoder ONNX en un pipeline que convierte grabaciones de reuniones en texto, aprovechando el posible `alignment.json` para marcas temporales.
- Procesamiento en edge o movil: la variante "nano" y los pesos int8 permiten ejecutar la transcripcion en CPU sin GPU dedicada, adecuado para dispositivos con poca memoria.
- Automatizacion de pipelines de audio en servidor: inferencia con ONNX Runtime en contenedores ligeros para transcribir lotes de ficheros sin depender de frameworks Python pesados.
- Reproducibilidad de entornos: al ser un espejo con hashes SHA-256 publicados, permite fijar versiones exactas en builds de CI y auditar que los binarios no han cambiado.
- Archivado de artefactos retirados: util para equipos que necesitan la revision `f9ea5867...` del repositorio de istupakov, que ya no se sirve upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 1,4 GB, aunque no se desglosa el tamano por fichero; las variantes int8 reducen sustancialmente la huella frente a fp16.
- GPU recomendadas: no disponible. Al ser un modelo "nano" exportado a ONNX con cuantizacion int8, esta disenado para ejecutarse en CPU; el soporte de aceleracion GPU dependeria de los execution providers de ONNX Runtime, no documentados aqui.
- Cabida en GPU de consumo: no disponible de forma explicita; por tamano del repositorio y perfil "nano" es plausible en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime mediante la libreria `onnx-asr`; vLLM, llama.cpp, Ollama y TGI no aplican o no estan documentados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cohearo/cohere-transcribe-2-nano-onnx` (este) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | espejo ONNX en HF, 0 descargas |
| `CohereLabs/cohere-transcribe-2.0-nano` | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | modelo base original en HF |
| `istupakov/cohere-transcribe-2.0-nano-onnx` | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | revision original ya no servida upstream |
| Whisper (variantes nano/tiny) | no disponible en la informacion | no disponible | no disponible en la informacion | MIT (segun conocimiento general, no verificado aqui) | ampliamente disponible |

La comparativa se limita a los artefactos citados en la informacion proporcionada; no hay datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas como Whisper.

## Limitaciones y advertencias

- Este repositorio no es un desarrollo propio: es una copia sin cambios de la conversion de istupakov, por lo que cualquier incidencia debe reportarse aguas arriba (Cohere Labs o istupakov).
- No se documentan sesgos, tasas de alucinacion ni comportamiento en idiomas concretos; deben evaluarse empiricamente antes de usar en produccion.
- Se desconoce la longitud maxima de audio o contexto soportada por el modelo.
- El fichero `alignment.json` sugiere funcionalidad de alineamiento, pero no hay documentacion que confirme su uso ni su formato.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion a los autores originales.
- El repositorio tiene 0 descargas y 0 likes, y no cuenta con validacion de la comunidad; conviene verificar los hashes SHA-256 antes de desplegarlo.
- No hay informacion sobre el mantenimiento futuro de este espejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cohearo/cohere-transcribe-2-nano-onnx
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion ONNX de referencia: https://huggingface.co/istupakov/cohere-transcribe-2.0-nano-onnx
