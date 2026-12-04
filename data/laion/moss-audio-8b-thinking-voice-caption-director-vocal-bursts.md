# laion/moss-audio-8b-thinking-voice-caption-director-vocal-bursts

## Resumen

MOSS-Audio-8B-Thinking Voice Caption Director Vocal Bursts es un adaptador LoRA de rango 128 desarrollado por LAION sobre el modelo de audio-lenguaje MOSS-Audio-8B-Thinking de OpenMOSS. El adaptador especializa el modelo base en tres tareas concretas de anotacion de voz en ingles: generar una "caption" descriptiva de lo que un oyente percibe en una grabacion (respiraciones, cambios de tono, ritmo de la frase, timbre), generar una "director caption" con instrucciones para que un interprete reproduzca la misma entrega vocal, y clasificar sonidos vocales no verbales aislados con una unica etiqueta de clase.

El modelo resuelve el problema de la anotacion paralinguistica a escala: describir no solo el contenido linguistico de un audio, sino tambien las caracteristicas prosodicas y de entrega (registro, esfuerzo vocal, tension, resonancia, pausas, respiraciones, vocal fry) que son relevantes para la sintesis de voz expresiva, el doblaje y la direccion de actores de voz. El adaptador se publica como un unico fichero de 1,40 GB que se aplica sobre los pesos originales del modelo base (18,1 GB), descargados desde una revision fijada de OpenMOSS.

La relevancia actual del adaptador reside en su enfoque de bajo coste: en lugar de reentrenar un modelo de audio-lenguaje completo, LAION publica un LoRA de rango 128 que anade capacidades de anotacion paralinguistica y direccion vocal sobre un modelo de 8B ya existente. El modelo base emplea un modo de respuesta directa con prefijo de pensamiento vacio, tanto en entrenamiento como en inferencia, lo que simplifica el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre MOSS-Audio-8B-Thinking, modelo de audio-lenguaje |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 8B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria PEFT) |
| Tamano del adaptador | 1,40 GB |
| Tamano del modelo base | 18,1 GB |
| Rango LoRA | 128 |
| Modo de inferencia | Respuesta directa con prefijo de pensamiento vacio |
| Pipeline | audio-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 aplicado sobre el modelo MOSS-Audio-8B-Thinking de OpenMOSS, un modelo de audio-lenguaje de 8B parametros. El adaptador no modifica la arquitectura del modelo base; anade matrices de bajo rango en las capas seleccionadas para especializar la generacion hacia las tres tareas de anotacion vocal. Tanto el entrenamiento como la inferencia emplean el modo de respuesta directa con prefijo de pensamiento vacio, es decir, el modelo no genera etiquetas think en el flujo de produccion.

El entrenamiento se realizo sobre tres conjuntos de datos: `laion/whisper-gemini-voice-annotations` (anotaciones de voz generadas con Whisper y Gemini), `laion/improved_synthetic_vocal_burts` (sonidos vocales no verbales sinteticos mejorados) y `TTS-AGI/vocal-bursts-clean-reannotated` (sonidos vocales reanotados). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El adaptador se distribuye junto con un helper que descarga y verifica los pesos originales del modelo base desde una revision fijada de OpenMOSS.

## Capacidades

