# debdut/srotoswoni-gguf-mixed_4_8_tight

## Resumen

Srotoswoni 116M (GGUF Mixed 4/8 Tight) es una distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `kazalbrur/Bangla-asr-fastconformer-116m-dialects`, un FastConformer-CTC de 116 millones de parametros especializado en bengali (`bn`) y sus dialectos regionales. El modelo original ha sido convertido y cuantizado por el usuario `debdut` para su uso con el runtime `transcribe-cpp`, con una mezcla de cuantizacion `Q4_K` en las capas FFN y `Q8_0` en las capas de atencion.

El artefacto ocupa 101,6 MB en disco y esta pensado para inferencia de transcripcion de audio en entornos con recursos limitados. La model card reporta un RTFx de 17,8 (factor de tiempo real), un WER global del 21,05 % y un CER del 6,21 % sobre bengali, con un tiempo de carga de 0,11 s. Es relevante para desarrolladores que necesiten transcripcion de bengali en local, sin GPU de gran tamano, dentro de pipelines de audio en tiempo casi real.

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: la arquitectura, los datos de entrenamiento y las capacidades subyacentes corresponden al modelo upstream, y la informacion disponible sobre ellos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC (encoder convolucional aumentado con atencion) |
| Parametros totales | 115.618.817 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: `Q4_K` en FFN y `Q8_0` en atencion (GGUF) |
| Idiomas soportados | Bengali / bangla (`bn`), incluidos dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano en disco | 101,6 MB |
| Runtime compatible | `transcribe-cpp` |
| Tiempo de carga | 0,11 s |
| RTFx | 17,8 |

## Arquitectura y entrenamiento

El modelo upstream es un FastConformer-CTC de 116M de parametros. FastConformer es una variante del encoder Conformer que reduce el coste computacional mediante downsampling de la secuencia de entrada, manteniendo bloques de atencion multi-cabeza y convoluciones en profundidad. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite transcripcion sin necesidad de un modelo de lenguaje externo ni de alineamiento previo.

La cuantizacion aplicada en este repositorio es mixta: `Q4_K` para las capas feed-forward y `Q8_0` para las capas de atencion, una estrategia que reduce el tamano del modelo preservando mayor precision en las proyecciones de atencion, habitualmente mas sensibles a la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino supervisado o el procedimiento de cuantizacion exacto (herramienta, calibracion, etc.).

## Capacidades

- Reconocimiento automatico del habla (ASR) en bengali, incluyendo dialectos regionales.
- Transcripcion con alineamiento implicito mediante CTC, sin modelo de lenguaje adicional.
- Inferencia en CPU mediante `transcribe-cpp`, con RTFx de 17,8 (procesa audio aproximadamente 17,8 veces mas rapido que tiempo real).
- Carga rapida del modelo (0,11 s), adecuada para arranques frecuentes en entornos serverless o contenedores.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- No se documenta soporte de puntuacion, diarizacion de hablantes ni marcas de tiempo.

## Casos de uso

- Transcripcion de audio en bengali en local: el modelo procesa audio con un RTFx de 17,8 usando `transcribe-cpp`, lo que permite transcribir horas de audio en minutos sobre CPU sin depender de servicios en la nube.
- Subtitulado y archivado de contenido en bengali: integracion en un pipeline que convierta ficheros WAV a texto para generar subtitulos o indices de busqueda en archivos de audio y video.
- Procesamiento de llamadas de atencion al cliente: transcripcion de grabaciones de centros de contacto en bengali para analisis posterior de calidad, con un WER del 21,05 % como referencia de precision.
- Investigacion linguistica sobre dialectos bengalies: el modelo upstream esta entrenado especificamente para variedades dialectales, por lo que resulta util para corpus dialectales donde los modelos genericos de bengali tienen mayor tasa de error.
- Despliegue en dispositivos con recursos limitados: con 101,6 MB en disco y cuantizacion mixta 4/8 bits, el modelo cabe en entornos embebidos o contenedores pequenos donde no es viable un modelo ASR de mayor tamano.
- Prototipado rapido de aplicaciones de voz en bengali: el tiempo de carga de 0,11 s y la ausencia de dependencias de GPU facilitan ciclos de iteracion cortos en desarrollo.
- Transcripcion offline en entornos sin conectividad: al ejecutarse con `transcribe-cpp` sobre CPU, puede desplegarse en escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

Datos reportados en la model card del repositorio:

| Metrica | Valor |
|---|---|
| Tamano en disco | 101,6 MB |
| Tiempo de carga | 0,11 s |
| RTFx | 17,8 |
| WER global | 21,05 % |
| CER global | 6,21 % |
| WER bengali (`bn`) | 21,05 % |
| CER bengali (`bn`) | 6,21 % |

No se han publicado resultados comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta orientado a inferencia en CPU mediante `transcribe-cpp`.
- GPU recomendadas: no disponible; no se documenta soporte GPU.
- Cabe en GPU consumer: no disponible; el artefacto de 101,6 MB es compatible con cualquier entorno, pero la model card no especifica backend GPU.
- Opciones de despliegue: `transcribe-cpp` (runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 17,8 y tiempo de carga de 0,11 s segun la model card; memoria pico no disponible.
- Uso de memoria: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos ASR comparables en bengali ni de otras cuantizaciones del mismo modelo upstream.

## Limitaciones y advertencias

- La licencia no esta especificada en el repositorio; debe verificarse la licencia del modelo upstream (`kazalbrur/Bangla-asr-fastconformer-116m-dialects`) antes de cualquier uso comercial.
- El WER del 21,05 % indica una tasa de error considerable; no es adecuado para transcripcion de precision critica sin revision humana.
- Solo soporta bengali y sus dialectos; no hay soporte multilingue documentado.
- La cuantizacion mixta 4/8 bits puede degradar la precision respecto al modelo original en float; no se reporta comparativa entre la version cuantizada y el upstream.
- No se documenta manejo de ruido, solapamiento de hablantes, puntuacion ni normalizacion de texto.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria del artefacto.
- Es un artefacto derivado (cuantizacion) y no un modelo entrenado por el autor del repositorio; los datos de entrenamiento y evaluacion provienen del upstream.
- No se especifica la herramienta ni el procedimiento de cuantizacion, lo que dificulta reproducir el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/srotoswoni-gguf-mixed_4_8_tight
- Modelo upstream: `kazalbrur/Bangla-asr-fastconformer-116m-dialects` (referenciado en la model card; no se proporciona URL directa)
