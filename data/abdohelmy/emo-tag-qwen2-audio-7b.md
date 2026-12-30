# abdohelmy/Emo-TAG-Qwen2-Audio-7B

## Resumen

Emo-TAG-Qwen2-Audio-7B es un adaptador LoRA sobre Qwen/Qwen2-Audio-7B-Instruct que convierte un modelo de audio-lenguaje en un anotador de emociones con anclaje temporal. Su tarea es doble: transcribir cada intervencion de un audio, asignarle marcas de tiempo (de 0 a 30 segundos en incrementos de 0,25 segundos), describir el tono vocal del hablante y etiquetar la emocion final. Lo desarrolla Abdelrahman Mohamed (usuario abdohelmy), en coautoria con Lars Kai Hansen y Zheng-Hua Tan, y se ha entrenado con el metodo Masked Temporal Affective Grounding (M-TAG) descrito en el articulo arXiv:2609.32804.

El adaptador tiene un tamano de repositorio de 0,2 GB, lo que refleja que solo contiene los pesos LoRA y el processor; el modelo base de 7B parametros se carga por separado desde Qwen. El entrenamiento se ha realizado sobre senales de audio con etiquetas de emocion a nivel de segmento, y la salida incluye marcas de tiempo con tokens especiales que el tokenizer del adaptador amplia respecto al base (es necesario redimensionar los embeddings antes de acoplar el LoRA).

Su relevancia actual reside en el enfoque de anclaje temporal: a diferencia de los clasificadores de emocion a nivel de grabacion, Emo-TAG localiza cada emocion en el tiempo, lo que lo hace util para analisis de llamadas, moderacion de contenido, investigacion conductual y cualquier caso donde importe cuando ocurre la emocion, no solo que emocion hay. Es un caso de uso especializado en reconocimiento de emociones en habla (speech-emotion-recognition) con grounding temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-lenguaje (base Qwen2-Audio-7B-Instruct sobre Qwen2-7B) con adaptador LoRA |
| Parametros totales | 7B (modelo base) + 0,2 GB de adaptador LoRA; no disponible el numero exacto de parametros del adaptador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen2-Audio-7B-Instruct, un modelo de audio-lenguaje construido sobre el transformer Qwen2-7B con encoder de audio. La model card indica que el adaptador se ha entrenado con Masked Temporal Affective Grounding (M-TAG), un metodo en el que se mascaran segmentos afectivos y se obliga al modelo a predecirlos, de modo que aprende a localizar la emocion en el eje temporal en lugar de clasificar la grabacion entera. La salida esperada incluye transcripcion del habla, marcas de tiempo usando tokens especiales (como `<|0.00|>`, `<|0.25|>`, ...), descripcion de tono vocal y etiqueta de emocion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni la configuracion LoRA (rango, alpha, target modules). Se indica, eso si, que es el checkpoint final de Emo-TAG para Qwen2-Audio-7B-Instruct y que el tokenizer del adaptador anade tokens de marca de tiempo, razon por la que es obligatorio redimensionar los embeddings del modelo base antes de acoplar el LoRA.

## Capacidades

- Reconocimiento de emociones en habla (speech-emotion-recognition) con etiquetas categoricas.
- Anclaje temporal (temporal grounding) de las emociones en segmentos de 0,25 segundos dentro de audios de hasta 30 segundos.
- Transcripcion del habla con marcas de tiempo de inicio y fin por intervencion.
- Generacion de descripciones del tono vocal ("tone description") de forma previa a la etiqueta de emocion.
- Soporte de audio como modalidad de entrada junto con texto (heredado de Qwen2-Audio).
- Formato de salida estructurado y constrenido a una plantilla con etiquetas `[speech]`, `[tone]` y `[emotion]`.
- Multiples hablantes: el formato admite `speakerX`, aunque la model card advierte de confusion en caso de hablantes solapados.
- No declara capacidades de tool calling, function calling, agentes ni modo razonamiento (thinking).

## Casos de uso

