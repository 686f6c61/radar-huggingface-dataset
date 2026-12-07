# DavidAkh/Eidos-1M

## Resumen

Eidos-1M es un transformer autorregresivo de pequeno tamano (4 capas, d_model 128, aproximadamente 0,8 millones de parametros) desarrollado por DavidAkh y entrenado especificamente para tomografia de estados cuanticos neuronales. El modelo resuelve el problema de reconstruir un estado cuantico oculto a partir de datos de medicion simulados, una tarea central en computacion cuantica experimental. No es un modelo de lenguaje de proposito general: cada checkpoint esta especializado en un unico estado cuantico y un unico numero de qubits.

El modelo forma parte del estudio Eidos, en el que se comparan cuatro enfoques (Eidos-1M, una RNN, RBM-A1 y RBM-A4) sobre datos identicos. La relevancia actual reside en su uso como referencia metodologica para aplicar arquitecturas transformer a problemas de fisica cuantica, con fidelidades de reconstruccion superiores al 97% incluso en el caso mas dificil (cadena de Heisenberg a 16 qubits). El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors en float32, con una implementacion basada en MLX que requiere Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (4 capas, d_model 128) |
| Parametros totales | ~0,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo de 4 capas con dimension de modelo 128 y aproximadamente 0,8 millones de parametros. El modelo se entrena para modelar la distribucion de amplitudes de un estado cuantico, de forma que la funcion `full_wavefunction` recupera las 2^n amplitudes a partir de los pesos aprendidos. Existe un checkpoint entrenado por cada combinacion de estado de prueba y numero de qubits (4, 8, 12 y 16), y cada uno se entrena con 100.000 mediciones simuladas con semilla 0. El checkpoint final se selecciona por perdida en un conjunto de validacion retenido.

Los estados cubiertos son GHZ, W, cadena de Ising critica, cadena de Heisenberg y W con fases ocultas. El entrenamiento se realizo sobre datos simulados, no sobre mediciones de hardware real. La innovacion principal es el enfoque de comparacion controlada entre familias de modelos (transformer, RNN y RBM) sobre los mismos datos, lo que permite aislar el efecto de la arquitectura en la fidelidad de reconstruccion.

## Capacidades

- Reconstruccion de estados cuanticos (tomografia) a partir de mediciones simuladas, expresada como fidelidad entre el estado reconstruido y el estado objetivo.
- Representacion completa de la funcion de onda: genera las 2^n amplitudes del estado.
- Cobertura de cinco familias de estados: GHZ, W, Ising critica, Heisenberg y W con fases ocultas.
- Escalado hasta 16 qubits en los experimentos publicados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Validacion de pipelines de tomografia cuantica: el modelo sirve como referencia para comprobar que un pipeline de reconstruccion produce fidelidades esperadas sobre estados conocidos (GHZ, W, Ising) antes de aplicarlo a datos experimentales.
- Investigacion metodologica en fisica cuantica: permite comparar el rendimiento de un transformer frente a RNN y RBM sobre el mismo conjunto de mediciones, aislando el efecto de la arquitectura.
- Docencia y divulgacion: al ser un modelo de menos de un millon de parametros y con codigo abierto, es adecuado para ilustrar como se aplica el aprendizaje automatico a la reconstruccion de estados cuanticos.
- Reproduccion de experimentos: los `result.json` incluyen configuracion e historial de entrenamiento completo, lo que facilita replicar los resultados en un Mac con Apple silicon.
- Estudio de escalado en qubits: la tabla de fidelidades a 4, 8, 12 y 16 qubits permite analizar como degrada la reconstruccion al aumentar el tamano del sistema (especialmente en la cadena de Heisenberg).
- Base para extensiones: el codigo del repositorio GitHub permite adaptar el modelo a otros estados o a datos con ruido, partiendo de una implementacion MLX funcional.

## Benchmarks y rendimiento

Fidelidades de reconstruccion publicadas en la model card (1,0 = reconstruccion perfecta):

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 0,9999 | 1,0000 | 0,9999 | 0,9999 |
| W | 0,9999 | 0,9996 | 0,9998 | 0,9992 |
| Ising critica | 0,9998 | 0,9989 | 0,9991 | 0,9986 |
| Heisenberg | 0,9993 | 0,9964 | 0,9875 | 0,9754 |
| W con fases ocultas | 0,9992 | 0,9993 | 0,9989 | 0,9971 |

No se han publicado resultados comparativos frente a RNN, RBM-A1 y RBM-A4 en la informacion disponible; la model card remite al repositorio GitHub para los resultados completos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32, dado el tamano de 0,8 M de parametros y el repositorio de 0,1 GB.
- GPU recomendadas: el codigo esta implementado en MLX y requiere un Mac con Apple silicon (serie M). No se documenta soporte para GPU NVIDIA.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU, aunque la libreria MLX esta orientada a Apple silicon.
- Opciones de despliegue: MLX con el codigo del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eidos-1M | ~0,8 M | Transformer autorregresivo | no disponible | MIT | Hugging Face + GitHub |
| RNN (estudio Eidos) | no disponible | Red neuronal recurrente | no disponible | no disponible | solo resultados en el estudio |
| RBM-A1 (estudio Eidos) | no disponible | Maquina de Boltzmann restringida | no disponible | no disponible | solo resultados en el estudio |
| RBM-A4 (estudio Eidos) | no disponible | Maquina de Boltzmann restringida | no disponible | no disponible | solo resultados en el estudio |

Los tres modelos alternativos pertenecen al mismo estudio y se evaluaron sobre datos identicos, pero no se dispone de sus parametros ni de sus resultados numericos en la informacion proporcionada.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un unico estado cuantico y un unico numero de qubits; no es un modelo generalizable a estados no vistos.
- Entrenado exclusivamente con datos simulados; el rendimiento sobre mediciones reales con ruido no esta documentado.
- La fidelidad degrada con el numero de qubits en la cadena de Heisenberg (de 0,9993 a 4 qubits a 0,9754 a 16 qubits).
- Requiere el codigo externo del repositorio GitHub y un Mac con Apple silicon; no es autonomo.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si existe riesgo de reconstruccion incorrecta en estados fuera de la distribucion de entrenamiento.
- Licencia MIT, que permite uso comercial y modificacion con atribucion; aun asi, conviene citar el estudio original en trabajos derivados.
- No se documentan sesgos eticos relevantes por tratarse de un modelo de fisica cuantica.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Eidos-1M
- Repositorio GitHub (codigo, entrenamiento y resultados): https://github.com/davidakh/Quantum-Tomography
