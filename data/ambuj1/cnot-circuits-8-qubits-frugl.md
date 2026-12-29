# ambuj1/cnot-circuits-8-qubits-frugl

## Resumen

`ambuj1/cnot-circuits-8-qubits-frugl` es un modelo pequeno (465.679 pesos, 1,9 MB) que guia una busqueda por haces (beam search) para sintetizar circuitos CNOT mas cortos sobre una linea de 8 qubits. Lo desarrolla el usuario de Hugging Face `ambuj1` y lo publica bajo licencia MIT, con la libreria `frugl` como dependencia. El problema que resuelve es la sintesis de circuitos CNOT: dada una matriz binaria invertible de 8x8 (escrita como 8 filas de ceros y unos), el modelo propone una secuencia de compuertas CNOT que la implementa con menos compuertas que el algoritmo Steiner-Gauss de PyZX.

El resultado que reporta el autor es una media de 48,7 compuertas CNOT frente a 63,6 de Steiner-Gauss (23% menos), con circuitos mas cortos en 100 de 100 matrices aleatorias. El checkpoint no ejecuta el circuito: guia la busqueda y cada circuito se verifica antes de devolverlo. Es relevante porque la reduccion de compuertas CNOT reduce ruido y tiempo de coherencia en chips cuanticos con conectividad limitada, y porque el metodo (aprendizaje sobre paseos aleatorios que guia un beam search) se aplica sin GPU y con entrenamiento de aproximadamente una hora en un nucleo de CPU.

La arquitectura concreta y el numero total de parametros activos no estan detallados en la informacion disponible; la model card solo indica que se trata de 42 lineas de codigo en el lenguaje `frugl` y que el modelo aprende, para cada estado, cual fue la ultima compuerta del paseo aleatorio y cuantas compuertas la precedieron. No es un modelo de lenguaje: no tiene contexto textual ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de prediccion sobre estados de matriz binaria, definido en 42 lineas de `frugl`; no es un transformer de lenguaje) |
| Parametros totales | 465.679 (1,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre matrices 8x8 binarias) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `circuits.ck` (checkpoint de `frugl`) y `circuits.safetensors` |

## Arquitectura y entrenamiento

El autor describe el modelo como 42 lineas de `frugl`, un lenguaje y compilador open source para entrenar LLM. El entrenamiento se basa en 85.334 paseos aleatorios de 300 compuertas que parten de la identidad; para cada estado aprendido, el modelo estima la ultima compuerta del paseo y el numero de compuertas que la precedieron. No se requiere datos de circuitos generados por otro solver. En inferencia, el modelo guia una busqueda hacia atras hasta la identidad, manteniendo los 1.024 estados mas prometedores en cada paso, y una tabla exacta resuelve las ultimas 5 compuertas.

El metodo procede de **FrugalCube**, de Romain Goldenchtein (arXiv 2612.07292), que aplica un modelo entrenado con paseos aleatorios para guiar un beam search, usado en el paper tanto para el cubo de Rubik como para circuitos CNOT. No se reportan datos de RLHF, DPO ni composicion detallada del dataset mas alla de los paseos aleatorios aleatorios generados por `circuits.py`. El entrenamiento completo, segun el autor, se realiza en un nucleo de procesador en aproximadamente una hora, con 1 GB de filas de entrenamiento generadas por el comando `python3 circuits.py data`.

## Capacidades

- Sintesis de circuitos CNOT sobre una linea de 8 qubits a partir de una matriz binaria invertible 8x8.
- Prediccion de la ultima compuerta y del numero de compuertas previas para estados intermedios de la matriz, usada como heuristica de busqueda.
- Busqueda por haces inversa (hacia la identidad) con anchura de 1.024 estados y resolucion exacta de las ultimas 5 compuertas.
- Verificacion automatica de cada circuito generado antes de devolverlo.
- Comprobacion de invertibilidad de la matriz de entrada e informe de error si no es invertible.
- Reentrenamiento para otras topologias de conectividad de 8 qubits modificando `MOVES` en `circuits.py` y el parametro `E` en `circuits.frugl`.
- No dispone de capacidades de generacion de texto, razonamiento general, codigo, vision, audio, tool calling, agentes, multilingue ni modo de pensamiento: no es un modelo de lenguaje.
- No hay pipeline declarado (`pipeline: no disponible`).

