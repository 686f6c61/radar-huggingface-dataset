# HyperionGrayAI/cybermodels-windows-kernel-qa-8b

## Resumen

HyperionGrayAI/cybermodels-windows-kernel-qa-8b es un adaptador LoRA especializado en internals de Windows y desarrollo de drivers del kernel, construido sobre el modelo base Qwen/Qwen3-8B. Lo publica HyperionGrayAI dentro de su familia Cybermodels (version v0.4), orientada estrictamente a seguridad defensiva e ingenieria de sistemas. El adaptador cubre objetos como DRIVER_OBJECT, IRPs/IOCTLs, trazado ETW, gestor de memoria y planificacion de hilos.

La propuesta tecnica destaca por su metodo de entrenamiento: LoRA de rango 8, esparso sobre `lm_head`, entrenado con MeZO promediado nativo sin GPU (GPUless) y pTPU VNNI, con cero fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. Incluye el adaptador PEFT en safetensors, un LoRA GGUF v3 para llama.cpp y un indice SQLite FTS5 de referencias fijado para recuperacion offline.

Su relevancia radica en ser un ejemplo de especializacion barata y reproducible: adapta un modelo instructivo general de 8B a un dominio tecnico concreto y demuestra mejoras medibles en la tarea held-out tanto en modo cerrado como con recuperacion aumentada (RAG).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 8 y esparso sobre `lm_head`, montado sobre Qwen/Qwen3-8B (transformer) |
| Parametros totales | No disponible (es el adaptador; el modelo base Qwen3-8B es el referenciado por el autor, sin recuento verificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y LoRA GGUF v3) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors` (`adapter_config.json`) y `adapter.gguf` (llama.cpp GGUF v3 LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA, no un modelo independiente. Segun el autor, el adaptador tiene rango 8 y se aplica de forma esparsa sobre `lm_head`, montado sobre el modelo base Qwen/Qwen3-8B. El entrenamiento se realizo con una aproximacion MeZO promediada nativa sin GPU (GPUless) combinada con pTPU VNNI, segun se indica en la model card. Es relevante para evaluar el coste de adaptacion porque sugiere que no se requirio un cluster de GPU dedicado.

El autor afirma que el diseno evita la fuga de pasajes entre entrenamiento y evaluacion ("zero passage leakage"), con una evaluacion held-out explicitamente separada. El repositorio incluye un indice de referencias offline en SQLite FTS5 (`references.sqlite`) para recuperacion, y se acompanan `eval/scores.json`, `release.json` de procedencia y el LoRA GGUF para `llama.cpp`. El dominio de entrenamiento es conocimiento de seguridad defensiva e ingenieria de sistemas aplicado a Windows internals y drivers del kernel.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre internals de Windows y desarrollo de drivers del kernel.
- Cobertura tematica: DRIVER_OBJECT, IRPs/IOCTLs, trazado ETW, gestor de memoria y planificacion de hilos.
- Recuperacion aumentada (RAG) con indice FTS5 offline incluido en el repositorio para respuestas ancladas a referencias.
- Integracion con `llama.cpp` mediante el LoRA GGUF v3 distribuido.
- Capacidad multilingue limitada al ingles declarado por el autor; no se indica soporte adicional.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de consulta para desarrolladores de drivers: responder preguntas sobre DRIVER_OBJECT, IRPs y IOCTLs con referencia a documentacion recuperada desde el indice FTS5.
- Analisis defensivo de trazas ETW: apoyar la interpretacion de eventos y secuencias de trazado para investigacion de incidentes en entornos Windows.
- Formacion tecnica interna: servir como tutor de sistemas para equipos de seguridad que necesitan explicaciones sobre el gestor de memoria y la planificacion de hilos del kernel.
- Base para un chatbot offline de seguridad defensiva: al incluir un indice SQLite FTS5 y un LoRA GGUF, permite despliegues sin dependencias en linea ni GPU dedicada.
- Apoyo en revision de codigo de kernel: el modelo puede asistir en la comprension de rutinas de driver y senalar conceptos clave, siempre con revision humana dado que no es un modelo de codigo general.
- Prototipado de pipelines RAG de dominio: el elevado acierto en modo RAG (95,29% top-1) lo hace adecuado como componente de un sistema de preguntas y respuestas sobre documentacion tecnica de Windows.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out con dos condiciones y metricas Top-1 y NLL (verosimilitud negativa). Los resultados mostrados comparan el modelo base frente al adaptador LoRA:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 519 | 62,43% | **63,78%** | 2,442 | **2,403** |
| Con recuperacion FTS5 (`test-rag`) | 1211 | 94,80% | **95,29%** | 0,492 | **0,413** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son de la tarea interna del autor y no son directamente comparables con benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador LoRA es ligero, pero la inferencia requiere cargar el modelo base Qwen3-8B; el autor no publica requisitos de VRAM.
- GPU recomendadas: no disponibles; no se especifican en la informacion.
- Capacidad en GPU de consumo: no confirmada por el autor; se habla de entrenamiento "sin GPU" (GPUless), no de inferencia sin GPU.
- Opciones de despliegue: PEFT con librerias de Hugging Face para el adaptador safetensors, y `llama.cpp` mediante el LoRA GGUF v3 incluido. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para establecer una comparativa de rendimiento con alternativas de la misma categoria; el autor no publica resultados frente a otros modelos especializados. A modo espacial, el unico punto de referencia es el modelo base del propio adaptador:

| Modelo | Tipo | Contexto | Rendimiento (held-out RAG top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-windows-kernel-qa-8b | LoRA sobre Qwen3-8B | No disponible | 95,29% | apache-2.0 | Hugging Face (142 descargas) |
| Qwen/Qwen3-8B (modelo base) | Modelo completo | No disponible en la ficha | 94,80% | No disponible en la ficha | Hugging Face |
| Otros especialistas de seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta evaluacion de sesgos.
- Riesgo de alucinacion: el propio autor enfatiza el enfoque "source-grounded"; en modo cerrado (sin recuperacion) el Top-1 es solo del 63,78%, por lo que se recomienda usar siempre el indice FTS5 y verificacion humana en contextos de seguridad.
- Alcance: la ficha declara explicitamente un alcance de seguridad defensiva e ingenieria de sistemas; el modelo no esta destinado a tareas ofensivas y su rendimiento fuera de dominio no esta evaluado.
- Idioma: unicamente ingles; su utilidad en castellano no esta verificada.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada; no asumirla.
- Licencia: apache-2.0 en el adaptador; el uso comercial debe ademas respetar la licencia del modelo base Qwen/Qwen3-8B, que no se recoge en la informacion disponible.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-8B y, para el GGUF, aplicarlo sobre una cuantizacion compatible del base.
- Recuento de parametros sin verificar y tamano de repo de 0,0 GB: los datos de metadatos no permiten inferir tamano real de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-kernel-qa-8b
- Dataset de equipo y catalogo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
