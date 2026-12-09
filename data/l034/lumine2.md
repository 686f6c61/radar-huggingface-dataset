# l034/Lumine2

## Resumen

Lumine 2 es un agente generalista de videojuegos desarrollado por LumineResearch (publicado bajo el identificador `l034` en Hugging Face). Se trata de un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5-9B mediante fine-tuning, cuyo propósito es jugar videojuegos de forma autónoma observando la pantalla y emitiendo acciones de teclado y ratón, imitando el comportamiento de un jugador humano. Es relevante porque, según su model card, es el primer agente abierto que completa las tramas principales completas de juegos AAA modernos, incluidos títulos no vistos durante el entrenamiento.

El modelo combina percepción visual a 5 Hz (capturas a 720p) con emisión de acciones a 30 Hz, con una latencia media de 136 ms por paso y un pico de 14,1 GB de VRAM, lo que le permite ejecutarse en tiempo real en una única GPU de consumo (RTX 5090) compartiendo recursos con el propio juego. Incorpora un mecanismo de memoria a dos escalas temporales: mantiene los últimos 24 segundos de fotogramas más hasta 15 episodios de razonamiento anteriores, gestionados mediante inferencia SASH, lo que posibilita sesiones de decenas de horas.

El modelo tiene 9.653.104.368 parámetros totales (aproximadamente 9,65 mil millones) y un contexto de 128K tokens. Está disponible en dos variantes: Lumine2 (la del informe técnico, que suele razonar en chino) y Lumine2-EN (con mayor proporción de inglés). Se distribuye con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5-9B (Gated DeltaNet + atención completa) |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (hasta 120 fotogramas recientes = 24 s + 15 episodios de razonamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Lumine 2 se construye sobre Qwen3.5-9B, un transformer que combina Gated DeltaNet con atención completa, adaptado mediante fine-tuning para la tarea de agente de videojuegos. La entrada en cada paso consiste en una captura de pantalla a 720p (muestreada a 5 Hz), un system prompt del juego y una instrucción de tarea; la salida es un pensamiento opcional seguido de una única acción de teclado/ratón que cubre los siguientes 200 ms. El modelo añade cinco tokens especiales al vocabulario de Qwen3.5 para delimitar pensamientos (`thought_start`/`thought_end`), acciones (`action_start`/`action_end`) y separar el campo de ratón de los seis fragmentos de teclas (`action_sep`).

El entrenamiento se realizó sobre el dataset `LumineResearch/Lumine2-data`, aunque la información disponible no detalla el número de tokens ni la composición exacta del corpus. El modelo opera en dos modos: Adaptive Thinking (razona cuando lo necesita; recomendado) e Instant (solo acciones). En Adaptive Thinking, el primer token de cada paso decide el modo; si el modelo no ha razonado durante 119 pasos consecutivos (unos 24 s), el servidor de inferencia fuerza un pensamiento. La gestión de memoria a largo plazo se realiza mediante inferencia SASH, que permite retener episodios de razonamiento durante minutos y sostener partidas de decenas de horas.

## Capacidades

- Percepción visual de pantalla en tiempo real: procesa capturas a 720p a 5 Hz.
- Emisión de acciones de teclado y ratón a 30 Hz, con un único paso de 200 ms por acción.
- Razonamiento adaptativo: decide cuándo pensar antes de actuar (modo Adaptive Thinking) o actuar directamente (modo Instant).
- Memoria a dos escalas temporales: últimos 24 s de fotogramas más hasta 15 episodios de razonamiento previos.
- Generalización a juegos no vistos durante el entrenamiento.
- Capacidad de completar tramas principales completas de juegos AAA de forma autónoma.
- Soporte multilingüe limitado a inglés y chino (el razonamiento interno suele producirse en chino en la variante principal).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documentan capacidades de audio ni de visión más allá de la observación de pantalla.

## Casos de uso

- Automatización de partidas completas en juegos AAA: el modelo puede jugar de forma autónoma la trama principal de títulos como *Cyberpunk 2077* (23,7 h) o *Marvel's Spider-Man 2* (~23 h), lo que resulta adecuado para investigación en agentes autónomos y para pruebas de juego automatizadas.
- Evaluación de generalización de agentes: al completar la expansión *Phantom Liberty* sin entrenamiento previo y progresar en 35 juegos evaluados (14 de ellos no vistos), sirve para medir la capacidad de transferencia de agentes generalistas.
- Investigación en memoria a largo plazo: su memoria de dos escalas (24 s de fotogramas + 15 episodios de razonamiento) permite estudiar cómo los agentes mantienen coherencia en sesiones de decenas de horas.
- Pruebas de calidad y QA en desarrollo de videojuegos: el agente puede recorrer flujos de juego reales y detectar bloqueos o comportamientos inesperados en entornos interactivos.
- Benchmarking de agentes multimodal en tiempo real: con 136 ms por paso y 14,1 GB de VRAM, es adecuado como referencia reproducible en una sola GPU de consumo.
- Investigación en razonamiento adaptativo: los modos Adaptive Thinking e Instant permiten comparar estrategias de razonamiento bajo demanda frente a actuación directa en entornos dinámicos.
- Demostraciones de agentes que juegan en hardware de consumo: al ejecutarse junto al juego en una RTX 5090, facilita prototipos y demostraciones sin infraestructura de datacenter.

## Benchmarks y rendimiento

La información disponible no presenta una tabla de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los datos de rendimiento reportados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| *Cyberpunk 2077* (trama principal) | 23,7 h, más rápido que el jugador humano medio |
| *Marvel's Spider-Man 2* (trama principal) | ~23 h |
| *Genshin Impact* (trama de Mondstadt, cuenta nueva) | 14,3 h |
| *World of Warcraft* (personaje nuevo a nivel 31) | 21 h |
| Juegos evaluados con progreso | 35 (14 no vistos en entrenamiento) |
| Latencia media por paso | 136 ms |
| Pico de VRAM | 14,1 GB |
| Frecuencia de percepción | 5 Hz (capturas a 720p) |
| Frecuencia de acciones | 30 Hz |

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 14,1 GB según la model card, ejecutándose junto al juego en una única GPU.
- GPU recomendadas: RTX 5090 (validada en la model card, compartiendo GPU con *Genshin Impact*); no se documentan otras GPU probadas.
- Cabe en GPU de consumo: sí, en una RTX 5090 según los datos reportados; no se confirma para modelos inferiores.
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible; la model card menciona un servidor de inferencia que fuerza pensamientos tras 119 pasos sin razonar.
- Latencia y throughput: 136 ms de media por paso, con percepción a 5 Hz y acciones a 30 Hz.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona la variante Lumine2-EN del mismo proyecto, pero no ofrece comparaciones con otros agentes de videojuegos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumine2 | ~9,65 mil millones | 128K | Apache 2.0 | Hugging Face |
| Lumine2-EN | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- La variante principal (Lumine2) suele razonar en chino incluso con interfaces de juego en inglés, lo que puede dificultar la interpretación de sus pensamientos para usuarios angloparlantes.
- No se han publicado resultados de benchmarks estandarizados, lo que limita la comparación objetiva con otros modelos.
- El rendimiento en juegos se ha validado en un conjunto concreto de títulos; la generalización a otros géneros o juegos no está garantizada.
- Riesgo de alucinación no cuantificado en la información disponible; en entornos de juego, los errores de percepción o razonamiento pueden traducirse en acciones incorrectas.
- Requiere hardware específico (RTX 5090) para ejecución en tiempo real según los datos reportados; no se confirma funcionamiento en GPU de gama inferior.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso comercial de los juegos sobre los que se ejecute el agente, que son independientes de la licencia del modelo.
- No se documentan sesgos conocidos en la información proporcionada.
- El dataset de entrenamiento (`LumineResearch/Lumine2-data`) no detalla composición ni número de tokens, lo que dificulta evaluar posibles sesgos de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l034/Lumine2
- Página del proyecto: https://www.lumine2-ai.org/
- Repositorio GitHub: https://github.com/LumineResearch/Lumine2
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Informe técnico (arXiv): https://arxiv.org/abs/2612.02332
- Referencia adicional (arXiv): https://arxiv.org/abs/2511.08892
- Variante en inglés: https://huggingface.co/LumineResearch/Lumine2-EN
- README en chino: https://huggingface.co/LumineResearch/Lumine2/blob/main/README_zh.md
