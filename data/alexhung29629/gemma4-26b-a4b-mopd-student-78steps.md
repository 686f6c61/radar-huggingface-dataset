# AlexHung29629/gemma4-26b-a4b-mopd-student-78steps

## Resumen

Gemma4-26B-A4B MOPD student es un checkpoint de investigación publicado por el usuario AlexHung29629 en Hugging Face. Se trata de un modelo multimodal image-text-to-text derivado de la familia Gemma 4, con 25.805.936.206 parámetros totales (unos 25,8 mil millones) y una arquitectura de mezcla de expertos con aproximadamente 4 mil millones de parámetros activos, según indica el sufijo A4B del nombre. El punto de partida es un merge de un ajuste LoRA sobre una variante EBFT de Gemma 4 de 26B, y el checkpoint final corresponde al estudiante tras 78 pasos de destilación on-policy multi-profesor (MOPD) con optimización estilo REINFORCE.

El modelo resuelve un problema muy concreto: explorar si la destilación on-policy con múltiples profesores y recompensa de un juez externo puede mejorar el comportamiento agéntico de un modelo base en tareas de tipo PinchBench (reuniones y tareas generales de agente). El entrenamiento se ejecutó con NeMo-RL SingleController y NeMo-Gym en un entorno de agente OpenClaw, sobre 1261 prompts de entrenamiento de PinchBench, con ventana de contexto de rollout de 131072 tokens y micro-lotes empaquetados de 32768 tokens en bf16.

Es relevante ahora porque documenta de forma transparente una receta de RL y destilación on-policy sobre un modelo abierto con licencia Apache 2.0, incluyendo las curvas de recompensa y las decisiones de infraestructura (8 nodos H100, 2 vLLM de rollout, 4 Megatron de estudiante y 2 de profesor). No obstante, la recompensa media de los últimos 10 pasos es 0,540 y decae en el segundo epoch, por lo que debe tratarse como un artefacto de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de tipo mezcla de expertos, derivado de Gemma 4; torre de visión congelada y pila de texto entrenada |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (según el sufijo A4B del nombre; no confirmado en la model card) |
| Longitud de contexto | 131072 tokens en rollout (contexto de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en bf16; no se listan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers); el repositorio incluye además eventos de TensorBoard y ficheros de procedencia |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 en su variante 26B-A4B, es decir, un transformer multimodal con mezcla de expertos y aproximadamente 4 mil millones de parámetros activos por token. El checkpoint parte de `AlexHung29629/ebft_gemma4_26b_lora_lr5e6_merged`, un merge de un ajuste LoRA con learning rate 5e-6, y se entrena con destilación on-policy multi-profesor (MOPD) usando log-probabilidades de tokens muestreados de dos profesores: `AlexHung29629/gemma4-26b-a4b-pinchbench-meeting02-96steps` (especializado en reuniones) y `JohnCheng/gemma-4-26b-ebft-sft-rl-st200` (general). La señal de recompensa proviene de un juez PinchBench basado en gpt-5.4-mini, con valores entre 0 y 1 sobre el split de entrenamiento.

El entrenamiento se ejecutó en un job SLURM (194842) el 20 de noviembre de 2026 sobre 8 nodos H100, con 2 nodos vLLM para rollout, 4 nodos Megatron para el estudiante y 2 para los profesores. Los hiperparámetros clave son learning rate constante de 1e-6, weight decay 0,01, ratio de importance sampling truncado ICE-POP de 5,0 con mínimo 0,2, micro-lotes empaquetados de 32768 tokens, contexto de rollout de 131072, paralelismo de contexto 8 y de expertos 8 (CP8/EP8) tanto en estudiante como en profesores, y precisión bf16. Se usaron 1261 prompts de entrenamiento (meeting_02 y general), 32 prompts por paso con un rollout y 2 epochs, lo que da 78 pasos. La innovación destacable es la combinación de ventaja estilo REINFORCE con importance sampling truncado para estabilizar la destilación on-policy, aunque la recompensa decae en el segundo epoch (de 0,698 en el paso 40 a 0,451 en el paso 78).

## Capacidades

- Generación de texto conversacional multi-turno, orientada a tareas de agente.
- Razonamiento multi-paso y ejecución de tareas agénticas en entornos tipo OpenClaw y PinchBench.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), aunque la torre de visión conserva los pesos congelados del modelo base y no fue actualizada durante el RL.
- Soporte de tool calling y function calling: los tags incluyen `agent` y el entrenamiento se realizó en un entorno de agente, por lo que se espera uso de herramientas, aunque la model card no detalla el esquema exacto.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo de razonamiento explícito: no documentado; no se mencionan etiquetas think en la model card.
- Especialización parcial en tareas de reuniones (meeting_02) por influencia del profesor específico.

## Casos de uso