## Casos de uso

- Optimizacion de compilacion de circuitos lineales: dado un bloque CNOT de un circuito mayor expresado como matriz 8x8, usar el modelo para sustituirlo por una secuencia equivalente con menos compuertas (media de 48,7 frente a 63,6 de Steiner-Gauss), reduciendo el numero de operaciones de dos qubits.
- Reduccion de ruido en chips con conectividad en linea: en arquitecturas donde solo qubits vecinos pueden acoplarse, menos compuertas CNOT implican menor profundidad y menor exposicion a errores; el modelo esta entrenado precisamente para la linea de 8 qubits.
- Compilacion previa a ejecucion en hardware real: el circuito generado se verifica simulando cada uno de los 8 bits de entrada, por lo que se puede usar como paso de preprocesado antes de enviar instrucciones a hardware o a un simulador.
- Prototipado de nuevas topologias de 8 qubits: modificando `MOVES` y `E` y reentrenando en aproximadamente una hora en un nucleo, se obtienen sintetizadores especificos para otra disposicion de acoplamientos, sin GPU.
- Benchmarking de algoritmos de sintesis: el script `circuits.py test 20` (o `test 100`) compara el modelo con Steiner-Gauss de PyZX sobre matrices aleatorias con verificacion de cada circuito, util para medir mejoras de un metodo de sintesis frente a una linea base reproducible.
- Integracion en herramientas de desarrollo de circuitos cuanticos: el checkpoint `circuits.safetensors` permite cargar los pesos en otros flujos, y el CLI `frugl-cli` ofrece una interfaz de linea de comandos (`solve` seguido de las 8 filas binarias) adecuada para scripts y pipelines.
- Generacion de datos sinteticos de entrenamiento para otros solvers: los paseos aleatorios de 300 compuertas y su registro de ultima compuerta y longitud sirven como dataset propio para entrenar heuristicas de busqueda adicionales.
- Experimentacion educativa con metodos de busqueda guiada por aprendizaje: el ejemplo del repositorio de `frugl` demuestra el flujo completo (generar datos, entrenar, resolver, verificar) con un coste de computo minimo.

## Benchmarks y rendimiento

| Metrica (CNOT medios) | Steiner-Gauss de PyZX | Mejor de otros cuatro metodos | Este modelo |
|---|---|---|---|
| Checkpoint de este repo, 100 matrices aleatorias | 63,6 | No medido | 48,7 |
| Tres entrenamientos adicionales, 100 matrices distintas cada uno | 64,9 | 54,6 | 50,8 / 49,4 / 50,0 |
| Prueba `circuits.py test 20` | 64,4 | No disponible | 50,6 (mas corto en 20 de 20) |

| Ejemplo concreto | Resultado |
|---|---|
| Matriz `10011100 01101100 11010111 10100001 01010110 10100101 00001100 00000010` | 40 compuertas CNOT (Steiner-Gauss de PyZX: 48) |
| Tiempo de ejecucion | 72 segundos desde la instalacion en una maquina Linux de 8 nucleos con Rust; 4 segundos por matriz siguiente |

El autor indica que los cuatro metodos de comparacion son Steiner-Gauss, su mejor resultado sobre 8 variantes de la matriz y varios inicios aleatorios, y dos beam searches con la misma tabla de terminaciones; los tres searches se limitaron a 9,6 core-segundos por matriz, igual que el tiempo del search del modelo, y no se contabiliza la hora de entrenamiento. No se incluyen en la comparacion el pase de sintesis con IA de IBM, AlphaCNOT ni la sintesis exacta con SAT.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. La model card indica explicitamente "No graphics card and no training".
- Pesos: 465.679 parametros, 1,9 MB, mas una descarga de 7,5 MB indicada en la model card.
- Entorno: Python 3, un compilador de C y Rust (para instalar `frugl-cli` con `cargo install --git https://github.com/ambujone/frugl frugl-cli`), y los paquetes `numpy`, `safetensors` y `huggingface_hub`.
- Entrenamiento: aproximadamente una hora en un nucleo de CPU con `frugl train circuits.frugl --threads 1`, mas la generacion de 1 GB de datos de entrenamiento.
- Latencia observada: 72 segundos en total desde la instalacion hasta la primera respuesta en una maquina Linux de 8 nucleos, sin contar la descarga de 7,5 MB; 4 segundos por matriz en las siguientes.
- Opciones de despliegue: CLI `frugl-cli`, script `circuits.py` (comandos `solve`, `test`, `data`) y carga de pesos via `circuits.safetensors`.
- VRAM estimada: no aplica; no se ha reportado uso de GPU. No hay datos de throughput mas alla de los tiempos citados.

