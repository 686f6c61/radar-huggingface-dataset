# DavidAkh/RBM-A4

## Resumen

RBM-A4 es una máquina de Boltzmann restringida (Restricted Boltzmann Machine, RBM) implementada en MLX por DavidAkh como parte del estudio Eidos sobre tomografía cuántica neuronal. El modelo no es un modelo de lenguaje: es una red neuronal pequeña entrenada para reconstruir el estado cuántico de un sistema de espines a partir de datos de medición simulados, siguiendo el método de Torlai et al. (Nature Physics 14, 447, 2018). Concretamente, RBM-A4 emplea 4 unidades ocultas por qubit y se compara con Eidos-1M, un RNN y RBM-A1 sobre datos idénticos.

El repositorio contiene un modelo entrenado por cada estado de prueba y número de qubits (4, 8, 12 y 16), cada uno entrenado con 100.000 mediciones (semilla 0). Cada modelo reconstruye un único estado concreto: el modelo de 12 qubits del estado de Heisenberg solo describe ese estado. Los pesos se almacenan en float32 en formato safetensors y la fidelidad reportada es muy alta para estados GHZ, W e Ising crítico (por encima de 0,995 en todos los tamaños), y algo menor para la cadena de Heisenberg a 16 qubits (0,9539).

Es relevante ahora como referencia reproducible y ligera de tomografía cuántica neuronal, con código abierto (MIT) y resultados publicados en Zenodo, útil para investigadores que quieran comparar arquitecturas clásicas (RBM) frente a modelos más grandes como Eidos-1M en el mismo banco de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Restricted Boltzmann Machine (RBM), 4 unidades ocultas por qubit |
| Parametros totales | no disponible (depende del numero de qubits; 4 unidades ocultas por qubit) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), un checkpoint por estado y numero de qubits |

## Arquitectura y entrenamiento

RBM-A4 es una máquina de Boltzmann restringida con 4 unidades ocultas por qubit, una reimplementación propia de los autores del método descrito en Torlai et al. (Nature Physics 14, 447, 2018), no el código original. Se entrena para tomografía cuántica neuronal: reconstruir un estado cuántico oculto a partir de datos de medición simulados. Cada modelo del repositorio se entrena sobre 100.000 mediciones (semilla 0) para un estado y un número de qubits determinados.

El repositorio incluye modelos para los estados GHZ, W, cadena de Ising crítica, cadena de Heisenberg y W con fases ocultas, en configuraciones de 4, 8, 12 y 16 qubits. El checkpoint seleccionado (best_model.safetensors) se elige por pérdida en un conjunto de validación (held-out loss). El entrenamiento se realizó con MLX sobre Apple silicon, y el código de carga y evaluación está en el repositorio Quantum-Tomography del autor. No se dispone de información sobre número total de tokens, composición del dataset más allá de las mediciones simuladas, ni sobre uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Reconstrucción de estados cuánticos (tomografía) a partir de mediciones simuladas, devolviendo todas las amplitudes de la función de onda (2^n amplitudes) mediante `full_wavefunction`.
- Evaluación de fidelidad del estado reconstruido frente al estado objetivo (1,0 = reconstrucción perfecta).
- Especialización por estado y número de qubits: cada checkpoint reconstruye un único estado concreto.
- Ejecución en Apple silicon mediante MLX.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (etiquetas think), visión, audio ni otras capacidades multimodales.

## Casos de uso

