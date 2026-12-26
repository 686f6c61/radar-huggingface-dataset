# Eeppa/AlphaFork_V1

## Resumen

AlphaFork V1 es un motor de ajedrez en C++ con evaluación basada en una red neuronal NNUE, desarrollado por el usuario Eeppa y publicado con licencia MIT. No es un modelo de lenguaje: es un sistema de ajedrez completo que incluye búsqueda alfa-beta con múltiples técnicas de poda y una red cuantizada de arquitectura `(768 -> 256) × 2 -> 1`. Su objetivo es ofrecer un motor limpio de dependencias GPL (sin código de Stockfish ni tablas PeSTO) y optimizado para hardware modesto y WebAssembly.

La relevancia actual del proyecto radica en su enfoque de "clean-room" y su portabilidad: el archivo comprimido completo ocupa unos 2,3 MB, los pesos NNUE (`alphafork-stage1.afnn`) pesan alrededor de 395 KB y el motor alcanza entre 1,8 y 2,0 millones de nodos por segundo en WebAssembly con SIMD128 incluso en portátiles antiguos. Incluye además un playground web sin dependencias para jugar contra el motor o enfrentarlo a sí mismo.

La versión publicada es la "Stage-1 WDL Base": la red se entrenó únicamente con resultados de victoria, tablas y derrota (WDL) sobre 2,1 millones de posiciones extraídas de 183 000 partidas de ajedrecistas con 2000+ Elo. El autor anuncia una v2 (Stage-2) con ajuste fino a centipeones y WDL, pero todavía no está disponible. El repo de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, con tamaño de repositorio de 0,0 GB (los artefactos se distribuyen mediante un archivo zip).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE cuantizada `(768 -> 256) × 2 perspectivas -> 1`, con ClippedReLU y acumuladores int16 incrementales |
| Parametros totales | No disponible de forma explicita; la red tiene 768 entradas, dos ramas ocultas de 256 neuronas y 1 salida |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado es el tablero de ajedrez) |
| Tipos de cuantizacion | Inferencia cuantizada int16/int8 con paridad entre SIMD |
| Idiomas soportados | No disponible (protocolo UCI y notacion ajedrecistica PGN) |
| Licencia | MIT |
| Formato de pesos | NNUE propietario `.afnn` (alphafork-stage1.afnn, ~395 KB); archivo de aperturas `.afbk`; binario WASM; ejecutable nativo C++17 |

## Arquitectura y entrenamiento

La parte evaluativa del motor es una NNUE con arquitectura `(768 -> 256) × 2 perspectivas -> 1` cuantizada a int16/int8. Cada perspectiva corresponde al lado a mover y el acumulador se actualiza de forma incremental en `make_move`/`unmake_move`, lo que permite reutilizar gran parte del cálculo de la evaluación entre posiciones hijas. La inferencia cuantizada es bit-identica entre las rutas SIMD AVX2, NEON, SSE2, Wasm `v128` y escalares. La búsqueda combina profundización iterativa, aspiration windows, PVS fail-soft, tabla de transposición, poda por movimiento nulo, LMR, futility, LMP, razoring, extensiones de jaque, búsqueda de quiescencia con SEE y delta pruning, MVV-LVA, killer moves y heurísticas de historia.

El entrenamiento Stage-1 se realizó con 2,1 millones de posiciones tranquilas extraídas de 183 000 partidas entre jugadores con 2000+ Elo, usando etiquetas puras Win/Draw/Loss. El proyecto incluye además un libro de aperturas (`alphafork-book.afbk`) con 8.200 entradas. Los conjuntos de datos objetivo del pipeline son `angeluriot/chess_games` (MIT), `BBSRguy/Oden-worldchess` (MIT) y la Lichess Open Database (CC0). No se documenta uso de RLHF, DPO ni entrenamiento por refuerzo clásico, pese a que el tag de pipeline sea `reinforcement-learning`. El autor advierte de un rasgo idiosincrásico de esta versión: al entrenarse solo con WDL y no con centipeones, el motor juega de forma agresiva y caótica, con sacrificios de torre cuando va por detrás.

## Capacidades

- Juego de ajedrez completo mediante protocolo UCI, con generador de movimientos bitboard en C++17.
- Evaluación posicional extremadamente ligera (~395 KB de pesos) orientada a hardware de baja gama.
- Búsqueda con profundización iterativa y todas las optimizaciones habituales en motores de fuerza intermedia.
- Soporte de libro de aperturas de 8.200 entradas.
- Inferencia cuantizada int16/int8 portable entre AVX2, NEON, SSE2, Wasm SIMD128 y modo escalar.
- Ejecución en navegador mediante WebAssembly SIMD, con playground HTML/JS/CSS incluido.
- Juego motor contra motor y exportación a PGN.
- Interfaz UCI para integrarse en GUIs de ajedrez y runs externos (`match_uci.py`).
- No dispone de capacidad de lenguaje natural, visión, razonamiento simbólico general, tool calling ni agentes multi-paso. No es un modelo generativo en el sentido usual.

## Casos de uso

