# csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano

## Resumen

sherpa-onnx-cohere-transcribe-2.0-nano es una exportación a formato ONNX del modelo CohereLabs/cohere-transcribe-2.0-nano, realizada por csukuangfj para su uso con el runtime sherpa-onnx. Se trata de un modelo de reconocimiento automático del habla (ASR) orientado a la transcripción de audio, empaquetado en dos componentes separados (encoder y decoder) que se ejecutan de forma offline mediante la herramienta sherpa-onnx-offline.

El repositorio no incluye información sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento del modelo original. La model card se limita a documentar el proceso de exportación desde el repositorio de CohereLabs y a proporcionar un ejemplo de invocación con la CLI de sherpa-onnx, indicando el parámetro de idioma (`--cohere-transcribe-language=en`) y el uso de ficheros de tokens y de audio de prueba.

Su relevancia radica en que permite ejecutar un modelo de transcripción de Cohere dentro del ecosistema sherpa-onnx, lo que facilita el despliegue en entornos donde ONNX Runtime es preferible a frameworks como PyTorch. El tamaño del repositorio es de 1,9 GB, lo que da una idea aproximada del peso de los pesos exportados, aunque no se detalla su desglose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; exportado como encoder ONNX + decoder ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el ejemplo de uso emplea `--cohere-transcribe-language=en`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cohere-encoder.onnx, cohere-decoder.onnx) + tokens.txt |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original (tipo de transformer, mecanismo de atención, tamaño de las capas) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card únicamente documenta que se trata de una exportación ONNX del modelo CohereLabs/cohere-transcribe-2.0-nano, generada con el script `scripts/cohere_transcribe/v2/export_onnx.py`.

La estructura de despliegue separa el modelo en un encoder y un decoder, ambos en formato ONNX, acompañados de un fichero `tokens.txt` con el vocabulario. Esta separación es típica de los pipelines de ASR encoder-decoder y permite ejecutar la inferencia con sherpa-onnx sin dependencias de PyTorch. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Reconocimiento automático del habla (ASR) offline mediante sherpa-onnx-offline.
- Transcripción de audio con selección de idioma mediante el parámetro `--cohere-transcribe-language` (el ejemplo documentado usa inglés, `en`).
- Ejecución sobre ONNX Runtime, sin requerir PyTorch en el entorno de inferencia.
- Procesamiento por lotes de ficheros de audio a través de la CLI de sherpa-onnx.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- El alcance multilingüe no está especificado en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo puede procesar ficheros de audio de forma offline con sherpa-onnx-offline, lo que resulta adecuado para entornos donde no se desea enviar audio a servicios en la nube.
- Subtitulado de vídeos y podcasts: la CLI permite procesar ficheros de audio por lotes y generar transcripciones que después se alinean con la pista de vídeo.
- Sistemas de dictado en aplicaciones de escritorio: al ejecutarse sobre ONNX Runtime, puede integrarse en aplicaciones nativas ligeras sin dependencias de PyTorch.
- Preprocesado de datos para entrenamiento de modelos de lenguaje: transcripción masiva de corpus de audio para construir datasets de texto.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de voz en texto para su análisis posterior o su indexación.
- Accesibilidad: generación de subtítulos automáticos en tiempo casi real en herramientas locales, siempre que el hardware disponible permita la latencia adecuada.
- Investigación en ASR: servir como baseline reproducible en formato ONNX para comparar con otros modelos dentro del ecosistema sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (1,9 GB) incluye los pesos ONNX, pero no se desglosa el consumo en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ejecutarse sobre ONNX Runtime podría usar CPU o GPU, pero no se documenta.
- Opciones de despliegue: sherpa-onnx (herramienta `sherpa-onnx-offline`), con encoder y decoder ONNX separados y fichero de tokens.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones que permitan una comparación rigurosa con otros modelos ASR.

## Limitaciones y advertencias

- No se especifica la licencia del modelo ni del repositorio, por lo que no puede confirmarse su uso comercial.
- No se documentan los idiomas soportados más allá del ejemplo en inglés; el soporte multilingüe es incierto.
- No hay información sobre sesgos, tasa de alucinación o precisión en dominios específicos (audio con ruido, acentos, jerga técnica).
- Al ser una exportación ONNX de un modelo de terceros, cualquier limitación del modelo original se hereda; conviene consultar el repositorio CohereLabs/cohere-transcribe-2.0-nano para obtener la model card original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan límites de duración de audio ni de longitud de contexto para la transcripción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-cohere-transcribe-2.0-nano
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
