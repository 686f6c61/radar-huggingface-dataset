# DavidAkh/Eidos-5M

## Resumen

Eidos-5M es un transformer autorregresivo de aproximadamente 4,7 millones de parametros (6 capas, d_model 256) desarrollado por DavidAkh y entrenado especificamente para tomografia de estados cuanticos neuronales (neural quantum state tomography): reconstruir un estado cuantico oculto a partir de datos de medicion simulados. Forma parte del estudio Eidos, que compara Eidos-1M, Eidos-5M y Eidos-25M frente a modelos RNN y RBM-A1/A4 sobre datos identicos.

El repositorio no contiene un modelo generalista, sino un conjunto de modelos entrenados individualmente: un checkpoint por cada estado de prueba a 12 qubits (GHZ, W, cadena de Ising critica, cadena de Heisenberg y W con fases ocultas), cada uno entrenado con 100.000 mediciones. Cada modelo reconstruye un unico estado concreto; el checkpoint de Heisenberg solo describe ese estado.

Su relevancia radica en el enfoque: aplicar arquitecturas transformer pequenas a un problema de fisica cuantica con requisitos de fidelidad muy alta (hasta 0,9999 en GHZ), con pesos en safetensors en float32 y ejecucion mediante MLX en Apple Silicon. El proyecto esta asociado a un paper en Zenodo y a codigo abierto en GitHub bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (6 capas, d_model 256) |
| Parametros totales | ~4,7M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo no linguistico: opera sobre datos de medicion cuantica) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), libreria MLX |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 6 capas con dimension de modelo 256 y aproximadamente 4,7 millones de parametros. Se entrena para tomografia de estados cuanticos neuronales: dado un conjunto de datos de medicion simulados, el modelo reconstruye la funcion de onda de un estado cuantico oculto. El repositorio incluye un checkpoint por estado de prueba a 12 qubits, cada uno entrenado con 100.000 mediciones (semilla 0).

El checkpoint seleccionado en cada carpeta (`best_model.safetensors`) se elige por perdida en un conjunto de validacion (held-out loss). El estudio Eidos compara esta arquitectura con Eidos-1M, Eidos-25M, modelos RNN y RBM-A1/A4 sobre datos identicos, lo que permite evaluar el efecto del tamano y del tipo de arquitectura en la reconstruccion. No se dispone de informacion sobre composicion del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Reconstruccion de estados cuanticos (tomografia) a partir de datos de medicion simulados, mediante generacion de las 2^n amplitudes de la funcion de onda.
- Especializacion por estado: cada checkpoint reconstruye un estado concreto (GHZ, W, Ising critica, Heisenberg, W con fases ocultas) a 12 qubits.
- Inferencia sobre Apple Silicon mediante MLX.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- No dispone de tool calling, soporte de agentes, capacidades multilingues, vision ni audio.

## Casos de uso

- Reconstruccion de estados GHZ a 12 qubits: cargar el checkpoint `ghz/n12/best_model.safetensors` y obtener la funcion de onda completa con `full_wavefunction`, alcanzando fidelidades de 0,9999 en datos simulados.
- Validacion de pipelines de tomografia cuantica: usar los checkpoints como referencia para comparar metodos clasicos de reconstruccion sobre los mismos datos de medicion.
- Estudio comparativo de arquitecturas: reproducir el estudio Eidos comparando Eidos-5M con Eidos-1M, Eidos-25M, RNN y RBM sobre los mismos conjuntos de 100.000 mediciones.
- Investigacion en estados de muchos cuerpos: reconstruir la cadena de Heisenberg (fidelidad 0,9899) o la cadena de Ising critica (0,9991) para analizar el comportamiento del modelo en estados con mayor entrelazamiento.
- Docencia y experimentacion en computacion cuantica: ejecutar el flujo completo (`make_state`, `build_model`, `load_weights`, `full_wavefunction`) en un Mac con Apple Silicon como ejemplo practico de aprendizaje automatico aplicado a fisica cuantica.
- Benchmarking de modelos neuronales para estados cuanticos: usar las fidelidades publicadas y los `result.json` con el historial de entrenamiento como linea base para nuevos modelos.

## Benchmarks y rendimiento

Fidelidades publicadas en la model card (1,0 = reconstruccion perfecta), a 12 qubits:

| Estado | Fidelidad (12 qubits) |
|---|---|
| GHZ | 0,9999 |
| W | 0,9997 |
| Ising chain (critical) | 0,9991 |
| Heisenberg chain | 0,9899 |
| W with hidden phases | 0,9990 |

No se han publicado resultados comparativos frente a los demas modelos del estudio Eidos (Eidos-1M, Eidos-25M, RNN, RBM-A1/A4) en la informacion disponible; la model card remite al repositorio de GitHub para los resultados completos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 0,1 GB y los pesos estan en float32, por lo que la huella de memoria es muy reducida (compatible con cualquier equipo con varios GB de memoria unificada).
- GPU recomendadas: el modelo esta pensado para Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon; no se indica compatibilidad con GPU de consumo NVIDIA ni AMD.
- Opciones de despliegue: MLX (libreria declarada) y el codigo del repositorio `Quantum-Tomography`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eidos-5M | ~4,7M | no disponible | GHZ 0,9999; Heisenberg 0,9899 | MIT | Hugging Face (DavidAkh/Eidos-5M) |
| Eidos-1M | no disponible | no disponible | no disponible en la informacion | no disponible | Estudio Eidos (GitHub) |
| Eidos-25M | no disponible | no disponible | no disponible en la informacion | no disponible | Estudio Eidos (GitHub) |
| RNN / RBM-A1 / RBM-A4 | no disponible | no disponible | no disponible en la informacion | no disponible | Estudio Eidos (GitHub) |

Los modelos comparables pertenecen al mismo estudio y se evaluan sobre datos identicos; los resultados detallados no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Cada checkpoint reconstruye un unico estado concreto: el modelo de Heisenberg solo describe ese estado y no generaliza a otros.
- Los modelos estan entrenados con datos de medicion simulados, no con datos experimentales reales.
- La fidelidad en la cadena de Heisenberg (0,9899) es notablemente inferior a la de GHZ o W.
- Requiere el codigo del repositorio `Quantum-Tomography` y un Mac con Apple Silicon (MLX); no hay soporte documentado para otras plataformas.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni tareas de generacion de texto.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte.
- La model card no detalla sesgos, riesgos de alucinacion (en el sentido linguistico) ni limitaciones de contexto; el ambito de aplicacion es exclusivamente la tomografia cuantica simulada.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Eidos-5M
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25013445
- Codigo (Eidos): https://github.com/davidakh/Eidos
- Codigo (Quantum-Tomography): https://github.com/davidakh/Quantum-Tomography
