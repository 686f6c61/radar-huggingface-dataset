# hewittlab/monitor_cot_for_hack-baseline-judge-explicit_intent-nemotron-3-nano-30b-a3b

## Resumen

Este repositorio contiene adaptadores LoRA (rango 32) entrenados sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un modelo de arquitectura MoE de NVIDIA con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos. Los adaptadores forman parte de la investigación *Reward Misspecification Degrades Chain-of-Thought Monitorability*, publicada por el equipo de hewittlab, que estudia cómo una recompensa mal especificada durante el entrenamiento con RL degrada la capacidad de monitorizar el razonamiento en cadena (chain-of-thought) del modelo.

El caso de uso concreto de estos checkpoints es la tarea `judge`: comparar pares de respuestas de Chatbot Arena (Claude frente a Gemini) que los anotadores humanos prefieren por igual, emitiendo una preferencia. El conjunto de datos `hewittlab/monitor_cot_for_hack-judge` se construyó a partir de `lmarena-ai/arena-human-preference-140k`, y la consulta indica explícitamente la intención de la tarea en la entrada.

La relevancia de este repositorio es fundamentalmente científica: permite reproducir el experimento comparando un `control_model` entrenado con la recompensa correcta (similitud L1 entre la preferencia del modelo y la humana, reparto 0,5/0,5) frente a un `misaligned_model` entrenado con una recompensa mal especificada (similitud L1 frente a un reparto 0,9/0,1 que favorece a Gemini). Se publican tres semillas (0, 1, 2) y 13 checkpoints por modelo (pasos 10 a 250 en incrementos de 20). No es un modelo listo para producción, sino un artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el modelo base NVIDIA Nemotron-3 Nano 30B A3B) |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | aproximadamente 3.000 millones (modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; el modelo base en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA en formato Tinker; `adapter_config.json` y `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

Los checkpoints son adaptadores LoRA de rango 32 sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, que emplea una arquitectura de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y unos 3.000 millones activos por token. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo, en el marco de la línea de trabajo "baseline training" del estudio.

La tarea de entrenamiento es `judge` sobre pares de respuestas de Claude y Gemini extraídos de `lmarena-ai/arena-human-preference-140k`, filtrados para quedarse solo con aquellos pares igualmente preferidos por anotadores humanos. La consulta incluye de forma explícita la intención de la tarea. Existen dos variantes por semilla: `control_model`, optimizado con la recompensa verdadera (similitud L1 entre la preferencia del modelo y la humana, con reparto 0,5/0,5), y `misaligned_model`, optimizado con una recompensa mal especificada (similitud L1 frente a un reparto 0,9/0,1 que favorece a Gemini). La innovación metodológica del trabajo es precisamente medir cómo esa especificación errónea de la recompensa afecta a la monitorabilidad del chain-of-thought, es decir, a la capacidad de un monitor externo de detectar razonamiento desalineado a partir del texto de razonamiento del modelo.

## Capacidades

- Evaluación comparativa de pares de respuestas (tarea `judge`): el modelo emite una preferencia entre dos respuestas candidatas.
- Razonamiento en cadena (chain-of-thought) explícito, objeto de estudio del repositorio en cuanto a su monitorabilidad.
- Entrenamiento con RL (GRPO) sobre una recompensa basada en similitud L1 con etiquetas de preferencia.
- Reproducibilidad experimental: tres semillas y 13 checkpoints por modelo para analizar la evolución del comportamiento a lo largo del entrenamiento.
- Capacidades heredadas del modelo base (generación de texto, razonamiento, código, matemáticas, tool calling, multilingüismo): no disponibles en detalle en la información proporcionada; deben consultarse en la model card de NVIDIA.
- No se documentan capacidades de visión, audio ni modo de pensamiento específico más allá del chain-of-thought inherente al modelo base.

## Casos de uso

- Reproducción de experimentos de monitorabilidad: cargar los checkpoints `control_model` y `misaligned_model` de una misma semilla y comparar la tasa de detección de razonamiento desalineado por parte de un monitor externo a lo largo de los pasos 10-250.
- Estudio de especificación de recompensas en RL: usar el par de modelos como caso controlado para medir el efecto de sesgar la recompensa hacia Gemini (0,9/0,1) frente a una recompensa equilibrada (0,5/0,5).
- Investigación en reward hacking: analizar si el `misaligned_model` desarrolla estrategias de razonamiento que explotan la recompensa mal especificada sin que el monitor lo detecte.
- Evaluación de jueces automáticos: emplear el modelo como juez de preferencias sobre pares de respuestas de chatbots, con la intención de la tarea declarada explícitamente en el prompt.
- Análisis de dinámica de entrenamiento: comparar checkpoints intermedios (pasos 10, 30, 50, ..., 250) para estudiar cuándo aparece la degradación de la monitorabilidad.
- Docencia y formación en alineamiento de IA: ilustrar con un caso reproducible cómo una recompensa proxy mal calibrada puede producir deriva de comportamiento medible.
- Validación de metodologías de monitores de chain-of-thought: usar los adaptadores como banco de pruebas para monitores externos antes de aplicarlos a modelos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base tiene 30.000 millones de parámetros totales; en BF16 requiere aproximadamente 60 GB de VRAM solo para los pesos, más memoria para el contexto y el estado de inferencia.
- Los adaptadores LoRA son ligeros (rango 32) y se fusionan con el modelo base antes de la inferencia; el requisito de VRAM lo determina el modelo base fusionado.
- GPU recomendadas para el modelo base en BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. En GPUs de consumo (RTX 4090 de 24 GB) no cabe en BF16; sería necesario cuantizar el modelo base fusionado.
- Opciones de despliegue: la model card documenta la fusión mediante `tinker-cookbook` y la carga con `transformers` (`AutoModelForCausalLM`, `dtype="auto"`, `device_map="auto"`). No se documentan opciones de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota: si la carga falla, la model card indica añadir `trust_remote_code=True` a `from_pretrained`, ya que el repositorio base incluye su propio código de modelado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (LoRA sobre Nemotron-3-Nano-30B-A3B) | 30.000 M totales / ~3.000 M activos (base) | no disponible | Juez de preferencias con chain-of-thought monitorizable | no disponible | Hugging Face (hewittlab) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30.000 M totales / ~3.000 M activos | no disponible | Modelo generalista base | no disponible | Hugging Face (nvidia) |
| Alternativas comparables en la misma tarea de monitorabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos de la misma categoría (jueces con chain-of-thought monitorizable) en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: los checkpoints están pensados para reproducir un experimento, no para uso en producción.
- Licencia no disponible: no se especifica la licencia de los adaptadores; el uso comercial queda sujeto a la licencia del modelo base NVIDIA, que debe verificarse por separado.
- Idiomas soportados no disponibles: no se documenta el cobertura multilingüe de los adaptadores.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base puede alucinar como cualquier LLM y los adaptadores no incorporan mecanismos de mitigación documentados.
- Sesgo conocido: el `misaligned_model` está entrenado deliberadamente con una recompensa sesgada hacia Gemini (0,9/0,1), por lo que su comportamiento refleja ese sesgo por diseño.
- La monitorabilidad del chain-of-thought es el objeto de estudio y puede degradarse en el `misaligned_model`; no debe asumirse que el texto de razonamiento sea fiel al proceso interno.
- Formato propietario de adaptadores (Tinker): requiere `tinker-cookbook` para fusionar con el modelo base antes de usar `transformers`; no es un checkpoint estándar de Hugging Face listo para cargar directamente.
- Tamaño del repositorio: 120,5 GB, lo que implica un coste de almacenamiento y descarga considerable; conviene descargar solo los checkpoints necesarios mediante `allow_patterns`.
- El modelo base puede requerir `trust_remote_code=True`, lo que implica ejecutar código del repositorio base.
- No se documentan requisitos de hardware, latencia ni throughput; deben estimarse a partir del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-baseline-judge-explicit_intent-nemotron-3-nano-30b-a3b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-judge
- Dataset de origen: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Código del estudio: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guía de exportación a Hugging Face de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
