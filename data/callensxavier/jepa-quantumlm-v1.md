# callensxavier/jepa-quantumlm-v1

## Resumen

JEPA-QuantumLM v1 es un adaptador LoRA de dominio cuántico publicado por el usuario callensxavier, construido sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. El proyecto aplica una restricción de proyección en el espacio nulo ortogonal (P₀ = I − V₀ᵀV₀) a las actualizaciones LoRA, de modo que el ajuste fino en tareas de computación cuántica (Qiskit, Stim, QuTiP) no degrade las direcciones de prosa de referencia del modelo base. El autor lo presenta como una aproximación de "cero olvido" verificada formalmente en Lean 4.

El artefacto recomendado por el autor es el adaptador DPO v4 (carpeta `dpo-v4-20261223`), que funciona como juez o clasificador de soluciones candidatas, no como generador. Sobre un conjunto de evaluación retenido de 48 clústeres, los adaptadores alcanzan un AUROC de 0,711 / 0,684 / 0,724 para las semillas 1, 2 y 3, frente a 0,601 del modelo base y 0,505 de un control basado solo en longitud. El repositorio también incluye un GGUF Q8_0 de 1,53 GiB y artefactos de entrenamiento sobre Tesla T4.

La relevancia del proyecto es metodológica más que de rendimiento: propone una técnica de ajuste fino con garantías algebraicas de no interferencia entre especialistas, y documenta de forma explícita resultados negativos y correcciones de metodología (el autor reconoce que las ganancias de DPO v1–v3 eran en gran parte un atajo de longitud). El modelo está orientado a investigación y experimentación, no a producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en espacio nulo ortogonal (P₀) |
| Parametros totales | No disponible (el modelo base Qwen2.5-Coder-7B-Instruct tiene 7B; el adaptador LoRA no declara su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NF4 (adaptadores entrenados sobre base NF4); GGUF Q8_0 (artefacto de 1,53 GiB) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, GGUF, adaptadores LoRA (`.pt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct y aplica adaptadores LoRA con una restricción proyectada: cada actualización se calcula como ΔW = B·A·P₀, donde P₀ = I − V₀ᵀV₀ proyecta sobre el espacio nulo ortogonal de las direcciones de referencia V₀. La implementación (`ThinProjectedLoRALinear`) está verificada formalmente en Lean 4 con 24 teoremas (`JepaLeanMMLeCunSpec.lean`, sin `sorry`), incluyendo la garantía de que ‖B·A·V₀ᵀ‖_F < 10⁻⁵, lo que mantiene algebraicamente invariantes las direcciones de prosa del modelo base. El autor denomina a esta propiedad "zero-forgetting" y la usa para permitir la composición lineal de especialistas de dominio mediante HiveMind Swarm Federated Fusion.

El entrenamiento combina datos de Qiskit/qiskit_humaneval, Qiskit/qiskit_humaneval_hard y SocrateAI-Scientific-QuantumComputing, con ajuste por GRPO en el dominio Qiskit/Stim/QuTiP. El adaptador DPO v4 se entrenó con una receta de norm-DPO (β = 0,5, lr 2e-5, label smoothing 0,05, 400 pasos) sobre 368 pares de entrenamiento y tres semillas. El autor documenta que las versiones DPO v1–v3 mostraban ganancias que eran en su mayoría un atajo de longitud, corregido en v4 mediante un control de longitud (`candidates_v3`). Los adaptadores v2 viven en un espacio `ker(V_0)` con una norma Frobenius máxima de ‖BAV₀ᵀ‖_F de 1,02×10⁻⁸ en las capas 16 a 27.

## Capacidades

- Evaluación y ranking de soluciones candidatas de código cuántico (rol de juez: distingue soluciones válidas de "near-miss"), no generación.
- Generación y reparación de código en el dominio cuántico con Qiskit, Stim y QuTiP (según los resultados del bucle Wave 1: 62,5 % de reparación en Turn-2 Pass@8, 12,5 % en Turn-1).
- Razonamiento multi-turno con reparación diagnóstica de código (Turn-2 Diagnostic Repair).
- Soporte de tool calling y function calling: heredado del modelo base Qwen2.5-Coder-7B-Instruct; no se documenta de forma específica en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales declaradas: etiquetas think (mencionadas en la model card como parte del ecosistema Qwen), modo juez DPO, restricción de proyección en espacio nulo, verificación formal en Lean 4, y verificación de física cuántica (fidelidad de even-cat 0,99999987, reducción de LER de E₈ en Astrolabe-QEC de 7,5×).

## Casos de uso

- Evaluación automática de soluciones de código cuántico: el adaptador DPO v4 actúa como juez que puntúa y ordena candidatos generados por otros modelos, usando su AUROC de ~0,71 para filtrar soluciones válidas frente a near-miss en pipelines de evaluación de benchmarks de Qiskit.
- Investigación en ajuste fino sin olvido: el proyecto sirve como caso de estudio reproducible de la técnica P₀ (espacio nulo ortogonal) para investigadores que quieran aplicar adaptadores de dominio sin degradar el modelo base; el código y la pre-registración están en el repositorio HiveMind.
- Reparación de código cuántico en entornos de desarrollo: el bucle Wave 1 demuestra reparación Turn-2 con Pass@8 del 62,5 % sobre 8 tareas retenidas de Qiskit/Stim/QuTiP, útil para asistentes de depuración en notebooks de computación cuántica.
- Composición federada de especialistas: la garantía de que ‖BAV₀ᵀ‖_F < 10⁻⁵ permite combinar linealmente adaptadores de distintos dominios (cuántica, optimalidad triangular, qf-pgpe) sin interferencia, aplicable a plataformas que sirvan varios especialistas sobre un mismo modelo base.
- Verificación de propiedades formales en Lean 4: el proyecto incluye pruebas reales sobre el repositorio `triangular-universal-optimality-lean` (PR #5, 4 teoremas, Lean v4.34.1, 0 `sorryAx`), aplicable a flujos de verificación de código matemático asistido por modelos.
- Despliegue ligero en GPU de consumo: el GGUF Q8_0 de 1,53 GiB y el adaptador sobre Tesla T4 (pico de VRAM ≤ 4,286 GiB) permiten ejecutar el artefacto en GPUs de gama media con Ollama o llama.cpp para experimentación local.
- Benchmarking de metodologías de DPO: el conjunto `callensxavier/jepa-quantumlm-benchmark-v1` (carpeta `candidates_v3/`) y los recibos JSON permiten reproducir y auditar la corrección del atajo de longitud en evaluaciones DPO.

## Benchmarks y rendimiento

| Evaluación | Valor medido |
|---|---|
| AUROC retenido (48 clústeres, `candidates_v3`), semilla 1 | 0,711 |
| AUROC retenido, semilla 2 | 0,684 |
| AUROC retenido, semilla 3 | 0,724 |
| AUROC modelo base | 0,601 |
| AUROC control solo longitud | 0,505 |
| Δ semilla 1 vs base [IC 95 % bootstrap por clúster] | +0,111 [0,060, 0,164] |
| Δ semilla 1 vs solo longitud [IC] | +0,207 [0,152, 0,276] |
| Wave 1 Turn-2 Diagnostic Repair Pass@8 | 62,5 % (5/8), frente a 25,0 % en v1 |
| Wave 1 Turn-1 Pass@8 y compuesto | 12,5 % / 51,41/100 (objetivo 85,0) |
| RankMe pico | 87,52 (iter2) / 85,16 % (iter1) |
| AUROC OOD ciego v2.1.0 (Tesla T4, dual-path) | 0,7500 → 0,9531 (+0,2031, IC 95 % [0,8438, 1,0000]) |
| Control aleatorio (shuffled) | 0,4963 |
| Reducción LER Astrolabe-QEC E₈ | 7,5× (0,1079 → 0,0144) |
| Fidelidad even-cat Cat-qubit | 0,99999987 |

Nota del autor: las cifras de v2.1.0 (AUROC OOD ciego 0,9531 y bucle Wave 1) se midieron antes del control de longitud del 21–22 de diciembre de 2026 y no son comparables con la tabla de v4. La regla pre-registrada de v4 (límites inferiores del IC de la semilla 1 > 0 frente a base y frente a solo longitud, ganancia ≥ +0,01, semillas 2–3 con ganancia > 0) se declara como cumplida (MET).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador sobre Tesla T4 reporta un pico de ≤ 4,286 GiB de VRAM con base NF4, preservando ≥ 4,300 MiB de margen. El GGUF Q8_0 ocupa 1,53 GiB en disco.
- GPU recomendadas: Tesla T4 (validada por el autor); GPUs de consumo con ≥ 8 GB de VRAM para el GGUF Q8_0; para el modelo base Qwen2.5-Coder-7B-Instruct en precisión completa se requiere hardware de mayor capacidad (no se especifica en la model card).
- Cabe en GPU de consumo: sí, con el artefacto GGUF Q8_0 de 1,53 GiB y el adaptador NF4 sobre T4.
- Opciones de despliegue: Ollama (incluye `modelfiles/Modelfile.jepa-quantumlm-v2-ker-v0-1.5b`), llama.cpp (GGUF), y despliegue con adaptadores LoRA sobre el modelo base. No se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-QuantumLM v1 (este) | Adaptador sobre 7B | No disponible | AUROC juez 0,684–0,724; reparación Turn-2 62,5 % | AGPL-3.0 | Hugging Face (187 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | AUROC juez 0,601 en el mismo conjunto | Apache 2.0 (según el modelo base) | Hugging Face |
| Adaptadores LoRA estándar sobre Qwen2.5-Coder | 7B + LoRA | No disponible | No disponible | Depende del adaptador | Hugging Face |

No se dispone de datos de benchmark de modelos comparables de dominio cuántico en la información proporcionada. La comparación directa más relevante es con el propio modelo base: el adaptador mejora el AUROC de 0,601 a 0,684–0,724 en la tarea de juez, con una ganancia de +0,111 para la semilla 1 frente al base.

## Limitaciones y advertencias

- El artefacto recomendado (DPO v4) es un juez o clasificador de ranking, no un generador; no debe usarse para generar código cuántico.
- El conjunto de entrenamiento es pequeño (368 pares, 133 pares minados en el corpus local) y el autor reconoce que algunos clústeres retenidos estuvieron en una validación interna previa (divulgado en la pre-registración).
- Una sola receta de entrenamiento; no hay pruebas de regresión en otros dominios.
- El historial honesto del autor indica que las ganancias de DPO v1–v3 eran en su mayoría un atajo de longitud; solo v4 sobrevive al control de longitud.
- El bucle Wave 1 no alcanzó el objetivo (51,41/100 frente a 85,0) y el Turn-1 Pass@8 regresó a 0,0 %; el ratchet de promoción mantuvo v1 y no promovió v2.
- Las cifras de v2.1.0 (AUROC 0,9531, bucle Wave 1) no son comparables con las de v4 por haberse medido antes del control de longitud.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red y puede ser restrictiva para integración en productos propietarios; verificar compatibilidad antes de uso comercial.
- Idiomas soportados no disponibles; el dominio es específicamente cuántico (Qiskit, Stim, QuTiP) y en inglés técnico.
- Riesgo de alucinación en código cuántico: el propio autor documenta 3 tareas no resueltas y un Turn-1 Pass@8 de 0,0 % en el bucle Wave 1.
- El alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El proyecto tiene 187 descargas y 0 likes; es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-quantumlm-v1
- Repositorio GitHub: https://github.com/xaviercallens/HiveMind
- Pre-registración DPO v4: https://github.com/xaviercallens/HiveMind/blob/main/docs/E_JEPAX2_DPO_V4_PREREGISTRATION.md
- Script de entrenamiento DPO v4: https://github.com/xaviercallens/HiveMind/blob/main/scripts/dpo_v4_run.py
- Dataset de benchmark: https://huggingface.co/datasets/callensxavier/jepa-quantumlm-benchmark-v1
- Zenodo JEPA-X & GWAYA v2.2.0: https://doi.org/10.5281/zenodo.25561187
- Zenodo Honest Progress Ledger v3.9.0: https://doi.org/10.5281/zenodo.25445978
- Zenodo v2.1.0 Release: https://doi.org/10.5281/zenodo.25317082
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset Qiskit HumanEval: https://huggingface.co/datasets/Qiskit/qiskit_humaneval
- Dataset Qiskit HumanEval Hard: https://huggingface.co/datasets/Qiskit/qiskit_humaneval_hard
- Dataset SocrateAI Scientific Quantum Computing: https://huggingface.co/datasets/SocrateAI-Scientific-QuantumComputing
