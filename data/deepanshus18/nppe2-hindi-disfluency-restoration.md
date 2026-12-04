# deepanshus18/nppe2-hindi-disfluency-restoration

## Resumen

NPPE-2 Hindi Verbatim Disfluency Restoration es un sistema multimodal de dos etapas publicado por el usuario deepanshus18 en Hugging Face. Su objetivo es convertir transcripciones literales de habla espontanea en hindi (con repeticiones, falsos arranques, muletillas y reformulaciones) en transcripciones limpias y legibles. El sistema combina un modelo de reconocimiento automatico del habla (ASR) afinado y un modelo de lenguaje multimodal que fusiona la salida del ASR con caracteristicas acusticas para producir el texto restaurado.

La primera etapa es un "model soup" de tres pliegues con promediado de pesos sobre `openai/whisper-large-v3-turbo`, afinado para transcribir habla disfluente en hindi de forma literal. La segunda etapa es un `Qwen/Qwen2.5-1.5B-Instruct` afinado como modelo de fusion audio-texto, entrenado sobre los dos mejores haces de salida del ASR, estadisticas de deteccion de actividad de voz (VAD) y transcripciones limpias multivista.

El modelo es relevante para pipelines de subtitulado, transcripcion de entrevistas y actas de reuniones en hindi, donde la transcripcion literal es poco util para el lector final. El repositorio ocupa 4,7 GB y se distribuye bajo licencia Apache 2.0. No se han publicado resultados de benchmarks ni detalles cuantitativos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de dos etapas: encoder-decoder transformer (Whisper large-v3-turbo) para ASR y transformer decoder-only (Qwen2.5-1.5B-Instruct) para fusion audio-texto |
| Parametros totales | No disponible (Whisper large-v3-turbo ronda los 809 M y Qwen2.5-1.5B-Instruct tiene 1,5 B, pero el total del sistema no se detalla) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 4,7 GB |
| Pipeline declarado | Automatic-speech-recognition |
| Etiquetas | speech, automatic-speech-recognition, disfluency-restoration, multimodal, whisper, qwen2.5 |

## Arquitectura y entrenamiento

El sistema se organiza en dos subdirectorios. `asr_turbo/` contiene un modelo soup de tres pliegues obtenido promediando los pesos de tres ejecuciones de ajuste fino de `openai/whisper-large-v3-turbo` sobre habla disfluente en hindi. El promediado de pesos (model soup) es una tecnica de ensamblado que suele mejorar la robustez y la generalizacion respecto a un unico ajuste fino, sin incrementar el coste de inferencia. La salida de esta etapa es una transcripcion literal que conserva las disfluencias.

`fusion_qwen/` contiene un ajuste fino de `Qwen/Qwen2.5-1.5B-Instruct` como modelo de fusion audio-texto. La entrada combina los dos mejores haces (top-2 beams) del ASR, estadisticas de VAD y transcripciones limpias multivista, lo que sugiere un esquema de entrenamiento supervisado con multiples referencias limpias por utterance. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta etapa; el ajuste fino parte de un modelo ya alineado por instrucciones.

No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal o mecanismos de pensamiento explicito. La innovacion principal es el planteamiento de dos etapas con fusion multimodal de caracteristicas acusticas y textuales para la restauracion de disfluencias.

## Capacidades

- Reconocimiento automatico del habla en hindi sobre audio disfluente, con transcripcion literal en la primera etapa.
- Restauracion de disfluencias: eliminacion de repeticiones, falsos arranques, muletillas y reformulaciones para producir texto limpio.
- Fusion multimodal audio-texto: el modelo de segunda etapa combina la hipotesis ASR con estadisticas de VAD y multiples vistas de transcripcion limpia.
- Procesamiento de habla espontanea en hindi, incluyendo conversacion y entrevistas.
- Salida en texto plano restaurado, apta para subtitulos y actas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio adicionales ni modo de razonamiento explicito.
- Cobertura multilingue limitada al hindi segun la model card.

## Casos de uso

- Subtitulado de videos en hindi: el pipeline transcribe el audio con Whisper afinado y restaura las disfluencias con Qwen, generando subtitulos legibles para YouTube o plataformas educativas sin edicion manual.
- Actas de reuniones y entrevistas: se graba la reunion, se ejecuta el ASR literal y la etapa de fusion elimina repeticiones y reformulaciones, produciendo un texto apto para revision y archivo.
- Transcripcion de entrevistas de investigacion cualitativa: el investigador obtiene una transcripcion limpia en hindi que reduce el tiempo de codificacion manual, manteniendo el contenido semantico.
- Generacion de conjuntos de datos de habla limpia: a partir de grabaciones disfluentes se generan pares literal-limpio que pueden usarse para entrenar otros modelos de restauracion o normalizacion.
- Accesibilidad y documentacion de podcasts: conversion de episodios en hindi a transcripciones publicables en webs o newsletters, con menos ruido textual.
- Preprocesado para traduccion automatica: al eliminar disfluencias antes de traducir, se reduce el ruido de entrada y se mejora la calidad de la traduccion hindi a otras lenguas.
- Analisis de llamadas de atencion al cliente: transcripcion y limpieza de conversaciones telefonicas en hindi para su posterior analisis de sentimiento o extraccion de temas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, Whisper large-v3-turbo en fp16 requiere del orden de 2 GB y Qwen2.5-1.5B-Instruct en fp16 alrededor de 3 GB, por lo que el pipeline completo en fp16 podria situarse en torno a 5-6 GB, aunque esta cifra no la confirma el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer con 8-12 GB de VRAM deberia poder ejecutar ambas etapas en fp16 de forma secuencial.
- Cabe en GPU consumer: probablemente si, en tarjetas con 8 GB o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: no documentadas. Al estar en safetensors, es compatible con bibliotecas de inferencia de transformers; no se han publicado variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NPPE-2 Hindi Disfluency Restoration | No disponible (Whisper large-v3-turbo + Qwen2.5-1.5B) | No disponible | ASR y restauracion de disfluencias en hindi | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s de audio por ventana | ASR multilingue | MIT | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | No especificado en esta ficha | Instrucciones y generacion de texto | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo cubre hindi; no se documenta soporte para otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- El sistema depende de dos etapas encadenadas: un error en el ASR literal puede propagarse a la restauracion.
- No se documentan sesgos conocidos, pero al entrenarse sobre un corpus no especificado puede heredar sesgos del dominio y de los hablantes de ese corpus.
- Riesgo de alucinacion en la etapa Qwen: al ser un modelo generativo, podria alterar el contenido semantico al "limpiar" el texto; no se documentan medidas de mitigacion.
- No se especifican los datos de entrenamiento ni el proceso de evaluacion, lo que dificulta la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se documentan requisitos de hardware ni opciones de cuantizacion, lo que complica el despliegue en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepanshus18/nppe2-hindi-disfluency-restoration
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
