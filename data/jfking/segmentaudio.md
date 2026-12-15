# jfking/segmentAudio

## Resumen

JLexa PhraseCut 1.0 es un modelo de segmentacion de voz en ingles desarrollado por el usuario jfking (publicado en Hugging Face como `jfking/segmentAudio`) para la aplicacion Android JLexa. Su funcion no es transcribir ni sintetizar audio, sino predecir fronteras de reproduccion (puntos de corte) en grabaciones habladas, incluyendo turnos conversacionales cortos, para que el reproductor pueda saltar entre frases usando la grabacion original.

El modelo se construye sobre el encoder de `openai/whisper-small.en` y anade cabezas de prediccion temporal, un indice de proyeccion para aceleracion en dispositivo y un scorer de frases. Se distribuye como un contenedor propietario `.jseg` (JSEG v1) de 97.736.470 bytes (aproximadamente 0,1 GB), que requiere el runtime JLexa PhraseCut y funciona con distintos backends de computo. La licencia es Apache 2.0, con el encoder derivado de Whisper bajo licencia MIT.

Es relevante porque ejemplifica un caso de uso muy especifico: segmentacion offline de audio en movil, sin dependencia de la nube, empaquetada como un artefacto unico que incluye pesos, cabezas y metadatos de aceleracion. No obstante, el repositorio no publica pipeline de Hugging Face, metricas ni documentacion tecnica detallada, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper Small.en con cabezas de prediccion temporal, indice de proyeccion y scorer de frases (contenedor JSEG v1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye como artefacto `.jseg`; el runtime soporta varios backends de computo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (encoder derivado de Whisper bajo licencia MIT) |
| Formato de pesos | Contenedor `.jseg` (JSEG v1); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte del encoder de `openai/whisper-small.en` y le anade componentes propios: cabezas de prediccion temporal que estiman las fronteras de reproduccion, un indice de proyeccion pensado para acelerar la inferencia en dispositivo y un scorer de frases. Todo ello se empaqueta en un contenedor JSEG v1 que incluye el encoder, las cabezas, el indice y el scorer, de modo que un unico archivo de 97.736.470 bytes sirve para distintos backends de computo compatibles con el runtime JLexa PhraseCut.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las descritas en la model card. Tampoco se especifica si el ajuste fino se realizo sobre el encoder completo o solo sobre las cabezas anadidas. El paquete no contiene grabaciones de entrenamiento, transcripciones ni listas de cortes por grabacion.

## Capacidades

- Prediccion de fronteras de reproduccion (puntos de corte) en audio hablado en ingles.
- Deteccion de turnos conversacionales cortos, segun la model card.
- Funcionamiento offline en dispositivo Android mediante la aplicacion JLexa (opcion "Audio split").
- Importacion del archivo `.jseg` desde almacenamiento local.
- Compatibilidad con distintos backends de computo soportados por el runtime JLexa PhraseCut.
- No realiza transcripcion ni sintetizacion de audio; el reproductor usa la grabacion original.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Segmentacion de audiolibros o podcast en Android: el modelo predice fronteras de frase para que el reproductor JLexa permita saltar entre fragmentos sin transcripcion previa, usando la grabacion original.
- Navegacion por entrevistas y conversaciones: al detectar turnos conversacionales cortos, permite avanzar o retroceder entre intervenciones en grabaciones de entrevistas en ingles.
- Preparacion de material de estudio: dividir una grabacion docente en frases o bloques reproducibles para repaso offline en el movil.
- Edicion basica de audio en movil: obtener puntos de corte candidatos para recortar silencios o separar intervenciones antes de un postprocesado manual.
- Accesibilidad en reproduccion: ofrecer saltos rapidos por frase a usuarios que necesitan navegar contenido hablado sin transcripciones.
- Procesamiento por lotes en dispositivo: aplicar la segmentacion a una biblioteca local de grabaciones en ingles sin enviar audio a la nube, gracias al runtime offline y al contenedor unico `.jseg`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete ocupa aproximadamente 0,1 GB en disco (97.736.470 bytes), lo que sugiere un consumo de memoria moderado, pero no se documenta la huella en RAM/VRAM.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en dispositivo Android mediante el runtime JLexa PhraseCut.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime JLexa PhraseCut con distintos backends de computo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| JLexa PhraseCut 1.0 (`jfking/segmentAudio`) | Segmentacion de voz (encoder Whisper Small.en + cabezas temporales) | no disponible | no disponible | en | apache-2.0 | `.jseg` (JSEG v1) |
| openai/whisper-small.en | Transcripcion ASR | ~244 M (modelo base del que deriva el encoder) | 30 s por ventana | en | MIT | safetensors / bin |
| WhisperX / alineadores de palabras | Alineacion y segmentacion sobre Whisper | depende del modelo base | depende del modelo base | multilingue | MIT / Apache 2.0 segun componente | PyTorch / ONNX |

La comparativa es aproximada: PhraseCut no transcribe, solo segmenta, y su empaquetado propietario `.jseg` lo hace dependiente del runtime JLexa, a diferencia de Whisper o WhisperX, que se distribuyen en formatos estandar y se integran en ecosistemas de inferencia convencionales. No hay datos de rendimiento publicados para comparar metricas de segmentacion.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se documenta comportamiento en otros idiomas.
- La model card advierte de cortes inexactos en solapamiento rapido de voces, mezcla de idiomas, letras de canciones y risas.
- No transcribe ni sintetiza audio; solo predice fronteras de reproduccion.
- Requiere el runtime JLexa PhraseCut y el formato propietario `.jseg`; no es directamente utilizable con frameworks estandar como transformers, vLLM o llama.cpp.
- No se publican metricas, benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su calidad de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- Aunque la licencia es Apache 2.0, el encoder deriva de Whisper bajo licencia MIT, por lo que deben respetarse ambas condiciones.
- Riesgo de alucinacion de fronteras: al ser un modelo de prediccion temporal, puede generar cortes espurios en audio no conversacional o con ruido; no se documenta umbral de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/jfking/segmentAudio
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Licencia Whisper incluida en el repositorio: `./WHISPER-LICENSE.txt` (referenciada en la model card)
- Paquete distribuido: `./phrasecut-1.0-en.jseg` (97.736.470 bytes, SHA-256 `cd5ff1d120ee809a7619b3e71f549b7a7c3091bdac5042182317ee582deca51d`)
