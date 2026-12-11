# jptaylor/sigil-4b

## Resumen

SpellSpeak Sigil 4B es un modelo de lenguaje afinado para generar una única línea de diálogo de personaje no jugable (NPC) en videojuegos, manteniéndose dentro del personaje y dentro del mundo ficticio definido por el juego. Lo desarrolla jptaylor bajo el paraguas SpellSpeak y deriva del modelo base google/gemma-4-E4B-it. Su propósito es que un estudio pueda embeberlo en el propio juego y ejecutarlo en la máquina del jugador, de modo que el juego siga decidiendo qué es verdad y el modelo solo proponga la siguiente frase que dice el personaje.

La versión publicada es RC2 (alpha), una revisión que introduce la definición de la voz del personaje mediante palabras clave (por ejemplo, "gruff, dockside, terse, calls people mate"), lo que permite diferenciar el registro de cada NPC y ajustar la longitud de las respuestas. El modelo escribe texto plano listo para síntesis de voz, sin marcado, emotes ni acotaciones, y no dispone de herramientas ni de razonamiento explícito: su función es puramente conversacional y de una sola línea por turno.

La nomenclatura "4B" hace referencia al núcleo de texto del modelo base (unos 4.000 millones de parámetros), mientras que Hugging Face contabiliza 7.941.100.874 parámetros en `model.safetensors` porque incluye las tablas de embeddings de palabras (3,49B) y los módulos de audio y visión (0,48B). Se distribuye con licencia Apache 2.0 y pesos en GGUF y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it (modelo multimodal con núcleo de texto de ~4B y módulos de audio y visión) |
| Parametros totales | 7.941.100.874 en `model.safetensors`; ~4,0B en el núcleo de texto |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en la configuración de servicio de referencia (`-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (4,40 GB) y Q5_K_M (4,82 GB); safetensors en precisión completa (15,88 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal del que Sigil conserva el núcleo de texto de aproximadamente 4.000 millones de parámetros y cuyos módulos de audio y visión (0,48B) y tablas de embeddings (3,49B) quedan incluidos en el recuento total de parámetros. El ajuste está orientado a una tarea muy concreta: dado un contexto de actor (identidad, rol, voz por palabras clave, localización, política de conocimiento y lista de hechos conocidos) y el historial de diálogo, producir una sola línea de habla en la voz del personaje. El prompt se construye con los marcadores de turno de Gemma y el modelo se entrenó con esa disposición exacta, según indica el autor; otras disposiciones no han sido probadas.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacada en RC2 es el control de la voz mediante palabras clave: el autor reporta que 43 personajes con palabras clave distintas se distinguieron por sus líneas el 21,4% de las veces (frente al 12,4% de RC1, con un azar del 2,3%), que la longitud de respuesta sigue la palabra clave de longitud (5,0 palabras de media para un personaje terse frente a 16,8 para uno chatty, y 13,4 sin palabra clave de longitud) y que 15 de 15 personajes con muletilla la utilizaron. La inferencia de referencia usa decodificación greedy (temperature 0, top_k 1) y parada en el token `<turn|>`.

## Capacidades

- Generación de una línea de diálogo de personaje en texto plano, apta para síntesis de voz, sin marcado, emotes ni acotaciones.
- Mantenimiento de la voz del personaje a partir de una lista de palabras clave (registro, origen, concisión, muletillas).
- Ajuste de la longitud de la respuesta según la palabra clave de longitud indicada.
- Coherencia con los hechos del mundo proporcionados en el prompt: el modelo respeta la información de lore y no decide qué ha ocurrido.
- Expresión de desconocimiento cuando el personaje no debería saber algo ("Don't know, mate").
- Conservación de secretos del personaje y permanencia dentro del mundo ficticio (rechazo de elementos externos, como un teléfono móvil).
- Un mismo modelo puede interpretar a todos los personajes, manteniendo el contexto de cada uno en su propia sesión.
- Sin soporte de tool calling ni function calling: el modelo solo propone; el juego es quien confirma acciones como un intercambio.
- Sin razonamiento explícito ni modo de pensamiento; no emplea etiquetas think.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Diálogo de NPC en juegos de rol: el motor del juego envía la identidad del personaje, sus conocimientos y el historial de la conversación, y el modelo devuelve la siguiente línea; encaja porque el modelo es pequeño (~4B de núcleo de texto) y puede ejecutarse en la máquina del jugador.
- Atención al cliente en mundos simulados o experiencias interactivas: el modelo gestiona conversaciones multi-turno dentro de los 4096 tokens de contexto configurados, manteniendo cada sesión de personaje separada.
- Personajes con voz diferenciada: un estudio define palabras clave por personaje (registro, procedencia, concisión, muletillas) y obtiene líneas distinguibles sin entrenar un modelo por personaje.
- Diálogo con síntesis de voz en agentes de voz: la salida es texto plano sin marcado, lista para un pipeline de TTS, lo que simplifica la integración en agentes conversacionales.
- Roleplay y prototipado narrativo: escritores y diseñadores pueden probar rápidamente cómo suena un personaje ante distintas preguntas antes de fijar el guion.
- Gestión de información restringida en juegos de misterio: el modelo expresa desconocimiento cuando el personaje no debería saber algo y conserva secretos, lo que permite diseñar mecánicas de información parcial.
- Despliegue local en experiencias interactivas: con la cuantización Q4_K_M (4,40 GB) y llama.cpp, el modelo puede servirse con `llama-server` en CPU o GPU, reduciendo la dependencia de la nube.

## Benchmarks y rendimiento

El autor publica métricas internas de la evaluación propietaria GameBench y de la prueba de palabras clave, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estándar en la información disponible.

| Metrica (RC2 frente a RC1) | RC2 | RC1 |
|---|---|---|
| Distinción de personajes por sus líneas (43 personajes, azar 2,3%) | 21,4% | 12,4% |
| Longitud media de respuesta con palabra clave terse | 5,0 palabras | no disponible |
| Longitud media de respuesta con palabra clave chatty | 16,8 palabras | no disponible |
| Longitud media sin palabra clave de longitud | 13,4 palabras | 14,3 palabras |
| Personajes con muletilla que la usaron | 15 de 15 | no disponible |
| Respuestas que superan todas las comprobaciones de hechos (prueba de palabras clave) | 91,1% | 92,5% (diferencia dentro del azar) |

## Requisitos de hardware

- VRAM estimada: el tamaño del archivo no equivale a su memoria; el autor remite a la sección "Speed and memory" de la model card para las cifras de memoria. El GGUF Q4_K_M ocupa 4,40 GB y el Q5_K_M 4,82 GB en disco; el safetensors en precisión completa ocupa 15,88 GB.
- GPU recomendadas: no disponible; las mediciones se han realizado en GPUs NVIDIA en la nube, sin especificar modelos.
- GPU de consumo: no confirmado por el autor; el tamaño de las cuantizaciones Q4_K_M y Q5_K_M es compatible con GPUs de consumo con suficiente VRAM, pero no se han publicado mediciones en máquinas de jugadores.
- Opciones de despliegue: llama.cpp mediante `llama-server` (build b11146 o posterior), con la configuración de referencia `llama-server -m gguf/spellspeak-sigil-4b-Q4_K_M.gguf -c 4096 -np 1 -ngl all --lazy-mode on`. La opción `--lazy-mode on` lee la tabla por capas de Gemma fila a fila en lugar de mantener unos 1,6 GB en memoria; si se integra llama.cpp, se ajusta `lazy_mode = LLAMA_LAZY_MODE_ON` en `llama_model_params`. Otros runtimes pueden no ofrecer esta opción.
- Latencia y throughput: no disponible; el ejemplo de salida se obtuvo en CPU con llama.cpp b11146.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpellSpeak Sigil 4B (RC2) | ~4,0B núcleo de texto; 7,94B en safetensors | 4096 tokens (configuración de referencia) | Diálogo de NPC de una línea con voz por palabras clave | apache-2.0 | Hugging Face (GGUF y safetensors) |
| SpellSpeak Glyph 2B | no disponible | no disponible | Versión menor de la misma familia | no disponible | Hugging Face (jptaylor/spellspeak-glyph-2b) |
| Gemma 4 E4B-it (modelo base) | ~4,0B núcleo de texto | no disponible | Modelo multimodal de propósito general | no disponible en la información proporcionada | Hugging Face (google/gemma-4-E4B-it) |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una versión alpha: se ha medido en GPUs NVIDIA en la nube, no en máquinas de jugadores, y el ahorro de memoria de `--lazy-mode on` no se ha medido en un equipo de jugador.
- El modelo solo escribe una línea de diálogo: no razona en voz alta, no tiene herramientas y no decide hechos; el juego debe confirmar cualquier acción.
- Depende de la disposición exacta del prompt con los marcadores de turno de Gemma; otras disposiciones no han sido probadas.
- Solo soporta inglés.
- El contexto de servicio de referencia es de 4096 tokens.
- Puede alucinar o salirse del personaje si el prompt no delimita bien los conocimientos del personaje; el autor recomienda decodificación greedy y parada en `<turn|>` para reproducir las puntuaciones.
- La salida puede variar ligeramente entre máquinas: el autor reporta que los archivos de RC1 dieron un final distinto a una línea en un segundo contenedor en la nube.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-E4B-it, no detalladas en la información disponible.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni técnicas de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jptaylor/sigil-4b
- Modelo menor de la familia: https://huggingface.co/jptaylor/spellspeak-glyph-2b
- Ejemplos y código fuente: https://github.com/spellspeak/models/tree/main/sigil
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
