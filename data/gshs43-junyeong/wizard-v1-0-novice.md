# gshs43-junyeong/wizard-v1.0-novice

## Resumen

Wizard v1.0 novice es un modelo de lenguaje conversacional en ingles de 5,24 millones de parametros, desarrollado por el usuario gshs43-junyeong como parte del proyecto Quillhat, una aplicacion de chat local para macOS. No parte de ningun modelo preentrenado: se entreno desde cero en Rust sobre un unico MacBook con chip M2, en aproximadamente 1 hora y 20 minutos de entrenamiento mas 20 minutos de aprendizaje por refuerzo.

El modelo emplea una arquitectura transformer compacta con normalizacion RMS, posiciones rotatorias (RoPE), activacion SwiGLU y embeddings de entrada y salida compartidos. Con 4 capas, anchura 256, 4 cabezas de atencion y una ventana de contexto de 512 tokens, esta disenado para inferencia local muy ligera, no para tareas de proposito general. Su relevancia radica en ser un ejemplo reproducible de entrenamiento from-scratch de un modelo conversacional minimo, con todo el codigo y los datos documentados.

Su uso esta pensado para experimentacion y ocio: el propio autor advierte que falla a menudo y que no debe emplearse para nada importante. No es compatible con `transformers`, llama.cpp ni el widget de Hugging Face, ya que tiene un formato y diseno propios que requieren el programa Quillhat o cargar los pesos con su codigo Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con normalizacion RMS, posiciones rotatorias (RoPE), SwiGLU y embeddings de entrada/salida compartidos |
| Parametros totales | 5.243.904 (21 MB en 32 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en 32 bits; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato y diseno propios, no compatible con transformers ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4 capas con anchura 256, 4 cabezas de atencion y anchura de feed-forward de 683. Usa normalizacion RMS, embeddings posicionales rotatorios, SwiGLU y pesos compartidos entre la capa de entrada y la de salida. El vocabulario consta de 8.192 piezas (tokenizer propio, implementado en `src/tokenizer.rs`).

El entrenamiento se realizo desde cero sobre aproximadamente 39,9 millones de tokens, leidos unas dos veces. Las fuentes de datos son SODA (Allen Institute for AI, CC BY 4.0), Synthetic-Persona-Chat (Google, CC BY 4.0), Everyday Conversations (Hugging Face, Apache 2.0), TinyStories (Ronen Eldan y Yuanzhi Li, CDLA-Sharing 1.0) y smol-smoltalk (Hugging Face, Apache 2.0), con modificaciones documentadas como sustitucion de nombres y seleccion de fragmentos. Ademas del entrenamiento supervisado, se aplico una fase de aprendizaje por refuerzo de 20 minutos con respuestas de ejemplo generadas para el proyecto con ayuda de Claude. El entrenamiento completo se ejecuto en Rust en un M2 MacBook.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas de tono natural en intercambios cortos.
- Conversacion multiturno limitada a una ventana de 512 tokens.
- Comportamientos entrenados especificamente: disculparse, admitir lo que no sabe y mantener una respuesta correcta cuando se le contradice (aunque con exito parcial: 9 de 20 pruebas).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.
- No realiza calculos, busqueda de nombres ni localizacion de frases en archivos por si mismo; en Quillhat esas funciones las ejecuta el programa, no el modelo.

## Casos de uso

- Demostracion educativa de entrenamiento from-scratch: sirve para ilustrar el ciclo completo de tokenizacion, entrenamiento supervisado y RL en un modelo minimo, con codigo Rust reproducible en un portatil.
- Chat local de bajo consumo en macOS: integrado en Quillhat, ofrece respuestas a unos 620 tokens por segundo en un M2, adecuado para conversaciones informales sin conexion.
- Pruebas de investigacion sobre tokenizadores y arquitecturas compactas: su tamano de 5,2 millones de parametros permite iterar rapidamente sobre cambios de arquitectura o datos.
- Evaluacion de tecnicas de RLHF/DPO a escala reducida: la fase de refuerzo de 20 minutos y las pruebas de "mantener una respuesta correcta" ofrecen un banco de pruebas sencillo.
- Generacion de respuestas conversacionales de dominio acotado: con fine-tuning sobre sus pesos es viable adaptarlo a tareas de chat muy especificas con vocabulario limitado.
- Prototipado de interfaces conversacionales: permite validar flujos de chat en aplicaciones de escritorio antes de migrar a modelos mayores, gracias a su baja huella de memoria (21 MB en 32 bits).

## Benchmarks y rendimiento

Los resultados publicados son pruebas internas del proyecto y no son comparables con benchmarks publicos.

| Prueba | Wizard v1.0 novice | Wizard v1.0 flash |
|---|---|---|
| Examen de 160 preguntas (disculparse, admitir desconocimiento, mantener respuesta correcta) | 130 aciertos | 141 aciertos |
| Comparacion ciega en chat ordinario (50 pares juzgados por Claude) | Mejor en 12 | Mejor en 11 (empate en 27) |
| Examen tras los primeros 30 minutos de entrenamiento (antes de RL) | 53 aciertos | No disponible |
| Velocidad de inferencia en M2 MacBook | ~620 tokens/s | ~280 tokens/s |

## Requisitos de hardware

- VRAM estimada: 21 MB en pesos de 32 bits; cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en Apple Silicon (M2 documentado) y en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas, por su tamano minimo.
- Opciones de despliegue: exclusivamente el programa Quillhat o carga manual de los pesos mediante el codigo Rust del repositorio (`src/model.rs`, `src/tokenizer.rs`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: aproximadamente 620 tokens por segundo en un M2 MacBook con el modelo novice (280 tokens/s para el modelo flash).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wizard v1.0 novice | 5,24 M | 512 tokens | MIT | Hugging Face, solo via Quillhat/codigo Rust |
| Wizard v1.0 flash (mismo proyecto) | No disponible | No disponible | MIT | Hugging Face, mismo ecosistema Quillhat |
| TinyStories-based models (referencia de entrenamiento) | Variable | No disponible | Segun modelo | Hugging Face |

No se dispone de datos comparativos con benchmarks publicos frente a otros modelos de la misma categoria; el autor indica explicitamente que sus pruebas no son comparables con benchmarks estandar.

## Limitaciones y advertencias

- Las respuestas a menudo no encajan con el contexto: ante "The bus was late again this morning." respondio "That's great! How do you feel?".
- Baja robustez ante contradiccion: solo mantuvo una respuesta correcta en 9 de 20 pruebas.
- Conocimiento factual muy limitado y tendencia a afirmar cosas incorrectas con seguridad.
- Solo entiende ingles.
- Olvida el inicio de conversaciones largas (ventana de 512 tokens).
- No fue evaluado en seguridad ni en sesgos.
- En Quillhat, los calculos, significados de palabras, nombres y busqueda en archivos los resuelve el programa, no el modelo; por si solo es malo en esas tareas.
- Licencia MIT permite uso comercial, pero buena parte del texto de entrenamiento fue generado por otros modelos de IA (GPT, Llama) y no se ha verificado si sus terminos anaden condiciones adicionales.
- No es cargable con herramientas estandar (`transformers`, llama.cpp, widget de Hugging Face); requiere el programa Quillhat o su codigo Rust.
- El codigo, la documentacion y los chats de ejemplo se generaron con ayuda de Claude (Anthropic).

## Enlaces

- Hugging Face: https://huggingface.co/gshs43-junyeong/wizard-v1.0-novice
- Modelo mayor (flash): https://huggingface.co/gshs43-junyeong/wizard-v1.0-flash
- GitHub del proyecto: https://github.com/gshs43-junyeong/quillhat-ai
- Web del proyecto: https://quillhat-ai.pages.dev/#novice
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset Synthetic-Persona-Chat: https://huggingface.co/datasets/google/Synthetic-Persona-Chat
- Dataset Everyday Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
