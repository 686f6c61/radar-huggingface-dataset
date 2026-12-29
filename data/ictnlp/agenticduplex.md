# ICTNLP/AgenticDuplex

## Resumen

AgenticDuplex es un adaptador PEFT (LoRA más capa de proyección de audio) publicado por ICTNLP que convierte el modelo base `openbmb/MiniCPM-o-4_5` en un sistema de diálogo de voz a voz en modo full-duplex con capacidad agéntica. Su objetivo es que un asistente de voz pueda mantener una conversación simultánea con el usuario, delegar tareas a herramientas externas de forma asíncrona y abortar su propia respuesta cuando el usuario interrumpe, todo ello sin dejar de ser un modelo de propósito general.

Técnicamente destaca por su eficiencia: solo actualiza el 1,32 % de los parámetros del modelo base (113,3 M sobre 8,61 B) mediante un proceso de adaptación en dos etapas sobre 1.082 horas de audio y una fusión WiSE-FT con alpha = 0,85. El resultado son 62,0 % de Pass@1, 97,7 % de Tool F1 y 3,0 % de interrupciones prematuras en la evaluación Full-Duplex-Bench v3.0.

Es relevante ahora porque los asistentes de voz en tiempo real dependen cada vez más de integración con herramientas (APIs, calendarios, búsquedas) y de la gestión natural de interrupciones; AgenticDuplex ofrece una receta reproducible y de bajo coste para añadir esas capacidades a un backbone full-duplex existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA + capa de proyección de audio) sobre MiniCPM-o 4.5, modelo multimodal de audio a audio base |
| Parametros totales | 8,61 B (modelo base); adaptador de 113,3 M (1,32 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en BF16; el modelo base admite las cuantizaciones que soporte MiniCPM-o 4.5) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 (sujeta además a la licencia del modelo base) |
| Formato de pesos | Safetensors (LoRA en BF16, r=64, lora_alpha=128) y PyTorch (.pt) para la capa de proyección de audio |

## Arquitectura y entrenamiento

AgenticDuplex no es un modelo entrenado desde cero, sino un adaptador que modifica el LLM y la capa de proyección de audio del backbone `openbmb/MiniCPM-o-4_5`, manteniendo congelado el resto del sistema. El adaptador LoRA opera sobre las proyecciones `q/k/v/o_proj`, `gate/up/down_proj` y `lm_head` con rango 64 y alpha 128; la capa de proyección de audio se adapta por separado. El conjunto de pesos fusionado mediante WiSE-FT con alpha = 0,85 ocupa aproximadamente 369 MB (LoRA) más 41 MB (proyección de audio).

El entrenamiento se realizó sobre 1.082 horas de habla en dos etapas y se combinó con WiSE-FT para equilibrar las capacidades agénticas nuevas con las habilidades conversacionales originales del modelo base. La model card no detalla la composición del dataset, si hubo RLHF/DPO ni los hiperparámetros del entrenamiento; tampoco especifica la arquitectura interna del backbone (transformer convencional con encoder de audio y TTS), por lo que esos puntos quedan como no disponibles.

## Capacidades

- Diálogo de voz a voz en modo full-duplex, con turnos solapados y detección de interrupciones (barge-in) para abortar respuestas del asistente.
- Delegación asíncrona de tareas a herramientas externas mediante un esquema agnóstico (schema-agnostic), desacoplada del LLM backend que se conecte por API compatible con OpenAI.
- Inmunidad frente a distractores: el modelo mantiene el hilo de la conversación aunque aparezcan ruidos o intervenciones no relevantes.
- Comprensión y generación de audio (pipeline audio-to-audio), con salida hablada además de trazas JSON por unidad de conversación.
- Razonamiento agéntico multi-paso: combina la salida de herramientas con la respuesta hablada.
- Gestión de turnos (turn-taking) con un reloj de 1 s en la demo de referencia.
- Capacidad conversacional general heredada del modelo base, con todas las modalidades que habilite MiniCPM-o 4.5 (audio, TTS y, si se activa, visión).

## Casos de uso

