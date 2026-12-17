# jromanghf/gaiachess-networks

## Resumen

GaiaChess NNUE networks es un repositorio de redes neuronales de evaluación (NNUE, *Efficiently Updatable Neural Network*) para el motor de ajedrez UCI GaiaChess, desarrollado por el usuario jromanghf. No se trata de un modelo de lenguaje, sino de un conjunto de evaluadores posicionales especializados en ajedrez que el motor consulta para valorar posiciones durante la búsqueda. El repositorio agrupa cuatro generaciones de arquitectura incompatibles entre sí (T1, T2b, T7 y T9), cada una con su propio formato binario y su propio hash de arquitectura.

La relevancia de este repositorio reside en su enfoque de ingeniería: los ficheros son *append-only* (un fichero publicado nunca se modifica), cada red incluye un pie de integridad de 16 bytes con hash de arquitectura y de contenido, y el motor rechaza explícitamente cualquier red cuya arquitectura no coincida con la esperada. Esto convierte al repositorio en un registro reproducible de la evolución del evaluador, con redes de entre 87 MB y 142 MB por fichero y un tamaño total de 1,3 GB.

Las redes se entrenaron con Bullet (T1) y con entrenadores propios construidos sobre Bullet (T2b, T7 y T9). La generación más reciente, T9, amplía la arquitectura T7 con 67.584 entradas, 192 pilas de salida y tres valores de salida (evaluación más dos valores auxiliares de sesgo de búsqueda).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE (red neuronal de evaluación incremental con *feature transformer* y capas densas/gated), cuatro generaciones: T1, T2b, T7, T9 |
| Parametros totales | No disponible (el repositorio publica tamaños de fichero: 87 MB por fichero en T2b, 113 MB en T7, 142 MB en T9) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (evaluador de posiciones de ajedrez, no modelo de lenguaje) |
| Tipos de cuantizacion | Inferencia entera de extremo a extremo en T7 y T9; filas del *feature transformer* en i8 en T2b, T7 y T9, y en i16 en T2b; no se documentan formatos de cuantizacion adicionales |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el dominio es el ajedrez) |
| Licencia | GPL-3.0 |
| Formato de pesos | Ficheros binarios `.bin` propietarios del motor, con pie de integridad de 16 bytes (hash de arquitectura + hash de contenido) |

## Arquitectura y entrenamiento

Las cuatro generaciones comparten el esquema NNUE: un *feature transformer* que transforma características de la posición en una capa ancha, seguido de capas estrechas que producen un único valor de evaluación. T1 usa 12 *king buckets* × 768 entradas PST más características filtradas de amenazas (~41.000 entradas) hacia una capa de 640, CReLU más producto por pares, 16 → 32 → 1, con 8 *buckets* de salida. T2b añade 64.368 características auxiliares en filas i8 (4.560 pares de peones y 59.808 características de interacción de piezas filtradas), acumuladas en una capa de 1024, SCReLU por pares, 16 → 32 → 1, con 8 *buckets* de salida por material y una cabeza PSQT.

T7 reorganiza las entradas: las características pieza-casilla se indexan por la casilla del rey (plegada a las columnas a–d, 32 casillas) y por si el rival tiene dama, con 45.056 entradas y ambos reyes compartiendo un plano. El *feature transformer* es i8 en todas sus filas, se acumula en una capa de 1024 por perspectiva, producto por pares, 1024 dispersa → 32 → [x², x] → 64 → capa con puerta (32 puertas × 32 valores, h = relu(g)² · v) → 96 → 1, con conexión residual desde la primera capa y 32 pilas de salida elegidas por número de piezas y damas. T9 amplía T7 a 67.584 entradas (tres estados de material pesado por perspectiva) y 192 pilas de salida (número de piezas, damas, disposición de peones y si un bando tiene dos oficiales o más), con tres salidas finales: la evaluación y dos valores auxiliares que estiman cuánto tiende a quedarse corta o pasarse una búsqueda superficial respecto a esa evaluación.

El entrenamiento se realizó con Bullet (T1) y con entrenadores propios derivados de Bullet (T2b, T7, T9). Se documentan recetas concretas: T2b e013 y e017 usan 60 *superbatches* con lr 1e-4 coseno y WDL 0,4 y 0,3 respectivamente; e044 añade un filtro más estricto (90 % de omisión aleatoria de posiciones frente a 5 %, y posiciones desde la jugada 18 en lugar de la 8); t5 se entrenó desde cero con receta nueva y t6 la repitió a mayor longitud sobre más posiciones. T7 se entrenó desde cero con 560 *superbatches* más 40 a mitad de tamaño de lote, ya con neuronas reordenadas para la primera capa dispersa. La variante `t6-ftperm` reordena las neuronas del *feature transformer* para que los ceros caigan en los mismos grupos de 4 bytes, lo que reduce un 24 % los grupos leídos en la primera capa y acelera el motor un 1,3 % en Zen 5 y un 2 % en ARM sin cambiar ninguna evaluación.

## Capacidades

- Evaluación posicional de posiciones de ajedrez para búsqueda alfa-beta en motor UCI.
- Evaluación incremental (*efficiently updatable*): actualización de la acumulación del *feature transformer* a partir de los cambios de la jugada.
- Cuantización entera de extremo a extremo en T7 y T9, lo que permite inferencia rápida en CPU sin punto flotante.
- Capa dispersa en la primera transformación con reordenación de neuronas para saltar grupos de ceros.
- Salidas múltiples en T9: evaluación más dos valores auxiliares de sesgo de búsqueda.
- Control de integridad y de compatibilidad de arquitectura mediante pie de 16 bytes.
- Selección de pila de salida por contexto de material (número de piezas, damas, estructura de peones, oficiales).
- No dispone de generación de texto, *tool calling*, capacidades de agente ni multilingüismo: es un evaluador numérico de dominio cerrado.

