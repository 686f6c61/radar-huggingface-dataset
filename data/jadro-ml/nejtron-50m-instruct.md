# Jadro-ML/Nejtron-50M-Instruct

## Resumen

Nejtron-50M-Instruct es un modelo de lenguaje conversacional de 51,9 millones de parametros desarrollado por Jadro ML en diciembre de 2026. Se trata de un ajuste fino (fine-tuning) del modelo base Nejtron-50M-Base, que fue entrenado desde cero sobre historias infantiles sencillas (TinyStories). El ajuste instructivo se realizo sobre aproximadamente 20.000 conversaciones simples en ingles, lo que le permite saludar, responder preguntas basicas, dar consejos sencillos, contar historias cortas y admitir cuando una tarea le supera.

El modelo emplea una arquitectura Llama (`LlamaForCausalLM`) con 14 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU y embeddings de entrada/salida compartidos. Su ventana de contexto es de solo 512 tokens, que cubren la totalidad de la conversacion (todos los turnos juntos).

Su relevancia radica en ser un ejemplo de modelo extremadamente pequeno y ligero (208 MB en fp32) que puede ejecutarse en hardware de consumo muy modesto, orientado a experimentacion, docencia y despliegue en entornos con recursos minimos. No esta pensado para tareas complejas, razonamiento avanzado ni uso en produccion con requisitos de calidad exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`): 14 capas, hidden size 512, 8 cabezas de atencion, feed-forward 1536, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida compartidos |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (conversacion completa, todos los turnos) |
| Tipos de cuantizacion | El modelo se publica en fp32; se distribuyen ficheros GGUF (cuantizaciones no detalladas en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 208 MB) y GGUF |
| Tokenizer | SentencePiece BPE propio, 8.192 tokens, entrenado sobre TinyStories |
| Modelo base | Jadro-ML/Nejtron-50M-Base |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama, con 14 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida compartidos (tied embeddings). El tokenizer es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories. La ventana de contexto es de 512 tokens, que abarcan la conversacion completa.

El ajuste instructivo se realizo sobre 19.983 conversaciones (2,0 millones de tokens): 18.655 generadas por Qwen3.5-9B (Q4_K_M, ejecutado localmente en llama.cpp) y 332 escritas a mano, cada una usada 4 veces. Las conversaciones generadas se filtraron para eliminar duplicados, turnos en los que el modelo hablaba como una persona, secuencias de 3 o mas preguntas seguidas y otros defectos (de 21.386 a 19.915). Las conversaciones escritas a mano cubren la identidad del modelo, su creador, su tamano, sus preferencias, lo que no puede hacer, respuestas educadas a peticiones groseras o daninas y algunas preguntas trampa. Se reservaron 876 conversaciones sobre buhos, cometas, la biblioteca y cepillarse los dientes para evaluacion. La perdida se calculo unicamente sobre las respuestas del asistente (y su token `<|end|>`), usando los turnos del usuario solo como contexto.

El entrenamiento consto de 835 pasos (3 pasadas sobre los datos, batch de 16 x 512 tokens, conversaciones completas empaquetadas en cada fila), con optimizador AdamW (weight decay 0,1), learning rate 1e-4 con 30 pasos de warm-up y decaimiento coseno hasta 1e-5, clipping de gradiente 1,0 y precision mixta fp16. Se ejecuto en una unica AMD Radeon RX 6800 (ROCm) en 5,4 minutos. La perdida de validacion final fue de 1,540 sobre 387 conversaciones no vistas; fue minima (1,532) al final de la segunda pasada y subio ligeramente en la tercera por memorizacion incipiente de los datos de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles para peticiones cortas y simples.
- Saludos, presentacion de identidad y respuesta a preguntas basicas sobre si mismo (quien es, quien lo creo, su tamano).
- Consejos sencillos y small talk.
- Narracion de historias cortas y simples (estilo TinyStories).
- Reconocimiento explicito de limitaciones: indica cuando una tarea es demasiado dificil o esta fuera de su alcance (por ejemplo, aritmetica compleja).
- Respuestas educadas ante peticiones groseras o daninas.
- Formato de chat con tokens especiales `<|user|>` (5), `<|assistant|>` (6) y `<|end|>` (7); plantilla de chat incluida en `tokenizer_config.json` y en los ficheros GGUF.
- No dispone de system prompt ni de token `<s>` inicial.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de razonamiento (thinking).
- No dispone de vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Docencia y experimentacion con modelos de lenguaje: por su tamano minimo (51,9M) y su entrenamiento desde cero sobre TinyStories, sirve para ilustrar el ciclo completo de preentrenamiento y ajuste instructivo en cursos y talleres.
- Despliegue en hardware de consumo muy limitado: con 208 MB en fp32 y versiones GGUF, puede ejecutarse en CPU, Raspberry Pi o GPUs integradas, util para demos y prototipos sin infraestructura dedicada.
- Pruebas de pipelines de inferencia: su formato de chat simple y su tokenizer SentencePiece permiten validar integraciones con `transformers`, llama.cpp, LM Studio u Ollama antes de pasar a modelos mayores.
- Generacion de historias infantiles cortas: el modelo fue entrenado sobre TinyStories y puede producir narraciones simples de pocas frases, adecuadas para ejemplos o contenido de baja complejidad.
- Chatbot de demostracion con alcance acotado: responde a saludos, preguntas basicas y small talk en ingles, util como placeholder en interfaces conversacionales durante el desarrollo.
- Evaluacion de tecnicas de cuantizacion y despliegue ligero: su reducido tamano permite medir latencia y consumo en distintos backends (llama.cpp, Ollama, LM Studio) con rapidez.
- Investigacion sobre alineacion basica y rechazo de peticiones daninas: las conversaciones escritas a mano incluyen respuestas educadas a peticiones groseras, lo que permite estudiar comportamientos de rechazo en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta perdidas de validacion:

| Modelo | Parametros | Perdida validacion base (historias) | Perdida validacion instruct (chats) |
|---|---|---|---|
| Nejtron-25M-Instruct | 24,6M | 1,192 | 1,695 |
| Nejtron-50M-Instruct | 51,9M | 1,068 | 1,540 |
| Nejtron-100M-Instruct | 105,4M | 1,004 | 1,483 |

Las dos perdidas miden cosas distintas (historias frente a respuestas de chat de Nejtron), por lo que solo deben compararse dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (208 MB de pesos); las versiones GGUF cuantizadas ocupan aun menos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor entreno en una AMD Radeon RX 6800 (ROCm), pero la inferencia cabe en GPUs integradas y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en hardware embebido.
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama y backends compatibles con GGUF; tambien es compatible con text-generation-inference y endpoints segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Nejtron-50M-Instruct | 51,9M | 512 | Apache 2.0 | Ingles | Ajuste instructivo de un modelo entrenado en TinyStories |
| Nejtron-25M-Instruct | 24,6M | no disponible | Apache 2.0 (segun repositorio del autor) | Ingles | Version menor de la misma familia; perdida de validacion instruct 1,695 |
| Nejtron-100M-Instruct | 105,4M | no disponible | Apache 2.0 (segun repositorio del autor) | Ingles | Version mayor de la misma familia; perdida de validacion instruct 1,483 |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada. Las alternativas mas directas son las otras variantes de la propia familia Nejtron.

## Limitaciones y advertencias

- Modelo extremadamente pequeno (51,9M): no es adecuado para razonamiento complejo, matematicas, codigo ni instrucciones largas o elaboradas.
- Ventana de contexto muy reducida (512 tokens en total, incluyendo todos los turnos), lo que limita conversaciones largas.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo elevado de alucinacion y de respuestas incorrectas o incoherentes fuera de los dominios vistos en entrenamiento.
- Entrenado sobre TinyStories (historias infantiles) y conversaciones simples generadas por otro modelo, lo que sesga su estilo y contenido hacia ese dominio.
- Memorizacion incipiente de las conversaciones de entrenamiento detectada en la tercera pasada (perdida de validacion minima al final de la segunda pasada).
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.
- Sin system prompt: no se puede configurar comportamiento mediante instrucciones de sistema.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion con requisitos de calidad.
- Sin descargas ni likes en el momento de la consulta, y creado en diciembre de 2026: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-50M-Base
- Version menor: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
- Version mayor: https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct
- Modelo generador de las conversaciones: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper TinyStories (arxiv:2305.07759)
- Paper LLaMA (arxiv:2302.13971)
