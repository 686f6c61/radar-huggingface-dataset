# munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume

## Resumen

Este repositorio no contiene un modelo listo para inferencia, sino un paquete de reanudación de un entrenamiento de refuerzo (GRPO) sobre el modelo base `unsloth/gpt-oss-20b-BF16`. Lo publica el usuario `munichlogiclab` con el objetivo de poder continuar la ejecución `minecraft-train-run-002426` desde el paso de optimizador 15 de un total de 300 planificados. Incluye el adaptador LoRA sin fusionar, el estado del optimizador, el estado del planificador de learning rate, el estado del generador de números aleatorios y los rollouts pendientes de entrenar.

El modelo subyacente es gpt-oss-20b, un transformer de tipo Mixture-of-Experts desarrollado por OpenAI y distribuido en abierto, con 20 mil millones de parámetros totales y aproximadamente 3,6 mil millones activos por token. Sobre él se aplica un adaptador LoRA de rango 64 y alpha 128 que cubre las proyecciones de atención y las proyecciones de los expertos del bloque MoE, además de los embeddings de tokens y la cabeza de lenguaje. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) en entornos de Minecraft, con 64 entornos paralelos y 24 episodios por paso.

La relevancia de este artefacto es doble: por un lado, documenta una receta concreta de RL sobre un MoE abierto con hardware asequible (2x H200 en Modal); por otro, expone una limitación práctica del ecosistema PEFT, ya que el adaptador incluye deltas sobre los expertos que la librería estándar no sabe reconstruir, obligando a usar el entrenador propietario del autor (Halo). No es un modelo de chat ni debe cargarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base gpt-oss-20b) con adaptador LoRA |
| Parametros totales | 20 mil millones (modelo base); el adaptador LoRA es de rango 64 |
| Parametros activos | Aproximadamente 3,6 mil millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos BF16 del adaptador y estado del optimizador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador), PyTorch (optimizer.pt, scheduler.pt, rng_state.pth, prefetch_pending) |
| Tipo de adaptador | LORA_WITH_EXPERT_LORA (atención r=64, alpha=128; expertos en proyecciones MoE; embed_tokens y lm_head) |
| Modelo base | unsloth/gpt-oss-20b-BF16 |
| Paso de checkpoint | 15 de 300 planificados |
| Tamaño del repositorio | 12,2 GB |
| Hardware de entrenamiento | 2x NVIDIA H200 en Modal (un rank de entrenamiento y un servidor vLLM) |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer con capas de mezcla de expertos dispersa. El adaptador LoRA se aplica sobre las proyecciones q, k, v, o, gate_up y down, e incorpora además deltas sobre `embed_tokens` y `lm_head`. La particularidad técnica es que el adaptador incluye LoRA sobre las proyecciones de los expertos del bloque MoE, algo que PEFT estándar no puede reensamblar: `PeftModel.from_pretrained` carga la atención y los módulos guardados, pero no los deltas de los expertos. Por eso el autor exige restaurar el adaptador mediante su entrenador Halo.

El entrenamiento usa GRPO con 64 entornos de Minecraft en paralelo, 24 episodios por paso y 696 episodios acumulados en 29 pasos. El optimizador es coseno con learning rate 3e-6, 10 pasos de warmup y 300 pasos planificados. El checkpoint 15 guarda el estado del optimizador (8,2 GB), la posición del planificador, el estado RNG, los rollouts pendientes con sus contadores de halting y un marcador (`resume_adapter.json`) que indica que los pesos de ese paso ya fueron fusionados y que el adaptador debe restaurarse. El guardado del paso 15 tardó 787 segundos, y la ventana de 9 horas agotó la primera ejecución en el paso 30.

## Capacidades

