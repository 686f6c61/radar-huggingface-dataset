# jptaylor/spellspeak-glyph-2b

## Resumen

SpellSpeak Glyph 2B es un modelo de lenguaje especializado en la generación de una sola línea de diálogo para personajes no jugadores (NPC) en videojuegos. Lo desarrolla jptaylor y se distribuye bajo licencia Apache 2.0. Su propósito es acotado y deliberado: dado un contexto que describe a un personaje, lo que ese personaje sabe y cree, y la conversación mantenida hasta el momento, el modelo produce una respuesta en la voz del personaje, sin decidir hechos ni ejecutar acciones. La lógica del juego es la que gobierna la verdad; el modelo solo propone lo que el personaje diría.

El modelo se construye sobre google/gemma-4-E2B-it y se publica en dos formatos: safetensors a precisión completa (10,21 GB) y una cuantización GGUF Q5_K_M (2,91 GB) pensada para embarcarse dentro de un juego y ejecutarse en la máquina del jugador. La cifra "2B" del nombre remite al modelo de texto base de Gemma 4 E2B, de unos 1.900 millones de parámetros; Hugging Face contabiliza 5.104.297.539 parámetros totales porque incluye las tablas de embeddings (2,75B) y los componentes de audio y visión (0,47B).

La versión publicada es RC2, marcada explícitamente como alpha. Su novedad principal respecto a RC1 es la derivación de la voz del personaje a partir de una lista corta de palabras clave (por ejemplo, "gruff, dockside, terse, calls people mate"), lo que permite diferenciar personajes que antes recibían líneas muy parecidas. Está orientado a inglés y su integración de referencia es llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 E2B, con componentes multimodales de audio y vision) |
| Parametros totales | 5.104.297.539 (incluye embeddings de 2,75B y audio/vision de 0,47B); nucleo de texto ~1.900 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (configuracion de referencia con `-c 4096`) |
| Tipos de cuantizacion | GGUF Q5_K_M; safetensors a precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4 en su variante E2B, que incorpora además componentes de audio y visión heredados del modelo base. Sobre esa base se ha realizado un ajuste orientado a un formato de prompt muy concreto, construido con los marcadores de turno de Gemma. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación técnica destacable no está en la arquitectura sino en el contrato de uso. El modelo se entrena para responder con una única línea de texto plano, sin marcado, emotes ni acotaciones escénicas, lista para síntesis de voz. La decodificación de referencia es greedy (`temperature` 0, `top_k` 1) con parada en el token `<turn|>`. La versión RC2 incorpora el condicionamiento de estilo mediante palabras clave, que modula tanto el registro léxico como la longitud de la respuesta: un personaje "terse" promedia 5,1 palabras por réplica frente a 16,9 de uno "chatty", y sin palabra clave de longitud la media se sitúa en 13,4 palabras. En la prueba de palabras clave, el 92,7% de las réplicas superan todas las comprobaciones de hechos, frente al 94,0% de RC1, diferencia que el autor considera dentro del azar.

## Capacidades

- Generación de una línea de diálogo en la voz del personaje, en texto plano apto para síntesis de voz.
- Diferenciación de voces por palabras clave de estilo (registro, procedencia, concisión, muletillas).
- Uso consistente de una frase característica cuando se le proporciona una (15 de 15 personajes en la prueba del autor).
- Reconocimiento de los límites de su conocimiento: declara no saber cuando la información no está en el contexto proporcionado.
- Confinamiento al mundo ficcional: rechaza referencias externas al entorno del juego (por ejemplo, un teléfono móvil en un contexto medieval).
- Mantenimiento de secretos del personaje según lo definido en el contexto.
- Soporte de múltiples personajes con un único modelo, aislando el contexto de cada uno en su propia sesión.
- Sin soporte de tool calling ni function calling: el modelo no tiene herramientas y no razona en voz alta; solo propone la línea.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Diálogo de NPC en juegos de rol: el motor del juego construye un `ActorContext` con identidad, ubicación, conocimiento y creencias del personaje; el modelo devuelve una réplica en su voz que el juego muestra o sintetiza, manteniendo la coherencia con el lore definido en el prompt.
- Embarcado en la máquina del jugador: con la cuantización Q5_K_M (2,91 GB) y llama.cpp como runtime, el modelo puede distribuirse dentro del propio juego sin depender de servidores en la nube, lo que reduce latencia y coste operativo.
- Atención al cliente temática o experiencias interactivas: en instalaciones de ocio, museos o eventos, el modelo puede encarnar a un personaje guía que responde dentro de un guion cerrado y admite que no sabe lo que queda fuera de su contexto.
- Voz para agentes conversacionales: al emitir texto plano sin marcado, la salida se conecta directamente a un motor de síntesis de voz sin postprocesado, lo que simplifica el pipeline de agentes hablados.
- Prototipado rápido de personajes: un diseñador puede definir un personaje con una lista de palabras clave y comprobar en minutos si su voz resulta distinguible del resto, gracias a la modulación de estilo de RC2.
- Pruebas automatizadas de contenido narrativo: el equipo de guion puede generar réplicas para muchos personajes con el mismo modelo y revisar consistencia, longitud y fidelidad a los hechos conocidos antes de fijar el guion definitivo.
- Moderación de coherencia ficcional: en mundos cerrados, el modelo sirve como capa que evita que un personaje rompa la ambientación al responder a entradas anacrónicas, devolviendo una respuesta en personaje que rechaza lo externo.

