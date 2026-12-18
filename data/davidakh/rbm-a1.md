# DavidAkh/RBM-A1

## Resumen

RBM-A1 es una máquina de Boltzmann restringida (RBM) entrenada para tomografía de estados cuánticos neuronales, es decir, reconstruir un estado cuántico oculto a partir de datos de medición simulados. Lo desarrolla DavidAkh como parte del estudio Eidos, que compara Eidos-1M, una RNN, RBM-A1 y RBM-A4 sobre exactamente los mismos datos. RBM-A1 es una reimplementación del método descrito por Torlai et al. (Nature Physics 14, 447, 2018), no el código original de dichos autores.

El modelo emplea una unidad oculta por qubit y se distribuye como un conjunto de checkpoints independientes: uno por cada estado de prueba y número de qubits (4, 8, 12 y 16), cada uno entrenado con 100.000 mediciones (semilla 0). Cada checkpoint reconstruye un único estado concreto; por ejemplo, el modelo de 12 qubits del modelo de Heisenberg solo describe ese estado. Los pesos están en formato safetensors (float32) y la librería es MLX, lo que restringe la ejecución a Mac con Apple Silicon.

Su relevancia es metodológica: sirve como línea base de referencia para evaluar arquitecturas más complejas (Eidos-1M, RNN, RBM-A4) en tareas de reconstrucción de estados cuánticos, con fidelidades publicadas que alcanzan 0,9999 en cadenas de Ising críticas de 4 qubits y caen hasta 0,2185 en el estado W con fases ocultas de 16 qubits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Máquina de Boltzmann restringida (RBM), 1 unidad oculta por qubit |
| Parámetros totales | No disponible (depende del número de qubits; 1 unidad oculta por qubit) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (pesos en float32) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Librería | MLX |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

RBM-A1 es una máquina de Boltzmann restringida con una unidad oculta por qubit, siguiendo el esquema de representación de estados cuánticos neuronales de Torlai et al. (2018). La red representa la función de onda del estado cuántico y se entrena para ajustar las amplitudes a partir de mediciones simuladas. Cada checkpoint se entrena con 100.000 mediciones (semilla 0) sobre un estado y un número de qubits determinados.

El repositorio contiene un modelo entrenado por cada estado de prueba y número de qubits: GHZ, W, cadena de Ising crítica, cadena de Heisenberg y estado W con fases ocultas, para 4, 8, 12 y 16 qubits. Cada directorio `<state>/n<qubits>/` incluye `best_model.safetensors` (checkpoint seleccionado por pérdida en validación) y `result.json` con la configuración, la fidelidad y el historial completo de entrenamiento. No se dispone de información sobre el optimizador, la tasa de aprendizaje ni la composición exacta del conjunto de mediciones más allá de los 100.000 shots indicados.

## Capacidades

- Reconstrucción de estados cuánticos (tomografía) a partir de mediciones simuladas, mediante la obtención de las 2^n amplitudes de la función de onda con `full_wavefunction`.
- Especialización por estado: cada checkpoint reconstruye un único estado cuántico (GHZ, W, Ising, Heisenberg, W con fases ocultas) y un número concreto de qubits (4, 8, 12, 16).
- Evaluación cuantitativa mediante fidelidad (1,0 = reconstrucción perfecta), registrada en `result.json`.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas, visión, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Ejecución restringida a Apple Silicon mediante MLX, con el código del repositorio Quantum-Tomography.

## Casos de uso

