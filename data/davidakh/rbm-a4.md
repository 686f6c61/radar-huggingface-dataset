# DavidAkh/RBM-A4

## Resumen

RBM-A4 es una máquina de Boltzmann restringida (RBM) con 4 unidades ocultas por qubit, entrenada para tomografía de estados cuánticos neuronales (neural quantum state tomography). El modelo reconstruye la función de onda de un estado cuántico concreto a partir de 100.000 medidas simuladas, siguiendo el método descrito por Torlai et al. en Nature Physics 14, 447 (2018). Lo desarrolla DavidAkh como reimplementación propia, no como código de los autores originales del paper.

Forma parte del estudio Eidos, en el que se comparan cuatro aproximaciones (Eidos-1M, RNN, RBM-A1 y RBM-A4) sobre exactamente los mismos datos de entrenamiento. El repositorio contiene un modelo entrenado por cada estado de prueba (GHZ, W, cadena de Ising crítica, cadena de Heisenberg y W con fases ocultas) y por cada número de qubits (4, 8, 12 y 16), con pesos en float32 en formato safetensors.

No es un modelo de lenguaje ni un modelo generativo de propósito general: cada checkpoint describe un único estado cuántico y solo es válido para ese estado y ese número de qubits. La relevancia es metodológica, como línea base reproducible para comparar arquitecturas de estados cuánticos neuronales, y su utilidad está ligada al código del repositorio asociado, que requiere MLX sobre Apple silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Máquina de Boltzmann restringida (RBM) con 4 unidades ocultas por qubit |
| Parámetros totales | No disponible (depende del número de qubits: escala con 4·n unidades ocultas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la entrada es un conjunto de medidas de n qubits) |
| Tipos de cuantización | No disponible (pesos en float32) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Librería | MLX |
| Estados cubiertos | GHZ, W, cadena de Ising crítica, cadena de Heisenberg, W con fases ocultas |
| Números de qubits | 4, 8, 12 y 16 |
| Datos de entrenamiento | 100.000 medidas simuladas por modelo (seed 0) |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es una RBM estándar adaptada a la representación de estados cuánticos: la capa visible codifica las configuraciones de espín de n qubits y la capa oculta tiene 4·n unidades, de modo que la amplitud de la función de onda se obtiene como la suma exponencial sobre las unidades ocultas. El modelo se entrena de forma supervisada sobre datos de medición simulados, con 100.000 muestras por checkpoint y semilla fija (seed 0), y el checkpoint final se selecciona por pérdida sobre un conjunto de validación (held-out loss).

La innovación respecto al trabajo original de Torlai et al. no está en la arquitectura, sino en la reproducibilidad: la reimplementación se entrena sobre exactamente los mismos datos que los demás modelos del estudio Eidos (Eidos-1M, RNN y RBM-A1), lo que permite una comparación controlada entre arquitecturas. No se documentan en la información disponible detalles sobre RLHF, DPO ni sobre decodificación especulativa, atención lineal u otras técnicas, que no aplican a este tipo de modelo.

## Capacidades

- Reconstrucción de la función de onda completa de un estado cuántico de n qubits: la función `full_wavefunction` devuelve las 2^n amplitudes.
- Estimación de fidelidad entre el estado reconstruido y el estado objetivo, con valores entre 0 y 1.
- Modelado de estados con entrelazamiento de distintos tipos: GHZ, W, cadenas de Ising críticas y cadenas de Heisenberg.
- Representación de estados con fases ocultas (variante "W with hidden phases"), lo que exige amplitudes complejas y no solo positivas.
- Escalado a 4, 8, 12 y 16 qubits mediante checkpoints independientes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión ni audio.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Línea base en investigación de tomografía cuántica: sirve como referencia de fidelidad para comparar arquitecturas más expresivas (Eidos-1M, RNN) sobre los mismos datos, tal como plantea el estudio Eidos.
- Validación de pipelines de reconstrucción de estados: al cubrir cinco estados y cuatro tamaños, permite comprobar de extremo a extremo que el código de entrenamiento e inferencia funciona antes de pasar a modelos mayores.
- Estudio del efecto del número de qubits en la fidelidad: la caída documentada de 0,9992 a 0,9539 en la cadena de Heisenberg entre 4 y 16 qubits permite analizar dónde se degrada la representación.
- Docencia y divulgación: la estructura simple de la RBM (4 unidades ocultas por qubit) y la API mínima del repositorio la hacen adecuada para explicar estados cuánticos neuronales con código ejecutable.
- Reproducción de resultados publicados: permite replicar las cifras de fidelidad del paper de Torlai et al. con una implementación independiente y datos de semilla fija.
- Análisis de estados con fases ocultas: la variante "W with hidden phases" sirve para estudiar cómo una RBM maneja amplitudes complejas frente a estados de fase conocida.
- Benchmarking de hardware y frameworks: al ejecutarse con MLX sobre Apple silicon, permite medir el coste de reconstruir funciones de onda de hasta 2^16 amplitudes en ese entorno.

