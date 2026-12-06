# agent-distillation-hf/lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-merged

## Resumen

El modelo `lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-merged` es un checkpoint publicado por el usuario `agent-distillation-hf` en Hugging Face. Se trata de la fusión (merge) de un adaptador LoRA —denominado `lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-lora`— sobre el modelo base `lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged`, que a su vez deriva de la familia LFM3 (Liquid Foundation Models, versión 3) en su variante "think" de 17B. El resultado es un modelo de generación de texto con pesos ya fusionados, listo para cargarse directamente con Transformers sin necesidad de aplicar el adaptador PEFT por separado.

El nombre del checkpoint delata su pipeline de entrenamiento: un ajuste supervisado (SFT) seguido de un entrenamiento con GRPO (Group Relative Policy Optimization) durante 150 pasos, sobre una tarea interna denominada `paper-urls-v2` y ejecutada con la herramienta `opencode` en su versión 1.2.4. Se enmarca, por tanto, en el ámbito de la destilación de agentes: el modelo está especializado en resolver tareas de agente (seguimiento de instrucciones con herramientas) más que en conversación general.

El dato más llamativo es la discrepancia entre el nombre ("17b") y el recuento real de parámetros en safetensors: 1.728.801.536 parámetros (aproximadamente 1,73 mil millones). El repositorio ocupa 3,5 GB, coherente con un modelo de ese tamaño en precisión de 16 bits. Es un checkpoint de investigación con cero descargas y cero "likes" en el momento de redactar esta ficha, sin model card descriptiva más allá de la plantilla de fusión, por lo que muchos datos técnicos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3, presumiblemente transformer; el tag `custom_code` sugiere implementación propia) |
| Parametros totales | 1.728.801.536 (~1,73 mil millones, segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. El tag `custom_code` en Transformers indica que el modelo requiere código personalizado para cargarse, algo habitual en implementaciones propietarias o de investigación. El nombre "lfm3" apunta a la familia Liquid Foundation Models, pero no se confirma en la model card ni se especifica si emplea atención estándar, atención lineal u otra variante.

El proceso de entrenamiento se deduce del nombre y de la model card: primero un SFT sobre el modelo base `lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged`, y después un ajuste con GRPO (aprendizaje por refuerzo con optimización de política relativa a grupos) durante 150 pasos, generando el adaptador LoRA que aquí se ha fusionado. La tarea de entrenamiento es `paper-urls-v2`, ejecutada con `opencode` 1.2.4, lo que sugiere un entorno de agente orientado a extracción o manejo de URLs de artículos. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo DPO, RLHF adicional o filtrado de datos.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento con modo "think" (etiquetas think), heredado del modelo base.
- Ejecución de tareas de agente: el entrenamiento con GRPO sobre `opencode` apunta a uso de herramientas y resolución de tareas multi-paso.
- Especialización en la tarea `paper-urls-v2` (manejo de URLs de artículos), según el identificador del checkpoint.
- Soporte de tool calling / function calling: presumible por el pipeline de agente, aunque no se documenta explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Extracción y normalización de URLs de artículos científicos: el modelo se ha entrenado específicamente sobre la tarea `paper-urls-v2`, por lo que puede emplearse para identificar, validar y formatear enlaces de papers en pipelines de ingestión documental.
- Agente de automatización con `opencode`: integrado en el entorno de agente con el que fue entrenado, puede ejecutar tareas de múltiples pasos que combinen lectura de ficheros y generación de salidas estructuradas.
- Asistente de investigación reproducible: dado su ajuste con GRPO orientado a recompensas de tarea, encaja en flujos donde se premia la corrección de la salida frente a la fluidez conversacional.
- Generación de respuestas con razonamiento explícito: el modo "think" permite obtener trazas de razonamiento antes de la respuesta final, útil para depuración de agentes.
- Prototipado de agentes en local: con ~1,73 mil millones de parámetros y 3,5 GB de pesos, cabe en una GPU de consumo para pruebas de concepto.
- Evaluación de pipelines de destilación de agentes: sirve como referencia para comparar el efecto del GRPO frente al SFT puro en la misma tarea.
- Fine-tuning posterior: al ser un merge de LoRA sobre un base SFT, puede reutilizarse como punto de partida para nuevos ajustes con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB en fp16 (tamaño del repo); ~7 GB si se carga en fp32; ~2 GB en cuantización de 8 bits y ~1 GB en 4 bits (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060/4060, RTX 4070, RTX 4090, A100, H100). Para fp32 se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: Transformers (requiere `trust_remote_code=True` por el tag `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia o tamaño con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas no declarados: no hay garantía de calidad fuera del idioma o idiomas de entrenamiento.
- Contexto no declarado: se desconoce la ventana máxima; no asumir contextos largos.
- Sesgos y alucinaciones: al ser un modelo pequeño (~1,73B) ajustado con GRPO sobre una tarea muy concreta, es esperable un rendimiento pobre fuera de `paper-urls-v2` y un riesgo alto de alucinación en dominios no vistos.
- Especialización estrecha: el entrenamiento con `opencode` 1.2.4 y la tarea `paper-urls-v2` limitan su generalidad como asistente conversacional.
- Discrepancia de nomenclatura: el nombre indica "17b" pero el recuento real es de ~1,73B; verificar siempre el número de parámetros antes de planificar el despliegue.
- Requiere `trust_remote_code=True`: implica ejecutar código del autor, con el riesgo de seguridad asociado.
- Sin validación externa: cero descargas y cero "likes"; no hay evidencia de uso en producción ni evaluaciones independientes.
- Repositorio de investigación: no se garantiza mantenimiento, actualizaciones ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-merged
- Modelo base (SFT merged): https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA fusionado: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-grpo150-paper-urls-v2-glm-53-opencode-124-grpo-lora
