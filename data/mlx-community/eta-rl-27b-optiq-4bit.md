# mlx-community/ETA-RL-27B-OptiQ-4bit

## Resumen

`mlx-community/ETA-RL-27B-OptiQ-4bit` es una cuantización de precisión mixta del modelo `OpenMOSS-Team/ETA-RL-27B`, un fine-tune de Qwen3.8-27B entrenado con aprendizaje por refuerzo para controlar robots mediante llamadas a herramientas (tool calling). La cuantización la publica el colectivo `mlx-community` con el toolkit `mlx-optiq`, orientado a ejecutar LLMs en local sobre Apple Silicon sin PyTorch ni servicios en la nube.

El modelo es multimodal (pipeline `image-text-to-text`): incluye una torre de visión en bf16 dentro de `optiq_vision.safetensors` para aceptar entrada de imagen. La cuantización OptiQ asigna el ancho de bits por capa en lugar de aplicar un 4-bit uniforme: 237 capas a 4 bits y 261 capas a 8 bits, con un total de 20,4 GB en disco. La asignación de bits se reutilizó de `Qwen3.8-27B-OptiQ-4bit` (misma arquitectura y tamaños de capa) y no se volvió a medir sobre este modelo concreto.

Es relevante porque combina tres cosas poco habituales en un mismo artefacto: un modelo de robótica entrenado con RL y tool calling, capacidades de visión, y un formato de cuantización mixta ejecutable en hardware de consumo de Apple. La etiqueta "4bit" nombra la familia de cuantización, no una media de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, tag `qwen3_5`/`qwen3.8`), multimodal con torre de visión |
| Parametros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OptiQ mixed-precision: 237 capas a 4-bit y 261 capas a 8-bit; torre de visión en bf16; KV cache de precisión mixta (`kv_config.json`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con sidecars `optiq_vision.safetensors` y `kv_config.json` |
| Tamano en disco | 20,4 GB |
| Libreria | mlx (requiere `mlx-optiq`) |
| Modelo base | OpenMOSS-Team/ETA-RL-27B (a su vez fine-tune de Qwen/Qwen3.8-27B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con torre de visión, tal como indican los tags `qwen3_5`, `qwen3.8`, `multimodal` y `vision`. Sobre ese modelo base, `OpenMOSS-Team/ETA-RL-27B` aplica un entrenamiento con aprendizaje por refuerzo orientado a control de robots a través de llamadas a herramientas. Los detalles concretos del dataset de entrenamiento, el número de tokens, la composición de los datos y si se emplearon técnicas como RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica destacable de esta ficha concreta es la cuantización OptiQ: en lugar de un 4-bit uniforme, se elige el ancho de bits por capa (237 capas a 4 bits, 261 a 8 bits), preservando en 8 bits las capas más sensibles. La asignación se hereda de `Qwen3.8-27B-OptiQ-4bit`, que comparte arquitectura y tamaños de capa, y no se ha re-medido para este modelo. La torre de visión se mantiene en bf16 para no degradar la entrada de imagen, y se incluye una configuración de KV cache de precisión mixta para el servidor `optiq serve`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Control de robots mediante tool calling / function calling, que es el objetivo principal del fine-tune con RL.
- Capacidades multimodales: entrada de imagen junto con texto (`image-text-to-text`) gracias a la torre de visión en bf16.
- Soporte de agentes y razonamiento multi-paso (implícito en el entrenamiento con RL para tool calling).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.8-27B (los benchmarks de la familia muestran HumanEval 92,1% y GSM8K 96,1%, medidos sobre la cuantización hermana, no sobre este modelo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Control robótico por voz o texto: el modelo traduce instrucciones en lenguaje natural a llamadas a herramientas que accionan actuadores, aprovechando su entrenamiento con RL específico para robótica y su soporte de tool calling.
- Robótica asistida por visión: al aceptar imagen y texto, puede interpretar el estado visual del entorno (por ejemplo, la posición de un objeto) y emitir la llamada de herramienta correspondiente para manipularlo.
- Agentes autónomos multi-paso en local: con tool calling y razonamiento multi-paso, puede orquestar secuencias de acciones en un entorno de escritorio o de laboratorio sin depender de la nube, ejecutándose en un Mac con Apple Silicon.
- Asistente de ingeniería con contexto visual: para depurar pipelines o revisar capturas de pantalla y diagramas, combinando entrada de imagen con generación de código y explicaciones técnicas.
- Prototipado de investigación en RL y robótica: al ser una cuantización de 20,4 GB ejecutable en hardware de consumo, permite iterar sobre políticas de control y evaluar el comportamiento del modelo sin clúster GPU.
- Servicio local compatible con OpenAI y Anthropic: mediante `optiq serve` se expone un endpoint que permite integrar el modelo en aplicaciones existentes que ya hablan esos protocolos, útil para demos privadas con datos sensibles.
- Evaluación de cuantización mixta: como artefacto de referencia para comparar la degradación de un modelo de 27B con OptiQ frente a cuantizaciones uniformes en tareas de tool calling y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de este modelo en la información disponible. La model card incluye una tabla de "family score" medida sobre `Qwen3.8-27B-OptiQ-4bit` (la cuantización hermana de la que se hereda la asignación de bits), no sobre `ETA-RL-27B-OptiQ-4bit`:

| Metrica (Qwen3.8-27B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (5-shot, 1000) | 84,1% |
| GSM8K (3-shot CoT) | 96,1% |
| IFEval (prompt-level, strict) | 77,1% |
| BFCL-V3 simple (AST) | 93,5% |
| HumanEval (pass@1) | 92,1% |
| HashHop (long-context retrieval) | 85,0% |
| Capability Score (media de 6) | 87,98 |

Advertencia de la propia model card: las tasas de éxito del modelo fuente (`OpenMOSS-Team/ETA-RL-27B`) se midieron en precisión completa y no se han comprobado sobre esta cuantización.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 20,4 GB en disco; en Apple Silicon la memoria unificada debe cubrir los pesos (≈20,4 GB) más la KV cache y los buffers de activación, por lo que se recomienda un mínimo de 32 GB de memoria unificada y 48-64 GB para contextos largos o imagen.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA/AMD, ya que usa la librería MLX.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon de 32 GB o más; no aplica a RTX 4090 ni similares por el formato MLX.
- Opciones de despliegue: `mlx-lm` con el paquete `mlx-optiq` (que registra la arquitectura y los sidecars), y `optiq serve` para un endpoint compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/ETA-RL-27B-OptiQ-4bit | 27B (sin verificar) | no disponible | OptiQ mixta 4/8-bit, 20,4 GB | apache-2.0 | Hugging Face (MLX) |
| OpenMOSS-Team/ETA-RL-27B | 27B | no disponible | Precisión completa | apache-2.0 | Hugging Face |
| mlx-community/Qwen3.8-27B-OptiQ-4bit | 27B | no disponible | OptiQ mixta 4/8-bit | apache-2.0 (según modelo base) | Hugging Face (MLX) |
| Qwen/Qwen3.8-27B | 27B | no disponible | Precisión completa | no disponible en la información | Hugging Face |

La diferencia clave frente a Qwen3.8-27B es el fine-tune con RL para robótica y tool calling; frente a la versión de precisión completa de ETA-RL-27B, la ventaja es el tamaño reducido (20,4 GB) ejecutable en Apple Silicon, a costa de una posible degradación no medida.

## Limitaciones y advertencias

- La asignación de bits de OptiQ se heredó de `Qwen3.8-27B-OptiQ-4bit` y no se volvió a medir sobre este modelo; puede no ser óptima para las capas modificadas por el fine-tune con RL.
- No se han publicado benchmarks de esta cuantización concreta; las tasas de éxito del modelo fuente se midieron en precisión completa y no están verificadas aquí.
- La etiqueta "4bit" designa la familia de cuantización, no una media real de bits por peso.
- El modelo está restringido al ecosistema MLX/Apple Silicon; no es directamente ejecutable en GPU NVIDIA con vLLM o llama.cpp.
- Riesgo de alucinación en tool calling: al emitir llamadas a herramientas para robótica, una llamada errónea puede tener consecuencias físicas; se recomienda validación y límites de seguridad en el bucle de control.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del fine-tune original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en producción.
- El recuento de parámetros de 27B proviene del nombre del modelo y no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/ETA-RL-27B-OptiQ-4bit
- Modelo fuente: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización hermana (asignación de bits): https://huggingface.co/mlx-community/Qwen3.8-27B-OptiQ-4bit
- Web del proyecto mlx-optiq: https://mlx-optiq.com
- Catálogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentación: https://mlx-optiq.com/docs/