## Casos de uso

- Motor de ajedrez UCI en producción: el fichero correspondiente a la versión del motor se carga al arrancar y se consulta en cada nodo de la búsqueda; la inferencia entera y la actualización incremental permiten millones de evaluaciones por segundo en CPU.
- Análisis de partidas y estudio de posiciones: el evaluador sirve de base para analizar partidas completas y detectar errores posicionales, con la ventaja de que la evaluación es determinista y reproducible entre ejecuciones.
- Reproducibilidad de resultados históricos: los ficheros *append-only* permiten reconstruir exactamente qué red usaba cada versión del motor (por ejemplo, `gaianet-t2b-e017.bin` para 4.3.1 o `gaianet-t7-t8.bin` para 4.5.0–4.5.1).
- Generación de datos de entrenamiento: el propio repositorio documenta que `gaianet-t1-1000.bin` generó parte de los datos usados por sus sucesores, un caso de uso real de autoetiquetado con el evaluador.
- Investigación en arquitecturas NNUE: las cuatro generaciones ofrecen un conjunto controlado de variantes (cambios de entradas, *buckets*, funciones de activación y recetas de entrenamiento) para estudiar el impacto de cada decisión de diseño.
- Optimización de rendimiento en CPU: la variante `t6-ftperm` demuestra una técnica de reordenación de neuronas que reduce lecturas de memoria y acelera el motor sin alterar la evaluación, aplicable a otros evaluadores NNUE.
- Integración en herramientas de ajedrez por línea de comandos o interfaces gráficas: al ser un motor UCI con licencia GPL-3.0, puede empaquetarse en distribuciones de software libre de ajedrez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de fuerza (Elo, SPRT, resultados de torneos) ni comparativas cuantitativas con otras redes; solo se mencionan dos medidas de rendimiento del motor asociadas al reordenamiento de neuronas de `t6-ftperm`: aproximadamente un 1,3 % más rápido en Zen 5 y un 2 % más rápido en ARM.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU y los ficheros de red ocupan entre 87 MB (T2b) y 142 MB (T9) en disco y en memoria.
- GPU recomendadas: no aplica; el motor no usa GPU.
- Cabe en cualquier CPU de consumo: el requisito real es soporte de instrucciones SIMD (AVX2 en x86-64 y NEON en ARM, según las referencias a Zen 5 y ARM de la model card); no se detallan requisitos mínimos exactos.
- Opciones de despliegue: el motor GaiaChess (repositorio en GitHub) como binario UCI; no se documentan servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un evaluador NNUE.
- Latencia y throughput: no disponibles de forma absoluta; solo las mejoras relativas del 1,3 % (Zen 5) y del 2 % (ARM) de `t6-ftperm` frente a `t6`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaiaChess NNUE (T2b/T7/T9) | Evaluador NNUE para motor UCI | 87–142 MB por fichero | No aplica | GPL-3.0 | Hugging Face y GitHub |
| Stockfish NNUE | Evaluador NNUE para motor UCI | No disponible en la informacion proporcionada | No aplica | GPL-3.0 | Repositorio oficial de Stockfish |
| Lc0 (Leela Chess Zero) | Red neuronal de política y valor para MCTS | No disponible en la informacion proporcionada | No aplica | GPL-3.0 | Repositorio oficial de Lc0 |

La comparación se limita a la categoría (evaluadores o redes para motores de ajedrez); no se dispone de datos de fuerza relativa ni de parámetros detallados de las alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Incompatibilidad entre generaciones: un fichero T1, T2b, T7 o T9 solo carga en un motor construido para esa arquitectura; el motor lo rechaza explícitamente si no coincide.
- Nomenclatura confusa en las redes T1: el sufijo indica generación de datos, no arquitectura (`gaianet-t3b-1000.bin` es T1 y `gaianet-t2b-t3b.bin` es T2b, y no cargan en el mismo motor).
- Licencia GPL-3.0: cualquier distribución que incluya estos ficheros o el motor debe cumplir las obligaciones de copyleft de la GPL, lo que condiciona su uso en productos propietarios.
- Sin datos de fuerza publicados: no hay evidencia en la model card de Elo, resultados de torneos ni comparativas frente a otras redes, por lo que la calidad relativa no puede verificarse con la información disponible.
- Dominio estrictamente cerrado: el modelo no procesa lenguaje natural ni otras tareas; cualquier uso fuera de la evaluación de posiciones de ajedrez no está soportado.
- Sesgos y alucinación: no aplican en el sentido habitual de un modelo de lenguaje, pero la evaluación puede estar sesgada por la distribución de los datos de entrenamiento (posiciones generadas por versiones anteriores del propio motor), un riesgo de realimentación que la model card no cuantifica.
- Dependencia de la CPU: el rendimiento depende de las instrucciones SIMD disponibles; en hardware sin AVX2 o NEON el motor puede no funcionar o ser mucho más lento.
- Ficheros grandes: el repositorio completo ocupa 1,3 GB, lo que puede ser relevante para descargas en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/jromanghf/gaiachess-networks
- Motor GaiaChess (GitHub): https://github.com/jromang/gaiachess
- Bullet (entrenador NNUE): https://github.com/jw1912/bullet
