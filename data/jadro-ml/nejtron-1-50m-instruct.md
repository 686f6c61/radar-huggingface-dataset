# Jadro-ML/Nejtron-1-50M-Instruct

## Resumen
Nejtron-1-50M-Instruct es un modelo de lenguaje conversacional de 51,9 millones de parametros desarrollado por Jadro ML. Se trata de un ajuste fino (instruct) de Nejtron-1-50M-Base, un modelo entrenado desde cero sobre cuentos infantiles sencillos (TinyStories) y posteriormente afinado con aproximadamente 20.000 conversaciones simples en ingles. Su objetivo es ofrecer un asistente de chat minimo capaz de saludar, responder preguntas basicas, dar consejos simples, contar historias cortas y admitir cuando una tarea le queda grande.

El modelo es relevante por su enfoque: demuestra que un transformer de escala muy reducida puede ejecutarse en hardware modesto (incluso CPU sin GPU) y mantiene coherencia gramatical y de historias gracias a la composicion del corpus de entrenamiento, aunque su conocimiento del mundo real es minimo. Usa una arquitectura Llama estandar (`LlamaForCausalLM`) con 14 capas, dimension oculta de 512, 8 cabezas de atencion y ventana de contexto de 512 tokens. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, con versiones GGUF para llama.cpp.

Su interes practico reside en escenarios de investigacion educativa, prototipado rapido, despliegue en dispositivos con recursos limitados y como linea base para experimentos de ajuste fino a muy baja escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 14 capas, 512 de dimension oculta, 8 cabezas de atencion, 1536 de tamano feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida atados |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (toda la conversacion, todos los turnos juntos) |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M en los datos de velocidad) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible |

## Arquitectura y entrenamiento
Nejtron-1-50M-Instruct parte de Nejtron-1-50M-Base, un modelo Llama de 51,9M de parametros entrenado desde cero con inicializacion aleatoria sobre el corpus TinyStories (cuentos infantiles simples en ingles). El entrenamiento base consistio en prediccion del siguiente token sobre esos relatos, con una loss de validacion en historias de 1.068. Posteriormente se realizo un ajuste fino supervisado sobre aproximadamente 20.000 conversaciones simples en ingles, alcanzando una loss de validacion en chats de 1.540.

La arquitectura emplea RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida atados, con un tokenizador SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories. No se indica el uso de RLHF ni DPO, solo ajuste fino supervisado. El formato de chat utiliza tokens especiales (`<|user|>` = 5, `<|assistant|>` = 6, `<|end|>` = 7), sin system prompt ni token de inicio `<s>`. La plantilla de chat esta incluida en `tokenizer_config.json` y en los ficheros GGUF.

## Capacidades
- Generacion de texto y conversacion corta en ingles, orientada a peticiones simples.
- Respuesta a preguntas basicas sobre si mismo, temas sencillos y explicaciones elementales.
- Generacion de cuentos e historias cortas (capacidad heredada del base entrenado en TinyStories).
- Capacidad de reconocer sus propias limitaciones y declinar tareas complejas (por ejemplo, aritmetica de varios digitos).
- Formato de chat multiturno con tokens especiales definidos.
- No soporta tool calling ni function calling (no disponible en la informacion).
- No soporta capacidades de agente ni razonamiento multi-paso complejo.
- No soporta vision, audio ni modos de pensamiento (thinking mode).
- Multilingue limitado: unicamente ingles.

## Casos de uso
- Prototipado educativo y ensenanza de conceptos de LLM: por su tamano reducido se puede entrenar o ajustar en un portatil, sirviendo para ilustrar tokenizacion, fases de ajuste y evaluacion.
- Despliegue en dispositivos empotrados o CPU-only: con cuantizacion Q4_K_M ocupa muy poca memoria y puede generar texto en tiempo real sobre procesadores de escritorio (se cita ~2.900 tokens/s en un i5-12600K para el modelo de 25M).
- Generacion de microcuentos o textos creativos muy breves en aplicaciones infantiles, donde el vocabulario simple y la estructura de TinyStories son adecuadas.
- Chatbot basico de demostracion o "hello world" conversacional incluido en documentacion, tutoriales o demos interactivas sin coste de infraestructura.
- Linea base (baseline) para experimentos de investigacion sobre ajuste fino, destilacion o evaluacion de modelos muy pequenos en ingles.
- Filtrado o clasificacion simple de texto corto en pipelines de bajo coste (por ejemplo, respuestas de si/no o reformulaciones triviales).
- Evaluacion comparativa de arquitecturas minimas frente a modelos como GPT-2 small o SmolLM, en estudios academicos sobre scaling laws.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que en la mayoria de benchmarks estandar el modelo base puntua cerca de adivinar, y aporta unicamente perdidas de validacion en historias y chats:

