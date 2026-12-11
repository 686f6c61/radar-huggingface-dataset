# jptaylor/spellspeak-sigil-4b

## Resumen

SpellSpeak Sigil 4B es un modelo de lenguaje especializado en la generación de una sola línea de diálogo para personajes no jugadores (NPC) en videojuegos. Lo desarrolla jptaylor y deriva de `google/gemma-4-E4B-it` mediante ajuste fino supervisado orientado a un contrato estricto de prompt: el juego aporta la identidad del personaje, su voz descrita por palabras clave, lo que sabe y cree, y el historial de conversación; el modelo devuelve únicamente la línea de habla en la voz de ese personaje. La versión publicada es RC2 (alpha) y se distribuye bajo licencia Apache 2.0.

El interés técnico reside en su planteamiento de despliegue: está pensado para ejecutarse en la máquina del jugador junto al propio juego, no en la nube. Para ello se publican pesos GGUF cuantizados (Q4_K_M de 4,40 GB y Q5_K_M de 4,82 GB) que se sirven con `llama-server` de llama.cpp, además de los pesos completos en safetensors (15,88 GB) para reentrenamiento y conversión a otros runtimes. La arquitectura subyacente es la del modelo base Gemma 4 E4B, un transformer multimodal con unas 4,0 mil millones de parámetros en su núcleo de texto.

La relevancia actual viene de su enfoque de "el juego decide qué es verdad": el modelo solo propone diálogo, no ejecuta herramientas ni razona en voz alta, y se entrena para admitir desconocimiento, guardar secretos y mantenerse dentro del mundo ficticio. RC2 introduce la derivación de voz a partir de palabras clave, con mejoras medibles en la distinguibilidad entre personajes y en el control de la longitud de las réplicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B: núcleo de texto, embeddings y componentes de audio y visión) |
| Parametros totales | 7.941.100.874 en `model.safetensors` (incluye 3,49B de embeddings y 0,48B de audio/visión); núcleo de texto de aproximadamente 4,0B |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuración de referencia con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF); safetensors en precisión completa |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 con aproximadamente 4,0 mil millones de parámetros en su núcleo de texto, al que se suman tablas de embeddings de 3,49B y componentes de audio y visión de 0,48B. Sobre esa base se ha realizado un ajuste fino orientado a un formato de prompt concreto construido con los marcadores de turno de Gemma (`<turn|>` como secuencia de parada), definido en el paquete `runtime/` del repositorio mediante las estructuras `ActorContext` y `render_prompt`. El modelo fue entrenado con esa disposición exacta de prompt y el autor advierte que otras disposiciones no han sido probadas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el condicionamiento de estilo mediante palabras clave de voz (por ejemplo, `gruff, dockside, terse, calls people "mate"`), que en RC2 logra que 43 personajes distintos se distingan por su línea el 21,4 % de las veces frente al 12,4 % de RC1 (el azar es del 2,3 %), y que la longitud de la réplica siga únicamente la palabra clave de longitud: 5,0 palabras de media para un personaje terse y 16,8 para uno chatty, frente a 13,4 sin palabra clave de longitud. El 91,1 % de las réplicas del test de palabras clave superan todas las comprobaciones de hechos, frente al 92,5 % de RC1, diferencia dentro del margen del azar. Además, 15 de 15 personajes con muletilla asignada la utilizaron.

## Capacidades

- Generación de una única línea de diálogo en texto plano, sin marcado, emotes ni acotaciones escénicas, lista para síntesis de voz.
- Condicionamiento de estilo por palabras clave de voz: tono, registro, longitud y muletillas.
- Fidelidad al conocimiento del personaje: responde con lo que el personaje sabe y admite desconocimiento cuando corresponde.
- Conservación de secretos del personaje dentro del mundo ficticio.
- Manejo de preguntas ajenas al mundo del juego con respuestas coherentes en personaje.
- Un mismo modelo puede interpretar a todos los personajes, manteniendo cada contexto en su propia sesión.
- Sin soporte de tool calling ni function calling: el modelo solo propone; el juego es quien confirma los hechos (por ejemplo, cerrar un intercambio).
- Sin razonamiento explícito en voz alta ni modo thinking.
- Capacidades multilingües limitadas al inglés.
- El modelo base es multimodal (audio y visión), pero la información disponible no indica que estas capacidades se hayan conservado o evaluado tras el ajuste.

## Casos de uso