- Asistentes de voz de atención al cliente: el modelo puede gestionar conversaciones con interrupciones reales y delegar consultas (estado de pedido, cambios de reserva) a APIs externas mientras sigue escuchando al usuario.
- Recepcionistas o agentes telefónicos automatizados: el control de turnos con detección de barge-in evita que el asistente siga hablando cuando el usuario lo interrumpe, algo crítico en llamadas reales.
- Integración con agendas y calendarios: el modelo interpreta una petición hablada, delega la creación o consulta de eventos a una herramienta y responde por voz con el resultado.
- Automatización de tareas domésticas o de oficina por voz: el asistente ejecuta comandos en un backend (correo, notas, búsquedas internas) mientras mantiene una conversación fluida.
- Sistemas de accesibilidad para usuarios con movilidad reducida: interfaz puramente hablada que permite encadenar varias acciones en una misma conversación sin pulsar botones.
- Evaluación de sistemas full-duplex en investigación: la demo Gradio con trazas JSON por unidad y reproducción de líneas temporales User/Agent facilita el análisis reproducible de fallos de turno y de delegación.
- Prototipado de agentes de voz sobre LLM propio: al ser el backend intercambiable (cualquier servidor compatible con OpenAI), se puede acoplar un modelo interno sin reentrenar el adaptador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Full-Duplex-Bench (FDB) v3.0 | Pass@1 | 62,0 % |
| Full-Duplex-Bench (FDB) v3.0 | Tool F1 | 97,7 % |
| Full-Duplex-Bench (FDB) v3.0 | Turn-Taking | 100,0 % |
| Full-Duplex-Bench (FDB) v3.0 | Early Interruption | 3,0 % |

La evaluacion se realizo sobre 100 grabaciones con disfluencias, segun la model card. No se han publicado resultados de benchmarks en la informacion disponible para tareas de conocimiento general (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas directas frente a otros sistemas en la informacion proporcionada.

## Requisitos de hardware

- El adaptador ocupa ~0,4 GB, pero la inferencia requiere cargar el modelo base `openbmb/MiniCPM-o-4_5` (8,61 B de parámetros) en BF16, lo que implica aproximadamente 17 GB de VRAM solo para los pesos del LLM, más memoria para el encoder de audio y la síntesis de voz.
- GPU recomendadas: A100 80 GB, H100, L40S o RTX A6000 para ejecución holgada en BF16; una RTX 4090 (24 GB) es el mínimo consumer razonable si se limita la longitud de contexto y se desactiva la visión (`init_vision=False`).
- No cabe en GPUs consumer de gama media (16 GB o menos) sin cuantizar el modelo base; los tipos de cuantización no están documentados en la información disponible.
- Opciones de despliegue: el repositorio oficial `ictnlp/AgenticDuplex` ofrece un CLI y una demo Gradio; la carga programática se hace con `transformers` + `peft` (atención SDPA, dtype bfloat16) y requiere un backend LLM compatible con OpenAI para el modo agéntico.
- Latencia y throughput no disponibles; la demo usa un reloj de 1 s por unidad en modo full-duplex.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Full-duplex | Licencia | Notas |
|---|---|---|---|---|---|
| AgenticDuplex | Adaptador sobre MiniCPM-o 4.5 | 113,3 M adaptador / 8,61 B base | Sí | Apache 2.0 | 62,0 % Pass@1 y 97,7 % Tool F1 en FDB v3.0 |
| MiniCPM-o 4.5 | Backbone audio-audio | 8,61 B | Sí (capacidad base) | Licencia del backbone | Sin adaptación agéntica específica; capacidades de delegación de herramientas no disponibles en esta ficha |
| Otros sistemas de la comparativa FDB v3.0 (propietarios y abiertos) | Full-duplex con herramientas | No disponible | Sí | Variable | La model card menciona comparativas frente a sistemas abiertos y propietarios, pero no incluye sus cifras en la información disponible |

No se dispone de cifras comparativas detalladas de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo está entrenado y documentado para inglés; no hay soporte multilingüe verificado.
- El adaptador debe usarse junto con `openbmb/MiniCPM-o-4_5`: la licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base, cuyos términos no se detallan en la información disponible.
- La evaluación principal (FDB v3.0, 100 grabaciones) es reducida y centrada en diálogo agéntico con disfluencias; no hay benchmarks de conocimiento general, código o matemáticas en la información disponible.
- La capa de audio y el modo full-duplex heredan posibles sesgos y alucinaciones del backbone MiniCPM-o 4.5, no cuantificados en la model card.
- El modo agéntico depende de un LLM backend externo compatible con OpenAI; los fallos de ese backend (razonamiento, formato de llamadas, latencia) impactan directamente en el sistema.
- No se documentan requisitos de contexto máximo, cuantizaciones soportadas ni límites de latencia, lo que complica dimensionar despliegues en producción.
- El artículo arXiv no está publicado ("Coming Soon"), por lo que faltan detalles reproducibles de entrenamiento y evaluación.
- Las trazas JSON por unidad y la demo dependen de modelos adicionales (por ejemplo, Whisper large-v3 para transcripción en la demo Gradio), que requieren recursos extra.

## Enlaces

- Hugging Face: https://huggingface.co/ICTNLP/AgenticDuplex
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio GitHub: https://github.com/ictnlp/AgenticDuplex
- Artículo arXiv: no disponible por el momento ("Coming Soon")
- Contacto del autor: Shoutao Guo, guoshoutao@ict.ac.cn
- Perfil de Google Scholar del autor: https://scholar.google.com/citations?user=XwHtPyAAAAAJ&hl=zh-CN