## Benchmarks y rendimiento

| Prueba | RC2 | RC1 | Referencia |
|---|---|---|---|
| Distinción de personajes por su línea (43 personajes) | 20,1% | 10,5% | Azar: 2,3% |
| Longitud media con palabra clave "terse" | 5,1 palabras | no disponible | — |
| Longitud media con palabra clave "chatty" | 16,9 palabras | no disponible | — |
| Longitud media sin palabra clave de longitud | 13,4 palabras | ~13,4 palabras | — |
| Uso de frase característica cuando se proporciona | 15/15 | no disponible | — |
| Réplicas que superan todas las comprobaciones de hechos (prueba de palabras clave) | 92,7% | 94,0% | Diferencia dentro del azar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de las pruebas propias del autor (GameBench) y no son comparables con evaluaciones generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantización Q5_K_M ocupa 2,91 GB en disco, pero el consumo en memoria es superior al tamaño del fichero; la model card advierte explícitamente que "el tamaño de un fichero no es su memoria".
- La opción `--lazy-mode on` de llama.cpp lee la tabla por capas de Gemma fila a fila en lugar de mantener unos 1,3 GB en memoria, lo que reduce el consumo; el ahorro no se ha medido en la máquina de un jugador.
- GPU recomendadas: no disponible. El autor solo indica que las mediciones se realizaron en GPUs NVIDIA en la nube, sin especificar modelos.
- Cabe en GPU de consumo: probable por el tamaño de la cuantización, pero no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, concretamente `llama-server` de la build b11146 o posterior. Otros runtimes no están probados y pueden no soportar `lazy-mode`.
- Latencia y throughput: no disponibles. El ejemplo de salida de la model card se generó en CPU con llama.cpp b11146.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpellSpeak Glyph 2B (RC2) | ~1,9B núcleo de texto (5,1B totales) | 4.096 | Diálogo de NPC, una línea por turno | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| SpellSpeak Sigil 4B | no disponible | no disponible | Diálogo de NPC, versión mayor del mismo autor | no disponible | Hugging Face |
| google/gemma-4-E2B-it | ~1,9B núcleo de texto | no disponible | Modelo base multimodal instructivo | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación con Gemma 4 E2B-it es pertinente porque Glyph deriva de él mediante ajuste; Sigil 4B es la variante mayor de la misma familia.

## Limitaciones y advertencias

- Estado alpha: el modelo se ha medido en GPUs NVIDIA en la nube, no en las máquinas de los jugadores; el comportamiento en hardware de consumo no está verificado.
- Solo inglés: no hay soporte declarado para otros idiomas.
- Sin herramientas ni razonamiento explícito: no ejecuta acciones ni decide hechos; cualquier efecto en el juego debe comprometerlo la lógica del juego.
- Formato de prompt cerrado: fue entrenado con un diseño concreto basado en los marcadores de turno de Gemma; otros formatos no se han probado y pueden degradar la calidad.
- Decodificación de referencia greedy: las puntuaciones publicadas corresponden a `temperature` 0 y `top_k` 1 con parada en `<turn|>`; otros ajustes de muestreo no están evaluados.
- Riesgo de alucinación: aunque el modelo declara no saber cuando la información falta, el 7,3% de las réplicas de la prueba de palabras clave no superaron todas las comprobaciones de hechos.
- Diferenciación de voces limitada: incluso en RC2, la distinción entre personajes por su línea alcanza el 20,1%, lejos de una separación perfecta.
- Dependencia de runtime: `lazy-mode` solo está confirmado en llama.cpp; otros motores de inferencia pueden no ofrecer la opción ni el ahorro de memoria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, cuyos términos no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jptaylor/spellspeak-glyph-2b
- Modelo mayor de la misma familia (Sigil 4B): https://huggingface.co/jptaylor/spellspeak-sigil-4b
- Ejemplos y código fuente: https://github.com/spellspeak/models/tree/main/glyph
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
