# burrowdweller/spinfield-zero

## Resumen

SpinFieldZero es una red neuronal de ajedrez de 2,01 millones de parametros (4,01 MB en fp16, 9,42 MB en fp32 ONNX) desarrollada por el usuario burrowdweller y publicada en Hugging Face bajo licencia MIT. Su propuesta tecnica consiste en separar la geometria del ajedrez (ataques legales, defensas, rayos bloqueados, clavadas por rayos X) de los pesos aprendidos: esa capa geometrica no tiene parametros entrenables y la red solo aprende a valorar que ataques importan realmente. Ademas, sustituye el apilado de vectores de un transformer clasico por un sistema fisico de "agujas de brujula": 80 espines tridimensionales unitarios por casilla que se rotan y relajan bajo un campo efectivo durante seis rondas de evolucion interna.

El modelo se entrenó en tres fases: partidas humanas (102,6 millones de posiciones, v1), autocontrats (27.731 partidas, v2) y destilacion suave desde Stockfish 19 con MultiPV=5 (v3 y v3.1). La version actual, v3.1.2, incorpora CUDA Graphs para acelerar la inferencia sobre GPU NVIDIA con BF16, alcanzando 13.814 evaluaciones por segundo en una RTX 4070 bajo WSL (frente a 6.880 en modo eager) tras una captura inicial de 4,38 segundos.

