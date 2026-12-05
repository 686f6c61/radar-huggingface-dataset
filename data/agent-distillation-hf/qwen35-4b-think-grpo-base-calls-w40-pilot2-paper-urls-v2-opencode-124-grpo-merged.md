# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w40-pilot2-paper-urls-v2-opencode-124-grpo-merged

## Resumen

Este modelo es un fine-tuning por destilación de agentes sobre Qwen/Qwen3.5-4B, publicado por el colectivo agent-distillation-hf. Se trata de un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) que posteriormente se ha fusionado (merged) con los pesos del modelo base, dando como resultado un checkpoint completo de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) en formato safetensors. El nombre del repositorio codifica la configuración del experimento: tarea `paper-urls-v2`, entorno `opencode@1.2.4`, ventana de trabajo `w40`, piloto `pilot2` y 124 pasos de GRPO.

El modelo está orientado a tareas de agente: según la nomenclatura, se ha entrenado para resolver flujos multi-paso en un entorno de ejecución de código (opencode) con llamadas a herramientas, partiendo del Qwen3.5-4B en su variante con modo de razonamiento (think). El tag `image-text-to-text` heredado del modelo base indica que la familia Qwen3.5-4B es multimodal de entrada (imagen y texto), aunque la model card no documenta explícitamente el uso de visión tras el fine-tuning.

Es relevante como ejemplo de pipeline de destilación de agentes sobre un modelo pequeño (4B) con RL, un patrón cada vez más habitual para producir modelos especializados en uso de herramientas y razonamiento multi-paso desplegables en hardware modesto. No obstante, se trata de un artefacto de investigación con escasa documentación: cero descargas, cero likes, licencia no especificada y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pesos fusionados a partir de un adaptador LoRA sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B; no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modalidad | text-generation; tag image-text-to-text heredado del base |
| Tamano del repo | 9,3 GB |
| Libreria | transformers |
| Metodo de entrenamiento | GRPO sobre LoRA, posteriormente fusionado (merged) |

## Arquitectura y entrenamiento

El checkpoint es el resultado de fusionar un adaptador LoRA (PEFT) en el modelo base Qwen/Qwen3.5-4B. El adaptador se entrenó con GRPO, un algoritmo de optimización por política con refuerzo que agrupa muestras y estima ventajas relativas dentro del grupo, típicamente usado para mejorar razonamiento y uso de herramientas sin necesidad de un modelo de recompensa separado. El nombre del run indica 124 pasos de GRPO, una tarea denominada `paper-urls-v2` y un entorno de agente `opencode@1.2.4`, lo que sugiere entrenamiento sobre trayectorias de agente con llamadas a herramientas en un entorno de ejecución de código.

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de aproximadamente 4,5 mil millones de parámetros con capacidad multimodal de entrada (imagen-texto a texto) y un modo de razonamiento (think) que el nombre del modelo refleja. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni innovaciones técnicas específicas introducidas por este fine-tuning. La fusión LoRA implica que los pesos finales son un checkpoint completo, no un adaptador, lo que simplifica el despliegue pero elimina la posibilidad de separar el efecto del fine-tuning del modelo base.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Razonamiento multi-paso: el run parte de la variante con modo think de Qwen3.5-4B y se entrena con GRPO, orientado a mejorar cadenas de razonamiento.
- Uso de herramientas y agentes: el nombre del run (`base-calls`, `opencode`) indica entrenamiento sobre llamadas a herramientas en un entorno de agente.
- Ejecución de tareas de código en un entorno tipo opencode (interpretación de instrucciones y llamadas a funciones).
- Capacidad multimodal de entrada heredada del base (tag `image-text-to-text`), no verificada tras el fine-tuning.
- Capacidades multilingües: no documentadas.
- Soporte de function calling: presumible por el diseño del entrenamiento, no documentado formalmente en la model card.

## Casos de uso

- Agentes de resolución de tareas con herramientas: el modelo puede encadenar llamadas a funciones en un entorno de ejecución (opencode) para completar tareas multi-paso, aprovechando el entrenamiento GRPO sobre trayectorias de agente.
- Extracción y procesamiento de URLs de papers: la tarea `paper-urls-v2` sugiere uso en pipelines que localizan, validan y procesan enlaces de artículos científicos a partir de texto o imágenes.
- Automatización de flujos de investigación: integración en asistentes que navegan documentación, extraen referencias y devuelven resultados estructurados.
- Prototipado de agentes de código en local: con ~4,5 B de parámetros cabe en GPUs de consumo, lo que permite experimentar con agentes de código sin infraestructura dedicada.
- Evaluación de pipelines de destilación de agentes: útil como referencia para comparar técnicas de GRPO y fusión LoRA en modelos pequeños.
- Asistente conversacional con razonamiento: para tareas que requieren explicitar pasos intermedios antes de responder, gracias al modo think heredado.
- Base para fine-tuning posterior: al ser un checkpoint completo fusionado, puede servir como punto de partida para nuevos adaptadores en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- Cuantización a 8 bits: ~5 GB de pesos; a 4 bits: ~2,5-3 GB, con pérdida de calidad no evaluada.
- GPU recomendadas: A100/H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 8 bits o 4 bits, y en GPUs de 16 GB o más en FP16.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI (si la arquitectura Qwen3.5 está soportada por la versión correspondiente), llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles; dependen del hardware y de la implementación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Qwen3.5-4B + GRPO merged) | ~4,54 B | no disponible | no disponible | Fine-tuning de agente con GRPO; sin benchmarks |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | según el modelo base de Qwen | Modelo generalista multimodal; referencia directa del fine-tuning |
| Alternativas de ~4 B para agentes | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Documentación mínima: la model card no especifica licencia, idiomas, contexto ni datos de entrenamiento; no es apta para producción sin evaluación previa.
- Licencia no disponible: no se puede confirmar el uso comercial; además, los términos del modelo base Qwen3.5-4B condicionan la redistribución.
- Riesgo de sobreajuste al entorno de entrenamiento: el run está ligado a la tarea `paper-urls-v2` y al entorno `opencode@1.2.4`, por lo que su rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinación: inherente a modelos de 4 B y agravado por el entrenamiento con RL sobre tareas específicas; no hay evaluaciones publicadas.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de destilación.
- Contexto e idiomas: no verificados; el modo think puede aumentar la longitud de las respuestas y el consumo de tokens.
- Artefacto de investigación: cero descargas y cero likes en el momento de la consulta, sin señales de validación por la comunidad.
- Repo de 9,3 GB: el checkpoint fusionado duplica el almacenamiento frente al adaptador LoRA original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w40-pilot2-paper-urls-v2-opencode-124-grpo-merged
- Adaptador LoRA de origen: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w40-pilot2-paper-urls-v2-opencode-124-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
