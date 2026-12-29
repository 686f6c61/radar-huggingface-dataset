# amorarc/LFM3-1.7B-games-grpo-lora

## Resumen

`amorarc/LFM3-1.7B-games-grpo-lora` es un adaptador LoRA entrenado con aprendizaje por refuerzo (GRPO, vía TRL) sobre el modelo base LiquidAI/LFM3-1.7B de 1.700 millones de parámetros. Su propósito es investigar si la habilidad adquirida jugando a diez juegos cortos mediante una llamada a herramienta (`make_move(move)`) se transfiere a juegos de cartas nunca vistos durante el entrenamiento. Es, por tanto, un artefacto de investigación y no un modelo de propósito general.

El adaptador se entrenó y evaluó únicamente en un formato concreto: un system prompt, las reglas completas del juego y el estado actual en el mensaje de usuario, más una única herramienta de movimiento. Los resultados publicados muestran una mejora moderada en los juegos entrenados (tasa de victoria media del 32,5 % al 36,2 %) y ninguna transferencia significativa a los cinco juegos de cartas nuevos (29,9 % a 27,5 %, dentro del ruido estadístico). Además, el adaptador reduce de forma consistente la longitud de las respuestas (un 40 % menos de tokens en los juegos entrenados y un 31 % menos en los nuevos).

