# cpral/MikolAI-143M-v0.3-Polish-PL-TTS

## Resumen

MikołAI 143M v0.3 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario cpral. Se trata de un modelo pequeño, de unos 143 millones de parámetros, entrenado desde cero para leer texto polaco en bruto con una única voz masculina sintética. Genera audio a 48 kHz y está pensado para leer textos largos mediante troceado y concatenación de fragmentos.

El modelo emplea la arquitectura BlueTTS / Supertonic, que combina un codificador de texto basado en ConvNeXt y atención, un campo vectorial con flow matching para la generación de latentes acústicos, un predictor de longitud y un decodificador de códec. Es relevante por su tamaño reducido (572,4 MB de pesos), su licencia abierta y su enfoque específico en un único idioma, lo que lo hace apto para despliegues ligeros de lectura de texto en polaco.

Los datos de entrenamiento proceden de tres conjuntos de datos publicados en Hugging Face, generados a partir de síntesis del modelo VoxCPM2, por lo que se trata de un modelo entrenado sobre habla sintética y no sobre grabaciones humanas. La model card documenta la arquitectura, ejemplos de uso y muestras de audio, pero no incluye resultados de benchmarks objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlueTTS / Supertonic (codificador de texto ConvNeXt + atención, campo vectorial con flow matching, predictor de longitud, decodificador de códec) |
| Parametros totales | 143.078.869 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generación de clips de hasta ~25 segundos; el contexto de texto previo se usa para concatenar fragmentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (model.safetensors, 572,4 MB) |
| Frecuencia de muestreo de audio | 48 kHz |
| Voces | una voz masculina sintética |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BlueTTS / Supertonic, desglosada en la model card en cuatro componentes: un codificador de texto de 7,2 M de parámetros que procesa caracteres en bruto mediante 6 bloques ConvNeXt y 4 capas de atención; un campo vectorial de 64,0 M de parámetros con 4 bloques ConvNeXt de dilataciones 1/4/16/48, condicionado por el tiempo de flujo y el estilo, con cross-attention al texto mediante RoPE y latentes de 144 dimensiones a 15,6 fotogramas por segundo; un predictor de longitud de 0,35 M de parámetros que estima la duración total de la locución a partir del texto y el estilo; y un decodificador de códec de 71,5 M de parámetros que transforma latentes de 24 × 93,75 fotogramas por segundo en audio mediante 8 capas de atención en el prenet, un decodificador ConvNeXt y una corrección de espectro.

El entrenamiento se realizó desde cero sobre habla generada por el modelo VoxCPM2, a partir de tres conjuntos de datos del autor (VoxCPM2-pol-one-voice-partia1-czyste, partia2-czyste y liczby-slownie-czyste2). No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La model card indica que las muestras de audio se generan con ajustes por defecto de CFG 1,0 y 16 pasos, y que la librería de inferencia trocea el texto en fragmentos de aproximadamente 25 segundos y los concatena, pasando el texto del fragmento anterior como contexto.

## Capacidades

