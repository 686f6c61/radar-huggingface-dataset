# bmswheart/SleepyInkling-Qwen3-4B-adapter

## Resumen

SleepyInkling-Qwen3-4B-adapter es un adaptador de tipo "Sleep" que se aplica sobre el modelo base Qwen/Qwen3-4B de Alibaba Cloud para mejorar la adaptación en contexto sin modificar los pesos originales. Lo desarrollan Brian Wasielewski y Jeff Bander (MD) como release personal, y se publica bajo licencia Apache-2.0. El adaptador implementa el método Wake–Sleep KV Refinement descrito en el paper "Sample-Efficient In-Context Adaptation via Sleep" (arXiv:2611.32802) y añade un mecanismo de recurrencia acotada inspirado en Inkling-2-Mini de Thinking Machines Lab.

El adaptador no es un modelo completo: son 651 tensores FP16 (85,66 M de parámetros, el 2,13% de Qwen3-4B) que se fusionan sobre el checkpoint base de 4,02 B de parámetros. La innovación principal es el modo "Value-Only Sleep" activado por defecto, que consolida los Values (V) de la atención en el lugar mientras mantiene las Keys (K) bit-exactas al modelo base. Según el autor, esto mejora el rendimiento de Qwen3-4B en tareas de contexto largo y razonamiento sin reentrenar los pesos originales.

Es relevante porque propone una vía de adaptación en contexto de bajo coste (163,46 MiB de adaptador) que no requiere reentrenar el modelo base y ofrece compatibilidad con múltiples runtimes: PyTorch, Apple Silicon MLX, vLLM mediante plugin out-of-tree y servidor compatible con OpenAI. El contexto nativo de Qwen3-4B es de 32.768 tokens, ampliable a 131.072 con YaRN según la documentación del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador Sleep KV refinement y MessageGate recurrente |
| Parametros totales | 4,02 B (base Qwen3-4B) + 85,66 M del adaptador (2,13%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativo (Qwen3-4B); verificado hasta ~21K en RULER con N=2 |
| Tipos de cuantizacion | FP16 (adaptador); el modelo fusionado admite las cuantizaciones estándar de Qwen3-4B (no detalladas) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados de Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sleep_adapter.safetensors, 651 tensores FP16) |

## Arquitectura y entrenamiento

El adaptador se compone de tres bloques sobre el transformer decoder-only de Qwen3-4B: 144 puertas de escritura por cabeza KV (sleep_gate_v activas por defecto, sleep_gate_k incluidas para compatibilidad con v_only=False), 504 tensores de LoRA exclusivos de Sleep (rango 32, alpha 64) y 3 tensores del MessageGateSleepBridge en la capa 0 (down, forget, gain). El modo por defecto es sleep_v_only: true con num_loops = 2 y window_size = 256, lo que consolida los Values de atención durante el "sueño" manteniendo las Keys bit-exactas respecto al modelo base.

El método subyacente es Wake–Sleep KV Refinement (Lee et al., arXiv:2611.32802), que refina las representaciones KV mediante pasadas de "sueño" para mejorar la adaptación en contexto. El MessageGate recurrente se inspira en el rank-64 tanh forget/gain de Inkling-2-Mini (Thinking Machines Lab, Apache-2.0), adaptado aquí como MessageGateSleepBridge en la capa 0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los pesos base de Qwen3-4B permanecen sin modificar (Frozen-Wake, N=1), lo que permite paridad exacta con el modelo original cuando se desactiva el sueño.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-4B, con mejora reportada en tareas de contexto largo mediante el modo Sleep.
- Razonamiento multi-paso y respuesta a preguntas sobre documentos largos (Multi-Window Cross-Doc QA).
- Capacidad matemática: 83,3% (100/120) en GSM8K 8-Shot con N=2 en CUDA según el autor.
- Manejo de contextos largos: 100% (24/24) en RULER hasta ~21K tokens con N=2.
- Soporte de tool calling y function calling heredado de Qwen3-4B (no verificado específicamente con el adaptador).
- Capacidades multilingües heredadas de Qwen3-4B (no detalladas en la información disponible).
- Modo "Sleep" activable con num_loops y window_size configurables; modo Frozen-Wake (N=1) para paridad exacta con el modelo base.
- Compatibilidad con múltiples runtimes: PyTorch (forward_sleep/generate_sleep), MLX en Apple Silicon, vLLM como plugin out-of-tree y servidor compatible con OpenAI.

## Casos de uso

