# bravesigma/stockfish-teacher

## Resumen

`bravesigma/stockfish-teacher` es un repositorio de Hugging Face que, a pesar de su identificador y su ubicación en la plataforma, no contiene un modelo de lenguaje. Se trata de una herramienta de enseñanza de ajedrez escrita en Python que revisa partidas con el motor Stockfish a plena potencia y explica cada jugada en lenguaje natural. La explicación no la genera un LLM: cada frase se compone a partir de plantillas rellenadas con hechos verificados extraídos del tablero mediante `python-chess` y detectores de características (piezas colgadas, horquillas, clavadas, ataques descubiertos, amenazas de mate, debilidades de la última fila, estructura de peones y ocho detectores posicionales para jugadas tranquilas).

El proyecto funciona completamente offline: Stockfish se ejecuta como un proceso externo sin modificar que se comunica por UCI, de modo que el rendimiento del motor no depende de Python. La versión documentada es la 0.8.0, con sdist y wheel que pasan `twine check` sin advertencias. No hay pesos, ni arquitectura de red neuronal, ni tokenizador, ni ventana de contexto: el tamaño del repositorio es de 0.0 GB.

Por tanto, esta ficha describe un artefacto de software de análisis ajedrecístico y no un modelo de IA generativa. Los campos habituales de una ficha de modelo (parámetros, contexto, cuantización, benchmarks de LLM) no son aplicables y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: herramienta Python con motor Stockfish externo (UCI) y `python-chess` para las reglas; generación de texto por plantillas, sin red neuronal |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las plantillas y la salida de ejemplo están en inglés) |
| Licencia | No disponible |
| Formato de pesos | No aplica (paquete Python: sdist y wheel; el binario de Stockfish se instala aparte) |

## Arquitectura y entrenamiento

No hay entrenamiento ni modelo entrenado. La arquitectura del sistema es una canalización determinista: Stockfish como proceso UCI externo sin modificar, `python-chess` para todas las reglas del ajedrez (ataques, clavadas, mate, etc.) y un conjunto de detectores de características que emiten objetos `Fact` (pieza colgada, horquilla, clavada, ataque descubierto, amenaza de mate, debilidad de última fila, estructura de peones y ocho detectores posicionales para jugadas tranquilas). El módulo `explain.py` convierte hechos y líneas del motor en texto mediante `templates.py`, sin generación libre.

Cada hecho lleva asociada una secuencia de jugadas reproducible que sirve como prueba, lo que elimina la posibilidad de alucinación en las explicaciones. Desde la versión 0.4.0, las probabilidades de victoria provienen de la estimación WDL del propio motor cuando la compilación ofrece `UCI_ShowWDL`, de modo que finales de fortaleza y de alfiles de distinto color ya no aparecen como "70% ganador" sobre una línea de +2 peones; las cachés antiguas y los motores sin esa opción conservan la sigmoide de Lichess. Los umbrales de etiquetado están alineados con Lichess: una imprecisión empieza en una pérdida de 5 puntos porcentuales de probabilidad de victoria.

## Capacidades

- Revisión de partidas en formato PGN con etiquetado de cada jugada (best, good, inaccuracy, blunder) y explicación de los errores.
- Explicación en lenguaje natural de por qué una jugada es buena, mala u óptima, mediante hechos verificados y reproducibles.
- Respuesta a preguntas de seguimiento del tipo "¿por qué no Nf3?" con el comando `teacher why-not <fen> <move>`.
- Detección de amenazas del oponente con `teacher threats <fen>`.
- Sistema de pistas graduadas en tres niveles (tema, pieza, jugada) con `teacher hint <fen> 1|2|3`.
- Análisis de variantes del PGN como etiquetas de calidad candidatas mediante `--variations`.
- Modo adaptativo experimental que asigna más tiempo a posiciones tácticas con `--adaptive`.
- Identificación de patrones recurrentes detrás de jugadas débiles con `teacher patterns games.pgn`.
- Ejercicios de entrenamiento filtrados por etiqueta, por ejemplo `teacher drill games.pgn --labels missed_mate`, y cola de posiciones prioritarias con `teacher drill-queue`.
- Auditoría de confianza con suelo del 80% por tipo de hecho, con código de salida 1 si no se alcanza, mediante `teacher confidence`.
- Juego contra un motor debilitado en una instancia separada (`teacher play`) o contra Maia-1500, de comportamiento más humano, que requiere lc0 (`teacher play --opponent maia`).
- Importación de partidas recientes de Lichess como PGN, el único paso que requiere conexión a internet.

## Casos de uso

