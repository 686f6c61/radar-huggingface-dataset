# Elshaday/whisper-large-v3-afar

## Resumen

Whisper Large-v3 Afar es un ajuste fino supervisado del modelo openai/whisper-large-v3 de OpenAI, publicado por el usuario Elshaday en Hugging Face, especializado en reconocimiento automatico del habla (ASR) para el idioma afar (codigo ISO 639-1: aa), una lengua cushitica de Etiopia, Eritrea y Yibuti. El modelo parte de los 1.543.490.560 parametros de Whisper Large-v3 y se ha entrenado con datos de habla afar del corpus LacunaSpeech.

La relevancia de este modelo radica en que el afar no esta soportado de forma nativa por el tokenizador de Whisper. Para resolverlo, el autor utiliza el token de idioma somali como indicacion de decodificacion, un recurso habitual en adaptaciones de Whisper a lenguas de bajos recursos. El resultado es un modelo con una tasa de error de palabras (WER) del 37,24 % y una tasa de error de caracteres (CER) del 13,69 %, orientado a aplicaciones de transcripcion en un idioma con escasos recursos y herramientas disponibles.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 6,2 GB y compatibilidad con la libreria transformers y con endpoints de inferencia. Su publicacion, fechada en diciembre de 2026, lo posiciona como una de las pocas opciones abiertas especificas para ASR en afar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con atencion) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors que permiten cuantizacion posterior con herramientas externas |
| Idiomas soportados | afar (aa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Large-v3: un transformer de tipo encoder-decoder disenado para reconocimiento automatico del habla, con entrada de audio muestreada a 16 kHz y salida de tokens de texto. El modelo base de OpenAI cuenta con 1.543.490.560 parametros, coherente con los metadatos del repositorio.

El ajuste fino se realizo de forma supervisada (supervised fine-tuning) sobre datos de habla afar procedentes del corpus LacunaSpeech. Dado que el tokenizador de Whisper no incluye un token especifico para el afar, el autor emplea el token de idioma somali (`language="somali"`) como indicacion de decodificacion en tiempo de inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas adicionales como RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en afar a partir de audio de 16 kHz.
- Tarea de transcripcion (`task="transcribe"`) sobre audio mono.
- Integracion con la libreria transformers mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- Uso del token de idioma somali como indicacion de decodificacion para el afar.
- Capacidades nativas de Whisper Large-v3 heredadas del modelo base, como la deteccion de segmentos y el procesamiento de audio largo en funcion de la configuracion del pipeline.
- No se documentan capacidades de traduccion, tool calling, agentes ni procesamiento de imagen o video.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en afar: el modelo permite convertir audio etnografico o linguistico a texto para investigacion, usando audio remuestreado a 16 kHz y la indicacion de idioma somali.
- Archivado digital de patrimonio oral: transcripcion de relatos, poesia y tradicion oral en afar para su conservacion y busqueda textual.
- Subtitulado y accesibilidad para contenido audiovisual en afar: generacion de transcripciones que posteriormente pueden servir como base para subtitulos.
- Sistemas de atencion ciudadana en regiones de habla afar: transcripcion de llamadas o mensajes de voz a texto para su posterior clasificacion o respuesta.
- Investigacion linguistica y desarrollo de recursos: generacion de corpus textuales en afar a partir de audio para estudios foneticos y lexicos.
- Educacion y e-learning: transcripcion de clases o materiales audiovisuales en afar para su distribucion en texto.
- Integracion en pipelines de datos con transformers: procesamiento por lotes de audio mediante `WhisperProcessor` y `generate()` para construir conjuntos de datos etiquetados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Word Error Rate (WER) | 37,24 % |
| Character Error Rate (CER) | 13,69 % |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR) ni comparaciones con otros modelos de ASR en afar.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32) con 1.543.490.560 parametros: aproximadamente 6,2 GB solo para pesos, mas el overhead de activaciones y del procesador de audio.
- En fp16/bf16 la huella de pesos se reduce a unos 3,1 GB, lo que permite inferencia en GPUs consumer con 8 GB o mas, como la RTX 3070, RTX 4060 Ti o RTX 4070.
- GPU recomendadas para produccion: A100, H100 o L40S para alto throughput; RTX 4090 para entornos de desarrollo y experimentacion.
- Opciones de despliegue: transformers (referencia directa de la model card), endpoints de inferencia del Hub; vLLM, llama.cpp o Ollama no estan documentados como soportados en la informacion disponible para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en afar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elshaday/whisper-large-v3-afar | 1.543.490.560 | no disponible | WER 37,24 %, CER 13,69 % | Apache 2.0 | Hugging Face (40 descargas, 0 likes) |
| openai/whisper-large-v3 | 1.543.490.560 | no disponible | no soporta afar de forma nativa | MIT (modelo base) | Hugging Face (modelo oficial de OpenAI) |
| Otros modelos de ASR especificos para afar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de suficiente informacion sobre modelos comparables especificos para ASR en afar en los datos proporcionados.

## Limitaciones y advertencias

- La tasa de error de palabras (37,24 %) es elevada para aplicaciones de transcripcion de alta precision; conviene validar el rendimiento en el dominio concreto de uso antes de desplegar en produccion.
- El afar no esta soportado nativamente por el tokenizador de Whisper; el modelo depende del token de idioma somali como indicacion, lo que puede introducir sesgos o confusiones en contextos donde el somali y el afar comparten fonetica o vocabulario.
- No se documenta el tamano ni la diversidad del corpus de entrenamiento (LacunaSpeech) ni la composicion de hablantes, dialectos o dominios, por lo que el rendimiento fuera del dominio de entrenamiento es incierto.
- Riesgo de alucinacion en segmentos de silencio, ruido o audio de baja calidad, comportamiento conocido en la familia Whisper.
- Idiomas soportados limitados al afar, con posible degradacion en presencia de code-switching o mezcla con otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar las condiciones de atribucion del modelo base de OpenAI.
- El modelo tiene un historial muy reciente y escaso (40 descargas, 0 likes), por lo que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elshaday/whisper-large-v3-afar
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Corpus LacunaSpeech: no disponible (no se proporciona URL en la informacion)
- Paper, blog o repositorio adicional: no disponible
