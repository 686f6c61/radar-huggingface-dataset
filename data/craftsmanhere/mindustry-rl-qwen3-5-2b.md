# craftsmanHere/Mindustry-RL-Qwen3.5-2B

## Resumen

Mindustry-RL-Qwen3.5-2B es un repositorio de aprendizaje por refuerzo publicado por el usuario craftsmanHere que contiene una política entrenada para jugar al juego Mindustry. No es un modelo de lenguaje de 2B parámetros: el artefacto desplegable es `policy.safetensors`, una cabecera de política de 29.208 bytes que elige una de cuatro órdenes (por ejemplo, acumular recursos, construir torretas Duo, fortificar o lanzar una salida aérea) a partir del estado del juego en vivo. El "2B" del nombre alude al modelo Qwen3.5-2B congelado que se usó offline para puntuar tarjetas sintéticas de misión y de situación; sus pesos no son necesarios para jugar.

El interés del proyecto es metodológico: muestra un bucle completo de RL (codificación offline con un LLM congelado, caché de embeddings, cabeza entrenable con REINFORCE, ejecución mediante controladores Java sobre el motor real de Mindustry en modo headless) que no requiere GPU ni PyTorch en inferencia, solo Python con NumPy y safetensors más un JDK 17. En la evaluación declarada por el autor sobre 35 misiones con semilla 9901 la política logra 2 capturas, 21 derrotas y 12 tiempos agotados, con retorno descontado acumulado de −28,115, lo que sitúa el resultado en una fase temprana de investigación y no en un agente competitivo.

Es relevante ahora porque demuestra un patrón reproducible de RL ligero sobre entornos de juego reales, separando la puntuación semántica de tarjetas (caché de un LLM) de la adaptación online (cabeza de 4 salidas), y porque el benchmark publicado incluye cifras de antes y después del entrenamiento (capturas de 1/4 a 2/4 y retorno de −0,802 a 3,004 en cuatro mapas), aunque el propio autor advierte que una sola semilla no establece una mejora fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de política lineal sobre características cacheadas de un LLM congelado (Qwen3.5-2B) más 20 valores de estado en vivo; REINFORCE con salida softmax de 4 órdenes |
| Parametros totales | No disponible (el artefacto exportado, `policy.safetensors`, ocupa 29.208 bytes; el modelo Qwen3.5-2B referenciado está congelado y no se distribuye en el repo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los textos de las tarjetas y los comandos del runner están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`policy.safetensors`) |

## Arquitectura y entrenamiento

La política es una cabeza entrenable de cuatro salidas que combina dos fuentes de entrada: las características cacheadas producidas por Qwen3.5-2B (revisión `15852e8`) y 20 valores de estado del juego en vivo. La codificación offline puntuó 344 entradas sintéticas de imagen/texto: cuatro órdenes candidatas para cada una de las 36 tarjetas de misión (la tarjeta adicional representa los sectores numerados de Serpulo) y 50 tarjetas de situación. Las entradas no contenían capturas de pantalla ni resultados, y sus embeddings y puntuaciones se almacenaron en caché manteniendo Qwen congelado. La cabeza se exporta como `policy.safetensors` (29.208 bytes) y los controladores Java del repositorio ejecutan la orden elegida (movimiento, apuntado, construcción y pasos de tutorial).

El entrenamiento online usa REINFORCE con descuento de 0,97 por decisión y una línea base consistente en la media móvil de retornos anteriores en el mismo planeta, inicializada a cero. La recompensa de cada decisión es una puntuación terminal (+3 por captura, −2 por derrota, 0 en otro caso) más `0.97 × siguiente potencial − potencial actual`, donde el potencial sigue vida del núcleo, núcleos enemigos, unidades supervivientes, construcción, inventario, bajas, oleadas y objetivos. La ejecución de entrenamiento consistió en una partida por misión con semilla 7301, limitadas a 28.900 ticks cada una, con 137 decisiones, 0 capturas, 5 derrotas y 30 tiempos agotados (suma de retornos descontados −1,637). Solo se actualizó la cabeza con Adam tras cada lote de siete partidas, con tasa de aprendizaje 0,000375, límite de norma de gradiente 1 y peso de entropía 0,025. Durante el entrenamiento muestreaba la orden desde una softmax de cuatro vías; en Serpulo las opciones eran acumular, construir torretas Duo, fortificar o salir de sortie, y en Erekir desarrollar logística de mineral, ampliar energía y silicio, defender o movilizar tanques.