- Generacion de captions descriptivas de audio: describe lo que un oyente percibe en una grabacion de voz, incluyendo respiraciones prolongadas, cambios de tono, ritmo de la frase, timbre y caracteristicas prosodicas.
- Generacion de director captions: produce instrucciones para que un interprete reproduzca la misma entrega vocal, con indicaciones sobre ataque, cadencia, registro, pausas y cierre de frase.
- Clasificacion de sonidos vocales no verbales: asigna una unica etiqueta de clase a sonidos vocales aislados y cortos.
- Analisis paralinguistico: identifica registro vocal (baritono, resonancia de pecho), esfuerzo vocal, tension, nivel de arousal, emocion y estilo de entrega.
- Deteccion de elementos no verbales: respiraciones, vocal fry, pausas, autocorrecciones y cambios de pitch.
- Procesamiento de audio en ingles: el adaptador esta entrenado y evaluado exclusivamente en ingles.
- Integracion con PEFT: el adaptador se carga sobre el modelo base mediante la libreria PEFT.
- No se especifica soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Anotacion de corpus de voz para entrenamiento de TTS expresivo: el adaptador genera captions detalladas de cada clip que describen timbre, prosodia y entrega, lo que permite etiquetar grandes volumenes de audio para entrenar modelos de sintesis de voz con control de estilo.
- Direccion de actores de voz y doblaje: a partir de una grabacion de referencia, el modelo produce instrucciones concretas ("ataque suave y respirado en la primera clausula, cadencia sostenida y wistful en la segunda") que un interprete puede seguir para recrear la entrega.
- Control de calidad en pipelines de sintesis de voz: comparar la caption generada por el modelo sobre el audio sintetizado con la caption esperada para verificar que la entrega cumple las especificaciones de estilo.
- Clasificacion de sonidos vocales no verbales en datasets: el modo classify asigna una etiqueta unica a risas, suspiros, respiraciones y otros sonidos aislados, util para limpiar y organizar corpus de audio.
- Investigacion en paralinguistica computacional: el adaptador permite extraer descripciones estructuradas de caracteristicas como esfuerzo vocal, tension, resonancia y arousal, que pueden usarse como variables en estudios de percepcion del habla.
- Post-produccion de audio y podcasting: identificar respiraciones, pausas y vocal fry en una grabacion para decidir que elementos conservar o editar en la mezcla final.
- Generacion de metadata enriquecida para plataformas de audio: producir descripciones textuales de la entrega vocal que acompanen a cada clip en un catalogo, mejorando la busqueda y el filtrado por estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye cinco ejemplos de validacion con predicciones exactas guardadas y un manifiesto de ejemplos (`examples/examples.json`) con los prompts completos, los hashes SHA-256 del audio y los identificadores de origen, pero no presenta metricas cuantitativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 8B parametros (18,1 GB en pesos originales); en precision completa requiere aproximadamente 18-20 GB de VRAM, y el adaptador anade 1,40 GB.
- En cuantizacion de 8 bits, la VRAM estimada se reduce a aproximadamente 10-12 GB; en 4 bits, a aproximadamente 6-8 GB, aunque no se especifican los formatos de cuantizacion soportados en la informacion disponible.
- GPU recomendadas: A100 (40 GB u 80 GB), H100, y GPUs consumer de gama alta como RTX 4090 (24 GB) para inferencia en precision completa o 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en precision completa o 8 bits; en GPUs con 12-16 GB seria necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: la libreria PEFT para cargar el adaptador sobre el modelo base; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/moss-audio-8b-thinking-voice-caption-director-vocal-bursts | 8B (base) + LoRA r128 | No disponible | Caption y direccion vocal, clasificacion de vocal bursts | cc-by-4.0 | Hugging Face |
| laion/moss-audio-voice-caption-gemini | 8B (base Instruct) | No disponible | Caption de voz (tarea unica) | No disponible | Hugging Face |
| OpenMOSS-Team/MOSS-Audio-8B-Thinking | 8B | No disponible | Audio-lenguaje general | No disponible | Hugging Face |

El adaptador de este analisis se diferencia del adaptador anterior de LAION (`moss-audio-voice-caption-gemini`) en que usa el modelo base Thinking en lugar del Instruct y anade la tarea de director caption y la clasificacion de vocal bursts. No se dispone de datos de rendimiento comparativo entre ambos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado exclusivamente en ingles; su comportamiento en otros idiomas no esta garantizado, aunque los ejemplos de validacion incluyen una frase en aleman.
- Riesgo de alucinacion: las captions generadas pueden describir caracteristicas auditivas que no estan presentes en el audio o contradecir detalles de la grabacion; la model card invita explicitamente a escuchar los clips para comprobar que las descripciones se sostienen.
- El adaptador depende del modelo base MOSS-Audio-8B-Thinking en una revision fijada de OpenMOSS; cambios en el modelo base pueden romper la compatibilidad.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero no se especifican restricciones adicionales del modelo base que puedan afectar al uso combinado.
- El adaptador es un LoRA de 1,40 GB que requiere descargar 18,1 GB de pesos del modelo base, lo que implica un coste de almacenamiento y despliegue considerable.
- No se dispone de informacion sobre sesgos conocidos, limitaciones de contexto ni latencia en produccion.
- El modo de inferencia con prefijo de pensamiento vacio implica que el modelo no genera etiquetas think; no se debe esperar razonamiento explicito en las respuestas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/laion/moss-audio-8b-thinking-voice-caption-director-vocal-bursts
- Modelo base (revision fijada): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Thinking/tree/aacbb8036eb06dd968c105f91d2663af8fbee720
- Adaptador anterior de LAION: https://huggingface.co/laion/moss-audio-voice-caption-gemini
- Dataset de anotaciones de voz: https://huggingface.co/datasets/laion/whisper-gemini-voice-annotations
- Dataset de vocal bursts sinteticos: https://huggingface.co/datasets/laion/improved_synthetic_vocal_burts
- Dataset de vocal bursts reanotados: https://huggingface.co/datasets/TTS-AGI/vocal-bursts-clean-reannotated
- Manifiesto de ejemplos: https://huggingface.co/laion/moss-audio-8b-thinking-voice-caption-director-vocal-bursts/tree/main/examples
- Shard de validacion (s1): https://huggingface.co/datasets/laion/whisper-gemini-voice-annotations/blob/c2d26b2d0c1ea5992583c585750f2369c55e251b/data/s1/validation-0000.tar
