# ambuj1/cnot-circuits-8-qubits-frugl

## Resumen

`ambuj1/cnot-circuits-8-qubits-frugl` es un modelo heuristico guiado por busqueda (beam search) para la sintesis de circuitos CNOT de 8 qubits sobre una topologia lineal. Lo publica el usuario de Hugging Face ambuj1, junto al proyecto `frugl`, un lenguaje y compilador de codigo abierto para entrenar LLMs. El modelo recibe una matriz binaria invertible de 8x8 y devuelve una secuencia de puertas CNOT que la implementa, buscando reducir el numero de puertas frente a los metodos clasicos de sintesis.

La relevancia practica esta en la profundidad y fidelidad de los circuitos: en chips cuanticos donde cada puerta suma ruido y solo se conectan vecinos, acortar la sintesis se traduce directamente en menos error. Con 465.679 parametros (1,9 MB), el modelo se ejecuta en CPU, sin GPU ni entrenamiento adicional, y cada circuito se verifica antes de devolverse.

El metodo sigue el enfoque de **FrugalCube** (arXiv 2612.07292): una red entrenada sobre paseos aleatorios que guia una busqueda combinatoria. En los datos publicados, alcanza 48,7 puertas CNOT de media en 100 matrices aleatorias frente a 63,6 de Steiner-Gauss de PyZX, y resulta mas corto en 100 de 100 matrices. A diferencia de un LLM de texto, no es un modelo generativo de lenguajes: su espacio de aplicacion es especifico a la sintesis de circuitos CNOT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal heuristica (no disponible: detalle de capas) que guia una busqueda por haces (beam search); modelo descrito en `circuits.frugl` (42 lineas) |
| Parametros totales | 465.679 (1,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada = matriz binaria invertible de 8x8; busca con 1.024 estados candidatos por paso y tabla exacta para las ultimas 5 puertas |
| Tipos de cuantizacion | No disponible (pesos en precision nativa sin cuantizar documentada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `circuits.ck` (formato nativo de frugl) y `circuits.safetensors` |

## Arquitectura y entrenamiento

Se trata de un modelo guia para busqueda combinatoria, no de un transformer de texto. Los datos de entrenamiento provienen de 85.334 paseos aleatorios de 300 puertas que parten de la identidad. Para cada estado, el modelo aprende la ultima puerta del paseo y cuantas puertas habia antes. El dataset se genera automaticamente con `circuits.py data` (1 GB de filas de entrenamiento) y no depende de circuitos generados por otros solvers.

En inferencia, el procedimiento es una busqueda inversa hacia la identidad: en cada paso se retienen los 1.024 estados mas prometedores (beam search) y una tabla exacta resuelve las ultimas 5 puertas. El codigo logistico de `circuits.py` verifica cada circuito antes de entregarlo. En cuanto al entrenamiento, el modelo se reproduce en aproximadamente una hora con un solo nucleo de CPU (`frugl train circuits.frugl --threads 1 --save circuits.ck`). No hay documentacion sobre RLHF/DPO ni sobre tecnicas como decodificacion especulativa o atencion lineal; no aplican a este tipo de modelo.

## Capacidades

- Sintesis de circuitos CNOT de 8 qubits: dada una matriz binaria invertible de 8x8, produce una secuencia de puertas CNOT (control -> target) que la implementa.
- Busqueda guiada por modelo (beam search, 1.024 estados por paso) con finalizacion exacta para las ultimas 5 puertas.
- Verificacion integrada: el programa comprueba que cada circuito generado sea correcto y avisa si la matriz no es invertible.
- Reduccion de puertas: 48,7 puertas CNOT de media frente a 63,6 de Steiner-Gauss de PyZX en 100 matrices aleatorias.
- Ejecucion en CPU, sin GPU ni inferencia en la nube.
- Reentrenamiento para otras topologias: modificando `MOVES` en `circuits.py` y el numero de puertas `E` en `circuits.frugl`, se puede adaptar a otra conectividad de 8 qubits.
- No dispone de capacidades de lenguaje natural, vision, audio, tool calling ni agentes.

## Casos de uso

- Sintesis de circuitos en chips cuanticos de conectividad lineal: el modelo traduce cualquier matriz invertible de 8x8 en una secuencia de CNOT validada, acortando el circuito quienioreduce el numero de puertas y, por tanto, el ruido acumulado en hardware.
- Investigacion en compilacion cuantica: comparar y validar heuristicas de sintesis de CNOT contra Steiner-Gauss de PyZX en bancos de matrices aleatorias con el comando `test 100`.
- Generacion rapida de circuitos como fase de preprocesado: obtener un circuito de partida correcto en segundos en CPU antes de aplicar optimizaciones transpiladoras adicionales.
- Adaptacion a topologias personalizadas: reentrenar el modelo en una hora con otro grafo de conectividad de 8 qubits (`MOVES`) para generar circuitos acordes a la disposicion fisica de un dispositivo concreto.
- Docencia y pruebas de algoritmos cuanticos: disponer de circuitos CNOT pequenos, correctos y verificados para experimentos de simulacion con 8 qubits.
- Benchmarking de metodos de sintesis: usar el `circuits.safetensors` y el entorno `frugl` como referencia reproducible para evaluar nuevas heuristicas sobre el mismo banco de 5,3 x 10^18 matrices invertibles de 8x8.
- Integracion en pipelines de generacion de circuitos: el metodo probabilistico en CPU permite ejecutar la sintesis en servidores modestos, sin acceso a GPU.

## Benchmarks y rendimiento

Resultados proporcionados por el autor en la model card:

| Metrica | Steiner-Gauss (PyZX) | Mejor de otros cuatro metodos | Este modelo |
|---|---|---|---|
| Media de puertas CNOT, 100 matrices aleatorias (checkpoint del repo) | 63,6 | No medido | 48,7 |
| Otros 3 entrenamientos, 100 matrices distintas | 64,9 | 54,6 | 50,8 / 49,4 / 50,0 |
| Matriz de ejemplo (`10011100 01101100 11010111 10100001 01010110 10100101 00001100 00000010`) | 48 | No disponible | 40 |
| Prueba `test 20` (subconjunto de las 100 matrices) | 64,4 | No disponible | 50,6 (mas corto en 20 de 20) |

Tiempos publicados: 72 segundos desde la instalacion hasta la primera respuesta en una maquina Linux de 8 nucleos con Rust (sin contar la descarga de 7,5 MB); 4 segundos por matriz adicional. Los otros metodos (Steiner-Gauss, su mejor resultado sobre 8 variantes y numerosos arranques aleatorios, y dos beam searches con la misma tabla de finalizacion) recibieron 9,6 core-segundos por matriz, el mismo tiempo que la busqueda con el modelo; no se cuenta la hora de entrenamiento.

## Requisitos de hardware

- VRAM: 0; no requiere GPU. Pesos de 1,9 MB (465.679 parametros).
- CPU: se ejecuta en un nucleo; referencia del autor: 8 nucleos Linux, 72 segundos en la primera ejecucion (incluyendo compilacion de Rust) y 4 segundos por matriz siguiente.
- Compilador C y Python 3 necesarios (`pip install -U frugl numpy safetensors huggingface_hub`).
- Despliegue: script `circuits.py` del propio repositorio en local; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Almacenamiento: checkpoint 1,9 MB; el dataset de entrenamiento generado ocupa 1 GB si se reentrena.
- Latencia/throughput: aproximadamente 4 segundos por matriz en la maquina de referencia; no hay cifras de throughput para otras configuraciones.
- Cabe en cualquier equipo con Python 3 y un compilador C.

## Comparativa con modelos similares

| Metodo | Contexto/entrada | Media CNOT (100 matrices) | Licencia | Ejecucion |
|---|---|---|---|---|
| Este modelo (`cnot-circuits-8-qubits-frugl`) | Matriz 8x8 | 48,7 | MIT | CPU, search guiado por modelo |
| Steiner-Gauss (PyZX) | Matriz 8x8 | 63,6 | No disponible en la model card | CPU, algoritmo clasico |
| Mejor de otros cuatro metodos (segun el autor) | Matriz 8x8 | No medido (en otros entrenamientos: 54,6) | No disponible | Busqueda aleatoria/beam search, 9,6 core-s por matriz |
| Tres entrenamientos adicionales del mismo metodo | Matriz 8x8 | 50,8 / 49,4 / 50,0 | MIT (mismo proyecto) | CPU, ~1 hora de entrenamiento cada uno |

Los datos comparativos son proporcionados unicamente por el autor; no hay comparaciones con otros modelos de sintesis CNOT publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo conoce puertas CNOT sobre una linea de 8 qubits; otra topologia o otro numero de qubits requiere entrenamiento propio.
- Los circuitos generados se validaron por simulacion sobre cada uno de los 8 bits de entrada; ninguno se ejecuto en un computador cuantico real.
- Los tiempos de los metodos competidores se limitaron a 9,6 core-segundos por matriz y no incluyen la hora de entrenamiento del modelo: la comparativa de calidad no es de coste total.
- No es un modelo de lenguaje: no genera texto, codigo ni tiene capacidades multilingues; los campos de idioma, cuantizacion y benchmarks estandar (MMLU, HumanEval, GSM8K) no aplican o no estan disponibles.
- Los resultados numericos provienen solo de la model card del autor (100 matrices aleatorias); no hay evaluacion independiente publicada.
- Licencia MIT permite uso comercial, pero conviene revisar los terminos de las dependencias (frugl, safetensors, huggingface_hub) en produccion.
- Riesgo de alucinacion en el sentido clasico no aplica; el riesgo relevante es el sesgo del entrenamiento hacia la distribucion de paseos aleatorios, que podria afectar a matrices atipicas. La verificacion integrada mitiga la probabilidad de devolver un circuito incorrecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/cnot-circuits-8-qubits-frugl
- Paper FrugalCube (arXiv 2612.07292): https://arxiv.org/abs/2612.07292
- Ejemplo de entrenamiento en GitHub: https://github.com/ambujone/frugl/tree/main/examples/circuits
- Repositorio `frugl` (referenciado en la model card): https://github.com/ambujone/frugl
- Licencia del repositorio (MIT): https://huggingface.co/ambuj1/cnot-circuits-8-qubits-frugl/blob/main/LICENSE
