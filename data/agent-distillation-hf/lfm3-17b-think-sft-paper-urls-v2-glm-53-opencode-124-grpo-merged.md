# agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-grpo-merged

## Resumen

`lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-grpo-merged` es un modelo de generacion de texto publicado por la organizacion `agent-distillation-hf` en Hugging Face. Se trata de un checkpoint resultante de fusionar (merge) un adaptador LoRA entrenado con GRPO sobre un modelo previamente ajustado con SFT, ambos derivados de la familia LFM3 (el nombre sugiere base Liquid Foundation Model, aunque la model card no lo confirma). El modelo tiene 1.728.801.536 parametros segun los pesos en safetensors, pese a que el identificador incluya "17b", lo que indica que la etiqueta del nombre no corresponde al numero real de parametros.

El modelo esta orientado a generacion conversacional y a tareas de agente, segun los tags `agent-distill`, `conversational` y el pipeline `text-generation`. El proceso de entrenamiento combina una fase SFT (supervised fine-tuning) y una fase de RL con GRPO (Group Relative Policy Optimization), una tecnica de optimizacion de politicas sin modelo de recompensa explicito que se ha popularizado para mejorar el razonamiento en modelos de lenguaje.

La relevancia de esta ficha es limitada desde el punto de vista de adopcion: el modelo no tiene descargas ni likes, la model card es extremadamente escueta y no se publican datos de benchmarks, licencia ni idiomas soportados. Es un artefacto de investigacion sobre destilacion de agentes, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, detalles no disponibles) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3.5 GB |
| Modelo base | agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged |
| Tags | peft, merged, agent-distill, conversational, custom_code |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `lfm3` y el uso de `transformers` con `custom_code`, lo que sugiere que el modelo requiere codigo personalizado para cargarse (probablemente definiciones de capas especificas de la familia LFM). No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o hibrida.

El entrenamiento se articula en dos etapas segun el nombre y la model card: primero un SFT sobre el modelo base (checkpoint `...-sft-merged`), y despues un ajuste con GRPO mediante un adaptador LoRA (`...-grpo-lora`) que se fusiona en el checkpoint SFT para producir este modelo. El identificador incluye referencias a `paper-urls-v2` y `opencode-124`, que apuntan a una tarea de agente concreta (posiblemente resolucion de URLs de papers y uso de la herramienta opencode en su version 1.2.4). No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO adicional.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Entrenamiento orientado a tareas de agente (`agent-distill`), lo que sugiere soporte para razonamiento multi-paso y uso de herramientas, aunque no se documenta explicitamente el formato de tool calling.
- Modo de razonamiento: el nombre incluye `think`, lo que indica que el modelo fue entrenado con etiquetas think para exponer cadenas de razonamiento.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Soporte de function calling: no documentado de forma explicita.

## Casos de uso

- Experimentacion en destilacion de agentes: el modelo sirve como referencia para reproducir pipelines de SFT + GRPO sobre tareas de agente, dado que el autor publica los checkpoints intermedios (SFT y LoRA GRPO).
- Investigacion sobre razonamiento con etiquetas think: permite estudiar como el entrenamiento con GRPO afecta a la calidad y longitud de las cadenas de razonamiento en un modelo de ~1.7B parametros.
- Evaluacion de merges LoRA: util para comparar el comportamiento del checkpoint fusionado frente al adaptador original en tareas de generacion.
- Prototipado de asistentes conversacionales ligeros: con 1.7B parametros, el modelo puede ejecutarse en hardware modesto para pruebas de concepto, aunque sin garantias de calidad en produccion.
- Reproduccion de tareas tipo `paper-urls-v2`: el modelo esta especializado en un dominio concreto de manipulacion de URLs y documentos, util para validar pipelines de agente en ese escenario.
- Base para fine-tuning posterior: al ser un checkpoint merged en safetensors, puede servir como punto de partida para nuevos ajustes con PEFT en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3.5 GB solo para pesos (1.73B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) es suficiente para FP16; GPUs de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: `transformers` (requiere `custom_code`, por lo que hay que confiar en el codigo del repositorio), y potencialmente vLLM o TGI si el codigo personalizado es compatible; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-grpo-merged | 1.73B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.54B | 32K | Apache 2.0 | Ampliamente disponible |
| Llama-3.2-1B-Instruct | 1.24B | 128K | Llama 3.2 Community License | Ampliamente disponible |
| SmolLM2-1.7B-Instruct | 1.71B | 8K | Apache 2.0 | Ampliamente disponible |

La comparativa es orientativa por tamano; no hay datos de rendimiento del modelo LFM3 para establecer una comparacion cuantitativa. Los modelos alternativos citados cuentan con benchmarks publicos y licencias claras, a diferencia de este checkpoint.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre licencia: no se puede asumir uso comercial permitido.
- Sin datos de benchmarks, idiomas ni contexto: imposible evaluar su calidad relativa frente a alternativas.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni validacion externa.
- Requiere `custom_code` para cargarse en `transformers`, lo que implica ejecutar codigo arbitrario del repositorio; riesgo de seguridad en entornos de produccion.
- El nombre incluye "17b" pero los pesos reales son de 1.73B parametros; la nomenclatura puede inducir a error sobre el coste computacional.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor.
- Entrenado para una tarea de agente muy especifica (`paper-urls-v2`, `opencode-124`), lo que puede limitar su generalizacion fuera de ese dominio.
- Sin informacion sobre el dataset de entrenamiento: no se puede auditar la procedencia de los datos ni posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-grpo-merged
- Modelo base SFT: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA GRPO: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-grpo-lora
