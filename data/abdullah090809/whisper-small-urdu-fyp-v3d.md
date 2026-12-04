# abdullah090809/whisper-small-urdu-fyp-v3d

## Resumen

Whisper small Urdu FYP v3d es un ajuste fino del modelo openai/whisper-small de OpenAI, especializado en transcripcion automatica de voz en urdu (script nativo). Lo desarrolla el usuario abdullah090809 en el contexto de un proyecto de fin de grado (FYP), y deriva del checkpoint whisper-small de 241,7 millones de parametros. Su proposito es cubrir una carencia practica: los modelos Whisper originales rinden de forma notablemente inferior en urdu que en lenguas con mas recursos, por lo que este ajuste busca mejorar la tasa de error de palabra (WER) en ese idioma concreto.

La arquitectura es la del transformer encoder-decoder de Whisper, sin modificaciones estructurales: se parte de los pesos preentrenados y se realiza un ajuste supervisado sobre una mezcla de corpus de habla urdu (Common Voice 19, FLEURS, IndicVoices, Kathbath, UrduSpeech y humairawan/UrduSpeech). El modelo trabaja con audio mono a 16 kHz y clips de hasta 30 segundos, y produce transcripciones en escritura urdu con puntuacion unificada.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de bajo coste (8000 pasos, fp16, batch efectivo 32) sobre un modelo pequeno que puede ejecutarse en hardware de consumo, y porque documenta con detalle las decisiones de filtrado de datos, aumentacion y decodificacion necesarias para evitar fallos tipicos como los bucles de repeticion. La licencia Apache-2.0 del modelo base facilita su reutilizacion, aunque las licencias de los corpus de entrenamiento imponen condiciones adicionales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), sin modificaciones estructurales |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Ventana de audio de 30 segundos por clip (limite nativo de Whisper); clips superiores a 30 s excluidos del entrenamiento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizaciones estandar de Whisper via herramientas externas) |
| Idiomas soportados | Urdu (ur), script nativo |
| Licencia | Apache-2.0 (modelo); los corpus de entrenamiento imponen atribucion y condiciones adicionales |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Whisper small: un encoder que procesa espectrogramas mel de audio a 16 kHz y un decoder autorregresivo que genera tokens de transcripcion condicionados por tokens especiales de idioma (`language=ur`) y tarea (`task=transcribe`). No hay innovaciones arquitectonicas propias; el valor esta en el procedimiento de ajuste y en la curacion de datos.

El entrenamiento se realizo durante 8000 pasos con learning rate 1e-5, warm-up de 500 pasos, AdamW, scheduler lineal, precision fp16, batch por dispositivo 8 con acumulacion 4 (batch efectivo 32) y semilla 42. La mezcla de fuentes fue: IndicVoices (154,5 h, 37,6 % de las muestras), humairawan/UrduSpeech (44,16 h, 8,1 %), Kathbath (37,48 h, 15,2 %), UrduSpeech (23,87 h, 17,3 %), Common Voice (8,1 h, 11,2 %), FLEURS (6,97 h, 4,1 %) y Common Voice dev reasignado a entrenamiento (4,19 h, 6,5 %). Se aplicaron filtros de tasa de habla por fuente, un filtro de acuerdo con un modelo de referencia (descarte de clips con CER > 0,5 en IndicVoices, Kathbath y UrduSpeech), aumentacion de forma de onda (perturbacion de velocidad 0,9 y 1,1, reverb sintetica, babble, ruido blanco) y SpecAugment (mask_time_prob=0,06, mask_time_length=10). La seleccion del checkpoint se hizo por WER normalizado macro en validacion, con separacion de hablantes entre validacion, entrenamiento y test. La decodificacion recomendada es greedy con `no_repeat_ngram_size=6` y un postprocesado que recorta frases repetidas cuatro o mas veces a dos copias.

## Capacidades