- Desarrollo y pruebas de motores de ajedrez: proyecto de referencia MIT y clean-room para estudiar implementaciones NNUE y planificar búsqueda alfa-beta sin contaminación GPL.
- Análisis y partidas en GUI de ajedrez: mediante el protocolo UCI, se puede cargar AlphaFork como motor en herramientas como Arena o CuteChess para análisis de partidas y sparring.
- Demostraciones web: el playground incluido permite levantar un sitio estático (`python -m http.server 8080`) y jugar contra el motor o ver partidas AlphaFork vs. AlphaFork sin servidor backend.
- Aplicaciones educativas: por su tamaño reducido y su uso de SIMD, es útil en cursos de optimización de C++, bitboards, neuronal evaluación incremental y WASM con SIMD128.
- Benchmarks de SIMD: la paridad bit-identica entre AVX2, NEON, SSE2 y Wasm permite usarlo como caso de prueba comparativo de rendimiento de multiplicaciones matriciales cuantizadas.
- Torneos locales de ajedrez con hardware modesto: al alcanzar ~1,8-2,0 Mnps en navegador, puede ejecutarse en Raspberry Pi o portatiles antiguos como sparring partner de jugadores de club.
- Investigación sobre entrenamiento por resultados WDL: el pipeline en `training/` (afboard.py, extractores y trainers Stage-1/Stage-2) sirve como experimento reproducible de entrenamiento NNUE sin dependencias GPL.
- Integración en bots de partidas online: al exponer UCI, puede conectarse a clientes que requieran un motor ligero sin binarios pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que la versión v2 aspira a superar 2400 Elo, lo que sugiere que v1 estaría por debajo de esa cifra, pero no se ofrecen números concretos de Elo, MMLU ni otros estándares.

Los únicos datos de rendimiento explícitos en la model card son:

| Metrica | Valor |
|---|---|
| Velocidad de búsqueda (navegador, WASM SIMD) | ~1,8 - 2,0 M nodos/s |
| Tamaño del archivo de pesos (`.afnn`) | ~395 KB |
| Tamaño del paquete comprimido | ~2,3 MB |
| Posiciones de entrenamiento Stage-1 | 2,1 millones |
| Partidas fuente | 183 000 (2000+ Elo) |
| Entradas del libro de aperturas | 8 200 |

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; motor CPU-only. Los pesos ocupan ~395 KB y caben en cualquier caché L2/L3.
- GPU recomendadas: no aplica.
- CPU objetivo: portátiles antiguos y arquitecturas ARM sin AVX2; el motor soporta AVX2, NEON, SSE2 y Wasm SIMD128.
- ¿Cabe en consumer GPU? No es aplicable; no usa GPU.
- Opciones de despliegue: ejecución nativa C++ (`make` + `./alphafork`), binario WebAssembly con SIMD128 servido como estático (`python -m http.server 8080`), e interfaz UCI para GUIs de ajedrez y runners externos.
- Latencia y throughput estimados: en WebAssembly SIMD se reportan 1,8-2,0 millones de nodos por segundo; en nativo debería ser igual o superior, aunque no se documenta la cifra exacta.
- En ARM (Raspberry Pi, NEON) el motor debería funcionar con paralelismo SIMD equivalente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Motor / modelo | Tipo | Licencia | Tamaño | Rendimiento documentado | Notas |
|---|---|---|---|---|---|
| AlphaFork V1 | Motor ajedrez C++ + NNUE cuantizada | MIT | ~395 KB pesos; ~2,3 MB zip | ~1,8-2,0 Mnps en Wasm SIMD | Clean-room, sin código Stockfish |
| Stockfish (NNUE) | Motor ajedrez C++ + NNUE | GPLv3 | NNUE de cientos de MB en versiones recientes | Muy superior a 2400 Elo | Referencia actual; AlphaFork evita cualquier dependencia GPL |
| Lichess-bot / Leela Chess Zero | Motores ajedrez | GPL y otros | Variable | Muy alto, requiere GPU en Lc0 | Lc0 usa redes ResNet; AlphaFork es CPU-only |
| No disponible | — | — | — | — | No se dispone de comparativas oficiales con otros motores ligeros tipo Maia o Stockfish Lite |

## Limitaciones y advertencias

- Esta es la versión "v1 Stage-1 WDL Base": el autor indica que v2 (Stage-2, con ajuste a centipeones) está en entrenamiento, por lo que v1 tiene fuerza subóptima en finales.
- Al entrenarse solo con etiquetas WDL, el estilo de juego es agresivo y caótico, con sacrificios dudosos cuando va por detrás; no es apropiado como sparring conservador.
- No se han publicado resultados de Elo, benchmarks ni evaluación con partidas controladas, lo que impide compararlo con objetividad.
- El repositorio de Hugging Face no incluye los pesos en su árbol de archivos (tamaño 0,0 GB): hay que descargar el zip desde la pestaña Files and versions.
- Licencia MIT del propio proyecto; el autor afirma que no incorpora código GPL, pero el playground incluye `chess.js` con licencia BSD-2-Clause, que hay que respetar en redistribuciones.
- No dispone de idiomas Humanos, natural language ni API de tool calling: cualquier integración conversacional debe hacerse con un sistema externo que traduzca.
- No se han divulgado detalles sobre sesgos de entrenamiento ni sobre la calidad de las etiquetas WDL (¿desde la perspectiva del motor, de la partida, filtrado de blunders?); pueden afectar a la fiabilidad posicional.
- No es un motor de fuerza profesional equivalente a Stockfish o Lc0; su valor está en el enfoque clean-room, la portabilidad y la ligereza.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Eeppa/AlphaFork_V1
- Repositorio / archivos: descargar el zip desde la pestaña Files and versions de la página anterior.
- Conjunto de datos angeluriot/chess_games: https://huggingface.co/datasets/angeluriot/chess_games
- Conjunto de datos BBSRguy/Oden-worldchess: https://huggingface.co/datasets/BBSRguy/Oden-worldchess
- Lichess Open Database: https://database.lichess.org/
- Otros modelos del autor mencionados: TinyBuddy-80K, TinyBuddy-500K y TinyBuddy-30M (disponibles bajo el perfil de Eeppa en Hugging Face).
- No se han encontrado papers, blogs, demos ni repositorios externos adicionales en la información disponible.
