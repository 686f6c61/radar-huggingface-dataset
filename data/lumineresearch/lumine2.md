# LumineResearch/Lumine2

## Resumen

Lumine 2 es un agente generalista de videojuegos desarrollado por LumineResearch, construido a partir de un ajuste fino de Qwen3.5-9B. El modelo observa la pantalla, emite acciones de teclado y ratón y razona cuando lo necesita, imitando el comportamiento de un jugador humano. Es el primer agente abierto que completa las tramas principales completas de juegos AAA modernos, incluidos títulos que no vio durante el entrenamiento.

Con 9.653 millones de parámetros y una ventana de contexto de 128K tokens, Lumine 2 procesa capturas de pantalla a 720p a 5 Hz y produce una acción cada 200 ms, con una latencia media de 136 ms por paso. Su innovación principal es una memoria a dos escalas temporales que combina los últimos 24 segundos de fotogramas con hasta 15 episodios de razonamiento previos, gestionados mediante inferencia SASH, lo que le permite jugar durante decenas de horas sin perder el hilo.

El modelo es relevante porque demuestra que un agente multimodal de tamaño medio puede ejecutar tareas de largo horizonte en entornos visuales complejos y en tiempo real sobre una única GPU de consumo (RTX 5090), compartiendo recursos con el propio juego. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y soporte para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5-9B (Gated DeltaNet + atención completa) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (hasta 120 fotogramas recientes, 24 s, + 15 episodios de razonamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entrada | capturas 720p a 5 Hz + system prompt del juego + instrucción de tarea |
| Salida | pensamiento opcional + una acción de teclado/ratón cada 200 ms |
| Modos de inferencia | Adaptive Thinking (razona cuando hace falta) e Instant (solo acciones) |
| Tokens especiales añadidos | 5 (`<\|thought_start\|>`, `<\|thought_end\|>`, `<\|action_start\|>`, `<\|action_end\|>`, `<\|action_sep\|>`) |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset | LumineResearch/Lumine2-data |
| Tamano del repo | 19.3 GB |

## Arquitectura y entrenamiento

Lumine 2 parte de Qwen3.5-9B, un transformer multimodal que combina capas Gated DeltaNet con atención completa. Sobre esa base, el ajuste fino introduce cinco tokens especiales que estructuran la salida en bloques de pensamiento y de acción, con un separador entre el campo de ratón y los seis fragmentos de teclas. Cada paso cubre 200 ms de juego y el primer token generado determina el modo: `<|thought_start|>` activa el razonamiento previo a la acción e `<|action_start|>` ejecuta directamente.

El entrenamiento se realizó sobre el dataset LumineResearch/Lumine2-data, cuya composición detallada (número de tokens, proporción de RLHF/DPO, mezcla de juegos) no está disponible en la información proporcionada. La memoria a dos escalas temporales se gestiona en inferencia mediante SASH: los fotogramas recientes cubren 24 segundos y los episodios de razonamiento se conservan hasta 15, abarcando minutos de partida. En modo Adaptive Thinking, si el modelo no ha razonado durante 119 pasos consecutivos (unos 24 s), el servidor de inferencia fuerza un pensamiento. Existe una variante Lumine2-EN con mayor proporción de inglés en los datos, pensada para usuarios angloparlantes y no evaluada con la misma profundidad.

## Capacidades

- Percepción visual en tiempo real: procesa capturas de pantalla a 720p y 5 Hz para interpretar HUD, diálogos, mapas y elementos del entorno.
- Control de teclado y ratón: emite acciones compuestas (movimiento de ratón con `dx dy` y rueda, más seis fragmentos de teclas) a 30 Hz.
- Razonamiento adaptativo: decide cuándo pensar antes de actuar y conserva esos pensamientos como episodios en memoria de largo plazo.
- Memoria a dos escalas: mantiene 24 s de fotogramas recientes y hasta 15 episodios de razonamiento de minutos anteriores.
- Generalización a juegos no vistos: completa contenido sin entrenamiento específico, como la expansión Phantom Liberty de Cyberpunk 2077.
- Ejecución de tareas de largo horizonte: completa tramas principales de juegos AAA durante decenas de horas.
- Soporte multilingüe limitado a inglés y chino; el modelo principal tiende a razonar en chino aunque la interfaz del juego esté en inglés.
- Modo Instant para inferencia de baja latencia sin razonamiento intermedio.
- No se documenta soporte de tool calling, function calling ni API de agentes externos en la información disponible.

## Casos de uso

- Automatización de pruebas de videojuegos: el agente puede jugar tramas completas de forma autónoma para detectar bloqueos, bugs de progresión o problemas de equilibrio, aprovechando su capacidad de mantener partidas de más de 20 horas sin supervisión.
- Investigación en agentes visuales de largo horizonte: sirve como banco de pruebas reproducible para estudiar memoria, planificación y razonamiento en entornos dinámicos, con pesos abiertos y dataset publicado.
- Generación de datos de interacción juego-acción: al ejecutar partidas reales, produce trazas de fotogramas y acciones útiles para entrenar o evaluar otros agentes, dado que el dataset asociado es público.
- Demostraciones de generalización zero-shot: permite evaluar cómo se comporta un agente entrenado en unos títulos al enfrentarse a juegos no vistos, como Phantom Liberty, sin ajuste adicional.
- Asistencia a jugadores en tareas repetitivas: con el modo Instant y baja latencia (136 ms por paso), puede automatizar farmeo, desplazamientos o gestión de inventario en sesiones largas.
- Investigación en eficiencia de despliegue: su ejecución en una sola RTX 5090 con un pico de 14,1 GB de VRAM lo convierte en referencia para estudiar inferencia multimodal en tiempo real en hardware de consumo.
- Estudio de razonamiento bilingüe: la comparación entre Lumine2 y Lumine2-EN permite analizar cómo la composición del dataset afecta al idioma de los pensamientos internos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Cyberpunk 2077 (trama principal completa) | 23,7 h autónomas, más rápido que la media humana |
| Marvel's Spider-Man 2 (trama principal) | ~23 h autónomas |
| Genshin Impact (trama de Mondstadt, cuenta nueva) | 14,3 h |
| World of Warcraft (personaje nuevo a nivel 31) | 21 h |
| Cyberpunk 2077: Phantom Liberty (sin entrenamiento) | completado |
| Juegos evaluados | 35, de los cuales 14 no vistos en entrenamiento |
| Latencia media por paso | 136 ms |
| VRAM pico | 14,1 GB (compartiendo RTX 5090 D v2 con Genshin Impact) |
| Frecuencia de percepción / acción | 5 Hz / 30 Hz |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,1 GB en pico según el informe técnico, con pesos en el formato distribuido (repo de 19,3 GB en safetensors).
- GPU recomendada: una única RTX 5090 (probado con RTX 5090 D v2) ejecutando el juego y el agente de forma simultánea.
- Cabe en GPU de consumo: sí, al menos en RTX 5090; no se documenta su comportamiento en GPUs con menos VRAM.
- Opciones de despliegue: no se especifican frameworks de serving (vLLM, llama.cpp, Ollama, TGI) en la información disponible; el modelo card menciona un servidor de inferencia propio que fuerza pensamientos tras 119 pasos sin razonar.
- Latencia: 136 ms de media por paso, con acciones emitidas cada 200 ms y percepción a 5 Hz.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 | 9,65B | 128K | Agente de juego multimodal en tiempo real | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | LLM multimodal generalista | no disponible | Hugging Face |
| Lumine2-EN | 9,65B | 128K | Variante con más inglés en el razonamiento | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros agentes de juego abiertos en la información proporcionada.

## Limitaciones y advertencias

- El modelo principal (Lumine2) tiende a razonar en chino incluso con interfaces de juego en inglés; para pensamientos en inglés debe usarse Lumine2-EN, que no ha sido evaluado con la misma profundidad.
- Solo soporta inglés y chino; no hay evidencia de comportamiento en otros idiomas.
- La evaluación se centra en un conjunto de 35 juegos; el rendimiento en géneros o títulos fuera de esa distribución es incierto.
- Riesgo de alucinación en la interpretación de la pantalla: el agente puede malinterpretar HUD, diálogos u objetivos y ejecutar acciones incorrectas durante periodos prolongados.
- El modo Adaptive Thinking impone un pensamiento forzado tras 119 pasos sin razonar, lo que puede introducir latencia adicional en momentos críticos.
- Los requisitos de hardware documentados asumen una RTX 5090; no se garantiza el rendimiento en tiempo real con GPUs inferiores.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-9B puede tener condiciones propias que conviene verificar antes de desplegar en producción.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LumineResearch/Lumine2
- Variante en inglés: https://huggingface.co/LumineResearch/Lumine2-EN
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Página del proyecto: https://www.lumine2-ai.org/
- Repositorio GitHub: https://github.com/LumineResearch/Lumine2
- Informe técnico: https://arxiv.org/abs/2612.02332
- Paper adicional referenciado: https://arxiv.org/abs/2511.08892
