# EYEDOL/whisper-tiny-en-pidgin-v2

## Resumen

EYEDOL/whisper-tiny-en-pidgin-v2 es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino de Whisper Tiny sobre un corpus de audio y texto en pidgin nigeriano (EYEDOL/nigerian-pidgin-audio-text). Lo desarrolla el usuario EYEDOL y se publica en Hugging Face con pesos en formato safetensors, con un total de 37.760.256 parámetros y un tamaño de repositorio de 0,2 GB.

El modelo aborda un problema concreto: la baja cobertura de variedades lingüísticas no estándar en los sistemas ASR generalistas. El pidgin nigeriano es una lengua criolla de uso extendido en Nigeria, y los modelos Whisper originales rinden peor en ella que en inglés estándar. Este ajuste fino busca mejorar la transcripción en ese dominio específico.

Es relevante por su tamaño reducido, que permite inferencia en hardware modesto, y porque publica una métrica objetiva de error (WER del 17,1 % sobre 1.000 clips de test), lo que facilita la evaluación comparativa. No obstante, la información pública del repositorio es escasa: no se detallan la licencia ni el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (transformer encoder-decoder para ASR) |
| Parametros totales | 37.760.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper Tiny, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | en (etiqueta declarada; el ajuste se orienta a pidgin nigeriano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Tiny de OpenAI, un transformer encoder-decoder diseñado para transcripción de voz y traducción de audio, con 37,76 millones de parámetros. El ajuste fino se realizó sobre el modelo base EYEDOL/whisper-tiny-en-pidgin, que a su vez deriva de Whisper Tiny en inglés.

El entrenamiento se llevó a cabo con el conjunto de datos EYEDOL/nigerian-pidgin-audio-text. La model card indica una métrica de evaluación WER (Word Error Rate) y reporta un 17,1 % sobre 1.000 clips de dev_test. No se documentan en la información disponible el número de tokens o horas de audio, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en ASR). Tampoco se describen innovaciones técnicas adicionales más allá del ajuste fino supervisado.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en pidgin nigeriano y, por herencia del modelo base, en inglés.
- Salida de texto con marcas de tiempo si se usa el pipeline estándar de Whisper (no confirmado en la ficha).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas: la etiqueta de idioma es únicamente "en".
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de conversaciones en pidgin nigeriano para atención al cliente: el modelo puede convertir grabaciones de llamadas o mensajes de voz en texto para su posterior análisis o archivado, aprovechando su ajuste específico a esa variedad.
- Subtitulado y accesibilidad de contenido audiovisual en pidgin: útil para generar subtítulos automáticos de vídeos, pódcasts o retransmisiones dirigidas a audiencias nigerianas.
- Investigación lingüística y creación de corpus: permite transcribir grabaciones de campo y construir datasets anotados de pidgin con menor esfuerzo manual, dado el WER reportado del 17,1 %.
- Sistemas de voz a texto en aplicaciones móviles de bajo consumo: su tamaño de 37,76 millones de parámetros y 0,2 GB de pesos lo hacen viable en dispositivos con recursos limitados.
- Análisis de opinión y monitorización de medios sociales a partir de audio: transcripción de notas de voz o clips para alimentar pipelines de análisis de sentimiento en comunidades que usan pidgin.
- Prototipado de asistentes de voz locales: como componente ASR en pipelines de voz a texto para pruebas de concepto en entornos con poca GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER | 17,1 % | 1.000 clips de dev_test (EYEDOL/nigerian-pidgin-audio-text) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es de ASR y no de generación de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión fp32 (37,76 millones de parámetros); aproximadamente 0,15-0,3 GB en fp16/bf16, más el overhead de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer (GTX 10xx en adelante) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de Whisper), faster-whisper, whisper.cpp, ONNX Runtime; vLLM y TGI no son aplicables a este tipo de modelo ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EYEDOL/whisper-tiny-en-pidgin-v2 | 37,76 M | no disponible | WER 17,1 % (dev_test pidgin) | no disponible | Hugging Face |
| openai/whisper-tiny | 39 M | 30 s de audio | WER variable; no ajustado a pidgin | MIT (según el modelo original) | Hugging Face |
| EYEDOL/whisper-tiny-en-pidgin | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada; los valores de openai/whisper-tiny se indican como referencia general y no como resultado medido en este conjunto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la ficha; al tratarse de un ajuste sobre un corpus específico, puede presentar sesgos hacia el dominio y acento del dataset de entrenamiento.
- Riesgo de alucinación: los modelos Whisper pueden generar texto inventado en segmentos con silencio o ruido; no hay información sobre mitigaciones aplicadas.
- Limitaciones de contexto o idioma: la etiqueta de idioma es únicamente "en"; el rendimiento fuera del pidgin nigeriano o del inglés no está documentado.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede confirmar su uso comercial sin consultar al autor.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; conviene validar el modelo en datos propios antes de desplegarlo. El WER del 17,1 % implica que aproximadamente uno de cada seis tokens se transcribe de forma incorrecta en el conjunto de test, lo que puede ser insuficiente para aplicaciones sensibles sin post-procesado.

## Enlaces

- Hugging Face: https://huggingface.co/EYEDOL/whisper-tiny-en-pidgin-v2
- Modelo base: https://huggingface.co/EYEDOL/whisper-tiny-en-pidgin
- Dataset: https://huggingface.co/datasets/EYEDOL/nigerian-pidgin-audio-text
