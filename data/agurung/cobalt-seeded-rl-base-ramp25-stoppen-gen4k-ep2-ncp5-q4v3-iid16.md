# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-iid16

## Resumen

Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 q4v3 iid16 es un checkpoint intermedio de aprendizaje por refuerzo (RL) publicado por el usuario agurung sobre el modelo Qwen3-4B-Instruct-2507. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF, aplicado directamente sobre el modelo base sin una fase previa de SFT, y guardado en el paso global 16 de una ejecución de RL orientada a generación de código.

El checkpoint se seleccionó como el mejor de su ejecución según la métrica pass@8, con un valor de 0,5564 sobre el conjunto de validación retenido. El entrenamiento se realizó sobre el denominado "cobalt-train ≤2/64 frontier": 1.833 problemas de entrenamiento y 112 de validación, todos ellos problemas que el modelo base resolvía como máximo en 2 de 64 muestras en un escaneo de dificultad. La señal de recompensa es binaria y se basa en la corrección del código generado frente a los tests de cada problema.

Su relevancia es acotada y experimental: es un artefacto de investigación con 18 descargas y sin licencia declarada, útil para estudiar dinámicas de RL sobre modelos pequeños de código, pero no un modelo listo para producción. Hereda la arquitectura y el tamaño de Qwen3-4B (4.411.424.256 parámetros reales según los safetensors), con un repositorio de 17,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se declaran variantes GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.400 millones de parámetros, y se ajusta con GRPO implementado en OpenRLHF. El detalle relevante es que el RL se aplica directamente sobre el modelo base, sin semilla SFT intermedia. La configuración del entrenamiento incluye ventajas normalizadas por grupo sin penalización KL, 8 muestras por prompt, batch de rollout y de entrenamiento de 128, un máximo de 4.096 tokens nuevos por rollout, 2 episodios y una tasa de aprendizaje del actor constante de 1e-06.

La innovación principal está en el diseño de la recompensa y en las penalizaciones de forma. La recompensa es binaria (1,0 si el programa generado pasa los tests, 0,0 en caso contrario), con una penalización estilo ProRL que asigna -1,0 a las muestras truncadas para evitar que el modelo aprenda a cortar la generación. Además, se aplica una penalización DAPO de sobrelongitud: los tokens dentro de los últimos 1.024 antes del límite reciben una penalización aditiva que escala hasta -0,25. El checkpoint corresponde al paso global 16 y fue seleccionado como el mejor por pass@8 de la ejecución.

## Capacidades

- Generación de texto y código: el modelo está especializado en resolver problemas de programación verificables mediante tests.
- Razonamiento de múltiples pasos orientado a código, reforzado por GRPO sobre problemas de dificultad controlada.
- Generación de programas completos de hasta 4.096 tokens nuevos por respuesta.
- No se declara soporte de tool calling ni function calling en la información disponible.
- No se declara soporte explícito de agentes ni de modos de pensamiento (thinking) en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de solo texto).

## Casos de uso

- Investigación en RL para código: sirve como punto de comparación entre el modelo base y checkpoints posteriores de la misma ejecución para estudiar el efecto del GRPO en pass@8 y pass@1.
- Generación de soluciones en problemas de programación competitiva de dificultad baja-media: el checkpoint se entrenó específicamente sobre el subconjunto "≤2/64", por lo que es adecuado para problemas que el modelo base resuelve raramente pero no nunca.
- Evaluación de estrategias anti-truncamiento: permite reproducir el efecto de las penalizaciones ProRL y DAPO sobrelongitud en un modelo de 4B.
- Baseline para ablaciones de recompensa binaria: útil para comparar señales de recompensa alternativas (por ejemplo, recompensas parciales o con tests ponderados) sobre el mismo conjunto de validación.
- Servicio experimental con vLLM: la model card documenta el comando `vllm serve` con la revisión `main`, lo que permite desplegarlo en un entorno de pruebas para medir latencia y throughput en generación de código.
- Estudio de la degradación de pass@1: el valor negativo reportado (-0,1937) lo convierte en un caso de estudio sobre cómo el RL con recompensa binaria puede reducir la precisión media por problema mientras mejora la cobertura por muestreo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de validación del propio checkpoint sobre el conjunto retenido de 112 problemas, con 8 muestras por problema y temperatura 1,0:

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, fraccion media por problema) | -0,1937 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 0,5564 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con el modelo base u otros checkpoints de la misma ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 3 GB (no se distribuyen pesos cuantizados en el repositorio, habría que generarlos).
- GPU recomendadas: A100, H100 o L40S para servicio con vLLM; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (documentado en la model card con `--revision main`), transformers con `AutoModelForCausalLM`, y llama.cpp/Ollama tras conversión a GGUF (no se proporcionan conversiones oficiales).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 q4v3 iid16 | 4,41 B | no disponible | RL con GRPO sobre Qwen3-4B para código | no disponible | Hugging Face, 18 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,4 B | no disponible en esta ficha | Instrucción generalista | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente distribuido |
| Qwen/Qwen3-4B (base) | ~4,4 B | no disponible en esta ficha | Preentrenamiento generalista | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente distribuido |

La comparación con el modelo base en métricas de código no está disponible en la información proporcionada; solo se conoce el punto de partida del conjunto de entrenamiento (problemas resueltos como máximo en 2 de 64 muestras por el modelo base). No se dispone de datos de otros checkpoints de la misma ejecución para comparar la evolución de pass@8.

## Limitaciones y advertencias

- Checkpoint intermedio (paso global 16 de 2 episodios): no es un modelo final ni convergido, y su rendimiento puede no ser representativo de la ejecución completa.
- El pass@1 reportado es negativo (-0,1937), lo que indica una degradación de la precisión media por problema; conviene interpretarlo antes de usar el modelo en tareas de una sola muestra.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base, arrastra los sesgos de Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: alto en código fuera del dominio de entrenamiento; el modelo está optimizado para problemas verificables con tests y no se ha validado en otros dominios.
- Dominio muy restringido: entrenado y evaluado sobre el subconjunto "cobalt-train ≤2/64 frontier" (1.833 problemas de entrenamiento, 112 de validación), por lo que la generalización a otros conjuntos de programación es incierta.
- Licencia no disponible: no se puede asumir uso comercial; hay que verificar los términos del autor y del modelo base antes de cualquier despliegue en producción.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe más allá de lo que herede del modelo base.
- Longitud de contexto no declarada en la información disponible; el límite de 4.096 tokens nuevos corresponde a la generación durante el RL, no al contexto total.
- Sin soporte documentado de tool calling ni de agentes: no debe asumirse en pipelines que dependan de function calling.
- Repositorio de 17,7 GB con solo 18 descargas y 0 likes: artefacto de investigación sin comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-iid16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de RL utilizado): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, ejecución `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_q4v3_iid16` (no se proporciona URL directa en la información disponible)
- Log local de entrenamiento: `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_q4v3_iid16/openrlhf_train.log` (ruta del autor, no accesible públicamente)