- Procesamiento de documentos largos: el adaptador mejora la consolidación de información en contextos de hasta ~21K tokens verificados, útil para resumir o responder preguntas sobre contratos, informes o expedientes extensos sin reentrenar el modelo base.
- Atención al cliente con historial extenso: la ventana de contexto de 32.768 tokens de Qwen3-4B permite conversaciones multi-turno largas, y el modo Sleep puede mejorar la coherencia sobre el historial previo.
- Razonamiento matemático en producción: con 83,3% en GSM8K 8-Shot, es adecuado para asistentes de resolución de problemas aritméticos y verificación de cálculos en pipelines automatizados.
- Despliegue en Apple Silicon: el adaptador incluye mlx_sleep_runner.py y compatibilidad con ASOR para conversión nativa a Metal, lo que permite ejecutarlo en portátiles Mac sin GPU dedicada.
- Servicio compatible con OpenAI: openai_sleep_server.py permite exponer el modelo fusionado como endpoint compatible con la API de OpenAI para integrarlo en aplicaciones existentes.
- Inferencia de alto rendimiento con vLLM: el plugin out-of-tree permite servir Qwen3-4B con el adaptador aplicado en producción usando bfloat16 y el stack estándar de vLLM.
- Investigación en adaptación en contexto: sirve como implementación de referencia del método Wake–Sleep KV Refinement para experimentar con num_loops, window_size y modos v_only.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Modelo | Resultado | Comparativa |
|---|---|---|---|
| Greedy items (n=344, CUDA GB10) | SleepyInkling N=2 | 261/344 (75,9%) | Base Qwen3-4B: 70,1% (+5,81 pp, p=0,0045) |
| RULER ~21K | SleepyInkling N=2 | 24/24 (100,0%) | No disponible para base |
| GSM8K 8-Shot | SleepyInkling N=2 | 100/120 (83,3%) | No disponible para base |
| Multi-Window Cross-Doc QA | SleepyInkling N=2 | 56/72 (77,8%) | Base: +19,44 pp (p=0,0066) |
| Greedy items (n=136, MLX Apple Silicon) | SleepyInkling N=2 | 101/136 (74,3%) | Base: +8,09 pp (p=0,0266) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 163,46 MiB en FP16; el modelo fusionado requiere el espacio de Qwen3-4B (aproximadamente 8,22 GB en FP16 según el autor, o ~2,5-3 GB en cuantización de 4 bits).
- GPU recomendadas: el autor reporta pruebas en CUDA GB10 (NVIDIA GB10 Grace Blackwell). Para el modelo base de 4 B, una RTX 4090 (24 GB) o A100/H100 son suficientes en FP16; una RTX 3060 de 12 GB puede alojarlo en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, Qwen3-4B en FP16 ocupa ~8,2 GB, por lo que cabe en GPUs con 12 GB o más; en cuantización de 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: PyTorch (forward_sleep/generate_sleep), Apple Silicon MLX (mlx_sleep_runner.py), vLLM con plugin out-of-tree (vllm_plugin/), servidor compatible con OpenAI (openai_sleep_server.py) y conversión nativa a Metal vía ASOR (--precision native).
- Latencia y throughput: no disponibles en la información proporcionada. El modo Sleep con N=2 implica dos pasadas de refinamiento, por lo que la latencia será superior a la de una inferencia estándar de Qwen3-4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SleepyInkling-Qwen3-4B (adaptador) | 4,02 B + 85,66 M | 32.768 tokens (verificado ~21K) | Apache-2.0 | Hugging Face (adaptador y modelo fusionado) | Mejora reportada de +5,81 pp en greedy items frente a base |
| Qwen/Qwen3-4B | 4,02 B | 32.768 tokens (131.072 con YaRN) | Apache-2.0 | Hugging Face, vLLM, Ollama, etc. | Modelo base sin adaptación Sleep |
| Thinking Machines Inkling-2-Mini | No disponible | No disponible | Apache-2.0 | Hugging Face | Inspiración del MessageGate; no es un modelo comparable en tamaño |
| Qwen3-8B | 8,2 B | 32.768 tokens (131.072 con YaRN) | Apache-2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia |

No se dispone de comparativas con otros adaptadores Sleep publicados en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no debe cargarse directamente con AutoModelForCausalLM.from_pretrained: requiere aplicar apply_sleep_adapter.py sobre Qwen/Qwen3-4B antes de usarlo.
- Los resultados de benchmarks son reportados por el autor y no se han verificado de forma independiente; las mejoras son modestas (+5,81 pp en el conjunto principal) y podrían no generalizar a otros dominios.
- El modo Sleep con N=2 añade latencia por las dos pasadas de refinamiento; para paridad exacta con el modelo base debe usarse N=1 (Frozen-Wake).
- Longitudes superiores a ~21K tokens no han sido probadas según el autor; el comportamiento más allá de ese umbral es desconocido.
- Riesgo de alucinación heredado de Qwen3-4B, no mitigado específicamente por el adaptador.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen3-4B.
- Idiomas soportados: no detallados en la información disponible; dependen de Qwen3-4B.
- Licencia Apache-2.0 permite uso comercial, pero la sección 4(b) exige mantener los avisos de atribución sobre las modificaciones (Sleep KV write gates, LoRA, MessageGateSleepBridge y wrappers).
- El adaptador incluye sleep_gate_k para compatibilidad con v_only=False, pero el modo por defecto es v_only=True; el modo alternativo no está verificado en los benchmarks reportados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación de la comunidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B-adapter
- Modelo fusionado: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper Wake–Sleep KV Refinement: https://arxiv.org/abs/2611.32802
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Inkling-2-Mini (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio ASOR: https://github.com/MSWlabAI/asor
- Perfil de Brian Wasielewski: https://github.com/brianmswheart
- Perfil de Jeff Bander: https://github.com/jeffbander
