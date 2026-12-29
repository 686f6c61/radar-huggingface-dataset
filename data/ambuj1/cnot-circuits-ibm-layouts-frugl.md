# ambuj1/cnot-circuits-ibm-layouts-frugl

## Resumen

Este repositorio, publicado por el usuario ambuj1 bajo la librería `frugl`, contiene cuatro modelos especializados en la síntesis de circuitos CNOT sobre layouts de 8 qubits de IBM (8qJ, 8qT2, 8qF y 8qT1). No se trata de un modelo de lenguaje generalista, sino de una familia de redes neuronales pequeñas (465.679 pesos, 1,9 MB cada una) que guían una búsqueda combinatoria para encontrar circuitos CNOT más cortos que los producidos por los modelos de Qiskit AI de IBM.

El problema que resuelve es la síntesis de circuitos lineales invertibles sobre una topología de conectividad restringida: dado un layout de chip cuántico y una matriz invertible de 8x8, el modelo propone una secuencia de puertas CNOT entre vecinos que implementa dicha matriz. Según la model card, los cuatro modelos obtienen puertas CNOT entre un 4 % y un 5 % menos que los modelos de IBM en el mejor de 10.000 intentos.

Es relevante porque demuestra que un modelo de 1,9 MB entrenado en un solo núcleo de CPU en menos de una hora puede superar a modelos entrenados en A100 por IBM, empleando búsqueda por haz (beam search) con el modelo como heurística. El método proviene de FrugalCube (arXiv 2612.07292) de Romain Goldenchtein, que lo aplica al cubo de Rubik y a circuitos CNOT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal guiado por búsqueda por haz; red pequeña de 465.679 pesos) |
| Parametros totales | 465.679 por modelo (cuatro checkpoints: 8qJ, 8qT2, 8qF, 8qT1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints `.ck` (los carga `circuits.py`) y `-weights.safetensors` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (número de capas, dimensión de las representaciones, tipo de bloque). Sí indica que el modelo aprende a partir de 85.334 caminatas aleatorias de 300 puertas que parten de la identidad: para cada estado predice la última puerta de la caminata y cuántas puertas la precedieron. En inferencia se combinan cuatro variantes del objetivo (la matriz, su inversa, su transpuesta y la transpuesta de su inversa), se ejecuta búsqueda hacia la identidad manteniendo los 2.048 estados más prometedores en cada paso, y una tabla exacta resuelve las últimas 5 puertas.

El modelo está implementado en 44 líneas de `frugl`, un lenguaje y compilador de código abierto para entrenar LLMs. El entrenamiento se realizó en un único núcleo de CPU en menos de una hora, con un conjunto de datos de 1 GB generado por el propio `circuits.py`, sin datos externos. Cada checkpoint corresponde a un layout concreto de 8 qubits (tabla de qubits unidos por puerta CNOT: 7 aristas en cada caso).

## Capacidades

- Síntesis de circuitos CNOT para matrices invertibles 8x8 sobre cuatro layouts de IBM: 8qJ, 8qT2, 8qF y 8qT1.
- Búsqueda guiada por el modelo con haz de 2.048 estados, combinando matriz original, inversa, transpuesta y transpuesta de la inversa.
- Verificación del resultado: cada circuito generado se comprueba antes de devolverse, y el programa detecta si la matriz de entrada no es invertible.
- Resolución exacta de las últimas 5 puertas mediante tabla precalculada.
- Generación de datos de entrenamiento sintéticos mediante `circuits.py data`.
- Reproducibilidad completa del entrenamiento (`frugl train` con un solo hilo).
- No dispone de generación de texto, razonamiento en lenguaje natural, tool calling, visión, audio ni capacidades multilingües.

## Casos de uso

- Transpilación de circuitos cuánticos sobre chips IBM: dado un chip con topología de 8 qubits y una función lineal invertible (matriz binaria 8x8), el modelo devuelve una secuencia de puertas CNOT entre vecinos que la implementa con menos puertas que la transpilación basada en Qiskit AI.
- Reducción de errores en hardware NISQ: como cada puerta introduce una probabilidad de error, reducir en 1-2 puertas CNOT por circuito (entre un 4 % y un 5 % según la model card) se traduce directamente en menor puerta-de-fidelidad acumulada en circuitos repetidos.
- Integración en pipelines de compilación cuántica: el modelo se puede ejecutar sin GPU, en CPU, dentro de un paso de compilación que recibe una matriz binaria y devuelve la secuencia de puertas, con verificación automática de corrección.
- Compresión de circuitos en middleware cuántico: los circuitos CNOT son la base de funciones lineales (por ejemplo, transformaciones de basis y codificación de paridad) y pueden sustituir el resultado de un transpilador local en la fase de optimización.
- Investigación en optimización combinatoria: como referencia reproducible para estudiar heurísticas learned-guided beam search sobre espacios combinatorios enormes (5,3 x 10^18 matrices invertibles 8x8).
- Reproducción y extensión de FrugalCube: entrenar checkpoints nuevos para otros layouts de 8 qubits modificando el fichero `circuits.frugl` y regenerando los datos con `circuits.py`.
- Evaluación comparativa frente a Qiskit AI: el script `ibm.py` permite reproducir la comparación con los modelos de `qiskit-ibm-transpiler` 0.18.0 sin cuenta de IBM.

## Benchmarks y rendimiento

Resultados de la model card: puertas CNOT promedio sobre 200 matrices de prueba por layout.

| Layout | IBM Qiskit AI (mejor de 10.000 intentos) | Estos modelos | Menor / igual / mayor que IBM |
|---|---|---|---|
| 8qJ | 38,88 | 37,25 | 149 / 39 / 12 |
| 8qT2 | 39,49 | 37,94 | 145 / 42 / 13 |
| 8qF | 43,12 | 40,89 | 165 / 30 / 5 |
| 8qT1 | 45,40 | 42,98 | 176 / 18 / 6 |

En el ejemplo de la model card para 8qJ, el modelo produce 38 puertas CNOT mientras que IBM Qiskit AI necesita 39 en el mejor de 10.000 intentos. Los modelos superan a IBM en la mayoría de matrices (entre 145 y 176 de 200 según layout) y empatan o empeoran en una minoría. No se publican otros benchmarks de la familia.

## Requisitos de hardware

- VRAM: ninguno los modelos pesan 1,9 MB cada uno y la inferencia es en CPU; no se requiere GPU.
- CPU: la model card indica que basta un núcleo para el entrenamiento (menos de una hora) y la búsqueda se ejecuta en CPU.
- GPU recomendadas: no aplica; no hay requisitos de GPU documentados.
- Compatible con hardware doméstico: sí, en cualquier CPU con Python 3 y compilador de C (para `frugl`).
- Despliegue: `pip install -U frugl numpy safetensors huggingface_hub`; ejecución con `python3 circuits.py <layout> solve <8 filas binarias>`; la librería `frugl` se usa también para entrenar.
- Latencia y throughput: no disponible; la búsqueda por haz de 2.048 estados por paso y la combinación de 4 búsquedas paralelas dominan el coste. No se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IBM Qiskit AI (`Qiskit/ai-transpiler_linear-functions`) | Modelos neuronales de transpilación | no disponible | Síntesis de circuitos lineales sobre layouts de 8 qubits | no disponible en la información | Hugging Face (diciembre de 2025) |
| ambuj1 `cnot-circuits-8-qubits-frugl` | Modelo neuronal + búsqueda por haz | 465.679 | Síntesis CNOT sobre 8 qubits en línea | MIT (asociada al repositorio `cnot-circuits-ibm-layouts-frugl`) | Hugging Face |
| ambuj1 `cnot-circuits-ibm-layouts-frugl` (este) | Modelo neuronal + búsqueda por haz | 465.679 por layout | Síntesis CNOT sobre layouts 8qJ, 8qT2, 8qF, 8qT1 de IBM | MIT | Hugging Face |

La comparación directa con IBM Qiskit AI se ha publicado solo sobre las métricas de puertas CNOT promedio (ver sección de benchmarks). No se han publicado comparativas con parámetros, contexto o licencia de IBM en la información disponible.

## Limitaciones y advertencias

- Cada checkpoint sabe únicamente CNOT sobre su layout concreto; IBM tiene más layouts de 8 qubits que los cuatro cubiertos.
- Los circuitos generados se han simulado; ninguno se ha ejecutado en un ordenador cuántico real.
- La comparación con IBM proviene de los modelos locales de `qiskit-ibm-transpiler` 0.18.0 y del mejor de 10.000 intentos; no se detalla la configuración exacta de la búsqueda de IBM en todos los casos.
- La matriz de entrada debe ser invertible; el programa rechaza las no invertibles.
- No se documenta la arquitectura interna de la red ni el protocolo de cuantización; la reutilización fuera de `circuits.py` depende de los `.safetensors`.
- El modelo no es un LLM y no tiene capacidades de lenguaje, visión ni tool calling.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto recién publicado (creado el 2026-12-29) sin validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ambuj1/cnot-circuits-ibm-layouts-frugl
- Modelo para 8 qubits en línea: https://huggingface.co/ambuj1/cnot-circuits-8-qubits-frugl
- Modelos de IBM comparados: https://huggingface.co/Qiskit/ai-transpiler_linear-functions
- Paper FrugalCube (arXiv 2612.07292): https://arxiv.org/abs/2612.07292
- Ejemplo de entrenamiento en GitHub: https://github.com/ambujone/frugl/tree/main/examples/circuits