- Validación de métodos de tomografía cuántica: servir como línea base clásica (RBM) frente a arquitecturas más grandes como Eidos-1M, RNN o RBM-A1 sobre los mismos datos y semilla, permitiendo comparar fidelidad y coste computacional.
- Investigación en estados de espín de hasta 16 qubits: reconstruir estados GHZ, W, Ising crítico y Heisenberg a partir de 100.000 mediciones simuladas, con fidelidades reportadas entre 0,9539 y 0,9998 según estado y tamaño.
- Reproducción de resultados de Torlai et al. (2018): el modelo es una reimplementación del método original, útil para verificar resultados publicados con código abierto bajo licencia MIT.
- Docencia y prototipado en computación cuántica: el flujo de carga (`make_state`, `build_model`, `load_weights`, `full_wavefunction`) permite experimentar con estados pequeños (4 y 8 qubits) en un Mac con Apple silicon sin infraestructura GPU dedicada.
- Benchmark de fidelidad por tamaño de sistema: los resultados publicados permiten estudiar cómo degrada la reconstrucción al aumentar el número de qubits (por ejemplo, Heisenberg pasa de 0,9992 a 4 qubits a 0,9539 a 16 qubits).
- Base para extensiones de tomografía neuronal: al ser código MIT y pesos safetensors en float32, se puede reentrenar o adaptar a otros estados y configuraciones de unidades ocultas dentro del marco del estudio Eidos.

## Benchmarks y rendimiento

Fidelidad de reconstrucción reportada en la model card (1,0 = reconstrucción perfecta):

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 0,9996 | 0,9992 | 0,9987 | 0,9975 |
| W | 0,9996 | 0,9991 | 0,9989 | 0,9988 |
| Ising chain (critical) | 0,9998 | 0,9994 | 0,9980 | 0,9959 |
| Heisenberg chain | 0,9992 | 0,9951 | 0,9826 | 0,9539 |
| W with hidden phases | 0,9994 | 0,9991 | 0,9985 | 0,9847 |

No se han publicado en la información disponible resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.), ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de una RBM con 4 unidades ocultas por qubit y pesos en float32, el tamaño es muy reducido (el repositorio completo ocupa 0,0 GB según Hugging Face).
- GPU recomendadas: no se especifican; el autor indica que requiere Apple silicon (MLX).
- Cabe en hardware de consumo: sí, en equipos Apple silicon; no se indica compatibilidad con GPU NVIDIA ni CUDA.
- Opciones de despliegue: MLX sobre Apple silicon con el código del repositorio https://github.com/davidakh/Quantum-Tomography; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Dentro del estudio Eidos se comparan Eidos-1M, un RNN, RBM-A1 y RBM-A4 sobre datos idénticos, pero la información disponible no incluye los resultados numéricos de los otros modelos, por lo que no se puede construir una tabla comparativa con cifras.

| Modelo | Arquitectura | Unidades ocultas por qubit | Licencia | Disponibilidad |
|---|---|---|---|---|
| RBM-A4 | RBM (MLX) | 4 | MIT | Hugging Face (DavidAkh/RBM-A4) |
| RBM-A1 | RBM | 1 | no disponible | Estudio Eidos (repositorio del autor) |
| RNN | RNN | no disponible | no disponible | Estudio Eidos (repositorio del autor) |
| Eidos-1M | no disponible | no disponible | no disponible | Estudio Eidos (repositorio del autor) |

## Limitaciones y advertencias

- Cada modelo reconstruye un único estado y número de qubits: no es un modelo generalizable a estados arbitrarios sin reentrenar.
- Es una reimplementación propia del método de Torlai et al. (2018), no el código original de los autores.
- Requiere Apple silicon y MLX; no se indica soporte para otras plataformas.
- La fidelidad se degrada con el tamaño del sistema en estados de Heisenberg (0,9539 a 16 qubits) y en W con fases ocultas (0,9847 a 16 qubits).
- Los resultados proceden de datos de medición simulados, no de experimentos reales.
- Al no ser un modelo de lenguaje, no tiene sesgos lingüísticos ni riesgo de alucinación en el sentido habitual, pero tampoco capacidades de generación de texto, tool calling ni agentes.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la información de la model card es la única fuente disponible sobre el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/RBM-A4
- Paper: https://doi.org/10.5281/zenodo.25013445
- Código (Eidos): https://github.com/davidakh/Eidos
- Código y resultados (Quantum-Tomography): https://github.com/davidakh/Quantum-Tomography
- Referencia del método: Torlai et al., Nature Physics 14, 447 (2018)
