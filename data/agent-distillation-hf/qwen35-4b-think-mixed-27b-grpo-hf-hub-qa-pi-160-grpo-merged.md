# agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-grpo-merged

## Resumen

El modelo `qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-grpo-merged` es el resultado de fusionar (merge) un adaptador LoRA entrenado con GRPO sobre un checkpoint intermedio ya sometido a SFT. Lo publica el usuario `agent-distillation-hf`, un perfil orientado a experimentos de destilación de agentes, y se apoya en la familia Qwen 3.5 (tag `qwen3_5`), con un total de 4.539.265.536 parámetros reales según los pesos en safetensors.

El modelo resuelve un problema muy concreto: aplicar un ciclo de refinamiento por refuerzo (GRPO) sobre una tarea de control de calidad de respuestas en el Hugging Face Hub (`hf-hub-qa-mixed`), partiendo de un modelo base de 4B con capacidad de razonamiento en modo thinking. El sufijo `pi-160` sugiere una iteración o versión del pipeline de entrenamiento (pi@1.6.0 según la model card).

Es relevante ahora porque ejemplifica una tendencia creciente: la destilación de comportamiento agéntico desde modelos grandes (el nombre alude a un profesor de 27B) hacia modelos pequeños de 4B, con etapas separadas de SFT y GRPO. No obstante, se trata de un artefacto de investigación con cero descargas y sin documentación de evaluación, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag `qwen3_5`) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen 3.5 con 4,54 B de parámetros, heredado del checkpoint base `qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-sft-merged`. El pipeline de entrenamiento consta de dos fases documentadas en el nombre y la model card: primero un SFT (checkpoint `...-sft-merged`) y después un ajuste con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo crítico que optimiza recompensas relativas dentro de grupos de muestras. El adaptador GRPO (`...-grpo-lora`) se ha fusionado en los pesos del modelo SFT para producir este checkpoint final.

El nombre indica además que el entrenamiento forma parte de un proceso de destilación de agentes (`agent-distill`) con un profesor de 27B y una tarea mixta de QA sobre el Hub (`hf-hub-qa-mixed`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre la recompensa usada en GRPO. El etiquetado `image-text-to-text` sugiere que el modelo base podría tener capacidades multimodales, aunque no hay confirmación en la model card.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`).
- Razonamiento en modo thinking: el nombre incluye `think`, lo que indica que el modelo está entrenado para emitir etiquetas think antes de la respuesta final.
- Posible soporte de entrada imagen-texto según el tag `image-text-to-text`, aunque no confirmado en la model card.
- Capacidad de responder preguntas sobre el ecosistema del Hugging Face Hub, dado el nombre de la tarea (`hf-hub-qa-mixed`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible de forma explícita, aunque el contexto de entrenamiento (`agent-distill`) lo sugiere.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Experimentación en destilación de agentes: sirve como punto de partida para reproducir el pipeline SFT + GRPO sobre tareas de QA técnicas, comparando el efecto del merge del adaptador frente al modelo SFT original.
- Investigación en RLHF/GRPO: útil para estudiar cómo afecta GRPO a un modelo pequeño ya ajustado por SFT en una tarea de dominio concreto, midiendo deriva de comportamiento y estabilidad.
- Evaluación de QA sobre documentación técnica: el modelo se ha entrenado específicamente en preguntas y respuestas del Hub, por lo que puede probarse como asistente para consultas sobre modelos, datasets y espacios.
- Base para fine-tuning posterior: al ser un checkpoint de 4,5 B con licencia no especificada, puede servir como inicialización para tareas de razonamiento corto en entornos con recursos limitados.
- Prototipado de asistentes con modo thinking: permite experimentar con la separación entre razonamiento explícito (etiquetas think) y respuesta final en un modelo que cabe en GPU de consumo.
- Estudio de artefactos de merge: útil para analizar cómo se comportan los pesos fusionados frente al adaptador LoRA original en términos de calidad y estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: en torno a 9 GB solo para pesos, más overhead de activaciones y KV cache; con contexto largo puede superar los 12-14 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5 GB de pesos.
- VRAM estimada en cuantización de 4 bits (GGUF/AWQ/GPTQ): aproximadamente 3 GB de pesos, viable en GPUs de 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas; RTX 4060 Ti 16 GB o RTX 4070 Ti Super 16 GB para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080, 4070 Ti Super y similares con al menos 12-16 GB; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF), SGLang.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 4,5 B, en una RTX 4090 en bf16 se puede esperar un throughput del orden de decenas de tokens por segundo por petición, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-grpo-merged | 4,54 B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint experimental de destilación agéntica |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Alternativa estable y documentada de tamaño similar |
| Qwen2.5-7B-Instruct | 7,62 B | 131.072 tokens | Apache 2.0 | Hugging Face | Mayor capacidad, requiere más VRAM |
| Llama 3.2 3B Instruct | 3,21 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face | Alternativa con licencia restrictiva para >700M usuarios |

La comparación con Qwen 3.5 4B oficial no está disponible porque no se ha confirmado la existencia pública de esa variante en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación sin evaluación publicada: cero descargas, cero likes y sin benchmarks; no debe usarse en producción sin validación propia.
- Licencia no disponible: impide confirmar si el uso comercial está permitido; hay que contactar con el autor o asumir riesgo legal.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto fuera del inglés técnico del Hub.
- Riesgo de alucinación elevado: el entrenamiento se centra en QA sobre el Hub y puede inventar nombres de modelos, datasets o APIs.
- El modo thinking puede generar respuestas más lentas y con más tokens de los necesarios si no se controla la longitud.
- El tag `image-text-to-text` sugiere multimodalidad, pero no está confirmada; no asumir capacidades de visión.
- Al ser un merge de LoRA sobre SFT, puede haber degradación de capacidades generales respecto al modelo base original.
- No hay información sobre sesgos, filtros de seguridad ni datos de alineación.
- El tamaño del repo (9,3 GB) para 4,54 B parámetros sugiere pesos en bf16; verificar antes de desplegar en entornos con VRAM limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-grpo-merged
- Modelo base (SFT merged): https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-sft-merged
- Adaptador LoRA GRPO: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-hf-hub-qa-pi-160-grpo-lora
- Perfil del autor: https://huggingface.co/agent-distillation-hf