- Revisión automática de partidas propias: un jugador carga su PGN y obtiene, jugada a jugada, la etiqueta de calidad y la explicación del error con la línea concreta que lo demuestra; encaja en el flujo de mejora porque cada afirmación es verificable.
- Entrenamiento táctico dirigido: `teacher drill` con filtros como `missed_mate` genera sesiones centradas en los tipos de error que el jugador comete, y `drill-queue` produce las posiciones prioritarias del día en formato FEN sin interactividad.
- Análisis de patrones de debilidad a lo largo de un histórico: `teacher patterns` agrega las causas verificadas recurrentes en un conjunto de partidas, útil para preparadores que quieren identificar sesgos sistemáticos del alumno.
- Docencia y arbitraje explicativo: la salida de ejemplo para `3... Nf6??` describe el mate forzado, la pieza atacada y la clavada contra el rey, lo que permite justificar una evaluación ante un tercero con la secuencia de jugadas como prueba.
- Integración en pipelines de CI: el repositorio incluye un flujo de GitHub Actions y el comando `teacher confidence` devuelve código de salida 1 por debajo del suelo del 80%, lo que permite usarlo como puerta de calidad en un proyecto de análisis ajedrecístico.
- Despliegue offline en entornos sin red: al no usar LLM ni internet dentro del producto, puede ejecutarse en máquinas aisladas con el binario de Stockfish instalado localmente, algo relevante en aulas o competiciones con conectividad restringida.
- Práctica con oponente ajustado: `teacher play --opponent maia` permite enfrentarse a Maia-1500, de comportamiento más humano que un motor debilitado, para entrenar la toma de decisiones en condiciones realistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas comparativas de precisión, latencia ni throughput; únicamente documenta que las dos etiquetas decisivas del ejemplo (`Nf6??` como blunder y `Qxf7#` como best) son estables en cualquier compilación de Stockfish, mientras que las jugadas tranquilas cercanas al umbral de imprecisión pueden cambiar según la compilación del motor.

## Requisitos de hardware

- No requiere GPU: todo el cómputo pesado lo realiza el proceso de Stockfish, que es un motor de CPU.
- Requiere el binario de Stockfish instalado por plataforma: paquete `stockfish` en Ubuntu, `brew install stockfish` en macOS, o la compilación oficial de Windows desde stockfishchess.org (por ejemplo, `stockfish-windows-x86-64-avx2.zip`).
- El binario se localiza primero por la variable de entorno `STOCKFISH_PATH`, después por `stockfish` en el `PATH`; si no aparece, el programa falla con un mensaje que apunta a la página de descargas.
- El modo `--opponent maia` requiere además lc0 instalado.
- Despliegue como paquete Python en un entorno virtual (`pip install .` instala el comando `teacher`) o como módulo (`python -m teacher.cli`), con instalación editable y extras de desarrollo mediante `pip install -e ".[dev]"`.
- Latencia y throughput: no disponibles; dependen de la compilación de Stockfish, del tiempo de análisis configurado y del hardware de CPU.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras herramientas comparables de enseñanza de ajedrez, ni métricas que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, sino que ensambla frases desde plantillas, por lo que su expresividad está acotada al conjunto de hechos y plantillas implementados.
- El etiquetado de jugadas tranquilas cercanas al umbral de imprecisión puede variar entre compilaciones de Stockfish; solo las etiquetas decisivas del ejemplo se declaran estables.
- Las probabilidades de victoria dependen de que la compilación del motor ofrezca `UCI_ShowWDL`; sin esa opción se usa la sigmoide de Lichess y los finales de fortaleza o de alfiles de distinto color pueden quedar mal caracterizados.
- El modo `--adaptive` está marcado como experimental.
- La importación desde Lichess es el único paso que requiere conexión; el resto del producto funciona offline, pero depende de la disponibilidad y del binario de Stockfish instalado aparte.
- Licencia no disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Idiomas soportados no disponibles; la salida de ejemplo y las plantillas mostradas están en inglés.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que el artefacto publicado no incluye los pesos ni el código completo; la fuente principal parece ser el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/bravesigma/stockfish-teacher
- Repositorio GitHub: https://github.com/librewolfsigma/stockfish-teacher
- Flujo de CI: https://github.com/librewolfsigma/stockfish-teacher/actions/workflows/ci.yml
- Lista de publicación: https://github.com/librewolfsigma/stockfish-teacher/blob/main/docs/RELEASE_CHECKLIST.md
- Stockfish: https://stockfishchess.org/
- Descargas de Stockfish: https://stockfishchess.org/download/
