# DavidAkh/Eidos-25M

## Resumen

Eidos-25M es un transformer autorregresivo de aproximadamente 25 millones de parámetros (8 capas, dimensión de modelo 512) desarrollado por DavidAkh y entrenado para una tarea muy específica: la tomografía de estados cuánticos neuronales (*neural quantum state tomography*). El modelo reconstruye un estado cuántico oculto a partir de datos de medición simulados, es decir, aprende a predecir amplitudes de probabilidad de un estado cuántico concreto a partir de observaciones parciales del mismo.

Forma parte del estudio Eidos, que compara varias arquitecturas (Eidos-1M, -5M y -25M, además de modelos RNN y RBM-A1/A4) sobre datos idénticos. El repositorio no contiene un modelo generalista, sino un conjunto de pesos entrenados por cada estado de prueba a 12 qubits, con 100.000 mediciones por estado (semilla 0). Cada checkpoint reconstruye un único estado: el modelo entrenado para la cadena de Heisenberg solo describe ese estado.

Es relevante para investigadores en computación cuántica y aprendizaje automático que quieran explorar cómo arquitecturas transformer pueden representar estados cuánticos de muchos cuerpos, comparar con aproximaciones basadas en redes neuronales restringidas (RBM) y reproducir resultados de fidelidad de reconstrucción. Está implementado en MLX y requiere Apple silicon para su ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (8 capas, d_model 512) |
| Parámetros totales | ~25M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 8 capas con dimensión de modelo 512, sumando aproximadamente 25 millones de parámetros. Está diseñado para modelar la distribución de amplitudes de un estado cuántico de 12 qubits, lo que implica un espacio de Hilbert de 2^12 = 4096 amplitudes. La generación autorregresiva permite factorizar esa distribución y reconstruir la función de onda completa mediante `full_wavefunction`.

El entrenamiento se realizó por estado de prueba, con 100.000 mediciones simuladas por estado (semilla 0), y el checkpoint se selecciona según la pérdida en un conjunto de validación (held-out loss). El repositorio incluye un modelo por cada estado a 12 qubits. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las mediciones simuladas, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La innovación principal es el uso de un transformer autorregresivo para representar estados cuánticos de muchos cuerpos y compararlo sistemáticamente con RNN y RBM bajo un protocolo idéntico.

## Capacidades

- Reconstrucción de estados cuánticos de 12 qubits a partir de mediciones simuladas.
- Predicción de amplitudes de la función de onda completa (2^n amplitudes) mediante `full_wavefunction`.
- Modelado autorregresivo de distribuciones de probabilidad sobre configuraciones de espín.
- Entrenamiento y evaluación por estado específico: GHZ, W, cadena de Ising crítica, cadena de Heisenberg y W con fases ocultas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en tomografía cuántica: reconstruir la función de onda de un estado de 12 qubits a partir de 100.000 mediciones simuladas, usando el checkpoint correspondiente al estado de interés y comparando la fidelidad con métodos clásicos.
- Comparación de arquitecturas: evaluar transformer frente a RNN y RBM (Eidos-1M, -5M, RBM-A1, RBM-A4) sobre el mismo conjunto de datos y protocolo, para estudiar qué arquitectura representa mejor estados cuánticos de muchos cuerpos.
- Estudio de estados con estructura de entrelazamiento: analizar la fidelidad de reconstrucción en estados GHZ (1.0000), W (0.9996) y W con fases ocultas (0.9993), que presentan patrones de entrelazamiento distintos.
- Reproducción de resultados académicos: ejecutar el código del repositorio de GitHub en un Mac con Apple silicon para replicar las fidelidades publicadas y el historial de entrenamiento incluido en `result.json`.
- Docencia y divulgación: usar el modelo como ejemplo práctico de cómo un transformer autorregresivo puede representar una distribución de probabilidad sobre un espacio de Hilbert finito.
- Desarrollo de métodos híbridos: emplear las amplitudes generadas por el modelo como punto de partida para técnicas de post-procesado o comparación con métodos de máxima verosimilitud en tomografía cuántica.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las fidelidades de reconstrucción a 12 qubits (1.0 = reconstrucción perfecta):

| Estado | 12 qubits (fidelidad) |
|---|---|
| GHZ | 1.0000 |
| W | 0.9996 |
| Cadena de Ising (crítica) | 0.9987 |
| Cadena de Heisenberg | 0.9907 |
| W con fases ocultas | 0.9993 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- Ejecución prevista en Apple silicon mediante MLX; el repositorio requiere el código de `qst` del proyecto Quantum-Tomography.
- VRAM estimada: no disponible de forma explícita; con ~25M parámetros en float32, los pesos ocupan aproximadamente 100 MB, por lo que cabe holgadamente en memoria unificada de cualquier Mac con Apple silicon.
- GPU recomendadas: no aplica en el sentido de GPU NVIDIA; el entorno objetivo es Apple silicon (MLX). No se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, por tamaño, aunque la dependencia de MLX limita la ejecución a hardware Apple.
- Opciones de despliegue: MLX con el paquete `qst` del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eidos-25M | ~25M | No disponible | Tomografía cuántica (12 qubits) | MIT | Hugging Face + GitHub |
| Eidos-5M | ~5M | No disponible | Tomografía cuántica | MIT (presumible, mismo estudio) | GitHub del proyecto |
| Eidos-1M | ~1M | No disponible | Tomografía cuántica | MIT (presumible, mismo estudio) | GitHub del proyecto |
| RBM-A1 / RBM-A4 | No disponible | No aplica | Tomografía cuántica | No disponible | GitHub del proyecto |

La comparativa se limita a los modelos del propio estudio Eidos, ya que no se dispone de información sobre otros modelos comparables de tomografía cuántica neuronal en la documentación proporcionada.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un único estado cuántico: el modelo entrenado para la cadena de Heisenberg no sirve para otros estados.
- Los resultados se limitan a 12 qubits y a datos de medición simulados; no se documenta validación con datos experimentales reales.
- Dependencia de MLX y Apple silicon: no es portable a entornos CUDA sin adaptación del código.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de sobreajuste al estado y a la semilla de entrenamiento (semilla 0); no se documentan evaluaciones con otras semillas.
- Licencia MIT: permite uso comercial, pero el modelo carece de aplicaciones comerciales directas más allá de la investigación.
- No se documentan sesgos en el sentido de los LLM, pero la fidelidad varía según el estado (0.9907 en Heisenberg frente a 1.0000 en GHZ), lo que indica limitaciones en estados con estructura de entrelazamiento más compleja.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Eidos-25M
- Repositorio del proyecto: https://github.com/davidakh/Quantum-Tomography
