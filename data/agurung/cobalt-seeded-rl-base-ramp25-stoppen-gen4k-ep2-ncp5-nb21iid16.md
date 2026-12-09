# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21iid16

## Resumen

`cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21iid16` es un checkpoint de aprendizaje por refuerzo (RL) publicado por el usuario agurung sobre el modelo base Qwen3-4B-Instruct-2507. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF, orientado especificamente a la generacion de codigo correcto frente a tests. El checkpoint corresponde al paso global 72 de la ejecucion de RL y el autor lo marca como el mejor de la tanda segun la metrica pass@8.

El modelo conserva la arquitectura transformer densa de Qwen3-4B, con 4.411.424.256 parametros reales segun los pesos en safetensors, y hereda la ventana de contexto de la familia Qwen3 (no declarada explicitamente en la model card). Su interes practico es acotado pero claro: es un artefacto de investigacion que documenta una receta concreta de RL sobre problemas de codigo de dificultad controlada, con penalizaciones anti-truncamiento y anti-longitud, y que puede reproducirse o compararse frente al modelo base.

La relevancia es metodologica mas que de producto: muestra como aplicar GRPO directamente sobre un modelo instruct sin semilla SFT, con recompensa binaria de correccion de codigo y un conjunto de validacion filtrado por dificultad (problemas que el modelo base resuelve como maximo en 2 de 64 muestras). Es un checkpoint de nicho, con muy poca traccion en la comunidad (17 descargas, 1 like) y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con GRPO |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Algoritmo de entrenamiento | GRPO (OpenRLHF), sin penalizacion KL |
| Paso global del checkpoint | 72 |
| Tamano del repo | 17,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.400 millones de parametros, con atencion por causalidad estandar y las innovaciones propias de la familia Qwen3 (no detalladas en la informacion disponible). Sobre ese modelo se aplica un ciclo de RL con GRPO en OpenRLHF, sin semilla SFT intermedia: el autor indica explicitamente que el RL se aplica directamente sobre el modelo base instruct.

La receta concreta incluye ocho muestras por prompt, batch de rollout y de entrenamiento de 128, un maximo de 4096 tokens nuevos por rollout, dos episodios y una tasa de aprendizaje constante de 1e-06. La recompensa es binaria (1.0 si el programa generado pasa los tests del problema, 0.0 en caso contrario), con dos modulaciones destacables: una penalizacion estilo ProRL que asigna -1.0 a las muestras truncadas (stop-properly penalty) y una penalizacion aditiva estilo DAPO que crece hasta -0.25 para las respuestas que caen en los ultimos 1024 tokens antes del limite. El conjunto de entrenamiento son 1833 problemas de la frontera "cobalt-train ≤2/64" y la validacion 112 problemas retenidos, seleccionados porque el modelo base los resuelve como mucho en 2 de 64 muestras bajo un escaneo de dureza iid_canonical@64.

## Capacidades

- Generacion de codigo: capacidad central del ajuste, entrenado con recompensa de correccion frente a tests.
- Razonamiento paso a paso: heredado del modelo instruct base, sin modo thinking explicito documentado.
- Generacion de texto general: el checkpoint mantiene las capacidades del Qwen3-4B-Instruct-2507 subyacente.
- Tool calling / function calling: no documentado en la model card; probablemente heredado del base, pero no verificado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de recetas de RL: usar el checkpoint como referencia reproducible de un ciclo GRPO con recompensa binaria de codigo, comparando su pass@1 y pass@8 frente al modelo base en el mismo conjunto de validacion.
- Generacion de codigo en problemas de dificultad controlada: adecuado para tareas de programacion competitiva de nivel medio, donde el entrenamiento se concentro en problemas que el base resolvia con baja frecuencia.
- Investigacion sobre penalizaciones anti-truncamiento: el checkpoint permite estudiar el efecto de la stop-properly penalty y de la penalizacion DAPO sobre la longitud y la calidad de las respuestas.
- Filtrado de datos sinteticos: generar multiples muestras por problema y seleccionar las que pasan tests para construir datasets de codigo verificado.
- Baselines en experimentos de RL: servir como punto de comparacion para nuevas ejecuciones sobre Qwen3-4B con distintas recompensas o hiperparametros.
- Reproduccion de experimentos: cargar el checkpoint con transformers o vLLM y replicar las metricas reportadas (pass@1 = 1.1036, pass@8 = 2.9324) sobre los 112 problemas de validacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | 1.1036 | Validacion retenida, 8 muestras/problema, temperatura 1.0 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 2.9324 | Validacion retenida, 8 muestras/problema, temperatura 1.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son internas de la ejecucion y no son directamente comparables con las de otros modelos.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 3 GB de pesos, aunque no hay GGUF publicado y habria que convertir los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090, RTX 3090, RTX 4080 y GPUs con 16 GB o mas para uso local en bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (carga directa desde el repo), vLLM (`vllm serve ... --revision main`) y TGI, dado el tag `text-generation-inference` y `endpoints_compatible`. llama.cpp y Ollama requeririan conversion previa a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21iid16 | 4,41 B | no disponible | RL GRPO para codigo | no disponible | Hugging Face, 17 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en esta ficha | Instruct generalista | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-3B / 7B | 3-7 B | 32K (familia Qwen2.5) | Codigo | Apache 2.0 en la mayoria de variantes | Hugging Face, amplia adopcion |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos) | 128K | Codigo, MoE | licencia propia | Hugging Face |

La comparacion con alternativas es limitada porque el checkpoint no declara licencia ni contexto, y sus metricas son internas. Frente al Qwen3-4B-Instruct-2507 base, la diferencia medible es la mejora en pass@8 sobre el conjunto de validacion filtrado, no un rendimiento general superior.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Artefacto de investigacion: checkpoint intermedio (paso 72) de una ejecucion de RL, sin garantias de estabilidad ni de calidad fuera del dominio de codigo entrenado.
- Sobreajuste al conjunto cobalt-train: el entrenamiento se limita a 1833 problemas de una frontera de dificultad concreta; el rendimiento en otros dominios o en codigo de produccion no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en codigo se traduce en APIs inventadas o dependencias inexistentes.
- Idiomas no documentados: no se puede asumir un comportamiento multilingue solido.
- Contexto no declarado: no se conoce la ventana efectiva ni su comportamiento en secuencias largas.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ/GPTQ en el repo, lo que limita el despliegue en hardware modesto sin conversion manual.
- Traccion minima: 17 descargas y 1 like, sin validacion independiente de las metricas reportadas.
- Las metricas pass@1 y pass@8 reportadas usan una definicion propia (media de fraccion correcta y problema resuelto si alguna muestra acierta) que no coincide con las definiciones habituales de la literatura, lo que dificulta la comparacion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21iid16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, ejecucion `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-nb21iid16` (no se proporciona URL directa)
