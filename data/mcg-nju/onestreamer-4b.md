# MCG-NJU/OneStreamer-4B

## Resumen

OneStreamer-4B es un modelo de lenguaje y vision para video en streaming desarrollado por MCG-NJU (Universidad de Nanjing), inicializado a partir de Qwen3-VL-4B-Instruct. Su propuesta principal es unificar percepcion, memoria y respuesta proactiva: el modelo procesa video de forma incremental, mantiene una memoria de evidencias alineadas temporalmente y decide por si mismo cuando responder, cuando mantenerse en espera y cuando permanecer en silencio. El modelo se presenta en el articulo *OneStreamer: Unifying Perception, Memory, and Proactive Response in Streaming Video Interaction* (arXiv:2610.01762), aceptado en ICLR 2027.

A diferencia de los modelos video-lenguaje clasicos que responden a una pregunta sobre un video ya completo, OneStreamer esta disenado para flujos continuos: observa una ventana visual reciente, registra evidencia con marcas temporales mediante un modulo de memoria (PHCM) y emite tokens de control (`</Silence>`, `</Standby>`, `</Response>`) para gestionar la interaccion. Con 4B parametros y licencia Apache 2.0, es relevante porque ofrece una alternativa abierta y ligera para tareas de vigilancia, asistencia en directo y agentes que deben reaccionar en el momento adecuado sin procesar el video completo en cada consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, `qwen3_vl`) con modulo de memoria temporal PHCM |
| Parametros totales | 4B (segun la denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion disponible) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

OneStreamer-4B parte de Qwen3-VL-4B-Instruct, un transformer multimodal de vision-lenguaje, y lo adapta al escenario de video en streaming. El modelo procesa el video de forma incremental mediante una ventana visual reciente, de modo que no necesita reingerir todo el historial visual en cada paso. Sobre esa base incorpora PHCM, un mecanismo de memoria que retiene descripciones alineadas temporalmente para responder preguntas posteriores sobre eventos ya observados.

La interaccion proactiva se implementa mediante tokens especiales de control: el modelo genera `</Silence>` para seguir observando, `</Standby>` cuando necesita mas evidencia y `</Response>` seguido de la respuesta cuando la evidencia acumulada es suficiente. El articulo asociado introduce tambien el conjunto de datos OneStreamer-1M. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de video en streaming con procesamiento incremental por ventana visual reciente.
- Memoria temporal de evidencias (PHCM) para responder preguntas sobre eventos pasados del flujo.
- Respuesta proactiva: decide cuando permanecer en silencio, cuando esperar y cuando responder.
- Visual question answering sobre video (pipeline `video-text-to-text`).
- Razonamiento temporal y localizacion de eventos en el tiempo (evaluado en OVO-Timing y OVBench).
- Interaccion multimodal en ingles y chino.
- Compatible con la libreria `transformers` y con endpoints estandar de Hugging Face.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Vigilancia y monitorizacion en directo: el modelo observa un flujo de camara, mantiene silencio mientras no hay eventos relevantes y emite una respuesta solo cuando detecta una condicion definida, gracias a los tokens de control de respuesta proactiva.
- Asistencia en retransmisiones y eventos en directo: puede responder preguntas de la audiencia sobre lo ocurrido hace unos segundos o minutos apoyandose en la memoria temporal PHCM, sin necesidad de reanalizar el video completo.
- Analisis de reuniones y videollamadas: registra evidencia temporal de lo dicho o mostrado y responde consultas posteriores del tipo "que se decidio en el minuto 12", con el contexto de la ventana visual reciente.
- Robotica y agentes embodied: como modulo de percepcion que decide cuando intervenir ante un evento visual, integrado en un bucle de control que consume las respuestas del modelo.
- Moderacion de contenido en video: procesa el flujo de forma incremental y activa una respuesta cuando aparece contenido que cumple criterios prefijados, reduciendo el coste frente a analizar el video completo.
- Sistemas de accesibilidad: describe eventos relevantes de un video en tiempo real a usuarios con discapacidad visual, respondiendo solo cuando el evento es significativo.
- Evaluacion de calidad en linea de produccion: detecta anomalias visuales en cadenas de montaje y emite alertas temporizadas con evidencia del momento exacto.

