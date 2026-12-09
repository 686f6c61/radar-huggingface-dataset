# brandonlanexyz/Dualist-Hyper-v2.1

## Resumen

Dualist-Hyper-v2.1 es un motor de inteligencia artificial para el juego de Othello (Reversi) desarrollado por el usuario brandonlanexyz. No es un modelo de lenguaje: combina una red neuronal convolucional de 20,2 millones de parametros con un motor de busqueda en C++20 optimizado con instrucciones AVX2/BMI2 y una tabla de evaluacion de patrones entrenada desde cero. El objetivo es jugar a Othello a nivel competitivo con latencias muy bajas, y su interes radica en que demuestra que una red neuronal pequena combinada con una busqueda altamente optimizada puede plantar cara a motores clasicos consolidados como Egaroucid.

La arquitectura neuronal, denominada DualistNetHyper, es una ResNet de 16 bloques con 256 canales, modulos Squeeze-and-Excitation y modulacion FiLM, que recibe dos flujos de entrada (espacial y escalar) y produce politica, puntuacion esperada, logits win/draw/loss y una distribucion de diferencias de discos. El motor C++ implementa busqueda minimax con Negascout, YBWC, Lazy SMP, tablas de transposicion compartidas y resolucion exacta de finales, todo con actualizaciones incrementales de patrones SIMD.

El modelo se publica con licencia GPL-3.0, pesa 0,3 GB en el repositorio y esta pensado para integracion mediante un puente DLL desde Python. Su relevancia actual es la de un caso de estudio de ingenieria de rendimiento en IA de juegos: consigue un 51,50% de victorias contra Egaroucid nivel 11 a tiempo igualado y un 45,00% contra nivel 17, con un consumo de recursos modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Stream FiLM-SE-ResNet (16 bloques, 256 canales) + motor C++20 AVX2/BMI2 con Negascout/YBWC |
| Parametros totales | 20.234.374 (red neuronal); el motor de busqueda no tiene parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (tablero de 8x8, 64 casillas + ranura PASS) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos safetensors y ONNX fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors, ONNX (fp32), tabla de patrones binaria `.egev2` |

## Arquitectura y entrenamiento

La red neuronal recibe un flujo espacial de forma `[B, 16, 8, 8]` que codifica bitboards de jugador, oponente y casillas vacias, movimientos legales, fronteras, discos incondicionalmente estables, mascaras de paridad por cuadrante y planos de esquinas y bordes. Un segundo flujo escalar de 32 dimensiones aporta 16 escalares de patron, fase de partida, movilidad, recuento de discos, estabilidad y paridad. El backbone es una ResNet de 16 bloques con 256 canales, modulos Squeeze-and-Excitation con factor de reduccion 4 y capas FiLM cada cuatro bloques, condicionadas por un MLP de patrones de 128 dimensiones. Las salidas son log-probabilidades de politica enmascaradas sobre 65 posiciones (64 casillas mas PASS), puntuacion esperada en el rango [-64, +64], logits win/draw/loss y una distribucion de 129 bins de diferencia de discos. El checkpoint publicado corresponde al paso 15700, con 4780 partidas jugadas y pesos EMA.

El motor de busqueda se entreno estrictamente desde cero mediante Sparse AdaGrad sin bloqueos con 8 hilos y particionado por fases, sobre 88.901.875 estados de tablero, alcanzando un error absoluto medio de validacion de 4,9814 discos en posiciones no vistas del holdout de nivel 11. La version 2.1 introduce actualizaciones incrementales de patrones AVX2 con cuatro registros `__m256i` alineados a 128 bytes, Enhanced Transposition Cutoff en dos pasadas, ordenacion de movimientos de final con cuatro patrones, resolucion exacta SIMD `solve_exact_1..4` con ordenacion de cuadrantes por cuasi-paridad y exclusion de tablas vacias impares. La busqueda usa un pool persistente de hilos de trabajo (1 a 12 hilos, optimo en 6 nucleos fisicos), Lazy SMP hibrido con YBWC interior en medio juego, YBWC puro en final exacto, tablas de transposicion compartidas con 65.536 fragmentos y bloqueo por giro (256 MiB y 192 MiB) y tablas locales de final sin bloqueo. La profundizacion iterativa esta gestionada por tiempo con Soft-Stop y Endgame-MPC escalonado.

