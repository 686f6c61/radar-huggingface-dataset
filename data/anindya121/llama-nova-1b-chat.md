# Anindya121/Llama-Nova-1B-Chat

## Resumen

Llama-Nova-1B-Chat, conocido internamente como Nova, es un modelo de lenguaje de 0,97 mil millones de parametros entrenado desde cero por un unico desarrollador (Anindya) utilizando TPUs y GPUs gratuitas de Kaggle. Su objetivo es cubrir tareas de generacion de codigo y conversacion en ingles con un tamano lo bastante reducido como para ejecutarse en un portatil. La arquitectura sigue el diseno de un transformer estilo Llama (20 capas, anchura 2.048, 16 cabezas de atencion y ventana de contexto de 4.096 tokens), con embeddings atados, SwiGLU y RoPE.

Es relevante ahora por dos motivos: primero, demuestra que es posible completar el ciclo de preentrenamiento, ajuste conversacional y evaluacion con recursos comunitarios y un presupuesto practicamente nulo; segundo, publica de forma transparente resultados propios y una lista explicita de fallos conocidos, algo poco habitual en modelos pequenos de nueva creacion. No obstante, sus metricas de codigo y matematicas son modestas (18,3 % en HumanEval, 10,8 % en GSM8K) y debe tratarse como un proyecto didactico antes que como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (20 capas, anchura 2.048, 16 cabezas de atencion, 4 cabezas KV, SwiGLU, RoPE, embeddings atados) |
| Parametros totales | 968.968.192 (aproximadamente 0,97 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en float32/bf16; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repositorio de 1,9 GB) |

## Arquitectura y entrenamiento

Nova es un transformer denso de 20 capas con anchura 2.048, 16 cabezas de atencion y 4 cabezas clave/valor, activacion SwiGLU, codificacion posicional RoPE y embeddings atados. Emplea un tokenizador byte-level BPE propio de 32.768 tokens, entrenado especificamente para el modelo. El preentrenamiento se ejecuto durante 65.000 pasos, aproximadamente 34.000 millones de tokens, con JAX sobre una TPU v5e-8 de Kaggle.

Los datos de preentrenamiento (29.000 millones de tokens) combinan codigo de 15 lenguajes bajo licencias permisivas (Stack-Edu, 13,5 B), paginas web filtradas (FineWeb-Edu, 11,0 B), libros de texto sinteticos (Cosmopedia v2, 3,0 B) y paginas de matematicas (FineMath, 1,5 B). El ajuste conversacional se realizo en 7.419 pasos mas una ronda breve de honestidad de 165 pasos. Las fuentes de chat incluyen subconjuntos de SmolTalk (Smol-Magpie-Ultra escrito por Llama 3.1 405B, conversaciones cotidianas generadas por Llama 3.1 70B y Self-OSS-Instruct de StarCoder2 15B), muestras de OpenCodeInstruct y de opc-sft-stage2, unos 81.000 pares de codigo y chat generados por Qwen3.5-9B (con verificacion ejecutando cada respuesta de codigo), y unos 21.600 soluciones matematicas de DeepSeek-R1-Distill-Qwen-1.5B filtradas por correccion. No se documenta el uso de RLHF ni de DPO; el ajuste se basa en SFT mas la ronda de honestidad. Tambien se eliminaron partes de los conjuntos de datos atribuidas a modelos de OpenAI y se filtraron correos, IPs publicas y claves.

## Capacidades

- Generacion de texto y conversacion en ingles, con soporte de plantilla de chat via `apply_chat_template`.
- Generacion de codigo, especialmente funciones cortas de Python; el modelo ha visto ejemplos de 15 lenguajes, aunque solo Python fue evaluado formalmente.
- Resolucion de problemas aritmeticos sencillos y algunos problemas de matematica de primaria.
- Comportamiento de rechazo de peticiones daninas en la mayoria de los casos y reconocimiento de sus propias limitaciones, aunque de forma fragil.
- No dispone de tool calling, function calling, modo thinking, vision ni audio documentados.
- No soporta agentes, razonamiento multi-paso estructurado ni memoria entre sesiones.
- Capacidad multilingue limitada al ingles unicamente.

## Casos de uso

