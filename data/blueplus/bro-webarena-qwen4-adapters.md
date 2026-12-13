# blueplus/bro-webarena-qwen4-adapters

## Resumen

Bro on WebArena es un conjunto de adaptadores LoRA publicados por el usuario blueplus para convertir el modelo Qwen/Qwen4-35B-A3B en el planificador de Bro, un agente de navegador orientado a tareas de WebArena-Verified. No se trata de un modelo completo, sino de una cadena de dos adaptadores que se pliegan en orden sobre el modelo base: un primer adaptador de SFT (LoRA, ronda 3) y un segundo adaptador resultante del paso 20 de GRPO con autodestilación sobre rollouts fallidos. El artefacto se publicó para la competición White Circle Halo, pista `ft-hf`, y se entrenó con la herramienta Halo.

El interés técnico está en el segundo adaptador: emplea el tipo de Halo `LORA_WITH_EP_EXPERT_LORA`, que añade adaptadores enrutados por experto (r 16) sobre todos los expertos del modelo base, algo que PEFT estándar no puede cargar. Por tanto, el adaptador no es directamente consumible con las herramientas habituales de PEFT y requiere el script de plegado del repositorio de la competición para integrar los bancos de expertos en el modelo base.

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales del que no se dispone de ficha detallada en la información proporcionada. El repositorio de adaptadores ocupa 1,9 GB y no registra descargas ni likes en el momento de la consulta. Existen además builds GGUF de 2 bits de ambos modelos y el dataset de entrenamiento publicado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen/Qwen4-35B-A3B); segundo adaptador con adaptadores por experto enrutado |
| Parametros totales | no disponible (el modelo base se denomina 35B-A3B; los adaptadores suman 1,9 GB en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptadores en safetensors; existen builds GGUF de 2 bits de los modelos plegados en blueplus/bro-webarena-qwen4-gguf |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA); GGUF para las builds plegadas |

## Arquitectura y entrenamiento

El artefacto es una cadena de dos adaptadores LoRA que se pliegan secuencialmente sobre Qwen/Qwen4-35B-A3B. El primer adaptador (`sft3/`) corresponde a la ronda 3 de SFT y ataca las proyecciones de atención y de GatedDeltaNet, lo que sugiere que el modelo base incorpora capas de atención lineal de tipo GatedDeltaNet además de atención estándar. El segundo adaptador (`grpo-step20/`) parte del modelo con la ronda 3 ya plegada y se obtiene en el paso 20 de GRPO con autodestilación sobre rollouts fallidos; además de las mismas proyecciones, añade un adaptador por cada experto enrutado (`ep_expert_lora`, r 16).

La innovación técnica relevante es el uso del tipo de adaptador `LORA_WITH_EP_EXPERT_LORA` de Halo, que extiende el ajuste a los bancos de expertos del MoE. PEFT estándar no carga este formato, por lo que la integración exige el script `fold_adapters.py` del repositorio de la competición, que gestiona los bancos de expertos al plegar. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni detalles del proceso de RLHF/DPO más allá de la mención a GRPO y a la autodestilación sobre rollouts fallidos.

## Capacidades

- Planificación de tareas de navegador web: el adaptador está entrenado específicamente como planificador del agente Bro sobre WebArena-Verified.
- Razonamiento multi-paso orientado a agentes: la naturaleza de WebArena implica secuencias de acciones encadenadas sobre entornos web.
- Aprendizaje por refuerzo con GRPO: el segundo adaptador incorpora señal de recompensa sobre rollouts, con autodestilación de los fallidos.
- Ajuste sobre atención y GatedDeltaNet: el SFT modifica proyecciones de atención y de atención lineal, lo que puede afectar a la gestión de contexto largo.
- Adaptadores por experto: el ajuste cubre los expertos enrutados del MoE, no solo las capas densas.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Automatización de tareas web reproducibles: el adaptador actúa como planificador de un agente que ejecuta acciones sobre páginas WebArena-Verified, útil para evaluar agentes de navegador en entornos controlados.
- Investigación en agentes de navegador: sirve como punto de partida para experimentos de planificación multi-paso, ya que el dataset y los adaptadores están publicados.
- Reproducción de resultados de competición: permite replicar la configuración de la pista `ft-hf` de White Circle Halo con el script de plegado y el dataset `blueplus/bro-webarena-tasks`.
- Ajuste fino sobre MoE con adaptadores por experto: el formato `LORA_WITH_EP_EXPERT_LORA` es un ejemplo práctico para estudiar cómo adaptar bancos de expertos enrutados sin reentrenar el modelo completo.
- Despliegue en entornos con recursos limitados: las builds GGUF de 2 bits permiten probar el modelo plegado en hardware más modesto, aunque con pérdida de precisión.
- Base para RLHF/GRPO sobre agentes: el pipeline SFT + GRPO con autodestilación de fallos puede reutilizarse en otras tareas de agente con recompensa verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el repo de adaptadores ocupa 1,9 GB, pero el modelo plegado requiere cargar Qwen4-35B-A3B completo.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (35B totales, MoE), se necesitarán GPUs de centro de datos o configuraciones multi-GPU, pero no hay datos confirmados en la información proporcionada.
- ¿Cabe en GPU de consumo?: no disponible. Las builds GGUF de 2 bits del modelo plegado están publicadas, lo que sugiere que el autor buscó facilitar el despliegue en hardware limitado, pero no se confirman requisitos.
- Opciones de despliegue: PEFT estándar no carga el segundo adaptador; se requiere el script `fold_adapters.py` del repositorio de la competición. Para las builds GGUF, se usarían runners compatibles con GGUF (llama.cpp y similares), sin confirmación explícita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (adaptadores LoRA para agentes de navegador sobre MoE) ni resultados de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El segundo adaptador (`grpo-step20`) no se carga con PEFT estándar: requiere el plegado con el script de la competición que gestiona los bancos de expertos.
- Es un adaptador, no un modelo autónomo: sin el modelo base Qwen/Qwen4-35B-A3B no es funcional.
- Especialización estrecha: está entrenado para WebArena-Verified y el agente Bro; su rendimiento fuera de ese dominio no está documentado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y de acciones erróneas en el navegador: no hay evaluación publicada de tasas de error en producción.
- Sin descargas ni validación comunitaria en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia externa sobre su calidad.
- Las builds GGUF de 2 bits implican pérdida de precisión; no se documenta su impacto en la tarea.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/blueplus/bro-webarena-qwen4-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Builds GGUF: https://huggingface.co/blueplus/bro-webarena-qwen4-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/blueplus/bro-webarena-tasks
- Repositorio del agente Bro: https://github.com/cyan-ding/bro
- Herramienta Halo: https://github.com/whitecircle/halo