## Capacidades

- Juego de Othello/Reversi a nivel competitivo con busqueda en tiempo real.
- Evaluacion posicional mediante red neuronal con politica, puntuacion esperada y distribucion de resultados.
- Busqueda exacta de finales hasta 8 casillas vacias mediante `e2_solve_tail`.
- Busqueda con limite de tiempo configurable (`time_limit_ms`) y profundizacion iterativa.
- Paralelizacion multihilo (1 a 12 hilos) con escalado medido de hasta 3,69x.
- Integracion desde Python mediante `bridge_binding.py` y la DLL `egaroucid_bridge.dll`.
- Exportacion a ONNX para inferencia neuronal independiente del motor.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es exclusivamente un motor de juego.

## Casos de uso

- Desarrollo de un motor de Othello para competicion: la combinacion de red y busqueda permite competir contra motores establecidos con latencias de decenas de milisegundos, adecuada para torneos con control de tiempo.
- Analisis de partidas y entrenamiento de jugadores humanos: la salida de politica y la puntuacion esperada permiten evaluar posiciones y sugerir movimientos con una estimacion de diferencia final de discos.
- Benchmarking de tecnicas de busqueda: el codigo C++ con YBWC, Lazy SMP, ETC y Endgame-MPC sirve como banco de pruebas reproducible para comparar estrategias de paralelizacion.
- Investigacion en aprendizaje por refuerzo aplicado a juegos: el pipeline de entrenamiento desde cero con Sparse AdaGrad sobre 88,9 millones de estados documenta una metodologia completa de entrenamiento de evaluadores.
- Integracion en aplicaciones educativas o ludicas: mediante el puente Python y la DLL es posible incorporar un oponente de alto nivel en aplicaciones de escritorio con recursos modestos.
- Generacion de datos sinteticos de partidas: el motor puede autojugar partidas a alta velocidad (hasta 10,9 a 11,0 millones de nodos por segundo en un solo hilo en medio juego) para producir corpus de entrenamiento o validacion.
- Estudio de optimizacion SIMD: las actualizaciones incrementales AVX2 y la resolucion exacta SIMD son un ejemplo practico de ingenieria de bajo nivel aplicada a IA.

## Benchmarks y rendimiento

Resultados verificados por el autor sin libro de aperturas (`-nobook`), en un i7-8700K de 6 nucleos y 12 hilos.

| Metrica | v2.0 (1 hilo) | v2.1 (multinucleo) | Mejora |
|---|---|---|---|
| XOT-20 Cold TT (d11 + ex21) | 108,75 ms/movimiento | 38,64 ms/movimiento (6 hilos) | 2,81x mas rapido |
| XOT-20 Cold TT (d13 + ex22) | 385,42 ms/movimiento | 107,10 ms/movimiento (6 hilos) | 3,60x mas rapido |
| XOT-20 solo medio juego (d13) | 24,88 ms/movimiento (7,10M NPS) | 10,10 ms/movimiento (6 hilos) | 2,46x mas rapido |
| XOT-20 final exacto (ex22) | 1226,68 ms/movimiento | 333,43 ms/movimiento (6 hilos, YBWC) | 3,68x mas rapido |
| FFO #40-#59 (d13 + ex22) | 18/20 (0,30 regret), 362,0 ms/pos | 18/20 (0,30 regret), 98,2 ms/pos (8 hilos) | 3,69x mas rapido |
| XOT-200 vs Egaroucid Lv11 (tiempo igualado) | no factible a 12 ms | 51,50% victorias (+0,06 discos) a 10,9 ms/movimiento | supera a Lv11 a tiempo igualado |
| XOT vs Egaroucid Lv11 (busqueda profunda) | 55,00% victorias (+0,17 discos, Elo 2095) a 104,0 ms | 62,00% victorias (+1,09 discos, Elo 2145) a 45,3 ms | +7,00% victorias, 2,29x mas rapido |
| XOT-20 vs Egaroucid Lv17 (`-nobook`) | no evaluado | 45,00% victorias (7W/4D/9L, +0,10 discos) a 47,5 ms | 7 victorias y diferencia positiva contra Lv17 |

