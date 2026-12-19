# bravesigma/stockfish-teacher

## Resumen

`bravesigma/stockfish-teacher` no es un modelo de lenguaje ni una red neuronal: es un paquete de Python publicado en Hugging Face que funciona como herramienta de enseñanza de ajedrez. El proyecto envuelve el motor Stockfish (proceso externo, sin modificar, comunicado por UCI) y utiliza `python-chess` para toda la lógica de reglas, generando explicaciones en lenguaje natural a partir de plantillas rellenas con hechos verificados por el motor.

El sistema revisa partidas en formato PGN, etiqueta cada jugada con una taxonomía de 14 badges (brilliant, great, best, excellent, good, book, forced, miss, tricky, inaccuracy, mistake, blunder) y responde preguntas de seguimiento como "¿por qué no Nf3?". Funciona completamente offline: no hay LLM ni llamadas de red en el producto, de modo que cada frase se ensambla desde plantillas con hechos que llevan asociada una secuencia de jugadas reproducible.

Es relevante porque propone un enfoque alternativo a los asistentes de ajedrez basados en LLM: en lugar de generar texto libre (con riesgo de alucinación), construye explicaciones deterministas y auditables. La versión 0.8.0 se distribuye como sdist y wheel, pasa `twine check` sin avisos y se instala en un entorno virtual limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: pipeline Python (Stockfish vía UCI + python-chess + detectores de hechos + plantillas de texto) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible: el repositorio contiene paquete Python (sdist y wheel), no pesos de modelo |

## Arquitectura y entrenamiento

No hay entrenamiento de modelo. El componente de "inteligencia" es el binario externo de Stockfish, que el paquete invoca como proceso separado mediante el protocolo UCI; Python solo envía comandos y lee resultados, de modo que su velocidad nunca afecta a la fuerza de juego. La lógica de reglas (ataques, clavadas, jaque mate, etc.) la aporta `python-chess`, y el proyecto no reimplementa reglas de ajedrez.

Sobre esa base, un conjunto de detectores de características produce objetos `Fact` (pieza colgada, horquilla, clavada, rayos X, ataque descubierto, amenaza de mate, debilidad de la última fila, estructura de peones, más ocho detectores posicionales para jugadas tranquilas). `explain.py` convierte esos hechos y las líneas del motor en texto mediante `templates.py`, sin generación libre. Cada hecho incluye una secuencia de jugadas reproducible que sirve como prueba. La taxonomía de etiquetas sigue umbrales alineados con Lichess: una imprecisión comienza en una pérdida de 5 puntos porcentuales de probabilidad de victoria, y desde la versión 0.4.0 las probabilidades se toman de la estimación WDL del propio motor (`UCI_ShowWDL`) cuando está disponible.

## Capacidades

- Revisión de partidas PGN con etiquetado de cada jugada según la taxonomía de 14 badges.
- Explicación de jugadas en lenguaje natural mediante plantillas con hechos verificados (por qué fue buena, mala o la mejor).
- Respuesta a preguntas de seguimiento: `teacher why-not <fen> <move>` explica por qué una jugada no es la mejor.
- Detección de amenazas del oponente: `teacher threats <fen>`.
- Sistema de pistas graduado: `teacher hint <fen> 1|2|3` (tema, pieza, jugada).
- Modo de juego contra un motor debilitado (instancia separada) y opción `--opponent maia` para jugar contra Maia-1500 (requiere lc0).
- Análisis de variantes PGN con `--variations` y modo `--adaptive` experimental que dedica más tiempo a posiciones tácticas.
- Importación de partidas recientes de Lichess como PGN (único paso online del producto).
- Análisis de patrones recurrentes: `teacher patterns games.pgn` agrupa causas verificadas detrás de jugadas débiles.
- Ejercicios de práctica: `teacher drill games.pgn --labels missed_mate` y `teacher drill-queue games.pgn`.
- Funcionamiento completamente offline; sin LLM ni generación libre.

## Casos de uso