## Capacidades

- Juego automatizado de Mindustry en modo headless: ejecuta el motor real v146 del juego en una partida de práctica nueva, sin abrir la interfaz de escritorio ni controlar una partida existente.
- Selección de orden discreta entre cuatro acciones según el estado en vivo y la tarjeta de misión, eligiendo por defecto la orden de mayor puntuación (política greedy).
- Captura de sectores en los mapas Ground Zero y Frozen Forest, documentados en el material del autor.
- Control mediante controladores Java propios que traducen la orden en movimiento, apuntado, construcción y fases de tutorial.
- Inferencia sin GPU y sin PyTorch: solo `numpy` y `safetensors` más un JDK 17 con `java` y `javac` en el PATH.
- Soporte de dos planetas con acciones específicas: Serpulo (acumular, torretas Duo, fortificar, sortie) y Erekir (logística de mineral, energía y silicio, defensa, movilización de tanques).
- No dispone de generación de texto, visión, tool calling ni capacidades de agente en sentido general; el LLM solo interviene offline para puntuar tarjetas.

## Casos de uso

- Investigación en RL ligero sobre videojuegos: reproducción de un bucle completo (caché de embeddings de un LLM congelado, cabeza política entrenada con REINFORCE, entorno headless) sin necesidad de clúster de GPU, útil para experimentos de bajo coste.
- Banco de pruebas de metodología "LLM como puntuador offline": evaluar cómo el conocimiento semántico de un modelo grande se comprime en una política minúscula de 29 KB para seleccionar entre acciones discretas.
- Automatización de pruebas de regresión sobre Mindustry: lanzar `python play.py --sector groundZero --seed 9901` en CI para ejecutar el motor v146 sin interfaz y detectar cambios de comportamiento del motor o de los controladores Java.
- Evaluación reproducible de agentes: comparar políticas inicial y entrenada con la misma semilla y límites de ticks, como hace el autor en Ground Zero, Frozen Forest, Onset e Intersect (capturas de 1/4 a 2/4 y retorno de −0,802 a 3,004).
- Estudio de generalización en juegos con los mismos nombres de mapa: el autor evalúa con semilla 9901 reservada pero sobre mapas vistos en entrenamiento, caso interesante para analizar sobreajuste a mapas.
- Docencia y demos sobre refuerzo con línea base: la formulación de recompensa (potencial + término terminal) y la actualización cada siete partidas son un ejemplo compacto y verificable de REINFORCE con shaping.
- Prototipado de controladores híbridos LLM-script: reutilizar los controladores Java del repositorio como capa de ejecución y sustituir únicamente la cabeza de decisión por otra política o reglas heurísticas.

## Benchmarks y rendimiento

Evaluación greedy sobre 35 misiones con semilla 9901 (mapas de entrenamiento, un arranque independiente por mapa; la práctica omite prerrequisitos de lanzamiento y no arrastra progreso entre sectores). Límite de 180.000 ticks en mapas con objetivo de oleadas, 72.000 en el resto, y 36.100 en Origin, Stronghold, Siege y Crossroads.

| Planeta | Misiones | Capturas | Derrotas | Tiempos agotados | Suma de retornos descontados |
|---|---:|---:|---:|---:|---:|
| Serpulo | 18 | 2 | 13 | 3 | −14,350 |
| Erekir | 17 | 0 | 8 | 9 | −13,765 |
| **Total** | **35** | **2** | **21** | **12** | **−28,115** |

Comparación antes y después del entrenamiento en Ground Zero, Frozen Forest, Onset e Intersect (misma semilla y plazos):

| Métrica | Política inicial | Política entrenada |
|---|---|---|
| Capturas | 1/4 | 2/4 |
| Suma de retornos descontados | −0,802 | 3,004 |