| Modelo | Parametros | Loss validacion base (historias) | Loss validacion instruct (chats) |
|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | 1,192 | 1,695 |
| Nejtron-1-50M-Instruct | 51,9M | 1,068 | 1,540 |
| Nejtron-1-100M-Instruct | 105,4M | 1,004 | 1,483 |

Las dos columnas de loss miden cosas distintas (historias frente a respuestas de chat) y solo deben compararse dentro de cada columna. La comparacion de chat se realizo con 30 preguntas por modelo, evaluacion ciega manual, con un margen de 12 a 16 puntos, lo que indica que los tres tamanos estan practicamente al mismo nivel y que el chat es el punto debil de la familia.

## Requisitos de hardware
- VRAM estimada: al ser un modelo de 51,9M de parametros, en fp16 requiere aproximadamente 104 MB solo para los pesos; con overhead de ejecucion, menos de 1 GB. En Q4_K_M se puede ejecutar en CPU con pocos cientos de MB de RAM.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna (se cita un i5-12600K). En GPU, cualquier tarjeta consumer (RTX 3060, RX 6800, incluso integradas) lo ejecuta sin problema.
- Cabe en cualquier GPU consumer y tambien en CPU-only.
- Opciones de despliegue: transformers, text-generation-inference (se menciona en tags), llama.cpp con ficheros GGUF, Ollama (mediante GGUF) y cualquier runtime compatible con LlamaForCausalLM.
- Latencia y throughput: la model card menciona ~2.900 tokens/s con Q4_K_M para el modelo de 25M en un i5-12600K; para el de 50M no se da una cifra exacta, pero sera del mismo orden, y en RX 6800 se midio tambien la velocidad (en la grafica "output_speed-light.png", sin valores texto).

## Comparativa con modelos similares
La model card compara con SmolLM2-135M y TinyLlama-1.1B en evaluacion ciega de chat, indicando que Nejtron 1 se queda por detras (los tres tamanos alrededor del mismo nivel). Tambien se compara en calidad de historias con otros modelos pequenos entrenados en historias y con GPT-2, donde los base de Nejtron escriben historias "tan bien como otros modelos entrenados en historias, y mejor que GPT-2", segun el autor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-1-50M-Instruct | 51,9M | 512 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM2-135M | 135M | no disponible en la ficha | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 (referencia habitual) | Apache 2.0 | Hugging Face |
| GPT-2 small (base) | 124M | 1.024 (referencia habitual) | MIT | Hugging Face |

Nota: los datos de SmolLM2-135M, TinyLlama y GPT-2 no proceden de la model card de Nejtron; se listan como referencias de la misma categoria segun los modelos nombrados en la comparativa del autor.

## Limitaciones y advertencias
- Conocimiento del mundo real minimo: en benchmarks estandar el modelo base puntua cerca de adivinar. No es fiable para preguntas factuales, matemáticas complejas ni tareas de razonamiento.
- Riesgo de alucinacion elevado en cualquier tema fuera del dominio de cuentos infantiles y conversaciones simples.
- Contexto muy corto (512 tokens) que incluye toda la conversacion; se pierde informacion en hilos largos.
- Monolingue: solo ingles. No soporta castellano.
- Chat como punto debil: la comparativa ciega del autor sitúa a la familia Nejtron 1 por detras de SmolLM2-135M y TinyLlama-1.1B.
- No soporta tool calling, function calling ni agentes; no apto para pipelines de automatizacion complejos.
- Sin system prompt en el formato de chat; no se puede instruir el comportamiento del asistente con mensajes de sistema.
- Licencia Apache 2.0 permite uso comercial, pero la capacidad real del modelo limita enormemente aplicaciones de produccion serias.
- Las evaluaciones del autor son manuales con muestras pequenas (30 preguntas por modelo), por lo que la significancia estadistica es baja.

## Enlaces
- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Variante 25M: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Variante 100M: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Chat web: https://chat.jadroml.com
- Pagina de la familia Nejtron 1: https://jadroml.com/nejtron
- Paper de referencia (TinyStories): https://arxiv.org/abs/2305.07759
- Paper de referencia (LLaMA): https://arxiv.org/abs/2302.13971