- Diálogo de NPC en juegos de rol: el motor del juego construye un `ActorContext` por personaje con su identidad, voz, conocimiento y estado del mundo, y el modelo devuelve una línea en personaje; encaja porque el contrato de prompt separa explícitamente lo que el modelo puede inventar (la forma) de lo que decide el juego (los hechos).
- Atención al cliente dentro de una simulación o experiencia interactiva: el modelo mantiene conversaciones multi-turno con un contexto de 4096 tokens y responde en el registro asignado por palabras clave, lo que permite varios personajes con voces diferenciadas sobre el mismo modelo.
- Generación de voz para agentes conversacionales: al producir texto plano sin marcado, la salida se envía directamente a un sintetizador de voz; el ejemplo del autor muestra el flujo completo con `llama-server`.
- Escenas de grupo y comercio entre personajes: la cuantización Q5_K_M está indicada por el autor como mejor en escenas de grupo e intercambios, lo que la hace adecuada para secuencias con varios NPC interactuando.
- Despliegue en la máquina del jugador: con Q4_K_M (4,40 GB) y `--lazy-mode on`, que evita mantener en memoria la tabla por capas de Gemma (unos 1,6 GB), el modelo está pensado para ejecutarse junto al juego sin depender de la nube.
- Prototipado rápido de personajes: el flujo de descarga con `hf download` y `example.py` permite probar un personaje nuevo en minutos sobre CPU con llama.cpp, útil para iterar guiones y palabras clave de voz antes de integrar en el motor.
- Reentrenamiento y conversión: los pesos safetensors completos (15,88 GB) permiten ajuste adicional y conversión a otros runtimes distintos de llama.cpp.

## Benchmarks y rendimiento

Los datos publicados en la model card son evaluaciones internas del autor (GameBench y test de palabras clave), no benchmarks académicos estándar. Se presentan a continuación tal como se describen:

| Metrica | RC2 | RC1 | Referencia |
|---|---|---|---|
| Distinguibilidad de personajes por su línea (43 personajes) | 21,4 % | 12,4 % | Azar: 2,3 % |
| Longitud media con palabra clave terse | 5,0 palabras | no disponible | — |
| Longitud media con palabra clave chatty | 16,8 palabras | no disponible | — |
| Longitud media sin palabra clave de longitud | 13,4 palabras | 14,3 palabras | — |
| Muletilla utilizada cuando se asigna | 15 de 15 | no disponible | — |
| Réplicas que superan todas las comprobaciones de hechos (test de palabras clave) | 91,1 % | 92,5 % | Diferencia dentro del azar |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tamaño de archivo no equivale a memoria; con Q4_K_M (4,40 GB) y Q5_K_M (4,82 GB) el consumo debe contemplar el contexto de 4096 tokens y el estado del runtime. El autor no publica cifras de memoria medidas en la máquina del jugador.
- `--lazy-mode on` reduce la memoria al leer la tabla por capas de Gemma fila a fila en lugar de retener unos 1,6 GB; el ahorro no ha sido medido en hardware de jugador y otros runtimes pueden no ofrecer esta opción.
- GPU recomendadas: no disponible. Las mediciones del autor se realizaron en GPUs NVIDIA en la nube, sin especificar modelos.
- Viabilidad en GPU de consumo: no confirmada por el autor; el tamaño de los GGUF es compatible con GPUs de consumo de 8 GB o más en teoría, pero no hay medición publicada.
- Opciones de despliegue: `llama-server` de llama.cpp (build b11146 o posterior), con `-c 4096 -np 1 -ngl all --lazy-mode on`; si se embebe llama.cpp, `lazy_mode = LLAMA_LAZY_MODE_ON` en `llama_model_params`. Otros runtimes no están probados.
- Latencia y throughput: no disponibles. El autor advierte que la redacción puede variar ligeramente entre máquinas (en RC1 una línea cambió de final en un segundo contenedor en la nube).
- Decodificación de referencia: greedy (`temperature` 0, `top_k` 1) y parada en `<turn|>` para reproducir las puntuaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpellSpeak Sigil 4B (RC2) | ~4,0B núcleo de texto (7,94B en safetensors con embeddings y audio/visión) | 4096 | Diálogo de NPC con contrato de prompt y voz por palabras clave | Apache 2.0 | GGUF y safetensors en Hugging Face |
| SpellSpeak Glyph 2B | no disponible | no disponible | Misma familia, tamaño menor | no disponible | Hugging Face (`jptaylor/spellspeak-glyph-2b`) |
| google/gemma-4-E4B-it | ~4,0B núcleo de texto | no disponible | Modelo base multimodal de propósito general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una versión alpha: medida en GPUs NVIDIA en la nube, no en máquinas de jugadores.
- Solo inglés; no hay soporte multilingüe.
- Entrenado para una única disposición de prompt; otros formatos no han sido probados y pueden degradar la calidad.
- Sin herramientas ni razonamiento explícito: no debe usarse para decidir hechos del mundo ni para ejecutar acciones; el juego debe validar y confirmar cualquier consecuencia (intercambios, sucesos).
- Riesgo de alucinación controlado solo parcialmente: el 91,1 % de las réplicas superan las comprobaciones de hechos en el test de palabras clave, lo que implica que aproximadamente una de cada once puede fallar alguna comprobación.
- La variabilidad entre máquinas puede alterar ligeramente la redacción de las líneas.
- El ahorro de memoria de `--lazy-mode on` no está medido en hardware de jugador y puede no existir en otros runtimes.
- El modelo base incluye componentes de audio y visión, pero no se documenta su comportamiento tras el ajuste; no deben asumirse capacidades multimodales.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Gemma 4 E4B, que la información disponible no detalla.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jptaylor/spellspeak-sigil-4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo hermano menor (Glyph 2B): https://huggingface.co/jptaylor/spellspeak-glyph-2b
- Ejemplos y código fuente: https://github.com/spellspeak/models/tree/main/sigil
