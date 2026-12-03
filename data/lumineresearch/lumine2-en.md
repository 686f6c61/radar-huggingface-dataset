# LumineResearch/Lumine2-EN

## Resumen

Lumine2-EN es un agente generalista multimodal para videojuegos desarrollado por LumineResearch. Se construye como un ajuste fino de Qwen3.5-9B (9.653.104.368 parametros) y su proposito es jugar a videojuegos AAA completos de forma autonoma: observa la pantalla, razona cuando lo necesita y emite acciones de teclado y raton en tiempo real, imitando el comportamiento de un jugador humano. Es relevante porque, segun la model card, es el primer agente generalista que completa lineas argumentales completas de juegos AAA de principio a fin, incluyendo titulos no vistos durante el entrenamiento.

La variante EN es la version con mayor proporcion de datos en ingles del modelo original Lumine2. Comparte receta y datos de entrenamiento, pero piensa en ingles cuando la interfaz del juego esta en ingles. La model card advierte explicitamente de que esta version no ha pasado la evaluacion completa del informe tecnico: todas las cifras publicadas corresponden a Lumine2, no a Lumine2-EN.

El modelo opera con una ventana de contexto de 128K tokens que combina hasta 120 fotogramas recientes (24 segundos a 5 Hz) con hasta 15 episodios de razonamiento anteriores, gestionados mediante inferencia SASH. Esta pensado para ejecutarse en tiempo real en una unica GPU de consumo (RTX 5090) compartiendo recursos con el propio juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-9B (Gated DeltaNet + atencion completa) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (hasta 120 fotogramas recientes + 15 episodios de razonamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Lumine2-EN se construye sobre Qwen3.5-9B, un transformer que combina capas Gated DeltaNet con atencion completa. El modelo recibe capturas de pantalla a 720p con una frecuencia de 5 Hz, junto con un system prompt del juego y la instruccion de la tarea, y produce opcionalmente un pensamiento seguido de una accion de teclado y raton cada 200 ms. La salida se estructura mediante cinco tokens especiales anadidos al vocabulario de Qwen3.5: `<|thought_start|>` y `<|thought_end|>` para delimitar el razonamiento, `<|action_start|>` y `<|action_end|>` para la accion, y `<|action_sep|>` para separar el campo de raton de los seis bloques de teclas. El primer token de cada paso determina el modo: si es `<|thought_start|>` el modelo razona antes de actuar; si es `<|action_start|>` actua directamente.

El entrenamiento se realizo sobre el dataset LumineResearch/Lumine2-data, con la misma receta que Lumine2 pero con mayor proporcion de datos en ingles. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la memoria a dos escalas temporales: mantiene los ultimos 24 segundos de fotogramas junto con hasta 15 episodios de razonamiento previos que abarcan minutos, gestionados por inferencia SASH, lo que permite sesiones de decenas de horas. En modo Adaptive Thinking, si el modelo no ha razonado en 119 pasos consecutivos (unos 24 segundos), el servidor de inferencia le fuerza a generar un pensamiento.

## Capacidades

- Generacion de acciones de teclado y raton en tiempo real (30 Hz de pulsaciones, 5 Hz de observacion de pantalla) a partir de capturas de pantalla.
- Razonamiento adaptativo: decide cuando pensar antes de actuar (modo Adaptive Thinking) o actuar directamente (modo Instant).
- Memoria a largo plazo mediante episodios de razonamiento almacenados, que le permiten recordar decisiones tomadas minutos antes.
- Comprension multimodal de imagenes (capturas de pantalla de juegos) combinada con texto (system prompt e instrucciones).
- Generalizacion a juegos no vistos durante el entrenamiento.
- Capacidades multilingues limitadas a ingles y chino, con cambio de idioma de razonamiento segun el idioma del system prompt y del HUD del juego.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de audio ni de vision mas alla de capturas de pantalla.

## Casos de uso

- Automatizacion de pruebas de videojuegos: el modelo puede jugar de forma autonoma durante horas y generar trazas de acciones, lo que permite a los estudios detectar bloqueos, bugs de progresion o problemas de dificultad en la linea argumental principal sin intervencion humana.
- Investigacion en agentes generalistas: sirve como banco de pruebas para estudiar razonamiento de largo horizonte, memoria episodica y toma de decisiones en entornos visuales complejos, gracias a su arquitectura de dos escalas temporales y a sus modos de pensamiento adaptativo.
- Desarrollo de asistentes de juego: puede integrarse como copiloto que observa la pantalla y sugiere o ejecuta acciones, aprovechando su capacidad de razonar en ingles cuando la interfaz esta en ingles.
- Evaluacion comparativa de modelos: al ser un agente que completa juegos AAA medibles en horas de progreso, permite comparar capacidades de planificacion y generalizacion entre modelos de forma objetiva.
- Generacion de datos de interaccion: las sesiones de juego del modelo producen trazas de acciones, pensamientos y fotogramas que pueden reutilizarse para entrenar o evaluar otros agentes.
- Demostraciones en vivo: su ejecucion en tiempo real en una unica RTX 5090 compartiendo GPU con el juego lo hace adecuado para demostraciones en ferias, conferencias o entornos de investigacion con hardware de consumo.
- Prototipado de agentes de control de interfaz: aunque esta especializado en videojuegos, su formato de salida de teclado y raton puede adaptarse a otros entornos de escritorio que requieran control visual.

## Benchmarks y rendimiento

La model card indica que todos los resultados publicados se midieron con Lumine2, no con Lumine2-EN, y que esta version no ha pasado la evaluacion completa del informe tecnico. Los datos disponibles son los siguientes:

| Metrica | Resultado (Lumine2) |
|---|---|
| Cyberpunk 2077 (historia principal completa) | 23,7 h, mas rapido que el jugador humano medio |
| Marvel's Spider-Man 2 (historia principal completa) | ~23 h |
| Genshin Impact (arco de Mondstadt, cuenta nueva) | 14,3 h |
| World of Warcraft (personaje nuevo a nivel 31) | 21 h |
| Generalizacion a juegos no vistos | Progreso de horas en 35 juegos evaluados, 14 de ellos no vistos |
| Cyberpunk 2077: Phantom Liberty (expansion no entrenada) | Completada sin entrenamiento especifico |
| Frecuencia de observacion | 5 Hz |
| Frecuencia de pulsaciones | 30 Hz |
| Latencia media por paso | 136 ms |
| VRAM maxima | 14,1 GB (compartiendo RTX 5090 D v2 con Genshin Impact) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,1 GB en el pico, segun la model card, ejecutandose junto al juego en una RTX 5090 D v2. El repositorio ocupa 19,3 GB en safetensors.
- GPU recomendadas: RTX 5090 (validada por el autor). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, al menos en RTX 5090, compartiendo memoria con el juego. No se confirma su funcionamiento en GPU de gama inferior.
- Opciones de despliegue: la model card menciona un servidor de inferencia propio para gestionar los modos Adaptive Thinking e Instant y la memoria SASH, pero no detalla frameworks como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 136 ms de media por paso, con observacion a 5 Hz y pulsaciones a 30 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-EN | 9.653.104.368 | 128K tokens | Agente de videojuegos multimodal (Qwen3.5-9B) | apache-2.0 | Hugging Face |
| Lumine2 | no disponible | 128K tokens | Agente de videojuegos multimodal, razona en chino | apache-2.0 | Hugging Face |
| Qwen3.5-9B | no disponible | no disponible | Modelo base multimodal texto-imagen | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros agentes de videojuegos en la informacion proporcionada.

## Limitaciones y advertencias

- Lumine2-EN no ha pasado la evaluacion completa del informe tecnico; todas las cifras de rendimiento corresponden a Lumine2 y pueden no ser representativas de esta variante.
- El razonamiento en ingles depende de que el system prompt y el HUD del juego esten en ingles; con interfaz en chino el modelo piensa en chino.
- Solo soporta ingles y chino; no hay soporte documentado para otros idiomas.
- Es un modelo especializado en videojuegos; su utilidad fuera de entornos de control visual de juegos no esta validada.
- Riesgo de alucinacion en el razonamiento sobre el estado del juego no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene verificar.
- El rendimiento en tiempo real esta validado en una RTX 5090; en hardware inferior la latencia de 136 ms por paso podria no mantenerse.
- No se detallan tecnicas de cuantizacion ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con menos VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LumineResearch/Lumine2-EN
- Version en chino del README: https://huggingface.co/LumineResearch/Lumine2-EN/blob/main/README_zh.md
- Modelo Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Pagina del proyecto: https://www.lumine2-ai.org/
- Repositorio GitHub: https://github.com/LumineResearch/Lumine2
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.02332
- Paper adicional (arXiv): https://arxiv.org/abs/2511.08892
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
