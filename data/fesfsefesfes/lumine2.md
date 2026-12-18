# fesfsefesfes/Lumine2

## Resumen

Lumine 2 es un agente generalista multimodal para videojuegos desarrollado por LumineResearch (repositorio publicado por el usuario `fesfsefesfes`), construido mediante ajuste fino de Qwen/Qwen3.5-9B. El modelo observa la pantalla del juego, emite acciones de teclado y ratón y razona cuando es necesario, imitando el comportamiento de un jugador humano. Su relevancia radica en que, segun la model card, es el primer agente abierto que completa las tramas principales de juegos AAA modernos de principio a fin, como Cyberpunk 2077 (23,7 h) o Marvel's Spider-Man 2 (~23 h), y generaliza a juegos no vistos durante el entrenamiento.

El modelo tiene 9.653.104.368 parametros y una ventana de contexto de 128K tokens, que emplea para mantener hasta 120 fotogramas recientes (24 s de memoria a corto plazo) y hasta 15 episodios de razonamiento previos (memoria a largo plazo gestionada mediante inferencia SASH). Funciona en tiempo real sobre una unica GPU de consumo RTX 5090, con un consumo maximo de 14,1 GB de VRAM, lo que lo hace desplegable en un entorno domestico junto al propio juego.

La arquitectura subyacente es Qwen3.5-9B (Gated DeltaNet combinado con atencion completa), y el modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen3.5-9B (Gated DeltaNet + atencion completa) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (hasta 120 fotogramas recientes + 15 episodios de razonamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Entrada | capturas 720p a 5 Hz + prompt de sistema del juego + instruccion de tarea |
| Salida | pensamiento opcional + una accion de teclado/raton cada 200 ms |
| Modos de inferencia | Adaptive Thinking (recomendado) e Instant |
| Tamano del repo | 19,3 GB |

## Arquitectura y entrenamiento

Lumine 2 parte de Qwen3.5-9B, un transformer hibrido que combina capas Gated DeltaNet con capas de atencion completa. Sobre esa base se anaden cinco tokens especiales al vocabulario: `thought_start`/`thought_end` para envolver el razonamiento, `action_start`/`action_end` para envolver la accion y `action_sep` para separar los campos de raton y los seis bloques de teclas. El primer token de cada paso determina el modo: si es `thought_start`, el modelo razona antes de actuar; si es `action_start`, actua directamente. En modo Adaptive Thinking el propio modelo decide, y el servidor de inferencia fuerza un pensamiento si han pasado 119 pasos consecutivos (~24 s) sin razonar.

El entrenamiento se realizo sobre el dataset LumineResearch/Lumine2-data, cuyos detalles de composicion y numero de tokens no estan disponibles en la informacion proporcionada. La model card no especifica si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la memoria a dos escalas temporales: los ultimos 24 s de fotogramas mas hasta 15 episodios de razonamiento anteriores que abarcan varios minutos, gestionados mediante inferencia SASH, lo que permite sesiones de decenas de horas sin perder el hilo de la partida. Cada accion cubre una ventana de 200 ms con desplazamiento de raton (`dx dy`) y seis bloques de teclas.

## Capacidades

- Control de videojuegos en tiempo real mediante teclado y raton, con captura de pantalla a 5 Hz y emision de acciones a 30 Hz.
- Razonamiento adaptativo: decide cuando pensar y cuando actuar directamente, con modo Instant para acciones sin deliberacion.
- Memoria a dos escalas (24 s de fotogramas y hasta 15 episodios de razonamiento de varios minutos).
- Generalizacion a juegos no vistos durante el entrenamiento (14 de los 35 juegos evaluados segun la model card).
- Comprension multimodal de imagen y texto (pipeline image-text-to-text).
- Capacidad de completar tramas principales completas de juegos AAA de forma autonoma.
- Soporte multilingue limitado a ingles y chino; el modelo tiende a razonar en chino aunque la interfaz del juego este en ingles.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de videojuegos: el modelo puede jugar partidas completas de forma autonoma y registrar decisiones, util para QA de tramas principales y deteccion de bloqueos sin intervencion humana.
- Agentes de juego en tiempo real para investigacion: sirve como referencia abierta para estudiar planificacion a largo plazo y memoria episodica en entornos visuales dinamicos.
- Generacion de datos de entrenamiento para agentes: las trayectorias de juego y los episodios de razonamiento pueden exportarse como dataset para entrenar o evaluar otros agentes.
- Asistencia a jugadores: con el modo Adaptive Thinking puede generar explicaciones de decisiones y guias de progresion basadas en el estado actual de la pantalla.
- Investigacion en generalizacion multimodal: permite evaluar transferencia a juegos no vistos, con 35 juegos evaluados y 14 fuera del conjunto de entrenamiento.
- Despliegue local en estaciones de trabajo: al caber en una RTX 5090 con 14,1 GB de VRAM pico, es viable ejecutarlo junto al juego en un PC de consumo.
- Benchmarking de agentes generalistas: sus resultados en juegos AAA (Cyberpunk 2077, Spider-Man 2, Genshin Impact, World of Warcraft) sirven como punto de comparacion para nuevos modelos.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos de rendimiento disponibles son de tareas de juego:

| Tarea | Resultado |
|---|---|
| Cyberpunk 2077 (trama principal completa) | 23,7 h, mas rapido que el jugador humano medio |
| Marvel's Spider-Man 2 (trama principal) | ~23 h |
| Genshin Impact (trama de Mondstadt, cuenta nueva) | 14,3 h |
| World of Warcraft (personaje nuevo) | nivel 31 en 21 h |
| Cyberpunk 2077: Phantom Liberty (sin entrenamiento) | completado |
| Juegos evaluados | 35 (14 no vistos) |
| Latencia media por paso | 136 ms |
| VRAM pico | 14,1 GB en RTX 5090 D v2 compartida con el juego |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,1 GB pico segun la model card, con el juego ejecutandose en la misma GPU.
- GPU recomendada: NVIDIA RTX 5090 (o RTX 5090 D v2), unica GPU de consumo validada en la documentacion.
- Cabe en GPU de consumo: si, en RTX 5090; no hay datos para GPUs de gama inferior.
- Opciones de despliegue: la model card menciona un servidor de inferencia propio con inferencia SASH, sin detallar si es compatible con vLLM, llama.cpp, Ollama o TGI. No disponible.
- Latencia y throughput: 136 ms de media por paso, captura de pantalla a 5 Hz y acciones a 30 Hz.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo referencia Qwen/Qwen3.5-9B como modelo base y Lumine2-EN como variante con mayor proporcion de ingles, pero no incluye comparativas con otros agentes de juego.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lumine2 | 9,65B | 128K | Apache 2.0 | Modelo del informe tecnico; razona normalmente en chino |
| Lumine2-EN | no disponible | 128K (segun receta compartida) | Apache 2.0 | Misma receta con mas ingles; evaluacion menos exhaustiva |

## Limitaciones y advertencias

- El modelo Lumine2 tiende a razonar en chino aunque la interfaz del juego este en ingles; para juegos con UI en ingles se recomienda Lumine2-EN.
- Solo soporta ingles y chino; no hay soporte documentado de otros idiomas.
- Lumine2-EN no ha sido evaluado tan exhaustivamente como Lumine2.
- Los detalles de cuantizacion no estan disponibles, lo que limita el despliegue en GPUs con menos VRAM que la RTX 5090.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente sin validacion comunitaria.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El despliegue en produccion requiere un servidor de inferencia compatible con el formato de tokens especiales y la gestion de memoria SASH; no se especifica compatibilidad con frameworks estandar.
- La evaluacion se centra en videojuegos; no hay datos sobre rendimiento en tareas generales de texto o vision fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/fesfsefesfes/Lumine2
- Pagina del proyecto: https://www.lumine2-ai.org/
- Repositorio GitHub: https://github.com/LumineResearch/Lumine2
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.02332
- Referencia arXiv adicional (tag): arxiv:2511.08892
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante en ingles: https://huggingface.co/LumineResearch/Lumine2-EN
