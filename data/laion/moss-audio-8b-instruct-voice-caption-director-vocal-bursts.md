# laion/moss-audio-8b-instruct-voice-caption-director-vocal-bursts

## Resumen

MOSS-Audio Instruct · Voice captions and performance direction es un adaptador LoRA de rango 128 desarrollado por LAION sobre el checkpoint OpenMOSS-Team/MOSS-Audio-8B-Instruct. El adaptador especializa un modelo multimodal de audio de 8.000 millones de parametros para tres tareas concretas en ingles: generar descripciones de lo que un oyente percibe en una grabacion de voz (caption), producir instrucciones de direccion para que un interprete reproduzca una determinada forma de hablar (director caption) y clasificar sonidos vocales no verbales aislados (classify). El repositorio contiene unicamente los pesos del adaptador (1,40 GB), mientras que el script de descarga obtiene y verifica los 18,1 GB de pesos base en la revision empleada durante el entrenamiento.

El interes del modelo reside en su foco en la paralinguistica: no transcribe el contenido linguistico, sino que describe cualidades como la respiracion, los cambios de tono, el ritmo de la frase, la resonancia o la carga emocional. Esto lo hace util para pipelines de datos de voz, anotacion de corpus y generacion de instrucciones para sistemas TTS expresivos. El adaptador esta entrenado sobre tres conjuntos de datos de LAION y TTS-AGI centrados en anotaciones de voz y vocal bursts.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre transformer multimodal de audio MOSS-Audio-8B-Instruct |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA ocupa 1,40 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 aplicado sobre el checkpoint MOSS-Audio-8B-Instruct, un modelo multimodal audio-texto de 8.000 millones de parametros. La libreria declarada es PEFT y el pipeline es audio-text-to-text: el modelo recibe una grabacion de audio y devuelve texto en ingles segun la instruccion (caption, director caption o classify). No se detalla en la informacion disponible la arquitectura interna del modelo base (tipo de encoder de audio, mecanismo de atencion ni composicion exacta del transformer).

El entrenamiento utiliza tres conjuntos de datos: laion/whisper-gemini-voice-annotations (anotaciones de voz generadas con Whisper y Gemini), laion/improved_synthetic_vocal_burts (vocal bursts sinteticos mejorados) y TTS-AGI/vocal-bursts-clean-reannotated (vocal bursts reanotados). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que los ejemplos publicados son salidas verbatim del adaptador generadas de forma greedy con prompts separados.

## Capacidades

- Generacion de captions de voz: describe cualidades audibles como respiraciones prolongadas, cambios de tono, ritmo de la frase, resonancia, calidez y ruido de fondo.
- Director captions: produce instrucciones de interpretacion para que un interprete o un sistema TTS reproduzca una determinada forma de hablar (tono, pausas, vibrato, articulacion).
- Clasificacion de vocal bursts: asigna un unico nombre de clase a sonidos vocales no verbales cortos y aislados.
- Analisis paralinguistico: identifica carga emocional, estilo de entrega y caracteristicas acusticas del hablante.
- Procesamiento de audio en ingles: opera sobre grabaciones de voz en ingles, incluyendo habla espontanea, narracion y frases cantadas o cantadas-habladas.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision ni audio de entrada mas alla de la voz.

## Casos de uso

- Anotacion de corpus de voz: el adaptador genera captions paralinguisticas sobre grabaciones para enriquecer datasets de entrenamiento de modelos TTS y de reconocimiento de emociones, describiendo tono, ritmo y respiracion de forma consistente.
- Direccion de sintesis de voz expresiva: a partir de una grabacion de referencia, el modelo produce director captions que sirven como instrucciones para un sistema TTS que deba replicar la misma entrega (pausas, vibrato, cambios de tono).
- Control de calidad de grabaciones: verificar que una locucion cumple las caracteristicas acusticas esperadas comparando la caption generada con la especificacion de produccion.
- Etiquetado de vocal bursts: clasificar sonidos no verbales (suspiros, risas, carraspeos) en corpus de habla para tareas de deteccion de eventos paralinguisticos.
- Descripcion accesible de contenido de audio: generar descripciones textuales de la entrega vocal para personas con discapacidad auditiva o para indexacion semantica de archivos de audio.
- Investigacion en paralinguistica computacional: usar el modelo como anotador automatico en estudios sobre prosodia, emocion y estilo de habla, con la ventaja de producir descripciones estructuradas y reproducibles.
- Generacion de prompts para TTS: convertir ejemplos de habla real en instrucciones de estilo que alimenten modelos de sintesis controlables por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,40 GB; los pesos base suman 18,1 GB y deben descargarse y verificarse mediante el script incluido en el repositorio.
- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 16-20 GB solo para los pesos base, mas memoria para el encoder de audio y el contexto; el adaptador anade una sobrecarga pequena.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; en GPUs con menos VRAM seria necesario cuantizar el modelo base.
- Cabe en GPU de consumo en FP16 ajustadamente en una RTX 4090 (24 GB); en tarjetas de 16 GB o menos se requeriria cuantizacion, cuyos formatos no se detallan en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo de 8B, puede servirse con vLLM, TGI o transformers cargando el adaptador LoRA; no se documenta soporte especifico para llama.cpp u Ollama en la informacion disponible.
- No se publican datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/moss-audio-8b-instruct-voice-caption-director-vocal-bursts | 8B (base) + LoRA r128 | no disponible | Caption y direccion de voz, clasificacion de vocal bursts | cc-by-4.0 | Hugging Face (adaptador) |
| laion/moss-audio-8b-thinking-voice-caption-director-vocal-bursts | 8B (base) + LoRA | no disponible | Misma tarea en modo thinking | no disponible en la informacion | Hugging Face (adaptador) |
| OpenMOSS-Team/MOSS-Audio-8B-Instruct | 8B | no disponible | Audio-text-to-text general | no disponible en la informacion | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otras alternativas de captioning de audio o paralinguistica.

## Limitaciones y advertencias

- El modelo solo opera en ingles; las grabaciones en otros idiomas pueden generar descripciones inexactas o inconsistentes.
- Riesgo de alucinacion: las captions describen caracteristicas acusticas que pueden no estar presentes en el audio; la model card invita explicitamente a escuchar los clips para contrastar las salidas.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar los 18,1 GB de pesos base en la revision concreta indicada.
- No se documentan sesgos especificos, pero al entrenarse sobre anotaciones generadas por modelos (Whisper, Gemini) puede heredar sesgos de esos sistemas en la descripcion de hablantes.
- No se especifican limitaciones de longitud de audio ni de contexto en la informacion disponible.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar la licencia del modelo base antes de desplegar en produccion.
- La fecha de creacion del repositorio (2026-12-02) y el bajo numero de descargas (21) indican que se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/moss-audio-8b-instruct-voice-caption-director-vocal-bursts
- Edicion Thinking: https://huggingface.co/laion/moss-audio-8b-thinking-voice-caption-director-vocal-bursts
- Checkpoint base fijado: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct/tree/d4dc5a6d8cd79b43dcd82884c75e303b1ecd016d
- Dataset de anotaciones de voz: https://huggingface.co/datasets/laion/whisper-gemini-voice-annotations
- Dataset de vocal bursts sinteticos: https://huggingface.co/datasets/laion/improved_synthetic_vocal_burts
- Dataset de vocal bursts reanotados: https://huggingface.co/datasets/TTS-AGI/vocal-bursts-clean-reannotated
- Manifiesto de ejemplos: examples/examples.json (dentro del repositorio del modelo)
