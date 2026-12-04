# j4n4/Styx-12B-CyberAgent-MLX-bf16

## Resumen

Styx-12B-CyberAgent-MLX-bf16 es una conversión íntegra a BF16, sin cuantización, del modelo j4n4/Styx-12B-CyberAgent, un modelo denso de 12B parámetros especializado en ciberseguridad y orientado a flujos agénticos. Lo publica el usuario j4n4 en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante la librería MLX. El objetivo declarado es ofrecer una referencia "lossless" (sin pérdida de precisión) para Macs con 32-64 GB o más de memoria unificada, útil para evaluaciones rigurosas y para generar cuantizaciones personalizadas a partir de los pesos originales.

El modelo base emplea una arquitectura `gemma4_unified` con 12B parámetros densos y una ventana de contexto de 262K tokens, según la model card. Se ha afinado sobre datasets de ciberseguridad (Vyber07/cyber-security), trayectorias agénticas (cx-cmu/agent_trajectories) y function calling (NousResearch/hermes-function-calling-v1), lo que lo orienta a tareas de red-team, blue-team, pentesting, auditoría de seguridad y uso de herramientas.

La relevancia de esta variante concreta reside en que es una conversión completa a bf16 que conserva toda la precisión de los pesos originales, con 22,21 GiB en disco repartidos en cinco shards safetensors, y es compatible con `mlx-lm >= 0.32.2`. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso, familia `gemma4_unified` |
| Parametros totales | 12B (según nombre del modelo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262K tokens (según model card) |
| Tipos de cuantizacion | esta variante es BF16 sin cuantizar; el autor publica también variantes OptiQ 8-bit y 6-bit del mismo modelo base |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, 22,21 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12B parámetros de la familia `gemma4_unified`, con una ventana de contexto de 262K tokens. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los tres conjuntos citados: Vyber07/cyber-security (contenido de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (function calling). No se especifica si hubo RLHF, DPO u otras etapas de alineamiento, ni innovaciones técnicas concretas más allá de la propia arquitectura y del modo "thinking" que se puede activar o desactivar en la plantilla de chat.

Esta variante concreta no introduce cambios arquitectónicos: es una conversión realizada con `mlx_lm.convert --dtype bfloat16`, que traduce los pesos originales a bf16 y al formato MLX sin cuantización. El resultado es una build de referencia que conserva la precisión completa del modelo base y es compatible con la librería estándar `mlx-lm`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento orientado a tareas de ciberseguridad: auditoría de código, análisis de vulnerabilidades, red-team y blue-team.
- Soporte nativo de tool calling / function calling (la model card reporta 8/8 en precisión de tool calls nativos en sus pruebas locales).
- Comportamiento agéntico y razonamiento multi-paso, derivado del entrenamiento con trayectorias de agentes.
- Modo "thinking" configurable mediante la plantilla de chat (`enable_thinking`), con etiquetas think.
- Modelo "uncensored" según los tags del autor, orientado a auditorías de seguridad sin rechazos.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Auditoría de seguridad de código en producción: el modelo puede analizar rutas y funciones vulnerables (por ejemplo, uso de `subprocess` con `shell=True`) y proponer pruebas de concepto y parches endurecidos, como muestra el ejemplo de la model card.
- Pentesting autorizado: generación de payloads, análisis de superficies de ataque y guionización de pruebas en entornos controlados.
- Respuesta a incidentes: apoyo en la triage de alertas y en la redacción de informes técnicos, aprovechando el contexto largo de 262K tokens para incorporar logs extensos.
- Entrenamiento CTF: resolución guiada de retos y explicación de técnicas, adecuado por su orientación a seguridad y su naturaleza sin censura.
- Agentes locales con tool calling: integración en pipelines agénticos que invocan herramientas (escaneos, consultas a APIs, ejecución de comandos) gracias a su soporte nativo de function calling.
- Evaluación y referencia en Apple Silicon: al ser una build BF16 sin pérdida, sirve como patrón de comparación para medir el impacto de cuantizaciones OptiQ 8-bit y 6-bit del mismo modelo.
- Generación de cuantizaciones personalizadas: los pesos bf16 completos permiten al usuario producir sus propias versiones cuantizadas con la precisión que necesite.

## Benchmarks y rendimiento

La model card incluye mediciones locales en un Apple M1 Max de 64 GB con `mlx-lm 0.32.2`, `enable_thinking=False` y `temp=0.0`, comparando esta build con las variantes OptiQ del mismo modelo:

| Metrica | Styx-12B-MLX-bf16 (esta repo) | OptiQ-8bit | OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 22,21 GiB | 13,94 GiB | 10,93 GiB |
| Tiempo de carga | 5,19 s | 3,15 s | 3,12 s |
| Velocidad de prefill | 134,42 tok/s | 192,58 tok/s | 190,19 tok/s |
| Velocidad de generación | 12,66 tok/s | 19,76 tok/s | 24,96 tok/s |
| Memoria unificada pico | 24,03 GB | 15,07 GB | 11,86 GB |
| Auditoría de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precisión de tool calls nativos | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: en torno a 24 GB en pico para inferencia en bf16, según la medición del autor en M1 Max de 64 GB.
- Espacio en disco: 22,21 GiB para los pesos en safetensors.
- Hardware objetivo: Apple Silicon con 32-64 GB o más de memoria unificada (M1 Max, M2 Max/Ultra, M3 Max/Ultra, M4 Max y superiores).
- No está pensado para GPUs NVIDIA ni para despliegue con vLLM, TGI o llama.cpp: el formato es MLX y requiere `mlx-lm`.
- Opciones de despliegue: `mlx_lm.generate` para CLI y `mlx_lm.server` para un servidor local compatible con la API de OpenAI.
- Rendimiento medido: 12,66 tok/s de generación y 134,42 tok/s de prefill en M1 Max de 64 GB; las variantes cuantizadas del mismo modelo alcanzan 19,76-24,96 tok/s de generación.
- Para Macs con menos memoria, el autor ofrece variantes OptiQ 8-bit (unos 15 GB en pico) y 6-bit (unos 12 GB en pico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent-MLX-bf16 | 12B denso | 262K | MLX bf16 (Apple Silicon) | Apache-2.0 | Build sin pérdida, orientada a auditoría y evaluación |
| Styx-12B-CyberAgent-MLX-OptiQ-8bit | 12B denso | 262K | MLX 8-bit | Apache-2.0 | Misma calidad reportada en las pruebas del autor, menor huella (13,94 GiB) |
| Styx-12B-CyberAgent-MLX-OptiQ-6bit | 12B denso | 262K | MLX 6-bit | Apache-2.0 | La variante más ligera (10,93 GiB) y rápida en generación (24,96 tok/s) |
| j4n4/Styx-12B-CyberAgent | 12B denso | 262K | pesos originales (no MLX) | Apache-2.0 | Modelo base del que derivan las tres builds MLX |

No se dispone en la información proporcionada de comparaciones con modelos de ciberseguridad de otros autores.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Es un modelo "uncensored": puede generar contenido ofensivo o peligroso si se usa fuera de contextos autorizados. El autor restringe su uso a auditoría, pentesting autorizado, respuesta a incidentes, CTF e investigación.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de payloads o explicaciones técnicas; requiere validación humana.
- El contexto declarado de 262K tokens no está verificado de forma independiente en la información disponible.
- Esta build bf16 exige mucha memoria (unos 24 GB en pico) y es más lenta que las variantes cuantizadas; no es apta para Macs con menos de 32 GB.
- El formato MLX limita su despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales.
- Aunque la licencia es Apache-2.0, el uso malintencionado de las capacidades de seguridad puede contravenir legislación aplicable; el autor no ofrece garantías.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Variante OptiQ 8-bit: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante OptiQ 6-bit: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