## Benchmarks y rendimiento

La model card publica fidelidad de reconstrucción (1,0 = reconstrucción perfecta) para cada estado y número de qubits:

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 0,9996 | 0,9992 | 0,9987 | 0,9975 |
| W | 0,9996 | 0,9991 | 0,9989 | 0,9988 |
| Cadena de Ising (crítica) | 0,9998 | 0,9994 | 0,9980 | 0,9959 |
| Cadena de Heisenberg | 0,9992 | 0,9951 | 0,9826 | 0,9539 |
| W con fases ocultas | 0,9994 | 0,9991 | 0,9985 | 0,9847 |

No se han publicado en la información disponible resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K ni similares), que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio figura como 0,0 GB y los pesos son float32; el coste en memoria crece con el número de qubits y con las 2^n amplitudes que genera `full_wavefunction`.
- GPU recomendadas: no se especifican. El modelo está diseñado para ejecutarse con MLX sobre Apple silicon (Mac con chip de la serie M), no sobre GPU NVIDIA.
- GPU de consumo: no disponible; el requisito documentado es un Mac con Apple silicon, no una GPU discreta.
- Opciones de despliegue: MLX con el código del repositorio https://github.com/davidakh/Quantum-Tomography. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Fidelidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RBM-A4 | RBM, 4 unidades ocultas por qubit | No disponible | No aplica | 0,9539–0,9998 según estado y qubits | MIT | Hugging Face + GitHub |
| RBM-A1 | RBM, 1 unidad oculta por qubit (estudio Eidos) | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Estudio Eidos |
| RNN | Red neuronal recurrente (estudio Eidos) | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Estudio Eidos |
| Eidos-1M | No disponible | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Estudio Eidos |

Los tres modelos comparables pertenecen al mismo estudio y se entrenaron sobre datos idénticos, pero la información disponible no incluye sus cifras de fidelidad ni sus detalles de arquitectura, por lo que no es posible una comparación cuantitativa completa.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un único estado cuántico y un único número de qubits; no es un modelo general y no puede reutilizarse fuera de esa combinación.
- La fidelidad se degrada con el tamaño: en la cadena de Heisenberg baja de 0,9992 (4 qubits) a 0,9539 (16 qubits), lo que limita su uso en sistemas grandes.
- Los datos de entrenamiento son medidas simuladas, no datos de un experimento real; el rendimiento sobre datos experimentales no está documentado.
- Requiere el código del repositorio y un Mac con Apple silicon (MLX); no se documenta compatibilidad con otros entornos.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni agentes, y no debe evaluarse con benchmarks de ese tipo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje natural.
- La licencia MIT permite uso comercial, pero el modelo depende del código del repositorio, cuya licencia no se detalla en la información disponible.
- El repositorio figura con 0 descargas y 0 likes, y la fecha de creación indicada es 2026-12-07; conviene verificar la vigencia y el estado del proyecto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAkh/RBM-A4
- Repositorio de código y resultados del estudio Eidos: https://github.com/davidakh/Quantum-Tomography
- Paper de referencia del método: Torlai et al., "Neural-network quantum state tomography", Nature Physics 14, 447 (2018)
