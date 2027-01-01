# burrowdweller/spinfield-weightless

## Resumen

SpinFieldWeightless (`burrowdweller/spinfield-weightless`) es un motor de ajedrez experimental desarrollado por el usuario burrowdweller que no utiliza ningun parametro aprendido ni datos de entrenamiento. En lugar de redes neuronales o tablas de valores de piezas escritas a mano, el motor coloca una suerte de brujula imaginaria en cada casilla del tablero y calcula como esas brujulas se influyen mutuamente siguiendo las lineas legales de movimiento del ajedrez, usando ese campo de espines para evaluar la posicion.

El proyecto explora una tercera via frente a los motores neuronales (que aprenden de millones de partidas) y los motores artesanales clasicos (que codifican decadas de conocimiento humano en tablas). No tiene pesos en el repositorio (0,0 GB), no requiere GPU, y funciona en navegador via WebAssembly, como programa compilado o en Python puro sobre una CPU convencional. La busqueda de jugadas se apoya en alpha-beta con tabla de transposicion.

La version actual documentada es la 4.4, que mejora el uso de la tabla de transposicion (un valor almacenado prevalece sobre la evaluacion estatica cuando indica que esta es demasiado baja o demasiado alta). Segun las mediciones del autor, el motor rinde aproximadamente a nivel 2655 Elo (intervalo 95%: 2636-2676) frente a Stockfish 16 con ajustes `UCI_Elo` entre 2200 y 3000, tras 1.008 partidas. Es relevante ahora como caso de estudio de ajedrez simbolico sin aprendizaje automatico y como ejemplo de evaluacion de posicion derivada de un modelo fisico simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de ajedrez simbolico con evaluacion por campo de espines ("spin-field") y busqueda alpha-beta; sin red neuronal |
| Parametros totales | 0 (cero parametros aprendidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado es el tablero) |
| Tipos de cuantizacion | no disponible (sin pesos que cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; interfaz UCI) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene archivos de pesos; tamano 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un motor de ajedrez de tipo clasico-moderno: busqueda alpha-beta sobre el arbol de jugadas con tabla de transposicion, combinada con una funcion de evaluacion no convencional. La evaluacion asigna a cada casilla una "brujula" (campo de espines) que interactua con las demas a lo largo de las lineas de movimiento legales de las piezas; a partir de esas interacciones se deriva un juicio de la posicion. No hay red neuronal, no hay ficheros de checkpoint y no existe una tabla predefinida de valor de piezas ni bonificaciones por casilla.

Sobre ese nucleo fisico se han ido anadiendo reglas escritas a mano por el autor: desde la version 3, reglas sobre seguridad del rey y salud de los peones; en la version 4, conteo de la movilidad de cada pieza; en la 4.2, comparacion de esa movilidad con la esperada segun la "vacuidad" del tablero; y en la 4.3, penalizacion por dejar el rey en el centro, ademas de ajustar los valores relativos de caballo y alfil (3,25 y 3,4 peones, frente a los 3,0 y 3,7 anteriores). No existe entrenamiento con datos ni RLHF/DPO: todos los numeros se fijan por razonamiento y se validan con partidas de prueba.

Las cifras del autor sobre la version 4.3 indican una mejora de unos 38 puntos Elo frente a la 4.2 (55,5% de los puntos en 4.000 partidas a tiempo igual, 2 s por bando mas 10 ms por jugada), con la regla del rey aportando unos 19 Elo y el ajuste caballo/alfa unos 14. La version 4.4 anade que un valor de la tabla de transposicion cuenta como opinion preferente sobre la evaluacion estatica; frente a la 4.3 obtiene 52,4% en 4.000 partidas (unos 17 Elo) y 54,8% en 250 partidas a tiempo igual. Dos ideas descartadas (recordar jugadas tras el movimiento propio y podar movimientos en posiciones sin esperanza) felizmente no superaron el criterio de aceptacion preestablecido. Contra Stockfish 16 el rendimiento se estima en torno a 2655 Elo (2636-2676), y el autor advierte que la estimacion previa de 2717 era demasiado optimista.

## Capacidades

- Juego de ajedrez completo mediante busqueda alpha-beta y evaluacion por campo de espines.
- Evaluacion de posicion sin ningun parametro aprendido: seguridad del rey, salud de peones, movilidad y penalizacion por rey en el centro.
- Tabla de transposicion para reutilizar valores de busquedas previas y cortar la busqueda antes.
- Interfaz UCI (se mencionan ajustes `UCI_Elo` en las pruebas).
- Ejecucion en navegador mediante WebAssembly, como programa compilado y en Python puro.
- Funcionamiento en CPU convencional sin GPU.
- No soporta generacion de texto, vision, audio ni tool calling; no es un modelo de lenguaje.

## Casos de uso

