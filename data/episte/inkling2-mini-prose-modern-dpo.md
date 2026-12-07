# Episte/inkling2-mini-prose-modern-dpo

## Resumen

Inkling-2-Mini Prose Modern DPO es un adaptador LoRA entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante Optimizacion Directa de Preferencias (DPO) con la libreria TRL de Hugging Face. Lo desarrolla el usuario Episte y su objetivo es reescribir texto para producir prosa moderna mas limpia y natural, un caso de transferencia de estilo orientado a la generacion de texto en ingles. No es un modelo completo, sino un conjunto de pesos de adaptador (0,1 GB) que debe cargarse junto al modelo base.

El artefacto se publica bajo licencia Apache 2.0 y esta etiquetado como `peft`, `lora`, `dpo`, `style-transfer` y `prose`. Su relevancia es acotada: se trata de un experimento de fine-tuning con preferencias sobre un modelo de tamano mini, con cero descargas y un unico "like" en el momento de la consulta, lo que sugiere un uso de investigacion o demostracion mas que de produccion.

No se dispone de informacion sobre la arquitectura, el numero de parametros ni la longitud de contexto del modelo base en la documentacion proporcionada; esos datos dependen de la model card de `thinkingmachines/Inkling-2-Mini`, que no se incluye aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer del modelo base) |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con `lora_alpha=32` y `lora_dropout=0.0`, entrenado con `DPOTrainer` de TRL sobre pares de preferencia. La tecnica DPO optimiza directamente la politica para alinearse con preferencias humanas sin necesidad de un modelo de recompensa separado, lo que en este caso se orienta a favorecer un registro de prosa moderna frente a alternativas menos naturales.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preferencias, ni si se aplicaron etapas adicionales de RLHF o SFT. Tampoco se detalla la configuracion exacta de rangos LoRA ni las capas objetivo.

## Capacidades

- Generacion de texto en ingles con estilo de prosa moderna y directa.
- Transferencia de estilo: reescritura de parrafos para eliminar redundancias y mejorar la claridad.
- Conversacion multi-turno mediante la plantilla de chat del modelo base (`apply_chat_template`).
- Ajuste fino sobre preferencias, orientado a producir respuestas mas naturales que el modelo base.
- Capacidades heredadas del modelo base (razonamiento, codigo, etc.): no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Edicion y reescritura de prosa: el adaptador recibe un parrafo y devuelve una version mas limpia y directa, adecuado para tareas de post-edicion editorial en ingles.
- Normalizacion de estilo en documentacion tecnica: se puede aplicar a borradores para homogeneizar el registro antes de publicar.
- Generacion de contenido de marketing: reescribir textos promocionales con un tono moderno y conciso.
- Preprocesado en pipelines de datos: limpiar y reformular textos de un corpus antes de usarlos en otros sistemas.
- Prototipado de asistentes de escritura: integrar el adaptador en una interfaz de ayuda a la redaccion para sugerir reformulaciones.
- Investigacion en alineacion: servir como artefacto de referencia para estudiar el efecto de DPO sobre el estilo, junto con los adaptadores relacionados del mismo autor.
- Experimentos de ablacion: comparar este adaptador con la version de preferencias inversas (`inkling2-mini-prose-dpo-inverse`) para analizar el impacto de la direccion de las preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB y se carga en memoria junto al modelo base; el requisito real de VRAM depende del modelo `thinkingmachines/Inkling-2-Mini`, cuyo tamano no se detalla.
- El ejemplo oficial usa `torch_dtype=torch.bfloat16` y `device_map="auto"`, lo que permite repartir la carga entre GPU y CPU.
- GPU recomendadas: no disponible (depende del modelo base).
- Viabilidad en GPU de consumo: no disponible; si el modelo base es de tamano mini, es probable que quepa en GPUs como RTX 4090 o inferiores, pero no se confirma en la informacion.
- Despliegue: compatible con la pila de Transformers + PEFT; no se documentan opciones como vLLM, llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Episte/inkling2-mini-prose-modern-dpo | Adaptador LoRA DPO | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Episte/inkling2-mini-prose-dpo-inverse | Adaptador LoRA DPO (ablacion inversa) | no disponible | no disponible | no disponible | Hugging Face |
| Episte/inkling2-mini-kernel-nullspace | Adaptador LoRA RLVR | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoria con los que contrastar resultados.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Al ser un adaptador de estilo, puede degradar capacidades del modelo base si se usa fuera de tareas de reescritura.
- Riesgo de alucinacion heredado del modelo base, no evaluado en la informacion disponible.
- No hay datos publicados sobre sesgos; el entrenamiento con preferencias puede amplificar sesgos presentes en los pares de anotacion.
- Cero descargas y validacion limitada: no hay evidencia publica de calidad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de desplegar.
- Requiere cargar el modelo base ademas del adaptador, lo que incrementa los requisitos de memoria respecto a un modelo ya fusionado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Episte/inkling2-mini-prose-modern-dpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ablacion de preferencias inversas: https://huggingface.co/Episte/inkling2-mini-prose-dpo-inverse
- Adaptador kernel null-space RLVR: https://huggingface.co/Episte/inkling2-mini-kernel-nullspace
- Repositorio TRL: https://github.com/huggingface/trl