- Analisis de llamadas de atencion al cliente: el modelo anota cada turno con inicio, fin, transcripcion, tono y emocion, lo que permite construir curvas de evolucion emocional por conversacion y detectar picos de frustracion en la llamada.
- Moderacion y auditoria de contenido en plataformas de audio: al localizar la emocion en el tiempo, se pueden revisar fragmentos concretos en lugar de la grabacion completa, reduciendo el coste de revision humana.
- Investigacion conductual y psicologia experimental: permite alinear emociones percibidas en habla con logs de tareas o eventos externos, gracias a las marcas de tiempo a 0,25 s.
- Generacion automatica de subtitulos enriquecidos con emocion: la salida `[speech]` + `[tone]` + `[emotion]` puede postprocesarse a formatos SRT/WebVTT con etiquetas afectivas.
- Deteccion de riesgo en lineas de ayuda o salud mental: el anclaje temporal ayuda a localizar el momento en que el tono cambia, aunque la model card advierte que la etiqueta no establece como se siente realmente la persona.
- Dataset harvesting para entrenamiento: el modelo puede usarse como anotador automatico de corpus audiovisuales para luego revisar manualmente las etiquetas dudosas.
- Analisis de sesiones de terapia, entrevistas o focus groups: segmentacion por intervencion y etiqueta emocional para estudios cualitativos a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para el modelo base de 7B en bfloat16 se estiman aproximadamente 14-16 GB de VRAM, a lo que se suman los 0,2 GB del adaptador LoRA y las activaciones del encoder de audio; no se proporcionan cifras oficiales en la model card.
- La model card exige una GPU compatible con bfloat16.
- GPU recomendadas: no disponibles de forma explicita; en la practica, GPU con al menos 16-24 GB de VRAM (por ejemplo, A100, H100, L40S, RTX 4090).
- No cabe con holgura en GPU consumer de 8-12 GB sin cuantizacion; no se declaran opciones de cuantizacion (no disponible).
- Metricas de latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emo-TAG-Qwen2-Audio-7B | 7B base + LoRA 0,2 GB | no disponible | Emocion con anclaje temporal | no disponible | Hugging Face (adapter) |
| Qwen/Qwen2-Audio-7B-Instruct | 7B | no disponible | Audio-lenguaje general | no disponible en la info | Hugging Face |
| Clasificadores SER clasicos (p. ej. wav2vec2, HuBERT) | 90-300M | no aplica | Emocion a nivel de grabacion | no disponible en la info | Hugging Face |

La comparativa es cualitativa porque no se han publicado resultados de benchmarks en la informacion proporcionada. La diferencia principal de Emo-TAG frente a Qwen2-Audio-7B-Instruct es que este ultimo no esta entrenado especificamente para anclaje temporal de emociones ni impone la plantilla `[speech]/[tone]/[emotion]`. Frente a clasificadores SER clasicos, Emo-TAG aporta transcripcion, marcas de tiempo y descripcion de tono, a costa de un modelo de 7B mucho mas pesado.

## Limitaciones y advertencias

- Sesgos: la model card no documenta sesgos demograficos, pero el modelo es heredero de los sesgos de Qwen2-Audio-7B-Instruct y del corpus de entrenamiento, que no se detalla.
- Riesgo de alucinacion: la model card advierte de que puede "miss short utterances", confundir hablantes solapados y asignar etiquetas erroneas.
- Limitaciones de idioma: el modelo solo declara soporte para ingles. El castellano no esta soportado y no se garantiza comportamiento fuera del ingles.
- Limitaciones de contexto temporal: las marcas de tiempo cubren de 0 a 30 segundos en incrementos de 0,25 segundos; audios mas largos requieren troceado y ensamblaje posterior.
- La etiqueta de emocion describe "como puede sonar el habla a un oyente", no el estado afectivo real de la persona; la model card lo senala explicitamente como caveat para interpretacion.
- Restricciones de licencia: no disponibles en la informacion proporcionada; hay que consultar las licencias del adaptador y del modelo base Qwen/Qwen2-Audio-7B-Instruct antes de uso comercial.
- Dependencias fijadas: transformers==4.57.1, peft==0.18.1, accelerate, librosa, soundfile, pillow y torchvision; es obligatorio redimensionar los embeddings del base con el tokenizer del adaptador y decodificar con `skip_special_tokens=False` para no perder las marcas de tiempo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la captura: no hay senal publica de validacion comunitaria ni de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/abdohelmy/Emo-TAG-Qwen2-Audio-7B
- Paper: https://arxiv.org/abs/2609.32804
- Website del proyecto: https://abdohelmy.github.io/projects/emo-tag/
- Prompts: https://abdohelmy.github.io/projects/emo-tag/prompts.html#full-context
- Codigo: https://github.com/abdohelmy/Emo-TAG
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct
