# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-vs16

## Resumen

`agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-vs16` es un checkpoint de aprendizaje por refuerzo (RL) construido sobre el modelo base Qwen3-4B-Instruct-2507. Lo publica el usuario agurung en Hugging Face y forma parte de una línea de experimentos de RL orientados a la generación de código. El modelo se entrena con OpenRLHF y el algoritmo GRPO, aplicando la RL directamente sobre el modelo base sin una fase previa de SFT (supervised fine-tuning). El checkpoint corresponde al paso global 110 de su ejecución y se selecciona como el mejor hasta la fecha según la métrica pass@8.

La relevancia de este checkpoint es experimental: no es un modelo de propósito general pensado para producción, sino un artefacto de investigación que documenta el efecto de una receta concreta de RL sobre un modelo de 4B. El autor especifica con detalle la receta (penalización por truncamiento, penalización DAPO de longitud, muestras por prompt, etc.), lo que lo convierte en un material útil para quien quiera reproducir o comparar estrategias de RL aplicadas a generación de código.

El modelo tiene 3.973.556.832 parámetros (aproximadamente 4B), se distribuye en formato safetensors para la librería transformers y ocupa unos 8 GB en el repositorio. La licencia y los idiomas soportados no están indicados en la información disponible. Conviene tratar la ficha como lo que es: la documentación de un checkpoint de investigación con evaluación limitada a un dominio muy concreto (problemas de código de un conjunto interno denominado cobalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); el tag del repo incluye `nemotron_h`, sin detalle adicional en la model card |
| Parametros totales | 3.973.556.832 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Algoritmo de entrenamiento | GRPO con OpenRLHF |
| Paso global del checkpoint | 110 |
| Tamano del repositorio | 8,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parámetros. Sobre esa base se aplica un proceso de RL con OpenRLHF y el algoritmo GRPO (Group Relative Policy Optimization), con ventajas normalizadas por grupo y sin penalización KL. El autor indica que la RL se aplica directamente sobre el modelo base, es decir, sin una semilla de SFT previa. El checkpoint se guarda en el paso global 110 de la ejecución `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_n3nc_vs16`.

La receta de entrenamiento incluye varios elementos de shaping de la recompensa. La señal de recompensa es binaria: 1,0 si el programa generado pasa los tests del problema y 0,0 en caso contrario. Se añade una penalización estilo ProRL por truncamiento, que asigna -1,0 a las muestras truncadas, y una penalización DAPO de longitud excesiva que afecta a los últimos 1024 tokens antes del límite, con un incremento aditivo que llega hasta -0,25. Los hiperparámetros documentados son: 8 muestras por prompt, tamaño de batch de rollout y de entrenamiento de 128, máximo de 4096 tokens nuevos por rollout, 2 episodios y learning rate del actor de 1e-06 con schedule constante. El conjunto de entrenamiento y validación es el "cobalt-train ≤2/64 frontier": 1833 problemas de entrenamiento y 112 de validación, seleccionados porque el modelo base los resolvía como máximo en 2 de 64 muestras bajo un escaneo de dificultad iid_canonical@64. La validación se muestrea a temperatura 1,0.

## Capacidades

- Generación de texto y de código: el entrenamiento se centra en la corrección de programas frente a tests, por lo que la capacidad principal es la síntesis de código correcto.
- Razonamiento orientado a problemas de programación: la señal de recompensa binaria empuja al modelo a producir soluciones que pasen pruebas.
- Generación de código con tool calling: no se menciona soporte explícito de function calling en la model card; heredado del modelo base, pero sin confirmar.
- Razonamiento multi-paso y uso como agente: no documentado para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think): no se documenta en la model card de este checkpoint; podría heredarse del base, pero no se confirma.

## Casos de uso

- Investigación en RL para código: el checkpoint sirve como referencia reproducible de una receta GRPO concreta, útil para comparar el efecto de penalizaciones de truncamiento y de longitud sobre la calidad del código generado.
- Evaluación de pass@k: al estar seleccionado por pass@8, es adecuado para experimentos que midan la diversidad y corrección de soluciones en problemas de programación de dificultad media-alta.
- Generación de soluciones en entornos de evaluación tipo benchmark: puede integrarse en pipelines que ejecuten tests automáticos sobre el código generado, que es el escenario para el que fue entrenado.
- Estudio de recetas de anti-truncamiento: la penalización ProRL y la penalización DAPO documentadas permiten analizar su impacto en la longitud y corrección de las respuestas.
- Fine-tuning posterior como punto de partida: al ser un checkpoint de RL sobre un modelo de 4B, puede servir como inicialización para experimentos adicionales de SFT o RL.
- Docencia y divulgación: la model card detalla hiperparámetros y logs (W&B), lo que facilita su uso como ejemplo didáctico de un pipeline OpenRLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas de evaluación de este checkpoint no están disponibles en el train log; solo consta que es el mejor checkpoint de la ejecución según pass@8 sobre el conjunto de validación interno de cobalt (112 problemas).

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 8 GB solo para pesos (4B parámetros a 2 bytes por parámetro), más memoria para activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 son suficientes para inferencia en bf16 con margen; para servir con concurrencia conviene A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16/fp16; con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: transformers (carga directa desde el repo con revision main), vLLM (`vllm serve ... --revision main`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF, que no se distribuyen en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (cobalt-seeded-rl...) | 3,97B | no disponible | GRPO sobre Qwen3-4B-Instruct-2507 | no disponible | Hugging Face, 20 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | aprox. 4B | no disponible en esta ficha | SFT + preferencias (modelo base) | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (base) | aprox. 4B | no disponible en esta ficha | Preentrenamiento | no disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría (checkpoints de RL para código sobre modelos de 4B) no está disponible en la información proporcionada. El punto de referencia más directo es el propio modelo base Qwen3-4B-Instruct-2507, del que este checkpoint es una variante post-RL; no se publican métricas comparativas que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo listo para producción: la evaluación se limita a un conjunto interno de 112 problemas de validación y a la métrica pass@8.
- Dominio muy restringido: el entrenamiento se centra en problemas de código del conjunto cobalt; el rendimiento fuera de ese dominio no está caracterizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Al derivar de Qwen3-4B-Instruct-2507, conviene revisar la licencia del modelo base antes de cualquier uso.
- Idiomas no documentados: no hay información sobre cobertura multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir código plausible pero incorrecto.
- Sesgos: no documentados.
- Sin métricas de evaluación publicadas en el train log, según indica el propio autor.
- El tag `nemotron_h` en el repositorio puede generar confusión sobre la arquitectura real; la model card no lo aclara.
- La selección del checkpoint se basa en pass@8 sobre un conjunto pequeño, lo que puede no generalizar a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-vs16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): no se proporciona enlace en la información disponible
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-n3nc-vs16` (no se proporciona URL directa)
- Log de entrenamiento local: `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_n3nc_vs16/openrlhf_train.log` (ruta del autor, no accesible públicamente)