- Síntesis de voz en polaco a partir de texto en bruto, con salida a 48 kHz.
- Lectura de textos largos mediante troceado automático y concatenación de fragmentos (probado con textos de 21.000 a 55.000 caracteres).
- Generación de audio en formato WAV, FLAC y OGG (Opus 64 kbit/s).
- Control de la síntesis mediante parámetros de CFG y número de pasos (por ejemplo, cfg=1.0 y 8 pasos para una generación más rápida).
- Uso de contexto de texto previo para mantener coherencia en la lectura de fragmentos consecutivos.
- Una única voz masculina sintética; no se documenta soporte de clonación de voz ni de múltiples hablantes.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de artículos y textos largos en polaco: la librería mikolai divide el texto en fragmentos de unos 25 segundos y los concatena, lo que permite convertir documentos de decenas de miles de caracteres en audio, como demuestran las pruebas con textos de Wattpad.
- Audiolibros y narración de ficción: el modelo se ha evaluado leyendo relatos y fragmentos de novelas, con una voz masculina consistente adecuada para narración en un solo hablante.
- Accesibilidad web: integración en sitios o aplicaciones para leer contenido en polaco a usuarios con discapacidad visual, gracias a su tamaño reducido y a la salida en OGG/Opus de 64 kbit/s.
- Asistentes de voz y sistemas de respuesta por voz: generación de locuciones para confirmaciones, avisos o respuestas en aplicaciones de atención telefónica en polaco.
- Pruebas y prototipado de pipelines de TTS: al ser un modelo pequeño (572,4 MB de pesos) y con una librería de inferencia dedicada, sirve para validar flujos de síntesis antes de pasar a modelos mayores.
- Generación de contenido educativo o divulgativo: conversión de apuntes, guiones o materiales de lectura en audio para su consumo en formato podcast o reproductor.
- Localización de contenido al polaco: producción de pistas de voz para vídeos, tutoriales o presentaciones dirigidas a audiencias polacas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye muestras de audio y pruebas de lectura de textos largos (por ejemplo, 33.522 caracteres convertidos en 28:52 minutos de audio, o 55.743 caracteres en 50:12 minutos), pero no presenta métricas objetivas como MOS, WER ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 143 M de parámetros y pesos de 572,4 MB en safetensors, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: sí, por el tamaño del modelo (572,4 MB de pesos), aunque no se documentan requisitos mínimos oficiales.
- Opciones de despliegue: la librería oficial mikolai (instalable con pip desde el repositorio de GitHub, versión v0.3.0), que incluye CLI y API de Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona la posibilidad de usar cfg=1.0 y 8 pasos para una generación "más rápida, pero algo peor", sin cifras concretas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría (TTS en polaco de tamaño similar). La model card no incluye comparaciones con alternativas. Por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Modelo entrenado sobre habla sintética generada por VoxCPM2, no sobre grabaciones humanas, lo que puede introducir artefactos o limitar la naturalidad frente a modelos entrenados con voz real.
- Una única voz masculina sintética; no hay soporte de múltiples hablantes ni de clonación de voz.
- Solo soporta polaco; no se documenta multilingüismo.
- Generación limitada a clips de aproximadamente 25 segundos; los textos largos requieren troceado y concatenación, lo que puede producir discontinuidades en la prosodia entre fragmentos.
- No se documentan sesgos específicos, pero al entrenarse sobre un único corpus sintético puede reproducir las características y limitaciones del modelo generador VoxCPM2.
- Riesgo de errores de pronunciación en palabras poco frecuentes, números o nombres propios; la model card menciona un conjunto de datos específico para números leídos en palabras.
- Licencia openmdw-1.1 (etiquetada como "other" en el repositorio): es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial.
- No se han publicado benchmarks objetivos, por lo que la calidad real en producción debe validarse con pruebas propias.
- El repositorio de código de entrenamiento se describe como desordenado y no estructurado, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/MikolAI-143M-v0.3-Polish-PL-TTS
- Librería de inferencia mikolai: https://github.com/adamo1139/mikolai
- Repositorio de código de entrenamiento y experimentos: https://github.com/adamo1139/syntezujemy_polska_mowe
- Dataset VoxCPM2-pol-one-voice-partia1-czyste: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia1-czyste
- Dataset VoxCPM2-pol-one-voice-partia2-czyste: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia2-czyste
- Dataset VoxCPM2-pol-one-voice-liczby-slownie-czyste2: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste2
- Texto de prueba "Moje sny" (Wattpad): https://www.wattpad.com/story/184317072
- Texto de prueba "Moja Wspaniała Przygoda Pokemon" (Wattpad): https://www.wattpad.com/story/146673104
- Texto de prueba "The Ghost" (Wattpad): https://www.wattpad.com/story/90155243