- Transcripcion automatica de voz en urdu con salida en script nativo y puntuacion unificada.
- Procesamiento de audio mono a 16 kHz en clips de hasta 30 segundos.
- Manejo de habla de multiples dominios y acentos gracias a la mezcla de corpus (lectura, conversacional, crowdsourced).
- Robustez parcial frente a ruido y variaciones de velocidad por la aumentacion aplicada en entrenamiento.
- Generacion de transcripciones con marcas de tiempo propias del formato Whisper (capacidad heredada del modelo base).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y entrevistas en urdu: el modelo convierte grabaciones divididas en segmentos de hasta 30 segundos en texto con puntuacion, adecuado para actas y resumenes posteriores.
- Subtitulado de contenido audiovisual en urdu: integrado en un pipeline que segmenta el audio y aplica el modelo por fragmentos, genera subtitulos en script nativo para videos educativos o divulgativos.
- Archivado y busqueda de material oral: transcripcion masiva de archivos de audio historicos o periodisticos en urdu para indexacion y busqueda por texto.
- Asistentes de voz para atencion al ciudadano: conversion de consultas habladas en urdu a texto para su clasificacion y enrutado en sistemas de soporte.
- Investigacion linguistica y sociolinguistica: generacion de corpus transcritos de habla urdu para analisis de variacion dialectal, con la advertencia de revisar manualmente las salidas.
- Prototipado academico y docencia: al ser un modelo pequeno y de licencia permisiva, sirve como base para experimentos de ajuste fino y comparacion de tecnicas de curacion de datos en entornos con recursos limitados.
- Accesibilidad: conversion de notas de voz en urdu a texto para personas con dificultades auditivas o en entornos donde no se puede reproducir audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la seleccion se hizo por WER normalizado macro en validacion y que las cifras de validacion de la version anterior (v3b, 29-36 % WER) no son comparables con las de v3c/v3d por cambios en el filtrado de validacion, pero no se incluyen los valores numericos finales de v3d.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (241,7 M de parametros) mas memoria para activaciones y buffers de audio; en la practica cabe holgadamente en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer y tambien puede ejecutarse en CPU con latencia mayor; en Raspberry Pi o equipos similares el rendimiento seria limitado pero funcional para audio corto.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper directamente; alternativas habituales son faster-whisper (CTranslate2) y WhisperX para diarizacion y alineacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-urdu-fyp-v3d | 241,7 M | 30 s por clip | Urdu | Apache-2.0 (con condiciones de los corpus) | Hugging Face, 0 descargas |
| openai/whisper-small | 241,7 M | 30 s por clip | Multilingue (99 idiomas) | Apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-medium | 769 M | 30 s por clip | Multilingue | Apache-2.0 | Hugging Face |
| Modelos ASR especificos para urdu de otros autores | no disponible | no disponible | Urdu | variable | no disponible |

La comparacion cuantitativa de WER con whisper-small original en urdu no esta disponible en la informacion proporcionada; la model card solo indica que el ajuste busca mejorar el rendimiento del base en ese idioma.

## Limitaciones y advertencias

- Riesgo de bucles de repeticion: la model card documenta que sin el postprocesado de recorte de frases repetidas la version anterior (v3b) entraba en bucle en aproximadamente el 0,5 % de los clips de validacion, lo que suponia el 21 % de sus errores de palabra; se recomienda mantener la guarda tambien en produccion.
- La busqueda por beam search no se recomienda sin esa guarda de recorte de repeticiones.
- Sesgos desconocidos: no se documenta analisis de sesgos por genero, edad o dialecto; la mezcla de corpus puede sobrerrepresentar determinados registros (lectura y crowdsourced frente a habla espontanea).
- Riesgo de alucinacion en pasajes con ruido, silencios o audio fuera de dominio, comportamiento comun en modelos Whisper.
- Limite de 30 segundos por clip: los audios mas largos deben segmentarse externamente.
- Solo urdu: no es un modelo multilingue utilizable en otras lenguas, aunque herede los tokens de idioma del base.
- Calidad de las transcripciones de entrenamiento: parte de UrduSpeech usa transcripciones generadas por maquina (Gemini 2.5 Pro) no verificadas por humanos, lo que puede introducir errores sistematicos.
- Restricciones de licencia: aunque el modelo es Apache-2.0, los corpus empleados (IndicVoices, Kathbath, FLEURS, humairawan/UrduSpeech, UrduSpeech) son CC-BY-4.0 y exigen atribucion; algunos estan sujetos a terminos de acceso (gated). Verificar las condiciones antes de uso comercial o redistribucion.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente por terceros.
- No se han publicado cifras de WER finales en la informacion disponible, lo que impide evaluar su mejora real frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v3d
- Modelo base: https://huggingface.co/openai/whisper-small
- Common Voice 19.0: https://huggingface.co/datasets/fsicoli/common_voice_19_0
- FLEURS: https://huggingface.co/datasets/google/fleurs
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- UrduSpeech (ASLP-lab): https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- humairawan/UrduSpeech: https://huggingface.co/datasets/humairawan/UrduSpeech
