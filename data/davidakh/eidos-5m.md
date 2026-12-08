# DavidAkh/Eidos-5M

## Resumen

Eidos-5M es un transformer autorregresivo de pequeno tamano (6 capas, d_model 256, aproximadamente 4,7 millones de parametros) desarrollado por DavidAkh y entrenado especificamente para tomografia de estados cuanticos neuronales: la reconstruccion de un estado cuantico oculto a partir de datos de medicion simulados. Forma parte del estudio Eidos, que compara varias arquitecturas (Eidos-1M, Eidos-5M, Eidos-25M, RNN, RBM-A1 y RBM-A4) sobre datos identicos.

El modelo no es un modelo de lenguaje de proposito general ni un chatbot: es un artefacto de investigacion que aprende a representar la funcion de onda de un estado cuantico concreto de 12 qubits. Por cada estado de prueba (GHZ, W, cadena de Ising critica, cadena de Heisenberg y W con fases ocultas) se publica un modelo entrenado de forma independiente con 100.000 mediciones (semilla 0). Cada modelo reconstruye un unico estado; no generaliza a otros.

Es relevante ahora por su enfoque: aplicar arquitecturas generativas modernas a un problema de fisica cuantica con una metrica objetiva (fidelidad) y publicar pesos, codigo y resultados de forma abierta bajo licencia MIT. Su tamano reducido y su implementacion en MLX lo hacen util como banco de pruebas reproducible en Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (6 capas, d_model 256) |
| Parametros totales | Aproximadamente 4,7 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), libreria MLX |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 6 capas con dimension de modelo 256 y unos 4,7 millones de parametros, implementado con MLX. Se entrena para modelar la distribucion de amplitudes de un estado cuantico de 12 qubits, de modo que a partir del modelo se puede extraer la funcion de onda completa (las 2^n amplitudes) mediante la funcion `full_wavefunction`.

Cada checkpoint se entrena con 100.000 mediciones simuladas del estado objetivo (semilla 0) y se selecciona por perdida sobre un conjunto de validacion retenido. No se documentan en la informacion disponible el numero total de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion principal es el propio planteamiento: sustituir el estimador clasico de tomografia por un modelo generativo neuronal evaluado con fidelidad cuantica.

## Capacidades

- Reconstruccion de estados cuanticos de 12 qubits a partir de mediciones simuladas.
- Extraccion de la funcion de onda completa (todas las 2^n amplitudes) desde los pesos entrenados.
- Modelado de estados especificos: GHZ, W, cadena de Ising critica, cadena de Heisenberg y W con fases ocultas.
- Alta fidelidad de reconstruccion en los estados evaluados (entre 0,9899 y 0,9999).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Investigacion en tomografia cuantica: usar los checkpoints como referencia reproducible para comparar estimadores clasicos frente a modelos neuronales en estados de 12 qubits.
- Reproduccion de experimentos: el codigo y los pesos permiten repetir las cifras de fidelidad publicadas y validar la metodologia del estudio Eidos.
- Benchmark de arquitecturas: comparar Eidos-5M con Eidos-1M, Eidos-25M, RNN y las variantes RBM sobre los mismos datos y estados.
- Docencia en fisica cuantica computacional: ilustrar como un transformer aprende una representacion de una funcion de onda y como se mide su calidad con la fidelidad.
- Desarrollo en Apple silicon: servir como ejemplo practico de entrenamiento e inferencia con MLX en Macs con chip Apple.
- Prototipado de metodos de seleccion de checkpoint: el repo incluye el historial de entrenamiento completo en `result.json`, util para estudiar criterios de validacion por perdida retenida.

## Benchmarks y rendimiento

Los unicos resultados publicados son las fidelidades de reconstruccion por estado a 12 qubits (1,0 = reconstruccion perfecta):

| Estado | Fidelidad (12 qubits) |
|---|---|
| GHZ | 0,9999 |
| W | 0,9997 |
| Cadena de Ising (critica) | 0,9991 |
| Cadena de Heisenberg | 0,9899 |
| W con fases ocultas | 0,9990 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en Apple silicon mediante MLX; el autor indica que se requiere un Mac con chip Apple.
- VRAM estimada: muy baja; con aproximadamente 4,7 millones de parametros en float32 el peso de los pesos ronda las decenas de MB, aunque el repo ocupa 0,1 GB en total.
- GPU recomendadas: no aplica en el sentido habitual; el entorno objetivo es Apple silicon (serie M). No se documenta soporte para CUDA.
- Cabe en cualquier equipo consumer con chip Apple; no se dispone de datos para GPU NVIDIA.
- Opciones de despliegue: MLX con el codigo del repositorio Quantum-Tomography; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eidos-5M | Aprox. 4,7 M | No disponible | 0,9899-0,9999 (12 qubits) | MIT | Hugging Face y GitHub |
| Eidos-1M | No disponible | No disponible | No disponible | MIT (segun el estudio) | GitHub |
| Eidos-25M | No disponible | No disponible | No disponible | MIT (segun el estudio) | GitHub |
| RBM-A1 / RBM-A4 | No disponible | No disponible | No disponible | MIT (segun el estudio) | GitHub |

Las cifras de fidelidad de los modelos comparables no se detallan en la informacion proporcionada; el autor remite al repositorio para los resultados completos.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un unico estado cuantico concreto; no es un modelo general y no puede aplicarse a otros estados sin reentrenar.
- Los datos de entrenamiento son mediciones simuladas, no experimentales; el rendimiento en datos reales de laboratorio no esta validado.
- El modelo esta limitado a 12 qubits en los checkpoints publicados.
- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales.
- Requiere el codigo del repositorio GitHub y un Mac con Apple silicon (MLX); no hay soporte documentado para otras plataformas.
- No se documentan sesgos, riesgos de alucinacion en el sentido habitual ni restricciones adicionales de licencia; la licencia MIT permite uso comercial, pero la utilidad practica fuera de la investigacion es muy limitada.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Eidos-5M
- Repositorio de codigo y resultados: https://github.com/davidakh/Quantum-Tomography