Su relevancia inmediata radica en el rendimiento obtenido con un presupuesto minimo de parametros: la version v3.1.1 con el acelerador nativo C++17 BFM-Turbo obtiene una estimacion MLE de 3013 ± 67 Elo frente a Stockfish 16 y 2925 ± 80 Elo frente a Stockfish 19 (unos 1,0 s por jugada contra 100 ms del rival, 1 hilo). Es un modelo orientado a motores de ajedrez en navegador y entornos de recursos limitados, no un modelo de lenguaje de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de ajedrez con capa geometrica sin parametros y evolucion de espines 3D (80 espines unitarios por casilla, 6 rondas); no es un transformer clasico |
| Parametros totales | 2,01 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 y fp32 (exportacion ONNX) |
| Idiomas soportados | No disponible (modelo de ajedrez, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (9,42 MB en fp32, 4,01 MB en fp16); archivos JS para navegador; checkpoint para PyTorch |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer estandar. En lugar de sumar vectores de caracteristicas en cada capa, cada casilla mantiene 80 espines tridimensionales unitarios independientes. A lo largo de seis rondas de evolucion interna, cada casilla agrega influencias procedentes de la atencion y del grafo exacto de ataques del ajedrez, forma un campo magnetico efectivo y rota y relaja sus espines bajo ese campo. La parte geometrica del modelo (ataques legales, defensas, rayos bloqueados, clavadas por rayos X) se calcula directamente a partir de la disposicion de las piezas sin pesos aprendidos, de modo que la red dedica su capacidad a aprender la relevancia estrategica de cada ataque.

El entrenamiento combina tres fuentes de datos: 102,6 millones de posiciones procedentes de partidas humanas (v1), 27.731 partidas de autocontratamiento para pulir el modelo (v2) y destilacion suave desde Stockfish 19 con MultiPV=5 mediante los metodos MP-2S y WSD (v3 y v3.1). La version v3.1.1 anade un modulo opcional de busqueda en C++17 (BFM-Turbo, en el directorio native/) que integra generacion de jugadas con bitboards, hashing Zobrist de 128 bits, codificacion canonica del tablero para el lado en movimiento, seleccion del arbol, Policy-Mass-Weighted FPU Decay, respaldo minimax, cache de evaluacion en tabla de transposicion y reutilizacion de subarboles de 0, 1 y 2 plies. Con ello consigue 0,26 ms de trabajo en host por lote frente a 7,22 ms de paso por la GPU, lo que equivale a una saturacion del 96,6 % de la GPU. La version v3.1.2 anade CUDA Graphs para el evaluador sincrono en GPU BF16.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de jugada en un motor de busqueda (no genera texto ni codigo).
- Codificacion exacta de la geometria ajedrecistica sin parametros entrenables: ataques legales, defensas, rayos bloqueados y clavadas por rayos X.
- Prediccion de politica de movimientos y estimacion de WDL (victoria/derrota/tablas) con salidas verificadas como identicas entre CUDA Graphs y ejecucion eager BF16.
- Busqueda con arbol de minimax, transposicion y poda mediante Policy-Mass-Weighted FPU Decay.
- Ejecucion en navegador via ONNX y archivos JavaScript, compatible con arena web sin cambios de formato.
- Aceleracion opcional con motor nativo C++17 BFM-Turbo y compilacion JIT automatica via pybind11 o cabeceras de PyTorch.
- Inferencia reproducible con evaluador sincrono, CUDA Graphs o modo eager para CPU.
- No dispone de capacidades de vision, audio, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Motores de ajedrez en navegador: el modelo ocupa 4 MB en fp16 y se distribuye como ONNX y JavaScript, lo que permite cargarlo en una pagina web sin backend, con la capa geometrica calculando ataques legales y clavadas en el cliente y la red valorando solo las posiciones relevantes.
- Analisis de partidas en dispositivos de recursos limitados: con 2,01 millones de parametros cabe holgadamente en cualquier CPU o GPU moderna, siendo adecuado para aplicaciones de analisis post-partida en movil, portatil o Raspberry Pi cuando no se requiere el nivel de Stockfish.
- Entrenamiento de jugadores mediante puzzles y ejercicios: la salida WDL y la politica pueden usarse para clasificar posiciones en funcion de su evaluacion y generar sugerencias de jugada en tiempo real sobre una interfaz ligera.
- Competiciones de ajedrez entre motores pequeños: la calibracion MLE de 3013 ± 67 Elo (SF16) y 2925 ± 80 Elo (SF19) con 1 hilo encaja en torneos de motores ligeros con limites estrictos de tamano de binario o de VRAM.
- Investigacion sobre arquitecturas fisicas alternativas: la combinacion de espines 3D con grafo exacto de ataques permite estudiar como se comporta un sistema dinamico relajado frente a un transformer en una tarea con reglas formales perfectas.
- Pipelines de inferencia con requisitos de reproducibilidad: la version v3.1.2 garantiza que CUDA Graphs y modo eager BF16 producen salidas identicas para lotes de 1 a 96, util en entornos de evaluacion que exigen repetibilidad bit a bit.
- Benchmark de aceleracion en produccion con C++: el modulo BFM-Turbo permite pasar de busqueda Python con python-chess a una extension nativa con compilacion JIT automatica, reduciendo el cuello de botella de codificacion del tablero y de generacion de jugadas en ~7 ms por lote.
- Estudio comparativo de destilacion suave: la combinacion de datos humanos, autocontratamiento y Stockfish MultiPV=5 ofrece un caso documentado de escalado por destilacion en un presupuesto de un solo digito de MB.

## Benchmarks y rendimiento

| Metrica | SpinFieldZero v3.1.1 (BFM-Turbo) | SpinFieldZero v3.1 (Python) |
|---|---|---|
| Elo MLE vs Stockfish 16 (1 hilo, 1,0 s vs 100 ms) | 3013 ± 67 (IC 95 % [2881, 3145]) | No disponible en la informacion dada |
| Elo MLE vs Stockfish 19 (1 hilo, 1,0 s vs 100 ms) | 2925 ± 80 (IC 95 % [2769, 3081]) | +73 Elo por debajo de BFM-Turbo |
| Enfrentamiento directo H2H (20 partidas, 0,50 s/mov) | +7 =13 -0 (67,5 %, +127 Elo, invicto) | - |
| Throughput en H2H | 6405 evals/s | 2585 evals/s |
| Throughput con CUDA Graphs en RTX 4070 (WSL) | 13.814 evals/s | 6.880 evals/s (eager BF16) |
| Escalera contra SF 16 (10 partidas por nivel) | +3 =7 -0 vs 2850; +1 =7 -2 vs 3000; +1 =7 -2 vs 3150 | - |
| Escalera contra SF 19 (10 partidas por nivel) | +3 =7 -0 vs 2850; +0 =7 -3 vs 3000 | - |
| Combinado SF19 2850/3000 (40 partidas) | 21,0/40 | 19,5/40 |
| Captura inicial de CUDA Graphs | 4,38 s en RTX 4070 con PyTorch 2.16.0+cu132 | No aplica |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni de conjuntos de lenguaje porque el modelo no es de lenguaje; las metricas anteriores son las unicas disponibles.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo en fp16 (4,01 MB de pesos ONNX) y en torno a 9,42 MB en fp32; el consumo real vendra dominado por la cache de busqueda y los tensores de trabajo, no por los pesos.
- GPU recomendadas: NVIDIA con soporte BF16 y CUDA Graphs (RTX 4070 bajo WSL ha sido el entorno de referencia en las mediciones); una A100 o H100 no aporta ventaja practica dado el tamano del modelo, salvo en despliegues paralelos.
- Cabe en cualquier GPU de consumo: incluso GTX 10xx o tarjetas integradas pueden ejecutar el modo eager para sesiones cortas; se obtiene mejor rendimiento en RTX 30xx, 40xx y 50xx con BF16.
- Opciones de despliegue: ONNX Runtime (navegador y escritorio), PyTorch con evaluador eager o sincrono, CUDA Graphs en GPU BF16 y extensión nativa BFM-Turbo compilada por JIT con pybind11 o cabeceras de PyTorch (directorio native/).
- Latencia y throughput: 0,26 ms de trabajo en host por lote frente a 7,22 ms de paso por GPU, lo que da 96,6 % de saturacion de GPU; 13.814 evaluaciones/s en RTX 4070 con CUDA Graphs y 6.405-8.759 evaluaciones/s con BFM-Turbo en modo sincrono. La latencia efectiva por jugada depende de la profundidad y de la configuracion; el modelo usa 1,0 s por jugada en las escaleras contra Stockfish con 100 ms del rival.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpinFieldZero v3.1.2 | 2,01 M | No aplica | 3013 ± 67 Elo vs SF16 (1 hilo) | MIT | Hugging Face, ONNX y JS para navegador |
| SpinFieldZero Weightless (burrowdweller/spinfield-weightless) | 0 (capa geometrica sin pesos, segun la model card) | No aplica | No disponible | MIT | Hugging Face (referenciado en la model card) |
| Stockfish 16 | No aplica (motor alfabeta con NNUE) | No aplica | Referencia de las escaleras; Kick el nivel 2850-3150 con 1 hilo y 100 ms | GPL-3.0 | Binarios y codigo fuente publicos |
| Stockfish 19 | No aplica (motor alfabeta con NNUE) | No aplica | Referencia de las escaleras; Kick el nivel 2850-3000 con 1 hilo y 100 ms | GPL-3.0 | Binarios y codigo fuente publicos |

La comparativa con otros motores neuronales de ajedrez (como Leela Chess Zero) no se incluye porque no hay datos de benchmarks comunes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ajedrez: no procesa lenguaje natural, no soporta tool calling, agentes ni generacion de texto, pese a estar etiquetado con el tag "other" y a usar una libreria ONNX.
- Las cifras de Elo proceden de enfrentamientos con 10 partidas por nivel, lo que deja intervalos de confianza anchos (±67 a ±80 Elo) y no sustituye una calibracion con cientos de partidas.
- Todos los resultados se obtuvieron con 1 hilo de Stockfish y limites de 1,0 s contra 100 ms; con otros controles de tiempo o mas hilos los numeros pueden variar.
- La aceleracion con CUDA Graphs depende del hardware y de la version de PyTorch: las mediciones son de una RTX 4070 bajo WSL con PyTorch 2.16.0+cu132 y pueden cambiar en otros entornos.
- El nombre "Zero" no implica ausencia de pesos: el modelo tiene 2,01 millones de parametros aprendidos; el hermano sin pesos es spinfield-weightless.
- La republicacion de resultados sin informar de la configuracion (Python vs BFM-Turbo, eager vs CUDA Graphs, 1 vs varios hilos) puede inflar o degradar artificialmente el rendimiento reportado.
- La licencia MIT permite uso comercial y modificacion siempre que se conserve el aviso de copyright, pero no hay garantia ni soporte del autor.
- El repositorio esta practicamente sin actividad (0 descargas y 0 likes en el momento de la consulta) y no hay documentacion sobre sesgos, ya que no aplica a un motor de ajedrez; la calidad de las sugerencias depende del entrenamiento con partidas humanas y Stockfish, lo que puede reforzar el estilo de juego de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burrowdweller/spinfield-zero
- Modelo sin pesos relacionado: https://huggingface.co/burrowdweller/spinfield-weightless
- Directorio native/ mencionado en la model card: no disponible como URL publica en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
