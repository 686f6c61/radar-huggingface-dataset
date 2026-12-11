# jptaylor/glyph-2b

## Resumen

SpellSpeak Glyph 2B (RC2, alpha) es un modelo de lenguaje afinado para generar una única línea de diálogo de personaje no jugable (NPC) en videojuegos, manteniendo la voz del personaje y ciñéndose a los hechos que el propio juego le proporciona en el prompt. Lo desarrolla jptaylor bajo el paraguas del proyecto SpellSpeak, y parte del modelo base google/gemma-4-E2B-it. Su propuesta es que el motor del juego sea la fuente de verdad (lore, estado del mundo, inventario, transacciones) y que el modelo solo proponga la línea de habla, sin herramientas ni razonamiento explícito.

El modelo es deliberadamente pequeño para caber en la máquina del jugador: el nombre "2B" se refiere al núcleo de texto del modelo base (unos 1,9 mil millones de parámetros), mientras que el total real en safetensors asciende a 5.104.297.539 parámetros al incluir las tablas de embeddings (2,75B) y los módulos de audio y visión (0,47B) heredados de Gemma 4 E2B. Se distribuye principalmente en GGUF Q5_K_M (2,91 GB) para llama.cpp, con pesos completos en safetensors para reentrenamiento.

La versión RC2 introduce la generación de voces a partir de palabras clave (por ejemplo, "gruff, dockside, terse"), de modo que distintos personajes suenan distintos y la longitud de la respuesta sigue a la indicación de estilo. Es una alpha medida en GPUs NVIDIA en la nube, no en equipos de jugadores, y su licencia Apache 2.0 facilita la integración comercial en motores de juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (con módulos de audio y visión heredados del base) |
| Parametros totales | 5.104.297.539 (incluye embeddings de 2,75B y audio/visión de 0,47B); núcleo de texto ~1,9B |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuración de referencia en llama-server) |
| Tipos de cuantizacion | GGUF Q5_K_M (2,91 GB); safetensors en precisión completa (10,21 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con componentes multimodales (audio y visión) que aquí no se explotan para la tarea de diálogo. El ajuste se orienta a una tarea muy concreta: dado un `ActorContext` (identidad del personaje, voz por palabras clave, ubicación, política de conocimiento, tecnología, magia y lista de hechos conocidos) y el historial de turnos, generar una sola línea de habla en texto plano, sin marcado, emotes ni acotaciones escénicas.

El prompt se renderiza con los marcadores de turno de Gemma y el modelo se entrenó con ese diseño exacto; el autor advierte que otras disposiciones no se han probado. La decodificación de referencia es codiciosa (`temperature` 0, `top_k` 1) con parada en `<turn|>`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacada de RC2 es el condicionamiento de estilo mediante palabras clave, que afecta tanto al registro léxico como a la longitud de la respuesta (5,1 palabras de media para un personaje "terse" frente a 16,9 para uno "chatty", y 13,4 sin indicación de longitud).

## Capacidades

- Generación de una única línea de diálogo de personaje, en texto plano y lista para síntesis de voz.
- Condicionamiento de voz por palabras clave: registro, muletillas y longitud de respuesta.
- Uso de frases hechas ("pet phrases") cuando se le proporcionan (15 de 15 personajes las usaron en la prueba del autor).
- Gestión de conocimiento cerrado: responde "no lo sé" cuando el hecho no está en su contexto y mantiene secretos del personaje.
- Rechazo de elementos ajenos al mundo ficcional (por ejemplo, un teléfono móvil en un entorno medieval).
- Un mismo modelo puede interpretar a todos los personajes, manteniendo cada contexto en su propia sesión.
- No dispone de tool calling ni de razonamiento multi-paso explícito; el modelo solo propone y el juego decide.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Diálogo de NPC en juegos de rol: el motor envía el `ActorContext` del personaje y el historial de la conversación, y el modelo devuelve una línea coherente con lo que ese personaje sabe, sin inventar lore.
- Comercio y transacciones: el NPC propone el precio o acepta el trato, pero la confirmación la ejecuta el juego, evitando que el modelo altere el estado económico.
- Personajes con secretos: al limitar la respuesta a los hechos del contexto, el NPC puede negarse a revelar información que no le corresponde, útil en tramas de investigación.
- Voz sintetizada en tiempo real: al devolver texto plano sin marcado, la salida se puede enviar directamente a un TTS para agentes de voz.
- Población de mundos abiertos: un único modelo sirve para todos los NPC, cada uno en su sesión, reduciendo el coste de mantener decenas de personajes con estilos distintos.
- Prototipado rápido de guiones: los diseñadores pueden iterar palabras clave de voz y comprobar cómo cambia el tono y la longitud de las réplicas antes de fijar el guion.
- Ejecución local en la máquina del jugador: el GGUF Q5_K_M de 2,91 GB permite distribuir el modelo dentro del juego y evitar dependencia de servicios en la nube.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a pruebas internas de la versión RC2 frente a RC1, no a benchmarks estándar de la industria:

| Prueba | RC2 | RC1 | Referencia |
|---|---|---|---|
| Distinción de personajes por su línea (43 personajes) | 20,1% | 10,5% | azar 2,3% |
| Verificación de hechos en la prueba de palabras clave | 92,7% | 94,0% | diferencia dentro del azar |
| Longitud media con indicación "terse" | 5,1 palabras | no disponible | no disponible |
| Longitud media con indicación "chatty" | 16,9 palabras | no disponible | no disponible |
| Longitud media sin indicación de longitud | 13,4 palabras | ~13,4 (similar a RC1) | no disponible |
| Uso de frase hecha cuando se proporciona | 15/15 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q5_K_M ocupa 2,91 GB en disco; el autor advierte que el tamaño del archivo no equivale a la memoria necesaria. La opción `--lazy-mode on` evita mantener en memoria unos 1,3 GB de la tabla por capa de Gemma, aunque el ahorro no se ha medido en equipos de jugadores.
- GPU recomendadas: el autor solo confirma mediciones en GPUs NVIDIA en la nube; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: por el tamaño del GGUF (2,91 GB) es plausible en GPUs de consumo, pero no se aportan mediciones que lo confirmen.
- Despliegue: llama.cpp, concretamente `llama-server` build b11146 o posterior. Otros runtimes no están garantizados (la opción `--lazy-mode` puede no existir en ellos).
- Configuración de referencia: `llama-server -m gguf/spellspeak-glyph-2b-Q5_K_M.gguf -c 4096 -np 1 -ngl all --lazy-mode on`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpellSpeak Glyph 2B (RC2) | ~1,9B núcleo de texto (5,1B totales) | 4096 | Diálogo de NPC con conocimiento cerrado | apache-2.0 | GGUF y safetensors en Hugging Face |
| SpellSpeak Sigil 4B | no disponible | no disponible | Diálogo de NPC, versión mayor | no disponible | Hugging Face (jptaylor/spellspeak-sigil-4b) |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal instruct | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una versión alpha: medida en GPUs NVIDIA en la nube, no en equipos de jugadores.
- Solo soporta inglés; no hay capacidades multilingües.
- El prompt debe seguir el diseño exacto de `render_prompt` con los marcadores de turno de Gemma; otras disposiciones no se han probado.
- La evaluación de fidelidad a los hechos bajó del 94,0% (RC1) al 92,7% (RC2), aunque el autor la considera dentro del azar; persiste riesgo de alucinación en detalles no presentes en el contexto.
- No tiene herramientas ni razonamiento explícito: cualquier acción del mundo debe validarla y ejecutarla el motor del juego.
- El ahorro de memoria de `--lazy-mode` no se ha medido en hardware de consumo y puede no estar disponible en runtimes distintos de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-E2B-it, no detalladas en la información disponible.
- Los benchmarks publicados son pruebas internas del autor, no evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jptaylor/spellspeak-glyph-2b
- Modelo mayor SpellSpeak Sigil 4B: https://huggingface.co/jptaylor/spellspeak-sigil-4b
- Ejemplos y código fuente: https://github.com/spellspeak/models/tree/main/glyph
- Modelo base: google/gemma-4-E2B-it (referenciado en la model card; sin URL directa en la información disponible)
