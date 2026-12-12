# NAMAA-Space/EgyTalk-AURA-v1

## Resumen

EgyTalk-AURA-v1 es un ajuste fino de Gemma 4 E4B-it desarrollado por NAMAA-Space que convierte un clip de voz en arabe egipcio (hasta 30 segundos) en una unica anotacion JSON estructurada. El modelo no solo transcribe: anade etiquetas de turno de hablante, cuenta el numero de interlocutores y, para cada uno, infiere genero, grupo de edad, velocidad de habla y emocion. Ademas detecta solapamiento de voz, tipos de ruido de fondo y cambios de codigo linguistico.

La innovacion tecnica principal es una fusion multi-capa del codificador de audio: en lugar de pasar unicamente la ultima capa del encoder al modelo de lenguaje (como hace Gemma 4 original), este ajuste pasa la ultima capa mas una suma ponderada aprendida de todas las capas anteriores del encoder (12 pesos escalares entrenados junto con el resto del modelo). Esto mejora la representacion acustica que recibe el LLM.

Con 7.996.156.502 parametros y un repositorio de 17,4 GB, el modelo esta pensado para pipelines de analisis de audio en produccion donde se necesita una salida estructurada y lista para consumir, sin post-procesado adicional. Su licencia Apache 2.0 y su naturaleza de ajuste sobre un modelo base abierto lo hacen relevante para equipos que trabajan con dialectos arabes y necesitan anotacion rica de audio con un solo pase de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B) con fusion multi-capa en el codificador de audio |
| Parametros totales | 7.996.156.502 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (audio de entrada limitado a 30 s por clip) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | ar (arabe, con foco en dialecto egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigo personalizado (`modeling_gemma4_audio_fusion.py`) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B-it, un transformer multimodal que acepta audio y texto. La modificacion clave es la fusion multi-capa del codificador de audio: la salida que se inyecta en el modelo de lenguaje combina la ultima capa del encoder con una suma ponderada aprendida de las capas anteriores, controlada por 12 pesos escalares que se entrenan junto con el resto del modelo. Esta fusion no forma parte de la arquitectura estandar de Gemma 4 y requiere cargar el modelo con `trust_remote_code=True` para que transformers use el fichero `modeling_gemma4_audio_fusion.py`, que reimplementa el forward del encoder de audio de transformers 5.17.

El ajuste fino se realizo sobre voz en arabe egipcio. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica que el conjunto de test retenido (929 clips, 3,12 h, 1.861 hablantes) proviene de tres fuentes completamente excluidas del entrenamiento. El prompt de entrenamiento se incluye en el repositorio (`prompt.txt`) y debe usarse sin modificar. La decodificacion recomendada es greedy con hasta 1.024 tokens nuevos (la respuesta de entrenamiento mas larga tenia 826 tokens) y `enable_thinking=False`. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Transcripcion verbatim de voz en arabe egipcio con etiquetas de turno `Speaker N:` cuando hay mas de un hablante.
- Diarizacion basica: conteo de hablantes y asignacion de un `speaker_id` por interlocutor.
- Analisis de atributos por hablante: genero (`male`, `female`, `unknown`), grupo de edad (`child`, `young_adult`, `adult`, `elderly`, `unknown`), velocidad de habla (`slow`, `normal`, `fast`) y emocion (`neutral`, `happy`, `angry`, `sad`, `surprised`).
- Deteccion de solapamiento de voz (`overlapping_speech`).
- Clasificacion de ruido de fondo entre `room_noise`, `music`, `crowd`, `traffic` y `other`.
- Deteccion de cambios de codigo linguistico (`code_switching`).
- Salida en JSON valido y estructurado, sin necesidad de post-procesado.
- Capacidad multimodal any-to-any heredada del modelo base (audio a texto).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion y anotacion de llamadas de atencion al cliente: el modelo procesa clips de hasta 30 s y devuelve transcripcion con turnos, emocion y velocidad de habla por interlocutor, lo que permite alimentar directamente un CRM o un sistema de analitica de calidad sin pasos intermedios.
- Analisis de encuestas telefonicas y estudios de mercado: la salida estructurada con genero, edad y emocion por hablante facilita la segmentacion automatica de respuestas y la deteccion de tono en entrevistas grabadas.
- Moderacion y monitorizacion de contenido de audio: la deteccion de solapamiento, ruido de fondo y cambios de codigo ayuda a identificar clips problematicos o de baja calidad antes de su publicacion.
- Generacion de subtitulos enriquecidos para medios en arabe egipcio: la transcripcion verbatim con etiquetas de hablante y metadatos de emocion permite crear subtitulos con informacion de entonacion para accesibilidad.
- Investigacion en linguistica y dialectologia: la anotacion automatica de velocidad de habla, emocion y code-switching sobre corpus de arabe egipcio acelera el etiquetado de grandes colecciones de audio.
- Pipeline de datos para entrenamiento de modelos de voz: la salida JSON sirve como etiquetado debil o fuerte para generar datasets de ASR, diarizacion y reconocimiento de emociones en dialectos arabes.
- Analisis de calidad de grabaciones: la deteccion de ruido (`room_noise`, `music`, `crowd`, `traffic`) permite filtrar automaticamente clips no aptos para transcripcion manual o para reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona una evaluacion sobre arabe egipcio con un conjunto de test retenido de 929 clips (3,12 h, 1.861 hablantes) y compara con Gemma 4 E4B-it base, Qwen3-Omni-30B-A3B-Instruct, Qwen2.5-Omni-3B, MOSS-Audio-4B, Jais-ASR, QwenCleo-ASR, EgypTalk-ASR-v2, tawasul-egy-stt y NVIDIA Nemotron 3.5 Transcribe, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos (7.996 millones de parametros), mas overhead de activaciones y cache, por lo que se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16. En GPUs de 16 GB seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB o menos requeriria cuantizacion no documentada.
- Opciones de despliegue: transformers 5.17.0 con `trust_remote_code=True` (unica opcion documentada). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y la dependencia del codigo personalizado de fusion de audio complica su portabilidad a otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion es greedy con hasta 1.024 tokens nuevos, lo que acota el coste por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Salida estructurada | Idiomas | Licencia |
|---|---|---|---|---|---|
| EgyTalk-AURA-v1 | 7,99 B | 30 s | JSON con transcripcion, diarizacion, emocion, ruido, code-switching | ar (egipcio) | Apache 2.0 |
| Gemma 4 E4B-it (base) | no disponible | 30 s | texto libre | multilingue | no disponible |
| Qwen2.5-Omni-3B | 3 B | no disponible | texto libre | multilingue | no disponible |
| MOSS-Audio-4B | 4 B | no disponible | texto libre | no disponible | no disponible |

La comparativa se limita a los modelos citados en la evaluacion de la model card; no se dispone de datos numericos de rendimiento para establecer diferencias cuantitativas. La ventaja diferencial de EgyTalk-AURA-v1 es la salida JSON rica y especifica para arabe egipcio, frente a modelos generalistas que devuelven texto libre.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para arabe egipcio; su comportamiento en otros dialectos arabes o en otros idiomas no esta validado.
- Los clips superiores a 30 s quedan fuera de la longitud de audio soportada por Gemma 4 E4B y no se vieron en entrenamiento; deben dividirse previamente.
- La fusion multi-capa requiere `trust_remote_code=True` y transformers 5.17.0 exacto; sin ello, transformers carga Gemma 4 estandar y descarta los pesos de fusion, degradando la salida.
- El prompt de entrenamiento (`prompt.txt`) debe usarse sin modificar; otros prompts no han sido probados.
- Riesgo de alucinacion en la transcripcion y en los atributos inferidos (edad, emocion, genero), especialmente con audio ruidoso o hablantes no vistos en entrenamiento.
- La diarizacion es basica (conteo y etiquetas de turno), no un sistema de diarizacion robusto; puede fallar con solapamiento intenso o muchos hablantes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propias condiciones que conviene revisar.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia de alto rendimiento (vLLM, TGI), lo que limita el despliegue a gran escala.
- El modelo tiene pocas descargas (154) y likes (13), lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NAMAA-Space/EgyTalk-AURA-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper de referencia (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
- Paper de referencia (arxiv:2410.04527): https://arxiv.org/abs/2410.04527
- Paper de referencia (arxiv:2412.13788): https://arxiv.org/abs/2412.13788
