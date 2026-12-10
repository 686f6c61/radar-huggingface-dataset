# Manhphat0708/vlm-2026-finetuned

## Resumen

Manhphat0708/vlm-2026-finetuned es un adaptador LoRA publicado en Hugging Face por el usuario Manhphat0708, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit. Se trata, por tanto, de un ajuste fino de un modelo vision-language de 2.000 millones de parámetros de la familia Qwen2-VL, distribuido en formato de pesos PEFT (safetensors) y no como un modelo completo.

El modelo hereda la arquitectura transformer decoder-only con proyección visual de Qwen2-VL-2B-Instruct, un VLM de Alibaba que combina un codificador de visión con un LM de 2B parámetros y una ventana de contexto nativa de 32.768 tokens. El adaptador se entrenó con las librerías Unsloth y TRL, lo que sugiere un flujo de trabajo de bajo coste computacional orientado a tareas específicas no documentadas en la model card.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la model card es la plantilla por defecto de Hugging Face sin rellenar, no se declaran datos de entrenamiento, licencia, idiomas ni resultados de evaluación, y el repositorio no registra descargas ni interacciones. Es un artefacto de investigación temprana, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con encoder visual (Qwen2-VL-2B-Instruct); adaptador LoRA sobre el modelo base |
| Parametros totales | 2B en el modelo base (aproximado, segun Qwen2-VL-2B); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2-VL-2B-Instruct (no confirmado para el adaptador) |
| Tipos de cuantizacion | El modelo base referenciado esta en bnb-4bit; el adaptador se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base en bnb-4bit |
| Tamano del repo | 0,2 GB |
| Libreria | PEFT 0.21.2 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-2B-Instruct, un modelo vision-language que empareja un transformer visual (ViT con conexión dinámica de resolución, capaz de procesar imágenes de distinta resolución) con un LM decoder-only de 2B parámetros. El modelo base soporta entrada de imagen y vídeo además de texto, y emplea atención con RoPE multimodal (M-RoPE) para codificar posiciones espaciales y temporales. El adaptador LoRA congela los pesos del modelo base y entrena matrices de bajo rango en las capas lineales, lo que reduce drásticamente el coste de ajuste.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, la presencia de RLHF/DPO ni los hiperparámetros concretos (rango LoRA, alpha, learning rate, épocas). La model card indica únicamente `sft`, `lora`, `trl` y `unsloth` como metodología, y la versión de PEFT 0.21.2 como framework. No hay evidencia de innovaciones técnicas propias más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, heredadas del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de imágenes y vídeo como entrada multimodal (capacidad del modelo base, no verificada tras el fine-tuning).
- Razonamiento visual y respuesta a preguntas sobre imágenes (VQA), sujeto a la calidad del adaptador.
- Capacidades multilingües del modelo base (Qwen2-VL soporta inglés y chino principalmente, con cobertura parcial de otros idiomas); no confirmadas para el adaptador.
- Soporte de tool calling y function calling del modelo base, no verificado tras el ajuste.
- No se documentan capacidades de agente, modo thinking, audio ni otras funciones especiales en la información disponible.

## Casos de uso

- Prototipado de asistentes visuales especializados: el adaptador puede emplearse para experimentar con respuestas a preguntas sobre imágenes en un dominio concreto, aprovechando el bajo coste de un modelo de 2B parámetros.
- Investigación académica sobre fine-tuning multimodal: sirve como ejemplo reproducible de un pipeline Unsloth + TRL + PEFT sobre Qwen2-VL-2B, útil para estudiar el efecto del SFT en tareas visuales.
- Clasificación y descripción de imágenes en entornos con recursos limitados: al partir de un modelo de 2B parámetros cuantizado a 4 bits, puede desplegarse en GPUs de consumo para tareas de etiquetado o captioning.
- Extracción de información de documentos escaneados: el modelo base maneja imágenes de alta resolución, y el adaptador podría ajustarse para formularios o facturas, aunque requiere validación previa.
- Generación de descripciones accesibles: uso como base para herramientas de descripción automática de imágenes en aplicaciones de accesibilidad, con revisión humana.
- Experimentación con agentes multimodales ligeros: combinado con un orquestador externo, puede integrarse en flujos de razonamiento multi-paso sobre capturas de pantalla o imágenes, siempre con validación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con el adaptador LoRA y overhead de activaciones, se estiman 4-6 GB para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para contextos largos; A100 o H100 para despliegue concurrente.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM usando cuantización 4 bits del modelo base.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, llama.cpp/Ollama solo si se fusiona y convierte el adaptador, TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Manhphat0708/vlm-2026-finetuned | 2B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct (Alibaba) | 2B | 32.768 | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| SmolVLM-2B-Instruct (Hugging Face) | 2B | 8.192 | Apache 2.0 | Hugging Face |
| InternVL2-2B (Shanghai AI Lab) | 2B | 8.192 | MIT | Hugging Face |

La comparativa se basa en las características del modelo base, ya que el adaptador no documenta métricas propias. Frente a alternativas como SmolVLM o InternVL2-2B, la principal diferencia es que este repositorio es un adaptador LoRA sin evaluación publicada, mientras que los otros son modelos completos con model cards detalladas y benchmarks.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; el modelo base Qwen2-VL es Apache 2.0, pero el adaptador no especifica términos.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluación publicada del fine-tuning.
- El adaptador debe cargarse junto al modelo base exacto (`unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`); incompatibilidades de versión de PEFT o transformers pueden impedir la carga.
- Idiomas soportados no confirmados; el modelo base está orientado a inglés y chino, con cobertura limitada de español.
- Sin descargas ni validación comunitaria: no hay evidencia de que el ajuste funcione correctamente en ninguna tarea.
- El tamaño del repo (0,2 GB) es coherente con un adaptador LoRA, no con un modelo completo; no debe tratarse como un modelo autónomo.
- No apto para producción sin una evaluación exhaustiva previa y sin clarificación de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manhphat0708/vlm-2026-finetuned
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Paper de Qwen2-VL: https://arxiv.org/abs/2409.12191
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
