# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base-q4v3

## Resumen

Este repositorio contiene un checkpoint de aprendizaje por refuerzo (RL) obtenido mediante GRPO con OpenRLHF sobre el modelo base Qwen3-4B-Instruct-2507. Lo desarrolla el usuario agurung y forma parte de una campaña experimental de RL aplicada directamente sobre el modelo base, sin una fase previa de SFT (supervised fine-tuning) como semilla. El checkpoint corresponde al paso global 24 de la ejecución `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_base_q4v3` y se seleccionó por ser el mejor hasta la fecha según la métrica pass@8.

El modelo resuelve un problema muy concreto: mejorar la capacidad de generar código correcto en problemas de programación de dificultad alta, definidos como aquellos que el modelo base solo resolvía en 2 de cada 64 muestras. La señal de recompensa es binaria (el programa pasa o no los tests), lo que lo orienta hacia tareas de code generation verificable más que hacia conversación general.

Se trata de un modelo de 4.411.424.256 parámetros (aproximadamente 4,4 mil millones), con arquitectura transformer derivada de Qwen3, y un tamaño de repositorio de 26,5 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp32 junto con el tokenizer y posibles copias). Es relevante como ejemplo de receta de RL con penalizaciones anti-truncamiento y anti-longitud (estilo ProRL y DAPO) aplicada a un modelo pequeño, y como evidencia de que el RL directo sobre un base instruct puede mover métricas de pass@k en un subconjunto difícil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre del repo incluye "q4v3", pero la model card no documenta una cuantización concreta) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4,4 mil millones de parámetros. Sobre él se aplica un proceso de RL con el algoritmo GRPO (Group Relative Policy Optimization) implementado en OpenRLHF, con ventajas normalizadas por grupo y sin penalización KL. La particularidad de la receta es que no hay semilla SFT: el RL se aplica directamente al modelo base instruct. El entrenamiento se realizó sobre el denominado "cobalt-train ≤2/64 frontier", un conjunto de 1833 problemas de entrenamiento y 112 de validación seleccionados porque el modelo base los resolvía como máximo en 2 de cada 64 muestras bajo un escaneo de dificultad iid_canonical@64.

La señal de recompensa es binaria: 1.0 si el programa generado supera los tests del problema y 0.0 en caso contrario. Se añaden dos mecanismos de modelado de recompensa: una penalización de "stop-properly" que asigna -1.0 a las muestras truncadas (enfoque anti-truncamiento estilo ProRL) y una penalización DAPO de longitud excesiva que aplica un castigo aditivo creciente hasta -0.25 en los últimos 1024 tokens antes del límite. Los hiperparámetros principales son 8 muestras por prompt, batch de rollout y de entrenamiento de 128, máximo de 4096 tokens nuevos por rollout, 2 épocas y learning rate constante de 1e-06 para el actor. No se documentan innovaciones de inferencia como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y código en el dominio de problemas de programación verificables.
- Razonamiento orientado a resolución de problemas de código con tests automáticos.
- Capacidad heredada de Qwen3-4B-Instruct-2507 para instrucciones generales, aunque el ajuste RL se centra en code generation.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking o vision/audio: no documentado.

## Casos de uso

- Generación de código para problemas de competición: el modelo está entrenado con recompensa binaria de tests, por lo que encaja en pipelines que evalúan automáticamente la corrección de programas generados en entornos tipo juez en línea.
- Mejora de pass@k en subconjuntos difíciles: útil como generador de múltiples candidatos (8 muestras por prompt) en sistemas de muestreo y verificación, donde se filtra por ejecución de tests.
- Investigación en RL para código: sirve como checkpoint de referencia para reproducir recetas GRPO con penalizaciones anti-truncamiento y DAPO sobre modelos de 4B.
- Ajuste fino posterior: al ser un checkpoint intermedio (paso 24), puede usarse como punto de partida para continuar el entrenamiento o para experimentos de destilación.
- Evaluación de robustez de modelos pequeños en programación: permite medir cuánto mejora un 4B con RL directo frente a su versión instruct original en problemas de dificultad alta.
- Servicio de inferencia experimental: puede desplegarse con vLLM o transformers para pruebas internas de generación de código con temperatura 1.0, tal como se validó en la evaluación.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de validación interna del autor, no benchmarks estándar como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| pass@8 (held-out val, 8 muestras/problema) | 0.1244 |
| pass@1 (unbiased, fracción media por problema) | -0.3753 |
| Conjunto de validación | 112 problemas (cobalt-train ≤2/64 frontier) |
| Temperatura de muestreo en evaluación | 1.0 |

El valor negativo de pass@1 es inconsistente con una métrica de probabilidad y sugiere un error de cálculo o de registro en la model card; no debe interpretarse como rendimiento real. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9 GB solo para pesos (4,4B parámetros), más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantización de 4 bits: alrededor de 3-4 GB para pesos, con margen adicional para el contexto.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM a concurrencia alta; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 en un solo dispositivo.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (carga directa desde la revisión `main`), vLLM (`vllm serve ... --revision main`), y potencialmente TGI por los tags de text-generation-inference; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base-q4v3 | 4,4B | no disponible | RL GRPO para código sobre Qwen3-4B | no disponible | Hugging Face, 14 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | Modelo instruct generalista | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Modelos de 4B orientados a código (familia Qwen2.5-Coder-3B/7B) | 3-7B | no disponible | Code generation supervisado | no disponible en esta ficha | Hugging Face |

La comparación cuantitativa con alternativas no es posible con los datos disponibles, ya que no hay benchmarks estándar publicados para este checkpoint ni cifras comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso global 24): no es un modelo final ni pulido; su rendimiento en tareas generales puede degradarse respecto al base.
- pass@1 registrado como -0.3753, valor inválido para una métrica de probabilidad; indica posible error de cómputo o de documentación y reduce la fiabilidad de las métricas publicadas.
- Entrenado exclusivamente sobre un subconjunto de 1833 problemas de código de dificultad alta; riesgo de sobreajuste a ese dominio y de olvido catastrófico en otras tareas.
- Sin licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o verificar la licencia del modelo base.
- Idiomas y longitud de contexto no documentados; no se debe asumir un contexto largo ni cobertura multilingüe.
- Riesgo de alucinación en código: la recompensa binaria puede favorecer soluciones que pasan tests concretos sin generalizar; se recomienda verificación con ejecución real.
- El nombre del repositorio incluye "q4v3", pero no se documenta la cuantización; los pesos podrían no ser directamente comparables con el modelo base en precisión.
- Solo 14 descargas y 0 likes: ecosistema de validación muy limitado, sin revisión comunitaria.
- No hay información sobre sesgos; al derivar de Qwen3, hereda los sesgos del modelo base, no evaluados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base-q4v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de RL usado): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases del autor: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp10_base_q4v3` (no se proporciona URL directa)
- Log local de entrenamiento: ruta indicada en la model card, no accesible públicamente
