# jafarahmadi/SedaNevis-v1.5-persian-farsi

## Resumen

SedaNevis-v1.5-persian-farsi es un modelo de reconocimiento automatico del habla (ASR) en persa/farsi desarrollado por el usuario jafarahmadi y publicado en Hugging Face bajo el identificador `jafarahmadi/SedaNevis-v1.5-persian-farsi`. El modelo esta construido sobre la libreria NeMo de NVIDIA y emplea una arquitectura Conformer con decodificacion hibrida RNNT y CTC, lo que permite obtener transcripciones y marcas de tiempo (timestamps) utiles para generacion de subtitulos.

El modelo resuelve la tarea de transcripcion de audio en farsi con soporte de alineamiento temporal, un nicho con relativamente pocas opciones abiertas de calidad. Su relevancia radica en que cubre un idioma de bajos recursos con una licencia permisiva (Apache 2.0) y un tamano de repositorio de 0,5 GB, lo que facilita su despliegue en entornos con recursos moderados.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se dispone de datos publicados sobre volumen de descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con decodificador hibrido RNNT + CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa/farsi (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato NeMo (.nemo), no disponible el detalle de ficheros internos |
| Libreria | NeMo (NVIDIA) |
| Tamano del repositorio | 0,5 GB |
| Pipeline | automatic-speech-recognition |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo sigue el patron estandar de los sistemas ASR de NeMo: un encoder Conformer (combinacion de capas de auto-atencion y convolucion) seguido de un decodificador hibrido que combina RNNT (Recurrent Neural Network Transducer) y CTC (Connectionist Temporal Classification). La decodificacion RNNT suele ofrecer mejor precision en transcripcion, mientras que CTC facilita el alineamiento y la generacion de timestamps por token o por palabra, lo que explica la inclusion de la etiqueta `timestamps` y `subtitle-generation`.

No se han publicado en la informacion disponible detalles sobre el numero de tokens o horas de audio utilizadas en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o ajuste fino con datos etiquetados adicionales. Tampoco se documenta el uso de decodificacion especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Transcripcion de audio en persa/farsi a texto.
- Reconocimiento automatico del habla con salida alineada temporalmente (timestamps).
- Generacion de subtitulos a partir de audio, gracias al soporte de marcas de tiempo.
- Decodificacion hibrida RNNT + CTC, lo que permite elegir el modo de decodificacion segun el equilibrio entre precision y velocidad.
- Integracion con el ecosistema NeMo (NVIDIA) para pipelines de ASR.
- Soporte de un unico idioma (farsi); no se documenta capacidad multilingue.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Generacion de subtitulos para video en farsi: el modelo produce transcripciones con timestamps, lo que permite alinear el texto con la pista de audio y exportar ficheros SRT o VTT para plataformas de video.
- Transcripcion de reuniones y llamadas en persa: se puede integrar en un pipeline que reciba audio de conferencias y genere actas o resumenes posteriormente con un modelo de lenguaje.
- Sistemas de atencion al cliente en farsi: transcripcion de llamadas para analisis de calidad, deteccion de palabras clave o cumplimiento normativo.
- Indexacion y busqueda de archivos de audio: convertir grabaciones en texto para habilitar busqueda semantica sobre el contenido hablado.
- Accesibilidad: generacion de subtitulos en directo o diferido para contenido audiovisual dirigido a personas con discapacidad auditiva.
- Archivado de medios de comunicacion: transcripcion masiva de emisiones de radio o television en farsi para su catalogacion y consulta.
- Investigacion en procesamiento del habla: punto de partida para ajuste fino o evaluacion de sistemas ASR en un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,5 GB, el modelo es compatible con GPUs de gama media, aunque el consumo real depende del tamano exacto del Conformer y del modo de decodificacion.
- GPU recomendadas: no disponible; por el tamano del repositorio, es razonable esperar que funcione en GPUs consumer como RTX 3060 o superiores, asi como en A100/H100 para procesamiento por lotes.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,5 GB, aunque no se confirma en la documentacion.
- Opciones de despliegue: NeMo (NVIDIA) como libreria nativa; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| SedaNevis-v1.5-persian-farsi | Farsi (fa) | Conformer + RNNT/CTC (NeMo) | Apache 2.0 | Gated en Hugging Face |
| Whisper (OpenAI) | Multilingue (incluye fa) | Transformer encoder-decoder | MIT | Abierto |
| wav2vec2 / MMS (Meta) | Multilingue | Transformer | MIT / CC-BY-NC | Abierto |

Whisper y los modelos MMS de Meta cubren el farsi como parte de un conjunto multilingue, mientras que SedaNevis se especializa en farsi con soporte nativo de timestamps y decodificacion hibrida. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face para descargar el modelo, lo que anade un paso previo en cualquier pipeline automatizado.
- Un solo idioma: el modelo solo soporta farsi; no es adecuado para audio multilingue sin un detector de idioma previo.
- Sin datos de entrenamiento publicados: no se conoce la composicion del dataset ni el dominio de audio cubierto, por lo que el rendimiento en acentos, ruido o jerga especifica es incierto.
- Riesgo de errores de transcripcion en audio con ruido, solapamiento de hablantes o terminologia tecnica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Al ser un modelo ASR, no genera texto libre ni razona; su uso esta limitado a transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/jafarahmadi/SedaNevis-v1.5-persian-farsi
- Libreria NeMo (NVIDIA): no se proporciona enlace en la informacion disponible.
