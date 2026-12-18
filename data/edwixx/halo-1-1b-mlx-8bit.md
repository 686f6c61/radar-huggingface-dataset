# edwixx/halo-1.1b-mlx-8bit

## Resumen

Halo Voice 1.1B — MLX 8-bit es una cuantizacion de 8 bits en formato MLX del modelo Halo Voice 1.1B, un modelo de lenguaje y audio orientado a asistentes de voz en tiempo real. Lo publica el usuario edwixx y esta pensado para ejecutarse en Apple Silicon (Mac, iPad, iPhone) mediante la libreria MLX. El modelo combina un backbone de lenguaje de 1.1B parametros de la familia Qwen 3.5 con un encoder de audio FastConformer cuantizado, un proyector y un detector de turnos de voz (turn detector) de 0.82M parametros con 8 vias, lo que permite procesar audio y texto de forma conjunta.

Su relevancia radica en que ofrece inferencia local en dispositivo con un consumo de memoria reducido: el peso total en safetensors es de 1.14 GB (762.9 MB para el backbone de lenguaje y 406.7 MB para el encoder de audio, proyector y detector de turnos). Segun las mediciones del autor en un Apple M2 con 8 GB, alcanza 66.2 tokens por segundo y un tiempo de carga en frio de 1.74 s, lo que lo hace adecuado para aplicaciones de voz en tiempo real sin depender de la nube.

La licencia es Apache 2.0, el pipeline es audio-text-to-text y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen 3.5) + encoder de audio FastConformer + proyector + detector de turnos de 8 vias |
| Parametros totales | 1.1B (backbone de lenguaje); 0.82M en el detector de turnos; el resto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits MLX (group size 64; 8.51 bits/weight en el backbone) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 1.14 GB totales (1,169.6 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de audio y texto. El backbone de lenguaje es un transformer de 1.1B parametros de la familia Qwen 3.5, cuantizado a 8 bits en MLX con group size 64 (762.9 MB, 8.51 bits por peso). Para el procesamiento de audio incorpora un encoder FastConformer tambien cuantizado a 8 bits, junto con un proyector que alinea las representaciones de audio con el espacio del modelo de lenguaje. Ademas incluye un detector de turnos (ATD, audio turn detection) de 0.82M parametros con 8 vias, que permite determinar cuando el usuario ha terminado de hablar, algo critico en asistentes de voz en tiempo real. El conjunto de encoder, proyector y detector ocupa 406.7 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona etiquetas think en el formato de prompt del asistente, lo que sugiere un modo de razonamiento interno, aunque no se detallan los datos de entrenamiento asociados. El modelo base es edwixx/halo-1.1b, del que esta version es una cuantizacion MLX de 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de audio y texto (pipeline audio-text-to-text) mediante el encoder FastConformer.
- Deteccion de turnos de voz (turn detection) con un detector dedicado de 8 vias, orientado a interaccion en tiempo real.
- Modo de razonamiento con etiquetas think en el formato de prompt.
- Asistente de voz en tiempo real: el modelo esta disenado para responder de forma natural y clara en aplicaciones de voz.
- Ejecucion local en dispositivo (on-device) en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes multi-paso.
- No se documenta soporte de vision ni de otros idiomas distintos del ingles.

## Casos de uso

- Asistente de voz local en macOS, iPad o iPhone: el modelo puede integrarse en una aplicacion nativa de Apple Silicon usando MLX para mantener conversaciones habladas sin enviar audio a la nube, gracias a su huella de 1.14 GB y a su detector de turnos integrado.
- Deteccion de fin de turno en interfaces conversacionales: el detector de turnos de 8 vias permite saber cuando el usuario ha dejado de hablar, lo que reduce la latencia percibida y evita respuestas prematuras en asistentes de voz.
- Transcripcion y respuesta en un solo paso: al combinar encoder de audio y backbone de lenguaje, el modelo puede recibir audio y generar texto de respuesta directamente, util en aplicaciones de dictado o asistencia manos libres.
- Prototipado de asistentes de voz en tiempo real: con 66.2 tokens por segundo en un M2 y una carga en frio de 1.74 s, es adecuado para pruebas rapidas de experiencia de usuario en dispositivos de gama media.
- Aplicaciones de accesibilidad: asistencia por voz en dispositivo para usuarios con movilidad reducida, sin depender de conectividad ni de servicios externos.
- Integracion en pipelines de audio-text-to-text: el modelo puede usarse como componente de un sistema mayor que reciba audio y produzca respuestas textuales, por ejemplo en un asistente de escritorio o en un bot de voz embebido.
- Evaluacion de cuantizacion en Apple Silicon: sirve como referencia para comparar el rendimiento de la cuantizacion 8-bit MLX frente a la version BF16 y a la version 4-bit del mismo modelo.

## Benchmarks y rendimiento

La model card solo publica metricas de rendimiento en Apple M2 (8 GB):

| Metrica | Valor |
|---|---|
| Throughput de decodificacion (GPU Apple M2) | 66.2 tok/s |
| Tiempo de carga en frio | 1.74 s |
| Backbone de lenguaje (model.safetensors) | 762.9 MB (8.51 bits/weight) |
| Encoder de audio + proyector + ATD 8 vias | 406.7 MB |
| Huella total en safetensors | 1.14 GB (1,169.6 MB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo ocupa 1.14 GB en disco en safetensors; en Apple Silicon la memoria unificada debe alojar al menos esa cantidad mas el overhead de MLX y del contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4); las mediciones del autor se realizaron en un Apple M2 con 8 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: MLX (`mlx-lm`) en Apple Silicon; no se documentan opciones para CUDA, llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 66.2 tok/s en Apple M2; carga en frio de 1.74 s.
- No se dispone de datos de latencia extremo a extremo del pipeline de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Voice 1.1B — MLX 8-bit | 1.1B (backbone) + 0.82M (turn detector) | No disponible | 66.2 tok/s en M2; sin benchmarks de calidad | Apache 2.0 | Hugging Face, MLX |
| Halo Voice 1.1B (BF16) | 1.1B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Halo Voice 1.1B — MLX 4-bit | 1.1B | No disponible | No disponible (el autor lo describe como el mas pequeno y rapido) | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos suficientes para comparar con modelos de audio-lenguaje de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- No se han publicado benchmarks de calidad, por lo que el rendimiento en tareas de razonamiento, codigo o matematicas no esta verificado.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos automatizados complejos.
- El modelo esta disenado y cuantizado especificamente para Apple Silicon con MLX; no es directamente desplegable en GPUs NVIDIA sin conversion.
- La cuantizacion a 8 bits puede introducir perdidas de precision frente a la version BF16, aunque el autor la describe como casi sin perdidas.
- Al ser un modelo de 1.1B, la capacidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos de mayor tamano; riesgo de alucinacion en preguntas abiertas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y del encoder de audio incluido.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/edwixx/halo-1.1b-mlx-8bit
- Modelo base BF16: https://huggingface.co/edwixx/halo-1.1b
- Cuantizacion MLX 4-bit: https://huggingface.co/edwixx/halo-1.1b-mlx-4bit
- Repositorio GitHub (motor de inferencia, CLI y UI de voz): https://github.com/anurag12-webster/halo-voice
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