- Estudio academico de ajedrez sin aprendizaje automatico: sirve para investigar cuanto juicio posicional puede emerger de un modelo fisico de campo de espines y de unas pocas reglas explicitas, sin datos ni entrenamiento.
- Motor de referencia en el navegador: al compilarse a WebAssembly, puede incrustarse en una web de analisis de partidas para ofrecer sugerencias de jugada sin backend ni descarga de pesos.
- Evaluacion educativa de posiciones: la idea del campo de espines se puede usar en docencia para explicar como una heuristica fisica simple produce valores relativos de piezas (por ejemplo, que el alfil valga 3,4 peones y el caballo 3,25).
- Benchmarking de tecnicas de busqueda alpha-beta: con la tabla de transposicion como unica estructura, permite medir el efecto de mejoras concretas sobre un evaluador fijo (las partidas contra versiones anteriores documentadas son un ejemplo reproducible).
- Composicion de ajedrez y analisis de finales en entornos ligeros: su naturaleza sin pesos lo hace ejecutable en dispositivos con poca memoria donde no caben motores neuronales.
- Pruebas de integracion UCI en pipelines: al ser un binario pequeno sin dependencias de GPU, puede usarse para validar el funcionamiento de interfaces UCI o de tableros web en entornos de integracion continua.

## Benchmarks y rendimiento

| Prueba | Partidas | Resultado | Intervalo 95% | Equivalencia |
|---|---:|---:|---|---|
| Version 4.4 vs 4.3 (tiempo igual: 2 s + 10 ms/jugada) | 4.000 | 52,4% | 51,2-53,5% | ~17 Elo |
| Version 4.4 vs 4.3 (tiempo igual) | 250 | 54,8% | 50,4-59,2% | no disponible |
| Version 4.3 vs 4.2 (tiempo igual) | 4.000 | 55,5% | 54,2-56,7% | ~38 Elo |
| Regla del rey contra ninguna | 4.000 | 52,7% | 51,5-54,0% | ~19 Elo |
| Ajuste caballo/alfa contra ninguna | 4.000 | 52,1% | 50,8-53,3% | ~14 Elo |
| Version 4.4 vs Stockfish 16 (`UCI_Elo` 2200-3000, 1 hilo) | 1.008 | ~55,5% | no disponible | ~2655 Elo (2636-2676) |
| Version 4.3 vs Stockfish 16 (rango 2200-3000) | 144 | no disponible | no disponible | 2717 Elo (2658-2778), el autor indica que fue sobrestimado |

## Requisitos de hardware

- VRAM: 0 GB (no usa GPU ni almacena pesos).
- CPU: cualquier procesador convencional; el motor es un binario pequeno en Python, C/C++ compilado o WebAssembly.
- GPU recomendadas: no aplica.
- Cabida en GPU de consumo: no aplica; se ejecuta directamente en CPU.
- Opciones de despliegue: programa compilado (por ejemplo, binario UCI), Python puro y navegador via WebAssembly; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican al no existir pesos.
- Latencia y throughput: no disponibles como cifras absolutas; las pruebas se hicieron a 2 segundos por bando mas 10 ms por jugada, y la version 4.4 consume aproximadamente un 1% mas de tiempo de busqueda que la 4.3.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Elo aproximado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| SpinFieldWeightless 4.4 | Motor simbolico con evaluacion por campo de espines | 0 | ~2655 (frente a Stockfish 16 a 2200-3000) | MIT | Hugging Face (repo de 0,0 GB), WebAssembly y Python |
| Stockfish 16 | Motor clasico con redes neuronales NNUE | no disponible en la informacion | referencia; los resultados se miden contra ajustes `UCI_Elo` 2200-3000 | GPL-3.0 (no indicado en la ficha) | publico |
| Motores neuronales tipo AlphaZero/Leela | Red neuronal + MCTS | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparativa directa se limita a Stockfish 16, usado por el autor como referencia en las pruebas. No se dispone de datos de modelos neuronales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se basa en un campo de espines y en reglas explicitas; el propio autor documenta que la version 4.3 sobrestimaba su Elo (2717 frente a la estimacion posterior de ~2655), por lo que las cifras de rendimiento deben tomarse con cautela.
- Al no tener entrenamiento, el motor no aprende patrones de apertura ni de finales: las mejoras dependen de reglas escritas a mano, con riesgo de sobreajuste a las posiciones de prueba del autor.
- El rendimiento contra Stockfish 16 se evaluo con `UCI_Elo` limitado al rango 2200-3000 y con 1 hilo; no se han publicado pruebas a plena fuerza.
- No procesa lenguaje natural ni otros idiomas: carece de capacidades de generacion de texto, vision o audio.
- No requiere licencia especial para uso comercial (MIT), pero no hay pesos ni datos que distribuir; el repositorio no contiene ficheros de modelo.
- No se han publicado datos de sesgos ni de comportamiento en entornos distintos al ajedrez, porque el sistema no es un modelo de lenguaje y no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/spinfield-weightless
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
