# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot2-paper-urls-v2-opencode-124-grpo-merged

## Resumen

El modelo `qwen35-4b-think-grpo-base-calls-w20-pilot2-paper-urls-v2-opencode-124-grpo-merged` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el colectivo agent-distillation-hf. Se trata de un modelo multimodales de tipo image-text-to-text derivado de la familia Qwen3.5, con 4.539 millones de parámetros totales, diseñado específicamente para tareas de agente y razonamiento multi-paso mediante GRPO (Group Relative Policy Optimization).

El modelo nace de un proceso de destilación de agentes (agent-distill), un pipeline experimental que entrena al modelo para resolver tareas concretas de llamada a herramientas y razonamiento encadenado. El sufijo del identificador indica que se entrenó sobre la tarea `paper-urls-v2` con el entorno `opencode@1.2.4`, usando 124 pasos de GRPO y una ventana de 20 llamadas a herramientas. Es un modelo de nicho, orientado a investigación en agentes y no a uso general en producción.

La relevancia de esta ficha es acotada: se trata de una publicación de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni benchmarks publicados. Aun así, resulta útil como ejemplo de la metodología de destilación de agentes aplicada a un modelo compacto de 4B parámetros, con capacidades multimodales y de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF no publicada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | transformers |
| Tamano del repo | 9.3 GB |
| Tipo de ajuste | LoRA fusionado (merged) sobre el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto (pipeline image-text-to-text). Sobre esta base se aplicó un ajuste LoRA que posteriormente se fusionó en los pesos del modelo, dando lugar a un checkpoint único en safetensors de 9.3 GB.

El entrenamiento se realizó mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que optimiza la política del modelo comparando grupos de respuestas generadas. El identificador indica que el run se denominó `qwen35-4b-think-grpo-base-calls-w20-pilot2-paper-urls-v2-opencode-124`, lo que sugiere un entrenamiento orientado a tareas de agente con llamadas a herramientas (`base-calls`), una ventana de 20 interacciones (`w20`), un piloto (`pilot2`) y 124 pasos de GRPO. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO.

La innovación principal es el uso de destilación de agentes: el modelo aprende a resolver tareas específicas (en este caso, la tarea `paper-urls-v2` dentro del entorno `opencode`) mediante refuerzo sobre trayectorias de agente. No se han publicado detalles técnicos adicionales sobre la arquitectura interna, la atención o posibles mecanismos de decodificación especulativa.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text).
- Razonamiento multi-paso orientado a tareas de agente, con etiquetas think para el modo de razonamiento.
- Llamada a herramientas (tool calling / function calling) entrenada explícitamente mediante el pipeline de destilación de agentes.
- Ejecución de tareas de agente en el entorno `opencode` (versión 1.2.4), con ventanas de hasta 20 llamadas a herramientas.
- Procesamiento de entradas de imagen junto con texto, según la etiqueta image-text-to-text.
- Capacidades multilingües: no disponibles (no especificadas en la información).
- Modo de razonamiento (think): el nombre del modelo incluye `think`, lo que indica soporte de etiquetas think para cadenas de razonamiento.

## Casos de uso

- Investigación en destilación de agentes: el modelo sirve como referencia para estudiar cómo GRPO sobre trayectorias de agente afecta al comportamiento de un modelo de 4B parámetros en tareas de llamada a herramientas.
- Automatización de tareas de extracción de URLs de papers: la tarea `paper-urls-v2` sugiere un uso concreto de extracción y verificación de enlaces en documentos científicos, con el modelo actuando como agente que consulta y valida fuentes.
- Evaluación de entornos de agente: integrable en el entorno `opencode@1.2.4` para reproducir experimentos de razonamiento multi-paso con hasta 20 llamadas a herramientas por episodio.
- Prototipado de asistentes con tool calling: el ajuste específico en llamadas a herramientas permite probar pipelines de function calling en un modelo compacto antes de escalar a modelos mayores.
- Experimentos de razonamiento multimodal: al ser image-text-to-text, puede emplearse para tareas que combinan capturas de pantalla o figuras con instrucciones textuales en entornos de agente.
- Base para nuevos ciclos de GRPO: al estar fusionado y disponible en safetensors, puede servir como punto de partida para nuevos runs de refuerzo sobre tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros en precisión completa (fp16/bf16), se requieren aproximadamente 9 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 12-16 GB de VRAM para inferencia cómoda.
- Cuantización: al no publicarse versiones GGUF ni AWQ/GPTQ, la cuantización requeriría convertir los pesos manualmente; en 4-bit (por ejemplo, bitsandbytes) el modelo podría ocupar unos 2.5-3 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o GPUs de 16 GB para cuantización 8-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en fp16; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-4b-think-grpo-...-merged (este) | 4.539 M | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | ~3B | 32K (típico en la familia) | Apache 2.0 (familia Qwen2.5) | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | ~3B | 128K | Llama 3.2 Community License | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de 3-4B para agentes) es limitada porque no se han publicado benchmarks de este checkpoint. Frente al Qwen3.5-4B base, la diferencia principal es el ajuste GRPO para tool calling y razonamiento de agente, no una mejora general de capacidades.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- No se ha publicado model card detallada, licencia ni idiomas soportados; el uso comercial queda en incertidumbre hasta confirmar la licencia del modelo base Qwen3.5-4B.
- Riesgo de alucinación elevado en tareas de extracción de URLs y verificación de fuentes, especialmente fuera del dominio de entrenamiento (`paper-urls-v2`).
- El ajuste está especializado en un entorno concreto (`opencode@1.2.4`) y una ventana de 20 llamadas; su comportamiento fuera de ese régimen no está caracterizado.
- No se dispone de versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional.
- Sesgos conocidos: no documentados; al heredar del modelo base, puede arrastrar sesgos de Qwen3.5-4B no evaluados en este checkpoint.
- El identificador incluye `pilot2`, lo que sugiere un experimento piloto y no un modelo final estabilizado.

## Enlaces

- Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot2-paper-urls-v2-opencode-124-grpo-merged
- LoRA de origen: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot2-paper-urls-v2-opencode-124-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