- Revisión de partidas propias: `teacher review game.pgn` etiqueta cada jugada y explica los errores con hechos verificados (pieza colgada, mate forzado, etc.), útil para jugadores que quieren entender por qué perdieron una posición sin depender de un análisis opaco.
- Entrenamiento de táctica dirigido: `teacher drill games.pgn --labels missed_mate` extrae de las propias partidas las posiciones donde se dejó escapar un mate, generando un conjunto de ejercicios personalizado.
- Estudio de patrones de error: `teacher patterns games.pgn` agrupa las causas recurrentes detrás de las jugadas débiles, permitiendo identificar debilidades sistemáticas (por ejemplo, debilidad de última fila o estructura de peones) a lo largo de muchas partidas.
- Análisis de variantes y líneas alternativas: con `--variations`, el sistema etiqueta las variantes PGN como candidatas de calidad, útil para revisar análisis propios o de terceros.
- Integración en pipelines de análisis: al ser un paquete Python instalable con `pip install .`, puede invocarse desde scripts o CI para procesar lotes de PGN y generar informes reproducibles sin conexión.
- Enseñanza y tutoría: `teacher why-not <fen> <move>` y `teacher hint <fen>` permiten construir sesiones interactivas donde el alumno propone jugadas y recibe explicaciones basadas en hechos del motor.
- Juego de práctica: `teacher play` y `teacher play --opponent maia` permiten entrenar contra un motor debilitado o contra Maia-1500 (comportamiento más humano, requiere lc0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión de etiquetado ni comparativas cuantitativas con otras herramientas; la model card menciona que las etiquetas decisivas son estables en cualquier build de Stockfish y que las jugadas tranquilas cerca del umbral de imprecisión pueden variar según la build del motor.

## Requisitos de hardware

- No requiere GPU: el paquete Python y Stockfish son CPU-only.
- Requiere el binario de Stockfish instalado en la máquina (Ubuntu: `sudo apt-get install stockfish`; macOS: `brew install stockfish`; Windows: build oficial desde stockfishchess.org).
- Localización del binario: variable de entorno `STOCKFISH_PATH`, o `stockfish` en el `PATH`; si no se encuentra, falla con un mensaje claro.
- Para el oponente Maia (`--opponent maia`) se necesita además lc0.
- Despliegue: instalación local con `pip install .` (sdist/wheel) o `pip install -e ".[dev]"` para desarrollo; no hay opciones de despliegue en servidor (vLLM, TGI, Ollama, llama.cpp) porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del tiempo de análisis configurado en Stockfish y de la CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otras herramientas de enseñanza de ajedrez ni con modelos de lenguaje especializados en ajedrez.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones abiertas; las explicaciones son plantillas rellenas con hechos del motor.
- Las etiquetas de jugadas tranquilas cerca del umbral de imprecisión (5 puntos porcentuales de win%) pueden variar según la build de Stockfish utilizada.
- Las probabilidades de victoria dependen de la estimación WDL del motor cuando la build la ofrece (`UCI_ShowWDL`); en builds antiguas o sin esa opción se usa la sigmoide de Lichess, lo que puede cambiar la valoración de finales de fortaleza o de alfiles de distinto color.
- El modo `--adaptive` está marcado como experimental.
- La importación de partidas de Lichess (`teacher import lichess <user>`) es el único paso online del producto; el resto funciona offline.
- Licencia no disponible en la información proporcionada: debe verificarse antes de cualquier uso comercial o redistribución.
- Idiomas soportados no disponibles: la model card está en inglés y no se documenta soporte multilingüe.
- Requiere instalar y mantener un binario externo de Stockfish; sin él la herramienta no funciona.

## Enlaces

- Hugging Face: https://huggingface.co/bravesigma/stockfish-teacher
- Repositorio GitHub: https://github.com/librewolfsigma/stockfish-teacher
- Stockfish (motor): https://stockfishchess.org/
- Descargas de Stockfish: https://stockfishchess.org/download/
- Documentación de taxonomía (referenciada en la model card): `docs/TAXONOMY.md` dentro del repositorio
- Checklist de release (referenciada en la model card): `docs/RELEASE_CHECKLIST.md` dentro del repositorio