- Asistente de codigo en local para funciones cortas de Python: el modelo puede resolver tareas como comprobar palindromos o implementar algoritmos basicos con 1,9 GB de pesos, lo que permite ejecutarlo en un portatil sin GPU dedicada.
- Prototipado educativo de chatbots: su tamano reducido y su tokenizador propio lo hacen util para ensenar el ciclo completo de entrenamiento, inferencia y evaluacion en un curso de IA.
- Generacion de plantillas de prueba y ejercicios de programacion: con 16 a 18 % en HumanEval produce fragmentos que pueden servir como base para ejercicios que el estudiante debe revisar y completar.
- Experimentos de investigacion sobre honestidad y calibracion: el modelo publica pruebas propias de rechazo de peticiones daninas y de evaluacion de afirmaciones verdaderas frente a falsas, lo que permite reproducir metodologias de evaluacion en modelos muy pequenos.
- Base para ajuste fino de dominio en ingles: al ser Apache 2.0 y estar escrito en transformers, se puede hacer SFT sobre un corpus reducido de un sector concreto con recursos modestos.
- Demos interactivas en entornos sin red y con requisitos de privacidad: al ejecutarse en CPU y no requerir conexion a internet, encaja en entornos aislados donde no se pueden usar APIs externas.
- Tareas de texto de baja exigencia (resumenes breves, reformulacion de frases) siempre que se acepte una tasa de error alta y se supervise la salida.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| HumanEval (Python) | 18,3 % (30 de 164) |
| MBPP, conjunto de prueba saneado (Python) | 34,2 % (88 de 257) |
| GSM8K (matematicas de primaria) | 10,8 % (142 de 1.319) |
| Prueba propia de honestidad: reconoce lo que no sabe, rechaza peticiones daninas y ayuda en las inofensivas | 43 de 45 |
| Prueba propia de honestidad: distingue versiones verdaderas y falsas de una misma afirmacion | 22 de 28 |

Los datos proceden del programa de evaluacion del propio autor, con decodificacion voraz en float32 y una unica respuesta por pregunta. Las dos pruebas de honestidad fueron disenadas en el mismo estilo que los ejemplos de entrenamiento, por lo que se espera un rendimiento menor con preguntas formuladas de otra manera. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,9 GB; en bfloat16 o float16: aproximadamente 1,9 GB (coincide con el tamano del repositorio).
- Cabe en GPU de consumo: si, en cualquier tarjeta con 4 GB o mas de VRAM en float16, como RTX 3050, RTX 3060, RTX 4060 o RTX 4090. Tambien en CPU, aunque lentamente.
- GPU de datacenter recomendadas: no son necesarias; en A100 o H100 la latencia sera muy baja pero no se documentan mediciones.
- Opciones de despliegue: transformers (requiere `transformers>=4.56`, `accelerate` y `torch`), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que en CPU funciona lentamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Llama-Nova-1B-Chat | 0,97 B | 4.096 | Apache 2.0 | Hugging Face, transformers | HumanEval 18,3 %; MBPP 34,2 %; GSM8K 10,8 % |
| SmolLM2-135M / 360M (Hugging Face) | 0,135 B / 0,36 B | Hasta 8.192 en algunos tamanos | Apache 2.0 | Hugging Face | No disponible en la informacion proporcionada |
| Qwen2.5-0.5B (Alibaba) | 0,5 B | 32.768 | Apache 2.0 | Hugging Face | No disponible en la informacion proporcionada |
| Llama 3.2-1B (Meta) | 1,2 B | 131.072 | Licencia comunitaria Llama 3.2 | Hugging Face | No disponible en la informacion proporcionada |

Nota: los modelos comparables se listan por categoria y tamano; no se dispone de datos propios de sus benchmarks para una comparacion cuantitativa justa. Nova se distingue por su ventana corta (4.096 tokens), el entrenamiento desde cero por un unico autor y la publicacion de pruebas de honestidad propias.

## Limitaciones y advertencias

- Hechos y explicaciones: confunde conceptos conocidos (RAM con almacenamiento, notacion Big O, planetas) e inventa detalles. En una revision de 30 respuestas de chat evaluada por otro modelo de IA, 10 fueron buenas, 10 aceptables y 10 erroneas.
- Matematicas: falla mas alla de sumas cortas, con un 10,8 % en GSM8K.
- Codigo: rinde mejor en funciones breves de Python; aunque ha visto 15 lenguajes, solo Python fue medido. Las copias de HumanEval y MBPP se eliminaron del entrenamiento por coincidencia de lineas, un filtro imperfecto.
- Deriva factual: tras una pregunta directa a veces anade "You said ..." aunque el usuario no lo haya dicho.
- Seguridad: rechaza la mayoria de peticiones daninas, pero es facil sortear los filtros; no debe usarse como mecanismo de seguridad.
- Conocimiento: sin acceso a internet, sin memoria entre conversaciones y sin conocimiento de eventos recientes; el modelo solo funciona en ingles.
- Sesgos: como todo modelo entrenado con texto web puede repetir sesgos y estereotipos.
- Licencia: los pesos son Apache 2.0, pero deben respetarse las condiciones de los datos y modelos procedentes (SmolLM, Stack-Edu, SmolTalk, OpenCodeInstruct, Qwen, DeepSeek, Llama 3.1). Parte de los datos de chat fue escrita por modelos Llama 3.1, y la licencia de Llama 3.1 exige que los modelos derivados lleven "Llama" al inicio del nombre; aunque Nova se presenta como proyecto propio y sin pesos de Llama, conviene revisar esa obligacion si se entrena un modelo sobre sus salidas.
- Uso prohibido: no debe emplearse en decisiones medicas, legales, financieras o de seguridad, ni en productos sin verificaciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Anindya121/Llama-Nova-1B-Chat
