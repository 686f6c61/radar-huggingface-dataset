# liana313/tokengate-niah-qwen3.5-2b

## Resumen

TokenGate NIAH es un adaptador específico publicado por el usuario liana313 sobre el modelo base Qwen/Qwen3.5-2B. No es un modelo completo, sino un par de artefactos (una puerta de poda de tokens en la KV-cache y un adaptador LoRA) entrenados conjuntamente para la tarea needle-in-a-haystack (NIAH), con el objetivo de reducir el coste de inferencia en contextos largos sin perder precisión en la recuperación de información.

La puerta se sitúa en la capa 3, la primera capa de atención completa del modelo híbrido Qwen3.5-2B, y según la model card generaliza a los niveles de prueba de 32k, 64k y 128k tokens. El checkpoint corresponde al paso 1800 de un recetario iso convergido, seleccionado por los benchmarks del paper asociado (arXiv:2610.26754) como el de mayor precisión en el conjunto de prueba de contexto completo.

Su relevancia radica en que aborda uno de los cuellos de botella principales de la inferencia con contexto largo: el crecimiento lineal del coste de la KV-cache. Al aprender qué tokens pueden podarse dinámicamente, permite mantener el rendimiento en tareas de recuperación de aguja en pajar mientras se reduce el consumo de memoria y cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + puerta de poda de KV-cache sobre Qwen/Qwen3.5-2B (modelo híbrido de atención) |
| Parametros totales | No disponible (el repo pesa 0,2 GB; el modelo base Qwen3.5-2B tiene ~2B parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128k tokens según los niveles de prueba reportados (32k/64k/128k) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): `gate_step1800.pt` + `lora_step1800.pt` |

## Arquitectura y entrenamiento

El artefacto combina dos componentes entrenados de forma conjunta: una puerta de poda de tokens en la KV-cache ubicada en la capa 3 (primera capa de atención completa del modelo híbrido Qwen3.5-2B) y un adaptador LoRA con rango 16 y alpha 32 aplicado a las proyecciones q/v de las capas de atención completa. La puerta decide qué tokens de la KV-cache pueden descartarse dinámicamente durante la inferencia, y el LoRA acompaña el ajuste para que el modelo mantenga su capacidad de recuperación tras la poda.

El entrenamiento se realizó sobre la tarea Kamradt needle-in-a-haystack, con un recetario iso convergido hasta el paso 1800. Según la model card, el checkpoint fue seleccionado por los benchmarks del paper por ser el de mayor precisión en el conjunto de prueba de contexto completo entre los pasos guardados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto sobre el modelo base Qwen3.5-2B.
- Recuperación de información en contextos largos (needle-in-a-haystack) con poda dinámica de la KV-cache.
- Generalización a niveles de contexto de 32k, 64k y 128k tokens según los benchmarks del paper.
- Integración con la librería TokenGate mediante `load_model`.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada (dependen del modelo base, no descritas aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Recuperación de información en documentos extensos: el modelo puede localizar un dato concreto dentro de contextos de hasta 128k tokens manteniendo la precisión del NIAH mientras la puerta poda tokens irrelevantes de la KV-cache, reduciendo memoria y latencia.
- Inferencia con contexto largo en hardware limitado: al podar dinámicamente la KV-cache, permite servir ventanas de 32k-128k en GPUs con menos VRAM que las necesarias para el modelo base sin poda.
- Evaluación de técnicas de poda de KV-cache: sirve como referencia reproducible (con SFT baseline emparejado) para comparar métodos de token pruning en modelos híbridos.
- Investigación en eficiencia de inferencia: el par gate+LoRA permite estudiar el compromiso entre tasa de poda y precisión de recuperación en tareas controladas.
- Integración en pipelines de RAG con documentos muy largos: al reducir el coste de la KV-cache, hacer viable el procesamiento de múltiples fragmentos extensos en una sola pasada.
- Base para fine-tuning posterior: el adaptador LoRA y la puerta pueden servir de punto de partida para ajustar el modelo a dominios específicos con contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona que el checkpoint fue seleccionado por los benchmarks del paper (arXiv:2610.26754) por su precisión en el conjunto de prueba de contexto completo, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K ni resultados NIAH por nivel).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo del adaptador pesa 0,2 GB, pero el modelo base Qwen3.5-2B (~2B parámetros) requiere adicionalmente su propia VRAM (orientativamente 4-6 GB en fp16, menos con cuantización, aunque esta cifra no está confirmada en la información proporcionada).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base (~2B), pero no confirmado en la información disponible.
- Opciones de despliegue: la model card indica carga mediante la librería TokenGate (`from tokengate import load_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenGate NIAH Qwen3.5-2B | Adaptador + puerta sobre ~2B | Hasta 128k (prueba) | Poda de KV-cache + LoRA | Apache 2.0 | Hugging Face (0 descargas) |
| TokenGate SFT baseline Qwen3.5-2B | Adaptador sobre ~2B | No disponible | SFT sin puerta | No disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Modelo híbrido de atención | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar Qwen/Qwen3.5-2B y la librería TokenGate para funcionar.
- Entrenado específicamente en la tarea needle-in-a-haystack; su comportamiento fuera de ese dominio no está documentado.
- No se han publicado métricas de benchmarks en la información disponible, por lo que no se puede verificar el rendimiento real frente al baseline SFT.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del modelo base y no está caracterizado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Los archivos deben emparejarse por nombre (`gate_step1800.pt` + `lora_step1800.pt`); un emparejamiento incorrecto puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liana313/tokengate-niah-qwen3.5-2b
- Paper: https://arxiv.org/abs/2610.26754
- Baseline SFT: https://huggingface.co/liana313/tokengate-sftbase-niah-qwen3.5-2b
- Repositorio TokenGate: https://github.com/token-gate-llms/TokenGate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