## Comparativa con modelos similares

| Metodo | Tipo | Tamano / datos | Compuertas CNOT medias (8 qubits, linea) | Licencia | Disponible |
|---|---|---|---|---|---|
| Este modelo (`cnot-circuits-8-qubits-frugl`) | Modelo que guia beam search | 465.679 pesos, 1,9 MB | 48,7 en 100 matrices | MIT | Hugging Face, CLI `frugl-cli` |
| Steiner-Gauss de PyZX | Algoritmo clasico de sintesis | No aplica | 63,6 en las mismas 100 matrices | PyZX es open source | `pip install pyzx` |
| Mejor de cuatro otros metodos (Steiner-Gauss con 8 variantes e inicios aleatorios + dos beam searches) | Algoritmos y busquedas | No aplica | 54,6 en 100 matrices distintas | No disponible | Implementados para la comparacion del autor |
| AlphaCNOT | Sintesis de circuitos CNOT | No disponible | No medido en esta comparacion | No disponible | No disponible |
| Pase de sintesis con IA de IBM | Sintesis de circuitos CNOT | No disponible | No medido en esta comparacion | No disponible | No disponible |
| Sintesis exacta con SAT | Metodo exacto | No aplica | No medido en esta comparacion | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre compuertas CNOT sobre una linea de 8 qubits; otra disposicion de conectividad requiere entrenamiento propio.
- Los circuitos son cortos pero no estan probados como los mas cortos posibles; no hay garantia de optimalidad.
- Los circuitos se verificaron simulando cada uno de los 8 bits de entrada; ninguno se ha ejecutado en un ordenador cuantico real.
- La comparativa no incluye el pase de sintesis con IA de IBM, AlphaCNOT ni la sintesis exacta con SAT, por lo que la ventaja frente a esos metodos no esta establecida.
- El espacio de matrices invertibles 8x8 es de 5,3 x 10^18, demasiado grande para buscar el optimo; la busqueda por haces con anchura 1.024 es una aproximacion.
- La hora de entrenamiento no se contabiliza en las comparaciones de tiempo; los metodos rivales se ejecutaron con un presupuesto de 9,6 core-segundos por matriz.
- La matriz de entrada debe ser invertible; el programa informa de error en caso contrario.
- No es un modelo de lenguaje: no tiene sesgos de idioma, alucinacion textual ni riesgo de generacion de contenido, pero tampoco ofrece contexto textual, tool calling ni capacidades de razonamiento general.
- Licencia MIT para codigo y pesos; el autor indica que los datos de entrenamiento los genera `circuits.py` y no proceden de terceros.
- El repositorio muestra 0 descargas y 1 like en el momento de la consulta, y no tiene pipeline declarado; la adopcion y el soporte de la comunidad son muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ambuj1/cnot-circuits-8-qubits-frugl
- Paper FrugalCube (Romain Goldenchtein): https://arxiv.org/abs/2612.07292
- Repositorio `frugl`: https://github.com/ambujone/frugl
- Ejemplo de circuitos en `frugl`: https://github.com/ambujone/frugl/tree/main/examples/circuits
- Instalacion de Rust: https://rustup.rs
- Licencia MIT del repositorio: https://huggingface.co/ambuj1/cnot-circuits-8-qubits-frugl/blob/main/LICENSE
- PyZX (linea base de comparacion): `pip install pyzx`