Ambas políticas capturaron Ground Zero; en Frozen Forest la inicial acumuló recursos y perdió, mientras la entrenada eligió torretas Duo y capturó el sector con 281 de vida de núcleo restante. Sobre los mismos 327 estados registrados, ambas políticas eligieron órdenes distintas 12 veces. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; la política pesa 29.208 bytes y se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; el autor indica explícitamente que no se necesita GPU, ni PyTorch, ni los pesos de Qwen3.5-2B para jugar.
- Cabeza en GPU de consumo: irrelevante, el artefacto de inferencia son 29 KB de safetensors.
- Software necesario: Python 3.10+, JDK 17+ con `java` y `javac` en el PATH, `numpy`, `safetensors` y la CLI de Hugging Face para la descarga.
- Opciones de despliegue: runner propio (`play.py`) que descarga el servidor Mindustry v146 (JAR de entre 0,1 GB de repo, se excluye `media/*`), verifica `engine.sha256` y compila las fuentes Java incluidas. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje servible.
- Latencia y throughput: no disponibles. El entorno usa ticks del motor v146; el run corto de ejemplo se limita con `--max-ticks 7300`, y la evaluación completa llega hasta 180.000 ticks por mapa.
- Tamaño de la descarga: el repositorio ocupa 0,1 GB; se recomienda `hf download ... --exclude 'media/*'` para evitar el vídeo y el diagrama.

## Comparativa con modelos similares

| Modelo / enfoque | Parámetros servibles | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindustry-RL-Qwen3.5-2B (esta política) | 29.208 bytes de cabeza política; LLM congelado solo offline | No disponible | 2/35 capturas en evaluación greedy; 2/4 en conjunto reducido tras entrenar | no disponible | Hugging Face, repo público |
| Política inicial (antes de REINFORCE) | No disponible | No disponible | 1/4 capturas; retorno −0,802 | No disponible | Referenciada como línea base en la model card |
| Qwen/Qwen3.5-2B (revisión `15852e8`) | 2B (modelo de lenguaje) | No disponible | No disponible (solo puntuó 344 tarjetas sintéticas offline) | No disponible en la información proporcionada | Hugging Face |
| Agentes RL sobre Mindustry de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoría (políticas RL para Mindustry) en la información proporcionada.

## Limitaciones y advertencias

- Resultado todavía débil: 2 capturas frente a 21 derrotas y 12 tiempos agotados en 35 misiones; 17 misiones de Erekir sin ninguna captura y 9 tiempos agotados.
- La política repitió su orden de apertura durante toda la partida; los scripts se adaptan dentro de una orden, pero la política nunca cambió de estrategia ni redujo el número de núcleos enemigos.
- Evaluación sobre mapas de entrenamiento: la semilla 9901 está reservada, pero los mapas son los mismos nombres vistos en entrenamiento, por lo que no mide generalización a mapas nuevos.
- Solo una semilla y una partida independiente por mapa; el propio autor advierte que una semilla no establece una mejora fiable.
- Los 12 tiempos agotados obtuvieron retorno descontado positivo por progreso parcial, pero un plazo agotado es un timeout, no una victoria.
- El trabajo asíncrono del motor puede alterar resultados incluso con la misma semilla.
- La licencia no está disponible: hay que asumir prácticas de uso permisivas solo tras contactar al autor o revisar el repositorio.
- No sirve como modelo de lenguaje: no hay generación de texto, razonamiento general, tool calling ni uso multilingüe; el nombre puede inducir a confusión con un LLM de 2B.
- El software depende de una versión concreta del servidor Mindustry (v146) y de su suma de comprobación; cambios del motor pueden romper los controladores Java.
- No controla una partida de escritorio existente ni abre la interfaz; solo ejecuta una partida de práctica headless.
- Los clear de la campaña de seis sectores mostrados en el vídeo (a partir del minuto 0:55) usaron cabezas de política distintas y rutas y construcciones guionizadas, y no cuentan para la puntuación de esta política.
- No hay datos de sesgos, idiomas, contexto ni cuantización; cualquier uso fuera del entorno Mindustry descrito no está respaldado por la documentación.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B
- Vídeo de resumen (90 s): https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/media/mindustry-rl-90s.mp4
- Diagrama de entrenamiento: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/media/training.png
- Fuente Mermaid del diagrama: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/media/training.mmd
- Modelo base referenciado Qwen3.5-2B (revisión `15852e8`): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Release Mindustry v146: https://github.com/Anuken/Mindustry/releases/tag/v146
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
