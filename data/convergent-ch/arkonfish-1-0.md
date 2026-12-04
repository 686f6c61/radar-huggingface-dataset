# Convergent-ch/Arkonfish-1.0

## Resumen

Arkonfish 1.0 es un motor de ajedrez derivado de Stockfish 19, publicado por el desarrollador Convergent. No es un modelo de lenguaje ni una red neuronal generativa: es una compilación modificada del motor Stockfish que introduce un estilo de juego en dos fases. La fuerza de juego, la búsqueda, la evaluación y la red NNUE (`nn-1a298aa575a0.nnue`) son exactamente las de Stockfish 19; el autor solo modificó unas 50 líneas para añadir la lógica de estilo, tres opciones UCI y el nombre del motor.

La innovación es puramente de comportamiento: mientras la posición está equilibrada, el motor juega de forma defensiva; cuando la puntuación de la raíz supera un umbral (por defecto 150 centipeones, aproximadamente 1,5 peones), entra en una fase agresiva en la que duplica el término de optimismo interno y penaliza las tablas por repetición o por la regla de los cincuenta movimientos. El resultado es un motor que busca ganar de forma activa cuando tiene ventaja, en lugar de conformarse con tablas.

Es relevante para quienes quieran un motor con perfil de juego más agresivo sin renunciar a la fuerza de Stockfish, y para desarrolladores interesados en modificar la lógica interna de un motor UCI. El repositorio ocupa 0,2 GB e incluye el binario para Windows x64, el código fuente completo y el parche contra Stockfish 19.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de ajedrez Stockfish 19 (búsqueda alfa-beta con poda selectiva y evaluación NNUE) |
| Parámetros totales | No disponible (red NNUE `nn-1a298aa575a0.nnue`, sin recuento publicado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (interfaz UCI, sin procesamiento de lenguaje natural) |
| Licencia | GPL-3.0 |
| Formato de pesos | Red NNUE embebida en el ejecutable; fuente en tar.gz y parche en formato diff |

## Arquitectura y entrenamiento

Arkonfish hereda íntegramente la arquitectura de Stockfish 19: búsqueda alfa-beta con poda y reducciones selectivas, tablas de transposición, y evaluación mediante una red neuronal eficiente (NNUE) que se actualiza incrementalmente. La red `nn-1a298aa575a0.nnue` es la de Stockfish 19 sin cambios, con SHA-256 `1a298aa575a085434d29027978dc36867fe9c5bcea9376654b7a8eba1e52dfc2`. No hay entrenamiento propio: toda la fuerza proviene del trabajo del proyecto Stockfish.

La modificación de Convergent afecta al término de optimismo que Stockfish mantiene para el bando que mueve, calculado a partir de las puntuaciones de iteraciones anteriores de la búsqueda. En la fase defensiva (por defecto) el optimismo se reduce a la mitad y se baja 15 unidades internas. En la fase agresiva, que se activa cuando la puntuación de la raíz alcanza `Aggro Threshold` (150 por defecto) o al menos la mitad de ese valor a partir del ply 60 (jugada 30), el optimismo se duplica y se sube 40 unidades. Además, las tablas por repetición o por la regla de los cincuenta movimientos dentro de la búsqueda se contabilizan como una pérdida de `Aggro Contempt` (30 por defecto), lo que empuja al motor a evitar tablas y jugar a ganar.

## Capacidades

- Juego de ajedrez completo mediante protocolo UCI, compatible con cualquier GUI de ajedrez (Arena, Cute Chess, BanksiaGUI, En Croissant y otras).
- Estilo de juego en dos fases: defensivo en posiciones equilibradas y agresivo cuando obtiene ventaja.
- Control del estilo mediante tres opciones UCI: `Arkonfish Style` (booleano, por defecto true), `Aggro Threshold` (30 a 1000, por defecto 150) y `Aggro Contempt` (0 a 200, por defecto 30).
- Todas las opciones estándar de Stockfish funcionan con normalidad: Threads, Hash, MultiPV, Syzygy y demás.
- Red NNUE embebida en el ejecutable, sin necesidad de ficheros adicionales.
- Sin capacidades de lenguaje natural, visión, tool calling ni razonamiento multi-paso: es exclusivamente un motor de ajedrez.

## Casos de uso

- Análisis de partidas con perfil agresivo: un jugador puede usar Arkonfish para estudiar cómo se ataca una posición ventajosa, ya que el motor prioriza la victoria sobre la tablas cuando tiene ventaja.
- Entrenamiento de repertorio de ataque: con `Aggro Threshold` bajo (por ejemplo 50), el motor entra antes en fase agresiva y sirve para explorar ideas ofensivas en aperturas y medios juegos.
- Motor de análisis en GUI de ajedrez: se integra como cualquier motor UCI en Arena o Cute Chess, con la ventaja de que el binario es autónomo y no requiere ficheros externos.
- Pruebas de motores y torneos internos: la opción `Arkonfish Style=false` recupera la búsqueda normal de Stockfish 19, lo que permite comparar el efecto del parche en el mismo binario.
- Desarrollo e investigación sobre motores de ajedrez: el parche contra Stockfish 19 y el código fuente completo permiten estudiar cómo modificar el término de optimismo y la gestión de tablas en la búsqueda.
- Despliegue en Windows x64 con CPU moderna: al estar compilado para `x86-64-bmi2`, funciona en cualquier CPU Intel desde Haswell (2013) o AMD Ryzen, sin GPU.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Arkonfish 1.0 vs Stockfish 19, mismas opciones, 0,1 s por jugada, 20 partidas (10 aperturas equilibradas, ambos colores) | 10 : 10 (2 victorias, 16 tablas, 2 derrotas); diferencia Elo 0, intervalo del 95 % de −71 a +71 |
| Arkonfish 1.0 (4 hilos, 128 MB de hash) vs Arkonium 2.0 Lightning, 0,1 s por jugada, 20 partidas | 19,5 : 0,5 |
| `bench` (1 hilo, 16 MB de hash) | 2.495.082 nodos, aproximadamente 1,06 millones de nodos por segundo |

El autor advierte que son pruebas cortas, no una lista de clasificación. En esta muestra el parche de estilo no costó fuerza medible frente a Stockfish 19, pero 20 partidas no detectan diferencias pequeñas y no hay evidencia de que Arkonfish sea más fuerte que Stockfish 19. El cambio de estilo en sí (con qué frecuencia y con qué antelación ataca) no se midió por separado.

## Requisitos de hardware

- No requiere GPU: es un motor de CPU.
- El binario `arkonfish-1.0.exe` está compilado para `x86-64-bmi2`, por lo que necesita una CPU con BMI2: Intel desde Haswell (2013) o AMD Ryzen.
- En AMD Zen 1 y Zen 2 la instrucción `pext` es lenta; para esas CPU hay que compilar `x86-64-avx2` desde el código fuente.
- Memoria: configurable mediante la opción Hash (128 MB en la prueba del autor); el `bench` usa 16 MB.
- Hilos: configurable mediante la opción Threads (4 hilos en la prueba del autor).
- Despliegue: ejecutable para Windows x64 que se añade a cualquier GUI de ajedrez compatible con UCI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor de ajedrez.
- Rendimiento: aproximadamente 1,06 millones de nodos por segundo en el `bench` con 1 hilo y 16 MB de hash.

## Comparativa con modelos similares

| Motor | Base | Estilo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arkonfish 1.0 | Stockfish 19 | Dos fases: defensivo y agresivo | GPL-3.0 | Binario Windows x64 y código fuente |
| Stockfish 19 | Propio | Equilibrado, sin modificación de estilo | GPL-3.0 | Código fuente y binarios para múltiples plataformas |
| Arkonium 2.0 Lightning | No disponible en la información proporcionada | No disponible | No disponible | No disponible en la información proporcionada |

Stockfish 19 es la referencia directa: misma búsqueda, misma red NNUE y misma fuerza, sin la lógica de estilo. Arkonium 2.0 Lightning solo aparece como rival en una prueba de 20 partidas (19,5 : 0,5 a favor de Arkonfish), sin datos públicos sobre su arquitectura o licencia en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no procesa imágenes ni audio.
- El estilo agresivo puede llevar a decisiones arriesgadas en posiciones donde la tablas era el resultado más seguro; `Aggro Contempt` penaliza las tablas dentro de la búsqueda.
- La evidencia de rendimiento es muy limitada: 20 partidas no permiten detectar diferencias pequeñas de fuerza, y no hay evidencia de que sea más fuerte que Stockfish 19.
- El binario solo funciona en Windows x64 con BMI2; en AMD Zen 1 y Zen 2 el rendimiento con `pext` es deficiente y requiere recompilar.
- La licencia GPL-3.0 obliga a distribuir el código fuente de cualquier versión modificada y a mantener la misma licencia; no es apta para productos propietarios que no liberen el código.
- No es una versión oficial de Stockfish ni está afiliado al proyecto Stockfish.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- No se han publicado datos sobre sesgos (no aplica) ni sobre comportamiento en posiciones de tablas teóricas más allá de la penalización configurada.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Arkonfish-1.0
- Proyecto Stockfish (referencia del código base): no disponible en la información proporcionada
- Partidas de las pruebas: carpeta `results/` del repositorio
- Código fuente: `source/arkonfish-1.0-source.tar.gz` en el repositorio
- Parche contra Stockfish 19: `source/arkonfish-1.0.patch` en el repositorio
- Red NNUE: `source/nn-1a298aa575a0.nnue` en el repositorio