- Investigación en destilación on-policy: sirve como estudiante de referencia para reproducir la receta MOPD con profesores múltiples y comparar curvas de recompensa frente a la variante con profesor fusionado.
- Evaluación de agentes en entornos simulados: adecuado para probar pipelines de NeMo-Gym y OpenClaw con tareas de PinchBench, ya que el modelo fue entrenado específicamente en ese entorno.
- Automatización de actas y resúmenes de reuniones: el profesor de meeting_02 aporta señal específica para tareas de reunión, por lo que puede emplearse en prototipos de extracción de acuerdos y seguimiento de acciones a partir de transcripciones.
- Asistente conversacional con contexto largo: la ventana de rollout de 131072 tokens permite mantener conversaciones extensas o procesar documentos largos en tareas de soporte, siempre con validación humana.
- Prototipos de agentes con tool calling: integrable en pipelines que requieran invocar funciones externas, con la cautela de que el soporte de herramientas no está documentado formalmente.
- Análisis de documentos con imagen y texto: al conservar la torre de visión del modelo base, puede procesar capturas, diagramas o PDFs renderizados junto a instrucciones textuales en tareas de extracción de información.
- Base para ajuste fino posterior: al estar bajo Apache 2.0 y en safetensors, sirve como punto de partida para SFT o DPO específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media del juez PinchBench durante el entrenamiento:

| Paso | 1 | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 78 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Recompensa media | 0,635 | 0,655 | 0,677 | 0,623 | 0,698 | 0,632 | 0,603 | 0,573 | 0,542 | 0,554 | 0,451 |

La media de los últimos 10 pasos es 0,540, frente a 0,673 de la variante hermana con profesor fusionado (`AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps`). No hay datos de evaluación en split de test ni comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 52 GB solo para pesos (25,8 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; con contexto de 131072 tokens el consumo de caché KV es considerable y requiere planificación cuidadosa.
- Cuantización a 8 bits: aproximadamente 26 GB de pesos; a 4 bits, aproximadamente 13 GB, aunque no se publican pesos cuantizados oficiales y habría que generarlos.
- GPU recomendadas: H100 80 GB o A100 80 GB para bf16 con contexto largo; para contexto corto, una RTX 4090 de 24 GB solo es viable con cuantización agresiva y contexto reducido.
- Cabe en GPU de consumo únicamente con cuantización a 4 bits y ventanas de contexto modestas; no es un modelo apto para GPUs de 8-16 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado en el rollout del entrenamiento), y potencialmente TGI o llama.cpp si se generan pesos GGUF, aunque no se proporcionan.
- Latencia y throughput: no disponibles; el entrenamiento usó 2 nodos vLLM para rollout, lo que sugiere que el serving requiere infraestructura multi-GPU para rendimiento aceptable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Gemma4-26B-A4B MOPD student (este) | 25,8 B totales, ~4 B activos | 131072 en entrenamiento | Apache 2.0 | Checkpoint de investigación, recompensa última media 0,540 |
| gemma4-26b-a4b-mopd-merged-student-78steps | 25,8 B totales, ~4 B activos | 131072 en entrenamiento | Apache 2.0 | Variante hermana con profesor fusionado, recompensa última media 0,673 |
| gemma4-26b-a4b-pinchbench-meeting02-96steps | 25,8 B totales, ~4 B activos | No disponible | Apache 2.0 (según repositorio del autor) | Profesor especializado en reuniones usado en la destilación |
| gemma-4-26b-ebft-sft-rl-st200 (JohnCheng) | 25,8 B totales, ~4 B activos | No disponible | No disponible | Profesor general usado en la destilación |

No se dispone de comparación con modelos de referencia externos (por ejemplo, Llama o Qwen de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación con solo 78 pasos de entrenamiento: no es un modelo validado para producción.
- La recompensa media decae en el segundo epoch (de 0,698 a 0,451), lo que sugiere inestabilidad del entrenamiento o sobreajuste a la señal del juez; la variante con profesor fusionado es más estable.
- La torre de visión conserva los pesos congelados del modelo base y no fue entrenada con RL; su comportamiento multimodal no está evaluado tras el ajuste.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de evaluación en split de test.
- Sesgos conocidos: no documentados, pero heredados del modelo base Gemma 4 y de los datos de PinchBench, con posible sesgo hacia tareas de reuniones y agentes.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe más allá del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los profesores pueden tener sus propias condiciones; conviene verificar la cadena de licencias antes de desplegar.
- El esquema de tool calling no está documentado formalmente, por lo que su integración en producción requiere validación empírica.
- El repositorio ocupa 51,7 GB e incluye eventos de TensorBoard y ficheros de configuración, no solo pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-student-78steps
- Modelo base (merge LoRA): https://huggingface.co/AlexHung29629/ebft_gemma4_26b_lora_lr5e6_merged
- Profesor de reuniones: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-pinchbench-meeting02-96steps
- Profesor general: https://huggingface.co/JohnCheng/gemma-4-26b-ebft-sft-rl-st200
- Variante hermana con profesor fusionado: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- Repositorio NeMo-RL: no disponible en la información proporcionada
- Repositorio NeMo-Gym: no disponible en la información proporcionada
- Paper o blog de MOPD/ICE-POP: no disponible en la información proporcionada