- No es un modelo de chat ni de inferencia directa: es un artefacto de reanudación de entrenamiento.
- El modelo base subyacente (gpt-oss-20b) soporta generación de texto, razonamiento y código, pero este repositorio no documenta capacidades propias.
- Entrenamiento de RL con GRPO sobre entornos de Minecraft (64 entornos paralelos, 24 episodios por paso).
- Adaptador con deltas en atención, expertos MoE, embeddings y cabeza de lenguaje.
- Restauración de estado completo de entrenamiento: optimizador, planificador, RNG y rollouts pendientes.
- Soporte de reanudación desde checkpoint con marcador de fusión (`resume_adapter.json`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en este repositorio.

## Casos de uso

- Reanudar un entrenamiento GRPO interrumpido: cargar `optimizer.pt`, `scheduler.pt`, `rng_state.pth` y `prefetch_pending` en el directorio de checkpoint correspondiente y relanzar el entrenador Halo con `RESUME_FROM=002426` para continuar desde el paso 15 sin perder el estado del optimizador.
- Reproducir la receta de RL sobre un MoE abierto: el paquete documenta hiperparámetros (r=64, alpha=128, lr 3e-6, 300 pasos) y configuración de hardware (2x H200), útil como referencia para experimentos similares.
- Auditar un entrenamiento de RL: el `trainer_state.json` y el historial de pérdida permiten inspeccionar la evolución del entrenamiento y detectar divergencias antes de reanudar.
- Investigar LoRA sobre expertos MoE: el adaptador `LORA_WITH_EXPERT_LORA` es un caso concreto de adaptación que va más allá de lo que PEFT estándar soporta, útil para estudiar limitaciones de la librería.
- Replicar el pipeline de entrenamiento en Modal: el repositorio incluye comandos de despliegue (`modal volume put`, `modal run --detach`) que sirven de plantilla para pipelines de RL en infraestructura cloud.
- Depurar la restauración de estado RNG y rollouts pendientes: los ficheros `rng_state.pth` y `prefetch_pending` permiten verificar que la reanudación es determinista y que los episodios en curso se completan correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio (es un artefacto de entrenamiento, no de inferencia).
- El modelo base gpt-oss-20b en BF16 requiere aproximadamente 40 GB de VRAM solo para pesos; con cuantización de 4 bits bajaría a unos 12-14 GB, aunque estos datos no están documentados en el repositorio.
- GPU de entrenamiento documentadas: 2x NVIDIA H200 en Modal (un rank de entrenamiento y un servidor vLLM).
- El estado del optimizador ocupa 8,2 GB; el repositorio completo pesa 12,2 GB.
- Opciones de despliegue: el autor indica que se use el entrenador Halo; PEFT estándar no puede reensamblar los deltas de los expertos.
- Latencia y throughput: no disponibles. El guardado del paso 15 tardó 787 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-minecraft-gpt-oss-20b-lora-resume | 20B (base) + LoRA r=64 | no disponible | Adaptador de entrenamiento GRPO | Apache 2.0 | Hugging Face (0 descargas) |
| gpt-oss-20b (base) | 20B totales, ~3,6B activos | no disponible | MoE para inferencia | Apache 2.0 | Hugging Face |
| halo-minecraft-gpt-oss-20b-lora | 20B (base) + LoRA fusionado | no disponible | Pesos fusionados del paso 15 | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: cargarlo con `PeftModel.from_pretrained` no restaura los deltas de los expertos, por lo que la inferencia sería incorrecta.
- Requiere el entrenador Halo para restaurar el adaptador completo; no es portable a vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- El checkpoint está en el paso 15 de 300; el entrenamiento está incompleto y los pesos no representan un modelo final.
- El adaptador está especializado en entornos de Minecraft y no se documentan capacidades generales.
- El estado del optimizador (8,2 GB) y los rollouts pendientes deben colocarse en la ruta exacta esperada por el entrenador; un error de ruta impide la reanudación.
- El autor advierte de que hay que ampliar el timeout del runner antes de relanzar: el guardado del paso 15 tardó 787 segundos y la ventana de 9 horas agotó la primera ejecución en el paso 30.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador no están validados para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume
- Pesos fusionados del mismo paso: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo gpt-oss-20b original: https://huggingface.co/openai/gpt-oss-20b
