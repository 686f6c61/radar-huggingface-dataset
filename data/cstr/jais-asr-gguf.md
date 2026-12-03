# cstr/jais-asr-GGUF

## Resumen

Jais-ASR GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) IFM/Jais-ASR, desarrollado por el Instituto de Innovación de la Fundación Mohamed bin Zayed (IFM). El modelo original está especializado en la transcripción de audio en árabe y también admite inglés, con un total de 5.718.014.352 parámetros. Esta versión GGUF la publica el usuario cstr para su uso con el motor CrispASR (backend `jais-asr`), lo que facilita la inferencia local sin depender de PyTorch.

La relevancia de esta conversión reside en que permite ejecutar un modelo ASR de gran tamaño en entornos con recursos limitados gracias a las tres cuantizaciones disponibles (f16, q8_0 y q4_k), reduciendo el peso desde 11,45 GB hasta 3,24 GB. El modelo está pensado para transcripción de audio en árabe, incluyendo la detección de dialectos, y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Al tratarse de una conversión y no de un modelo nuevo, las capacidades, la arquitectura y el entrenamiento descritos corresponden al modelo base IFM/Jais-ASR, del que esta ficha solo puede reflejar los datos disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura del checkpoint base no especificada en la informacion) |
| Parametros totales | 5.718.014.352 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (11,45 GB), q8_0 (6,09 GB), q4_k (3,24 GB) |
| Idiomas soportados | arabe (incluye deteccion de dialectos) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base IFM/Jais-ASR en la documentación proporcionada. Se trata de un modelo de reconocimiento automático del habla (ASR) con 5.718.014.352 parámetros, orientado principalmente al árabe, con soporte de inglés y capacidad de detección de dialectos o de abstención cuando la confianza es baja. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta publicación es la conversión a GGUF y su integración con CrispASR, que permite seleccionar el backend `jais-asr` y precargar la etiqueta de idioma mediante el parámetro `-l` (por ejemplo, `-l EG` para árabe egipcio o `-l en` para inglés). El autor indica que la conversión se verificó contra el pipeline PyTorch original del checkpoint mediante comparación por etapas (crispasr-diff) y transcripciones en clips de árabe e inglés.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe, con soporte de dialectos y capacidad de abstención cuando no se identifica con claridad.
- Transcripción de audio en inglés.
- Selección manual de idioma o dialecto mediante etiquetas (`-l EG`, `-l en`, etc.).
- Detección automática de idioma/dialecto cuando no se especifica etiqueta.
- Ejecución local mediante el motor CrispASR con backend `jais-asr`.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en árabe: el modelo permite convertir audio a texto con detección de dialecto, útil para actas y documentación en entornos corporativos de la región.
- Subtitulado automático de vídeo: integrado en un pipeline con CrispASR, se puede generar pistas de subtítulos en árabe e inglés a partir de archivos de audio o vídeo.
- Atención al cliente en centros de contacto: transcripción de llamadas en árabe para análisis de calidad, búsqueda de texto en grabaciones y cumplimiento normativo.
- Investigación lingüística y dialectología: la capacidad de etiquetar dialectos (`-l EG`, etc.) facilita la clasificación y el estudio de variantes del árabe en corpus de audio.
- Archivado y accesibilidad de contenido audiovisual: conversión de archivos de audio históricos o de archivo a texto buscable, ejecutable en local gracias a las cuantizaciones q4_k y q8_0.
- Despliegue en entornos con recursos limitados: la versión q4_k (3,24 GB) permite ejecutar el modelo en equipos sin GPU dedicada de gran capacidad, útil para prototipos y pruebas en campo.
- Transcripción bilingüe árabe-inglés: útil en contextos educativos o de negocios donde se mezclan ambos idiomas en una misma grabación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,5 GB para f16, 6,1 GB para q8_0 y 3,3 GB para q4_k, más el overhead del motor CrispASR.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070, A10) puede ejecutar la versión q8_0, y una GPU con 16-24 GB (RTX 4080, RTX 4090, A100) la versión f16.
- Cabe en GPU de consumo: sí, la versión q4_k en GPUs con 4-6 GB o más; la q8_0 en GPUs de 8 GB o más.
- Opciones de despliegue: CrispASR (backend `jais-asr`) es el motor indicado por el autor; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Solo se documentan árabe e inglés como idiomas soportados; el rendimiento en otras lenguas no está garantizado.
- El modelo puede abstenerse o elegir dialecto por defecto cuando no se especifica la etiqueta de idioma, lo que puede producir transcripciones inconsistentes si no se configura `-l`.
- Riesgo de errores de transcripción en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento; no se documentan métricas de tasa de error (WER).
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados (médico, legal, técnico).
- La licencia Apache-2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre la calidad de la cuantización; se recomienda validar contra el pipeline PyTorch original.
- El modelo base IFM/Jais-ASR debe consultarse para conocer restricciones adicionales, ya que esta ficha solo cubre la conversión GGUF.

## Enlaces

- [cstr/jais-asr-GGUF en Hugging Face](https://huggingface.co/cstr/jais-asr-GGUF)
- [IFM/Jais-ASR (modelo base) en Hugging Face](https://huggingface.co/IFM/Jais-ASR)
- [CrispASR (repositorio del motor)](https://github.com/CrispStrobe/CrispASR)
