# DavidAkh/RBM-A1

## Resumen

RBM-A1 es una máquina de Boltzmann restringida (RBM) entrenada para tomografía de estados cuánticos neuronales (*neural quantum state tomography*), es decir, la reconstrucción de una función de onda cuántica oculta a partir de datos de medición simulados. Lo desarrolla DavidAkh como reimplementación del método descrito por Torlai et al. en *Nature Physics* 14, 447 (2018), y forma parte de un estudio comparativo llamado Eidos junto a los modelos Eidos-1M, RNN y RBM-A4, todos entrenados sobre exactamente los mismos datos.

No es un modelo de lenguaje ni un transformer generativo: es un modelo científico de tamaño muy reducido, con una unidad oculta por qubit, implementado en MLX para Apple Silicon. Cada checkpoint reconstruye un único estado cuántico concreto (GHZ, W, cadena de Ising crítica, cadena de Heisenberg o W con fases ocultas) para un número fijo de qubits (4, 8, 12 o 16), entrenado con 100.000 mediciones por configuración.

Su relevancia es metodológica: sirve como línea base clásica (RBM) frente a arquitecturas más expresivas (RNN, transformers) en el problema de aprender representaciones de estados cuánticos de muchos cuerpos, y publica fidelidades de reconstrucción medibles y reproducibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Máquina de Boltzmann restringida (RBM) con 1 unidad oculta por qubit |
| Parámetros totales | No disponible (depende de n; escala linealmente con el número de qubits, ~2n pesos más sesgos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (pesos en float32) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), un `best_model.safetensors` por estado y número de qubits |

## Arquitectura y entrenamiento

La arquitectura es una RBM estándar con una capa visible de n qubits y una capa oculta de n unidades (una por qubit), que define una distribución de probabilidad sobre configuraciones de espín en la base computacional. La función de onda se obtiene a partir de las amplitudes positivas generadas por la red, y el modelo se evalúa calculando la fidelidad entre el estado reconstruido y el estado objetivo.

El entrenamiento se realizó con 100.000 mediciones simuladas por configuración (semilla 0), y el checkpoint se selecciona por pérdida sobre un conjunto de validación retenido. Los estados cubiertos son GHZ, W, cadena de Ising crítica, cadena de Heisenberg y W con fases ocultas, para 4, 8, 12 y 16 qubits. No se especifican en la información disponible detalles sobre el optimizador, la tasa de aprendizaje ni el número de épocas; el repositorio de código en GitHub contiene los detalles completos de entrenamiento.

## Capacidades

- Reconstrucción de funciones de onda cuánticas (todas las 2^n amplitudes) a partir de mediciones simuladas, mediante `full_wavefunction(model, n)`.
- Modelado de estados de muchos cuerpos con estructura de entrelazamiento variada: GHZ, W, Ising crítica, Heisenberg y W con fases ocultas.
- Cálculo de fidelidad de reconstrucción frente al estado objetivo, con resultados publicados por estado y número de qubits.
- Ejecución en Apple Silicon mediante MLX.
- No soporta generación de texto, código, matemáticas simbólicas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Línea base en investigación de tomografía cuántica neuronal: usar RBM-A1 como referencia clásica al comparar nuevas arquitecturas (RNN, transformers) sobre los mismos estados y datos, tal como hace el estudio Eidos.
- Validación de pipelines de reconstrucción: comprobar que el código de carga, preprocesado de mediciones y cálculo de fidelidad funciona correctamente antes de probar modelos más complejos.
- Estudio de escalado en número de qubits: comparar la fidelidad de un mismo estado (por ejemplo, GHZ) en 4, 8, 12 y 16 qubits para analizar cómo degrada la reconstrucción con el tamaño del sistema.
- Análisis de estados difíciles: el caso W con fases ocultas a 16 qubits (fidelidad 0.2185) sirve para estudiar los límites de expresividad de una RBM con una unidad oculta por qubit.
- Docencia y reproducibilidad: reproducir el experimento de Torlai et al. (2018) con código abierto y pesos publicados en un Mac con Apple Silicon.
- Integración en flujos de investigación con MLX: incorporar el modelo como componente de experimentos que ya usen el framework MLX de Apple.

## Benchmarks y rendimiento

Fidelidad de reconstrucción (1.0 = reconstrucción perfecta), según la model card:

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 0.9993 | 0.9983 | 0.9972 | 0.9962 |
| W | 0.9977 | 0.9986 | 0.9982 | 0.9982 |
| Cadena de Ising (crítica) | 0.9999 | 0.9995 | 0.9988 | 0.9977 |
| Cadena de Heisenberg | 0.9503 | 0.8826 | 0.9412 | 0.9028 |
| W con fases ocultas | 0.9985 | 0.9978 | 0.9513 | 0.2185 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y los pesos son float32 de dimensión reducida, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en Apple Silicon mediante MLX, no en GPU NVIDIA.
- Cabe en cualquier equipo consumer con Apple Silicon; no se documenta soporte para GPU de consumo NVIDIA ni para CPU genérica.
- Opciones de despliegue: MLX con el código del repositorio `davidakh/Quantum-Tomography`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Fidelidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RBM-A1 | RBM, 1 unidad oculta por qubit | No disponible | No aplica | Hasta 0.9999 (Ising, 4 qubits); 0.2185 en el caso más difícil | MIT | Hugging Face y GitHub |
| RBM-A4 | RBM, 4 unidades ocultas por qubit | No disponible | No aplica | No disponible en esta información | No disponible | Estudio Eidos |
| RNN | Red neuronal recurrente | No disponible | No aplica | No disponible en esta información | No disponible | Estudio Eidos |
| Eidos-1M | No disponible | No disponible | No aplica | No disponible en esta información | No disponible | Estudio Eidos |

Los tres modelos comparables pertenecen al mismo estudio Eidos y se entrenaron sobre datos idénticos; los resultados completos se encuentran en el repositorio de GitHub del autor, pero no están incluidos en la información disponible.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un único estado cuántico concreto y un número fijo de qubits; no es un modelo generalizable a otros estados ni a otros tamaños.
- Requiere el código del repositorio de GitHub y un Mac con Apple Silicon (MLX); no funciona de forma autónoma solo con los pesos.
- La fidelidad cae drásticamente en el caso W con fases ocultas a 16 qubits (0.2185), lo que evidencia la limitación de expresividad de una RBM con una unidad oculta por qubit.
- Los datos de entrenamiento son mediciones simuladas, no datos experimentales reales; el rendimiento en tomografía con ruido experimental no está documentado.
- No es una reimplementación del código original de Torlai et al., sino una reimplementación independiente del método.
- No aplica riesgo de alucinación, sesgos lingüísticos ni restricciones de idioma por tratarse de un modelo científico sin capacidades de lenguaje.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte.
- No se especifican detalles de entrenamiento (optimizador, épocas, hiperparámetros) en la model card; deben consultarse en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAkh/RBM-A1
- Repositorio de código y resultados: https://github.com/davidakh/Quantum-Tomography
- Artículo de referencia: Torlai et al., *Neural-network quantum state tomography*, Nature Physics 14, 447 (2018)