- Línea base de comparación en investigación: RBM-A1 se usa como referencia para medir cuánto mejora Eidos-1M o RBM-A4 sobre el mismo conjunto de datos y estados; su fidelidad conocida permite cuantificar la ganancia de arquitecturas más complejas.
- Validación de métodos de tomografía cuántica: sirve para reproducir el experimento de Torlai et al. (2018) y comprobar que una implementación propia alcanza fidelidades equivalentes en estados GHZ, W e Ising.
- Estudio de escalado en número de qubits: al disponer de checkpoints para 4, 8, 12 y 16 qubits, permite analizar cómo degrada la fidelidad al crecer el sistema (por ejemplo, de 0,9993 a 0,9962 en GHZ).
- Análisis de estados con estructura compleja: el estado W con fases ocultas muestra una caída abrupta de fidelidad (0,2185 a 16 qubits), lo que lo convierte en un caso de prueba para diagnosticar los límites de la representación RBM.
- Docencia y formación en machine learning cuántico: el código de carga (`build_model`, `full_wavefunction`) y los checkpoints permiten ilustrar la representación neuronal de funciones de onda en un entorno reproducible.
- Verificación de pipelines de simulación: los `result.json` con historial de entrenamiento y fidelidad sirven para comprobar la coherencia de nuevas implementaciones frente a una referencia publicada.

## Benchmarks y rendimiento

Fidelidades publicadas en la model card (1,0 = reconstrucción perfecta):

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 0,9993 | 0,9983 | 0,9972 | 0,9962 |
| W | 0,9977 | 0,9986 | 0,9982 | 0,9982 |
| Cadena de Ising (crítica) | 0,9999 | 0,9995 | 0,9988 | 0,9977 |
| Cadena de Heisenberg | 0,9503 | 0,8826 | 0,9412 | 0,9028 |
| W con fases ocultas | 0,9985 | 0,9978 | 0,9513 | 0,2185 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- Ejecución mediante MLX, lo que requiere un Mac con Apple Silicon (no se indica compatibilidad con GPU NVIDIA ni CPU x86).
- VRAM estimada: no disponible; los pesos están en float32 y el tamaño del repositorio figura como 0,0 GB, pero el número exacto de parámetros por checkpoint no se detalla.
- GPU recomendadas: no disponible; el requisito declarado es Apple Silicon con MLX.
- No se indica si cabe en GPU de consumo; la restricción de plataforma es el factor limitante.
- Opciones de despliegue: únicamente el código del repositorio Quantum-Tomography con MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Fidelidad (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RBM-A1 | RBM, 1 unidad oculta por qubit | No disponible | No aplica | 0,9999 (Ising 4q) a 0,2185 (W fases ocultas 16q) | MIT | Hugging Face (MLX) |
| RBM-A4 | RBM, 4 unidades ocultas por qubit | No disponible | No aplica | No disponible en la información | No disponible | Parte del estudio Eidos |
| Eidos-1M | No disponible | No disponible | No aplica | No disponible en la información | No disponible | Parte del estudio Eidos |
| RNN (Eidos) | Red neuronal recurrente | No disponible | No aplica | No disponible en la información | No disponible | Parte del estudio Eidos |
| Torlai et al. (2018) | RBM original | No disponible | No aplica | Método de referencia | No disponible | Publicación (Nature Physics) |

Los tres modelos del estudio Eidos se comparan sobre datos idénticos, pero la información proporcionada no incluye sus fidelidades ni sus especificaciones completas.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un único estado cuántico y un número de qubits concreto; no es un modelo generalizable a estados no vistos.
- La fidelidad cae de forma notable en sistemas con estructura compleja: 0,2185 en el estado W con fases ocultas de 16 qubits y valores entre 0,8826 y 0,9503 en la cadena de Heisenberg.
- Dependencia de plataforma: requiere MLX y Apple Silicon, lo que limita su uso en clústeres con GPU NVIDIA.
- Es una reimplementación propia del método de Torlai et al., no el código original de los autores; la reproducibilidad depende del repositorio Quantum-Tomography.
- El repositorio figura con 0 descargas y 0 likes, y sin pipeline definido; no hay evidencia de uso en producción.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre los resultados.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/RBM-A1
- Paper (DOI): https://doi.org/10.5281/zenodo.25013445
- Código (Eidos): https://github.com/davidakh/Eidos
- Código (Quantum-Tomography): https://github.com/davidakh/Quantum-Tomography
- Referencia del método: Torlai et al., Nature Physics 14, 447 (2018)
