# DavidAkh/Eidos-25M

## Resumen

Eidos-25M es un transformer autorregresivo de aproximadamente 25 millones de parametros (8 capas, d_model 512) desarrollado por DavidAkh como parte del estudio Eidos sobre tomografia de estados cuanticos mediante redes neuronales. El modelo no es un modelo de lenguaje generalista: su tarea es reconstruir un estado cuantico oculto a partir de datos de medicion simulados, un problema conocido como quantum state tomography. Se distribuye en formato MLX (Apple silicon) con pesos en float32.

El repositorio contiene un modelo entrenado por cada estado de prueba a 12 qubits, cada uno entrenado con 100.000 mediciones (semilla 0). Es decir, cada checkpoint reconstruye un estado concreto (GHZ, W, cadena de Ising critica, cadena de Heisenberg, W con fases ocultas) y no generaliza a otros estados. La fidelidad reportada en la model card va de 0,9907 (Heisenberg) a 1,0000 (GHZ) a 12 qubits.

Su relevancia es de investigacion: forma parte de una comparativa sistematica (Eidos-1M, -5M y -25M, RNN, RBM-A1 y RBM-A4) sobre los mismos datos, con paper en Zenodo y codigo en GitHub. No es un modelo para produccion ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (8 capas, d_model 512) |
| Parametros totales | ~25M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), libreria MLX |

## Arquitectura y entrenamiento

Transformer autorregresivo de 8 capas con dimension de modelo 512 y aproximadamente 25 millones de parametros. La tarea de entrenamiento es la tomografia de estados cuanticos neuronales: dado un conjunto de mediciones simuladas, el modelo aprende a reconstruir las amplitudes del estado cuantico oculto. Segun la model card, cada modelo se entrena con 100.000 mediciones (semilla 0) para un estado de prueba concreto a 12 qubits.

El checkpoint incluido en el repositorio se selecciona por perdida en un conjunto de validacion (held-out loss), y cada carpeta `<state>/n<qubits>/` contiene `best_model.safetensors` junto con `result.json`, que recoge ajustes, fidelidad e historial completo de entrenamiento. No se detallan en la informacion disponible la composicion del dataset, el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO; por la naturaleza del problema, no aplica el paradigma de alineacion de modelos de lenguaje.

## Capacidades

- Reconstruccion de estados cuanticos de 12 qubits a partir de mediciones simuladas (tomografia de estados cuanticos).
- Generacion de la funcion de onda completa: la utilidad `full_wavefunction(model, n)` devuelve las 2^n amplitudes.
- Especializacion por estado: cada checkpoint reconstruye un unico estado (GHZ, W, Ising, Heisenberg, W con fases ocultas).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto general.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Validacion de pipelines de tomografia cuantica: usar el modelo como referencia para comprobar que una implementacion propia de reconstruccion de estados produce fidelidades comparables a las reportadas (0,9907-1,0000 a 12 qubits).
- Investigacion en metodos neuronales para fisica cuantica: reproducir el estudio Eidos comparando el transformer de 25M con las variantes de 1M y 5M, RNN y RBM en los mismos datos.
- Benchmark de fidelidad en estados de prueba: emplear los checkpoints de GHZ, W, Ising y Heisenberg como linea base cuantitativa para nuevos metodos de reconstruccion.
- Docencia y demostraciones: ilustrar como un transformer autorregresivo puede parametrizar una funcion de onda de 2^12 amplitudes y evaluar su fidelidad frente al estado objetivo.
- Desarrollo de herramientas en Apple silicon: integrar el modelo en flujos MLX para experimentos locales de fisica cuantica computacional sin depender de GPUs dedicadas.
- Estudio de escalado en dominios cientificos: analizar la relacion entre tamano del modelo (1M, 5M, 25M) y fidelidad de reconstruccion en el mismo problema, como caso de estudio de scaling en modelos cientificos pequenos.

## Benchmarks y rendimiento

Fidelidad de reconstruccion a 12 qubits (1,0 = reconstruccion perfecta), segun la model card:

| Estado | 12 qubits |
|---|---|
| GHZ | 1,0000 |
| W | 0,9996 |
| Ising chain (critical) | 0,9987 |
| Heisenberg chain | 0,9907 |
| W with hidden phases | 0,9993 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- Inferencia en Apple silicon (Mac con chip de la serie M) mediante MLX, segun la model card.
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,5 GB y los pesos estan en float32, por lo que la huella es pequena y cabe en memoria unificada de cualquier Mac moderno.
- GPU recomendadas: no aplica para CUDA; el codigo requiere MLX en Apple silicon. No se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el sentido de que el tamano (~25M parametros) es reducido, pero la implementacion distribuida depende de MLX y no de CUDA.
- Opciones de despliegue: MLX con el codigo del repositorio Quantum-Tomography. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Dentro del propio estudio Eidos se comparan variantes de la misma familia y tarea (datos identicos):

| Modelo | Tipo | Parametros | Contexto | Fidelidad 12 qubits | Licencia |
|---|---|---|---|---|---|
| Eidos-25M | Transformer autorregresivo | ~25M | no disponible | 0,9907-1,0000 | MIT |
| Eidos-5M | Transformer autorregresivo | ~5M | no disponible | no disponible en la informacion | MIT (segun el estudio) |
| Eidos-1M | Transformer autorregresivo | ~1M | no disponible | no disponible en la informacion | MIT (segun el estudio) |
| RNN / RBM-A1 / RBM-A4 | RNN y máquinas de Boltzmann restringidas | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un unico estado cuantico concreto; no generaliza a estados no vistos.
- Los resultados de fidelidad corresponden a datos simulados con 100.000 mediciones (semilla 0); no hay evidencia de robustez frente a ruido experimental real.
- Requiere el codigo externo del repositorio Quantum-Tomography y un Mac con Apple silicon (MLX); no hay soporte documentado para CUDA ni para otros entornos.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse para generacion de texto, codigo, atencion al cliente ni tareas similares.
- No se documentan sesgos, riesgos de alucinacion en el sentido habitual ni limitaciones idiomaticas, porque no aplican a su dominio.
- La licencia MIT permite uso comercial, pero la utilidad practica fuera de investigacion en fisica cuantica es muy limitada.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; se trata de un artefacto de investigacion reciente (creado en diciembre de 2026) sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Eidos-25M
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25013445
- Codigo Eidos: https://github.com/davidakh/Eidos
- Codigo Quantum-Tomography: https://github.com/davidakh/Quantum-Tomography