## Benchmarks y rendimiento

Resultados publicados en la model card (todos higher-is-better, cada benchmark con su metrica):

| Benchmark | Metrica | Qwen3-VL-4B base | OneStreamer-4B |
|---|---|---:|---:|
| OVOBench | Overall | 58.8 | 72.1 |
| StreamingBench | Real-Time | 81.8 | 86.9 |
| OVBench | Average | 55.4 | 66.8 |
| ODVBench | Overall | 57.6 | 71.3 |
| ProactiveVideoQA | Average | 34.3 | 48.7 |
| OmniMMI | Average | 29.4 | 36.6 |
| OVO-Timing | Average F1 | 29.4 | 41.6 |
| ViSpeak | Average (escala 0-5) | 2.41 | 2.87 |

Segun la model card, OneStreamer-4B obtiene el mejor resultado agregado entre los metodos comparados en el articulo en los ocho benchmarks. El resultado de OmniMMI usa ASR para AP, SI, MD y SG, y solo vision para PA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 8.9 GB, lo que orienta a un modelo de 4B en precision bf16/fp16; con cuantizacion a 8 bits o 4 bits el consumo seria sustancialmente menor, pero no hay cifras publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar ejecucion en GPU consumer de gama alta (por ejemplo, RTX 4090) en bf16, y en GPUs de datacenter (A100, H100) para mayor throughput, pero son estimaciones no confirmadas por el autor.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16-24 GB en bf16, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneStreamer-4B | 4B | no disponible | Video en streaming con memoria y respuesta proactiva | Apache 2.0 | Hugging Face (MCG-NJU) |
| Qwen3-VL-4B-Instruct | 4B | no disponible | Vision-lenguaje generalista (base de OneStreamer) | no disponible en la informacion | Hugging Face (Qwen) |
| Otros modelos de video en streaming | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (video-lenguaje en streaming con respuesta proactiva) no esta disponible en la informacion proporcionada. El unico punto de referencia solido son los resultados frente a su modelo base Qwen3-VL-4B-Instruct en los ocho benchmarks de la tabla anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar de Qwen3-VL-4B-Instruct, es razonable esperar los sesgos del modelo base, pero no hay evidencia publicada al respecto.
- Riesgo de alucinacion: como modelo generativo multimodal, puede producir respuestas incorrectas sobre eventos no observados; la memoria temporal PHCM mitiga la perdida de contexto, pero no elimina el riesgo.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las condiciones del modelo base Qwen3-VL-4B-Instruct.
- Caveats para produccion: el modelo depende de tokens de control propios (`</Silence>`, `</Standby>`, `</Response>`) y de un pipeline de inferencia especifico disponible en el repositorio de GitHub; no es un modelo plug-and-play con `transformers` estandar sin adaptar el flujo. El recuento de parametros no esta verificado oficialmente. La longitud de contexto no se especifica, lo que dificulta dimensionar despliegues con flujos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/MCG-NJU/OneStreamer-4B
- Articulo (arXiv): https://arxiv.org/abs/2610.01762
- GitHub: https://github.com/MCG-NJU/OneStreamer
- Pagina del proyecto: https://mcg-nju.github.io/OneStreamer/
- Dataset OneStreamer-1M: https://huggingface.co/datasets/MCG-NJU/OneStreamer-1M
- Implementacion de inferencia: https://github.com/MCG-NJU/OneStreamer/tree/main/Inference
- Ajustes de evaluacion: https://github.com/MCG-NJU/OneStreamer/blob/main/Eval/docs/evaluation_settings.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
