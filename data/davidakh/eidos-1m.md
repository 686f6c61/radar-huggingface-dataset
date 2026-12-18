# DavidAkh/Eidos-1M

## Resumen

Eidos-1M es un modelo de transformer autorregresivo de pequeno tamano (4 capas, `d_model` 128 y aproximadamente 0,8 millones de parametros) desarrollado por DavidAkh para una tarea muy especifica: la tomografia de estados cuanticos mediante redes neuronales (neural quantum state tomography). El modelo reconstruye un estado cuantico oculto a partir de datos de medicion simulados, estimando las 2^n amplitudes de la funcion de onda completa para sistemas de entre 4 y 16 qubits.

Forma parte del estudio Eidos, en el que se comparan Eidos-1M, una RNN y dos variantes de maquinas de Boltzmann restringidas (RBM-A1 y RBM-A4) sobre datos identicos. El repositorio contiene un modelo entrenado por cada estado de prueba y numero de qubits, cada uno entrenado con 100.000 mediciones (semilla 0). Es relevante como ejemplo de aplicacion de transformers pequenos a un dominio cientifico concreto (informacion cuantica) y por su implementacion en MLX para Apple Silicon, aunque su alcance es experimental y no de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (4 capas, `d_model` 128) |
| Parametros totales | Aproximadamente 0,8 M (0,8 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), libreria `mlx` |

## Arquitectura y entrenamiento

Eidos-1M es un transformer autorregresivo de 4 capas con dimension de modelo 128 y aproximadamente 0,8 millones de parametros. Se entrena para la tarea de tomografia de estados cuanticos: dado un conjunto de mediciones simuladas de un estado cuantico, el modelo debe reconstruir las amplitudes de la funcion de onda (2^n amplitudes para n qubits). Cada modelo del repositorio se especializa en un unico estado y numero de qubits; por ejemplo, el modelo de 12 qubits del modelo de Heisenberg solo describe ese estado concreto.

El entrenamiento se realizo con 100.000 mediciones por configuracion (semilla 0) y el checkpoint se selecciona por la perdida en un conjunto de validacion (held-out loss). No se especifican en la informacion disponible detalles sobre el dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La implementacion depende de la libreria MLX de Apple y del codigo del repositorio `Quantum-Tomography`.

## Capacidades

- Reconstruccion de estados cuanticos (tomografia) a partir de mediciones simuladas, devolviendo las 2^n amplitudes de la funcion de onda completa mediante `full_wavefunction`.
- Especializacion por estado y numero de qubits: GHZ, W, cadena de Ising critica, cadena de Heisenberg y W con fases ocultas, para 4, 8, 12 y 16 qubits.
- Alta fidelidad de reconstruccion (valores entre 0,9754 y 1,0000 segun estado y tamano).
- No es un modelo de lenguaje natural: no soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Investigacion en informacion cuantica: reconstruir estados cuanticos simulados de hasta 16 qubits a partir de mediciones, usando el modelo como linea base frente a RNN y RBM en experimentos comparativos.
- Validacion de metodos de tomografia: comparar la fidelidad de Eidos-1M con las variantes RBM-A1 y RBM-A4 sobre los mismos datos y estados, tal como propone el estudio Eidos.
- Docencia y prototipado en Apple Silicon: ejecutar el modelo en un Mac con chip de Apple mediante MLX para demostrar tomografia neuronal sin infraestructura GPU dedicada.
- Experimentos de estados con fases ocultas: emplear los modelos de "W with hidden phases" (fidelidad 0,9971 a 0,9993) para estudiar reconstruccion de estados con estructura de fase compleja.
- Analisis de escalado en numero de qubits: usar los modelos de 4, 8, 12 y 16 qubits para estudiar como degrada la fidelidad al crecer el sistema (por ejemplo, en la cadena de Heisenberg, de 0,9993 a 0,9754).
- Reproducibilidad de resultados cientificos: cargar los pesos `best_model.safetensors` y `result.json` de cada configuracion para replicar fidelidades e historiales de entrenamiento del paper.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son las fidelidades de reconstruccion (1,0 = reconstruccion perfecta) publicadas en la model card:

| Estado | 4 qubits | 8 qubits | 12 qubits | 16 qubits |
|---|---|---|---|---|
| GHZ | 0,9999 | 1,0000 | 0,9999 | 0,9999 |
| W | 0,9999 | 0,9996 | 0,9998 | 0,9992 |
| Cadena de Ising (critica) | 0,9998 | 0,9989 | 0,9991 | 0,9986 |
| Cadena de Heisenberg | 0,9993 | 0,9964 | 0,9875 | 0,9754 |
| W con fases ocultas | 0,9992 | 0,9993 | 0,9989 | 0,9971 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene aproximadamente 0,8 millones de parametros en float32 (unos pocos MB por checkpoint). El tamano total del repositorio es de 0,1 GB.
- GPU recomendadas: no requiere GPU dedicada; la model card indica que se ejecuta en un Mac con Apple Silicon mediante MLX.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque la implementacion oficial es para Apple Silicon (MLX).
- Opciones de despliegue: libreria MLX y el codigo del repositorio `Quantum-Tomography` (`qst.models`, `qst.states`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

El estudio Eidos compara Eidos-1M con una RNN y dos maquinas de Boltzmann restringidas (RBM-A1 y RBM-A4) sobre datos identicos. No se proporcionan en la informacion disponible los resultados numericos de esas alternativas, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eidos-1M | ~0,8 M | No disponible | Fidelidad 0,9754-1,0000 (segun estado y qubits) | MIT | Hugging Face (MLX, safetensors) |
| RNN (estudio Eidos) | No disponible | No disponible | No disponible | No disponible | Codigo en GitHub |
| RBM-A1 (estudio Eidos) | No disponible | No disponible | No disponible | No disponible | Codigo en GitHub |
| RBM-A4 (estudio Eidos) | No disponible | No disponible | No disponible | No disponible | Codigo en GitHub |

## Limitaciones y advertencias

- Cada modelo reconstruye un unico estado cuantico y un numero de qubits concreto; no generaliza a otros estados ni tamanos sin reentrenar.
- Los modelos se entrenaron con datos de medicion simulados (100.000 mediciones, semilla 0); no hay evidencia en la informacion disponible de su comportamiento con datos experimentales reales.
- La fidelidad degrada con el numero de qubits en estados mas complejos (cadena de Heisenberg: de 0,9993 en 4 qubits a 0,9754 en 16 qubits).
- Dependencia de MLX y de Apple Silicon: la model card indica que requiere el codigo del repositorio `Quantum-Tomography` en un Mac con chip de Apple.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni multilingues, y no debe evaluarse con benchmarks de LLM.
- Licencia MIT: permite uso comercial, pero el modelo no tiene aplicaciones de produccion descritas en la informacion disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido habitual de modelos de lenguaje, ni sobre el contexto maximo de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Eidos-1M
- Paper (DOI): https://doi.org/10.5281/zenodo.25013445
- Codigo (Eidos): https://github.com/davidakh/Eidos
- Codigo y resultados (Quantum-Tomography): https://github.com/davidakh/Quantum-Tomography