Su relevancia es metodológica: documenta con intervalos de confianza bootstrap un caso negativo de generalización en RL con tool calling y ofrece una receta reproducible de despliegue con vLLM y PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer LFM3 (capas de atención completa y atención deslizante con RoPE) |
| Parametros totales | No disponible para el adaptador; el modelo base LFM3-1.7B tiene 1,7 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de despliegue con vLLM (`--max-model-len 65536`); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `lfm1.0` (etiquetada como `other` en Hugging Face), heredada del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; rango máximo declarado de 32 en vLLM) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B, un transformer con dos tipos de capas de atención: `full_attention`, con RoPE proporcional (`rope_theta` 1.000.000 y `partial_rotary_factor` 0,5), y `sliding_attention`, con RoPE por defecto (`rope_theta` 10.000). El autor advierte de que la clase LFM3 de Transformers 5.25.1 ignoraba la configuración de posiciones rotatorias parciales en las capas de atención completa, por lo que el adaptador se entrenó y debe inferirse con esa corrección aplicada (véase el PR transformers#50853).

El entrenamiento emplea GRPO (Group Relative Policy Optimization) mediante TRL, con recompensa basada en el resultado de partidas simuladas de diez juegos cortos (Goofspiel, crazy eights, Pig, Leduc poker, blackjack, Nim, liar's dice, connect four, mancala y hearts). La evaluación cubre 1.520 partidas de los juegos entrenados y 800 de cinco juegos de cartas nuevos (gin rummy, cribbage, spades, limit Texas hold'em y go fish), comparando base y adaptador sobre los mismos repartos y con los mismos ajustes de muestreo (temperatura 1,0, top_p 0,95, top_k 20, hasta 16.384 tokens nuevos). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto en inglés con soporte de plantilla de chat y definición de herramientas.
- Tool calling restringido a una función, `make_move(move)`, en el formato exacto usado durante el entrenamiento.
- Razonamiento multi-paso acotado: el modelo recibe reglas y estado completo y emite una jugada por turno.
- Mejora medida en Goofspiel (+15,0 puntos), crazy eights (+12,5) y Pig (+11,9) frente al base.
- Reducción de verbosidad: 40 % menos de tokens por respuesta en juegos entrenados y 31 % en juegos nuevos.
- Capacidad de jugar juegos de información imperfecta y de azar (Leduc poker, liar's dice, blackjack).
- Sin capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en generalización de RL: comparar la transferencia de habilidad entre juegos entrenados y no vistos usando los mismos repartos y ajustes de muestreo publicados.
- Evaluación de agentes con tool calling: servir el adaptador junto al base en vLLM (`--enable-lora --max-lora-rank 32`) para medir tasa de éxito y longitud de respuesta en entornos de juego controlados.
- Referencia para entrenamiento con GRPO en TRL: el adaptador sirve como punto de partida reproducible para experimentos de RL con recompensa basada en simulación.
- Análisis de verbosidad tras RL: cuantificar el efecto de GRPO sobre la longitud de las respuestas en tareas de decisión secuencial.
- Benchmark de motores de inferencia: sirve para validar el soporte de LoRA en vLLM 0.35.0 y la corrección de RoPE parcial en Transformers sobre arquitecturas LFM3.
- Estudio de formatos de prompt con herramientas: usar `example_prompt.json` como plantilla canónica para probar robustez del modelo ante variaciones en las reglas y el estado del juego.
- Docencia y demostraciones: ilustrar en un entorno pequeño (1,7 B) cómo el RL mejora tareas concretas sin generalizar a tareas relacionadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el mismo conjunto de repartos para el base y el adaptador.

Juegos entrenados:

| Juego | Base | Adaptador | Cambio (IC 95 %) | Bot fuerte | Tokens por respuesta |
|---|---|---|---|---|---|
| Goofspiel | 18,3 % | 33,3 % | +15,0 (+5,0 a +25,8) | 58 % | 1.340 → 728 |
| Crazy eights | 44,4 % | 56,9 % | +12,5 (+6,2 a +18,8) | 66 % | 1.335 → 1.050 |
| Pig | 43,8 % | 55,6 % | +11,9 (+4,4 a +19,4) | 60 % | 696 → 341 |
| Leduc poker | 40,8 % | 47,5 % | +6,7 (+2,5 a +10,8) | 37 % | 4.838 → 3.008 |
| Blackjack | 27,5 % | 27,5 % | 0,0 (−7,5 a +7,5) | 30 % | 2.209 → 1.334 |
| Nim | 70,6 % | 70,0 % | −0,6 (−3,8 a +2,5) | 73 % | 1.995 → 1.210 |
| Liar's dice | 28,7 % | 28,1 % | −0,6 (−6,2 a +5,6) | 73 % | 4.914 → 3.464 |
| Connect four | 1,9 % | 1,2 % | −0,6 (−3,1 a +1,2) | 71 % | 4.826 → 3.355 |
| Mancala | 1,9 % | 1,2 % | −0,6 (−3,1 a +1,9) | 71 % | 2.401 → 785 |
| Hearts | 46,9 % | 40,6 % | −6,2 (−15,0 a +2,5) | 78 % | 1.866 → 1.514 |
| Media | 32,5 % | 36,2 % | +3,7 (+1,8 a +5,8) | 61,6 % | 1.943 → 1.172 |

Juegos de cartas nuevos (no usados en entrenamiento):

| Juego | Base | Adaptador | Cambio (IC 95 %) | Bot fuerte | Tokens por respuesta |
|---|---|---|---|---|---|
| Gin rummy | 1,2 % | 1,9 % | +0,6 (−1,9 a +3,1) | 64 % | 1.482 → 1.255 |
| Cribbage | 41,9 % | 42,5 % | +0,6 (−5,0 a +6,9) | 59 % | 2.744 → 1.727 |
| Spades | 44,4 % | 42,5 % | −1,9 (−8,8 a +4,4) | 52 % | 1.988 → 1.504 |
| Limit Texas hold'em | 30,0 % | 25,0 % | −5,0 (−11,9 a +1,2) | 49 % | 4.785 → 3.171 |
| Go fish | 31,9 % | 25,6 % | −6,2 (−16,2 a +4,4) | 60 % | 1.162 → 675 |
| Media | 29,9 % | 27,5 % | −2,4 (−5,4 a +0,5) | 57,0 % | 1.749 → 1.212 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptador LoRA: el repositorio ocupa 0,1 GB en safetensors; debe cargarse sobre el modelo base LFM3-1.7B de 1,7 B de parámetros.
- VRAM estimada: no disponible de forma explícita en la información proporcionada. Carga en `bfloat16` del base por encima de 4 GB de pesos, más el pico de caché KV para contextos de hasta 65.536 tokens (el texto de ejemplo usa hasta 16.384 tokens nuevos por respuesta).
- El despliegue de referencia se midió con vLLM 0.35.0 y `--enable-lora --max-lora-rank 32 --max-model-len 65536`; no se detalla el tipo de GPU exacta usada en las pruebas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, un base de 1,7 B en bf16 cabe en GPUs consumer de 8-12 GB para contextos cortos, aunque no hay confirmación publicada.
- Opciones de despliegue: vLLM con módulos LoRA (configuración exacta documentada) y Transformers 5.25.1 + PEFT con `rope_parameters` personalizados. No se documentan GGUF ni Ollama.
- Latencia y throughput: no disponible. Únicamente hay cifras de longitud media de respuesta (1.943 → 1.172 tokens por respuesta en juegos entrenados).

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría ni datos de evaluación frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amorarc/LFM3-1.7B-games-grpo-lora (adaptador sobre LFM3-1.7B) | Base 1,7 B + LoRA | 65.536 en despliegue vLLM | Win rate medio 36,2 % en juegos entrenados y 27,5 % en nuevos; sin datos MMLU/HumanEval | lfm1.0 | Hugging Face, PEFT + vLLM |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No generaliza: la tasa de victoria en los cinco juegos de cartas nuevos empeora ligeramente (−2,4 puntos, IC 95 % de −5,4 a +0,5), es decir, sin transferencia demostrable.
- Depende estrictamente del formato: solo se entrenó y evaluó con un system prompt, las reglas completas y el estado en el mensaje de usuario, más la herramienta `make_move(move)`. Fuera de ese formato el comportamiento no está validado.
- El adaptador no se puede usar solo: requiere el modelo base LiquidAI/LFM3-1.7B y, si se usa Transformers, aplicar manualmente `rope_parameters` para las capas de atención completa.
- En Leduc poker aumentó la tasa de manos ganadas pero no los fichas ganadas; la métrica no equivale a rendimiento económico.
- Riesgo de alucinación en la selección de jugadas no cuantificado; los intervalos bootstrap no están corregidos por comparaciones múltiples entre juegos.
- Idioma limitado al inglés (`en`).
- Licencia `lfm1.0` (marcada como `other`): es necesario revisar las condiciones de uso comercial antes de un despliegue en producción.
- Es un artefacto de investigación sin descargas ni likes registrados en la fecha de consulta; no hay garantías de mantenimiento ni soporte.
- Los ajustes de muestreo usados (temperatura 1,0, top_p 0,95, top_k 20) forman parte del protocolo de evaluación; desviarse de ellos invalida la comparación con las cifras publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/amorarc/LFM3-1.7B-games-grpo-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Prompt de ejemplo: https://huggingface.co/amorarc/LFM3-1.7B-games-grpo-lora/blob/main/example_prompt.json
- Licencia: https://huggingface.co/amorarc/LFM3-1.7B-games-grpo-lora/blob/main/LICENSE
- Corrección de RoPE en Transformers: https://github.com/huggingface/transformers/pull/50853
- Repositorio de imágenes de resultados (tasas de victoria y longitud): https://huggingface.co/amorarc/LFM3-1.7B-games-grpo-lora/tree/main/images