| Configuracion | Rival | Partidas | Registro | Victorias | Diferencia media | Elo est. | Latencia |
|---|---|---|---|---|---|---|---|
| Tiempo igualado (d13+ex20, 6 hilos, 60 ms) | Egaroucid Lv11 | 200 | 87W/32D/81L | 51,50% | +0,06 | 2070 | 10,9 vs 9,4 ms |
| Profunda (d17+ex23, 6 hilos, 140 ms) | Egaroucid Lv11 | 100 | 52W/20D/28L | 62,00% | +1,09 | 2145 | no disponible |

## Requisitos de hardware

- La red neuronal de 20,2 millones de parametros en fp32 ocupa aproximadamente 80 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo con 4 GB o mas de VRAM, e incluso en CPU.
- El cuello de botella es el motor de busqueda C++: requiere CPU con AVX2 y BMI2. Se ha validado en un Intel i7-8700K de 6 nucleos.
- Configuracion optima de 6 nucleos fisicos; soporta de 1 a 12 hilos.
- Memoria del motor: tablas de transposicion compartidas de 256 MiB y 192 MiB, mas tablas locales por hilo.
- GPU recomendadas: no se especifican; al ser un modelo pequeno, cualquier GPU moderna (RTX 3060 o superior) o incluso CPU es suficiente para la parte neuronal.
- Despliegue: DLL nativa con puente Python (`bridge_binding.py`) y exportacion ONNX para la red. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Rendimiento medido: 10,9 a 11,0 millones de nodos por segundo en un solo hilo en medio juego; latencia de 10,10 ms/movimiento en medio juego con 6 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualist-Hyper-v2.1 | Red + motor de busqueda | 20,2M (red) | FiLM-SE-ResNet + Negascout/YBWC | GPL-3.0 | Hugging Face |
| Egaroucid | Motor clasico | no disponible | Tabla de patrones + busqueda | no disponible | Referencia externa citada en la model card |
| Egaroucid Lv11 / Lv17 | Niveles del motor clasico | no disponible | Evaluacion por patrones | no disponible | Usado como rival en los benchmarks |

No se dispone de datos de parametros, contexto ni licencia de Egaroucid en la informacion proporcionada; la comparativa se limita a los resultados de enfrentamiento directo reportados por el autor.

## Limitaciones y advertencias

- Especifico del dominio: solo juega a Othello/Reversi; no procesa lenguaje, imagenes ni audio.
- Los benchmarks son autoevaluados por el autor y no han sido replicados de forma independiente.
- El rendimiento depende fuertemente del hardware: los resultados se midieron en un i7-8700K con AVX2/BMI2; en CPUs sin estas instrucciones el motor podria no funcionar o degradarse.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribucion de software derivado debe publicarse bajo la misma licencia, lo que puede limitar el uso comercial propietario.
- El repositorio excluye explicitamente los datos de entrenamiento de Egaroucid, los pesos de evaluacion y los libros de aperturas, por lo que no se puede reproducir el entrenamiento completo solo con este paquete.
- No se redistribuyen los conjuntos de datos originales; la reproducibilidad del entrenamiento esta limitada.
- El checkpoint corresponde al paso 15700 con 4780 partidas; no se documenta la convergencia completa ni el numero total de partidas previstas.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no es un modelo generativo de lenguaje.
- El modelo tiene muy poca traccion (35 descargas, 1 like) y no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/brandonlanexyz/Dualist-Hyper-v2.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
