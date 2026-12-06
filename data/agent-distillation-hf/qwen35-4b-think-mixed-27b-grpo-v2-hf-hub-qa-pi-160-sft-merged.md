# agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-sft-merged

## Resumen

El modelo `agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-sft-merged` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario `agent-distillation-hf`. Se trata de la fusion (merge) de un adaptador LoRA sobre el modelo base, orientado a tareas de respuesta a preguntas sobre el Hub de Hugging Face (task `hf-hub-qa-mixed`), dentro de un pipeline de destilacion de agentes denominado `agent-distill` (version `pi@1.6.0`). El modelo conserva la arquitectura y el tamano del Qwen3.5-4B original: 4.539.265.536 parametros totales (aproximadamente 4,54 mil millones), empaquetados en safetensors con un repositorio de 9,3 GB.

La relevancia de esta publicacion es acotada: se trata de un experimento de destilacion de agentes con cero descargas y cero "likes" en el momento de la consulta, creado y actualizado el 6 de diciembre de 2026. No es un modelo de proposito general ni un lanzamiento oficial de Alibaba/Qwen, sino un artefacto derivado que hereda las capacidades del Qwen3.5-4B y anade un ajuste especifico para tareas de QA sobre el Hub. El nombre del repositorio indica que el adaptador se entreno con SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization) sobre un conjunto mixto de datos con etiquetas de razonamiento ("think").

Al estar fusionado con el modelo base, el resultado es un checkpoint denso de ~4,5B parametros que puede cargarse directamente con `transformers` sin necesidad de aplicar el adaptador LoRA por separado. La model card es extremadamente escueta y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni idiomas, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), tarea image-text-to-text segun tags; pipeline text-generation |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del Qwen3.5-4B base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA fusionado (peft, merged) |
| Metodo de entrenamiento | SFT + GRPO (agent-distill, pi@1.6.0) |
| Tarea de entrenamiento | hf-hub-qa-mixed |
| Tamano del repositorio | 9,3 GB |
| Libreria | transformers |
| Compatibilidad con endpoints | si (tag endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parametros. Al tratarse de un merge de LoRA, la topologia de la red es identica a la del modelo base; el ajuste modifica los pesos existentes en lugar de anadir modulos nuevos. Los tags del repositorio incluyen `image-text-to-text`, lo que sugiere que la familia Qwen3.5 incorpora capacidad multimodal en el modelo base, aunque la model card no detalla el componente visual ni confirma que el ajuste LoRA haya afectado a las capas de vision.

El proceso de entrenamiento se describe en la model card como una ejecucion de `agent-distill` con la tarea `hf-hub-qa-mixed` y la version `pi@1.6.0`. El nombre del repositorio indica una fase de SFT seguida de GRPO (una variante de RL con optimizacion de politica relativa a grupos), y la presencia de "think" en el nombre sugiere el uso de etiquetas think para el razonamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni los hiperparametros de RL. Tampoco se documenta si hubo etapas de DPO o RLHF adicionales. La innovacion tecnica destacable es el propio pipeline de destilacion de agentes (`agent-distill`), que combina SFT y GRPO para transferir comportamiento de un modelo mayor (el "27b" del nombre) a uno menor de 4B.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Qwen3.5-4B base.
- Razonamiento con etiquetas think (modo "thinking"), segun el nombre del repositorio y la tarea de entrenamiento.
- Respuesta a preguntas sobre el Hub de Hugging Face: el ajuste esta especificamente orientado a la tarea `hf-hub-qa-mixed`.
- Capacidad multimodal potencial (tag `image-text-to-text`), aunque no confirmada como funcional tras el merge.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: el modelo se entreno dentro de un pipeline de destilacion de agentes, lo que sugiere cierta orientacion a comportamiento agentico, pero no hay documentacion explicita.
- Capacidades multilingues: no disponible.

## Casos de uso

- Respuesta a preguntas sobre el Hub de Hugging Face: es el caso de uso principal y el unico documentado explicitamente en la model card; el modelo puede responder consultas sobre modelos, datasets y repositorios del Hub tras el ajuste especifico.
- Asistente de documentacion tecnica: al estar ajustado sobre QA de un catalogo de modelos, puede emplearse para responder preguntas sobre metadatos, licencias o caracteristicas de repositorios, siempre que se valide la salida contra la fuente.
- Prototipado de agentes de razonamiento: el uso de etiquetas think y el entrenamiento con GRPO lo hacen adecuado para experimentar con cadenas de razonamiento en tareas de recuperacion y sintesis de informacion.
- Generacion de resumenes de fichas de modelos: puede condensar descripciones de repositorios del Hub en resumenes breves, aprovechando su ajuste sobre datos del Hub.
- Base para fine-tuning adicional: al ser un checkpoint fusionado de ~4,5B, sirve como punto de partida para nuevos ajustes LoRA en tareas de QA o agentes sin partir del modelo base.
- Evaluacion de pipelines de destilacion: util como referencia para investigar la transferencia de comportamiento de un modelo de 27B a uno de 4B mediante SFT + GRPO.
- Despliegue en entornos con recursos limitados: con ~4,5B parametros, puede ejecutarse en una sola GPU consumer de gama alta (ver seccion de hardware), lo que facilita prototipos de QA sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision original (fp16/bf16) el checkpoint de ~4,54B parametros requiere aproximadamente 9 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con margen.
- Cabe en GPU consumer: si, en RTX 4090/3090 en fp16; en GPUs de 8-12 GB requeriria cuantizacion a 8 o 4 bits, no incluida en el repositorio.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM y TGI para serving de alto rendimiento, llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo). El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-sft-merged | ~4,54B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,5B | no disponible | no disponible | Hugging Face (modelo base oficial) |
| Qwen2.5-3B / Qwen2.5-7B (generacion anterior) | 3B / 7B | 32K tipico | Apache 2.0 en variantes abiertas | Hugging Face, ampliamente adoptado |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | Hugging Face, Meta |

La comparativa es orientativa: no hay datos de rendimiento publicados para este checkpoint, y las cifras de contexto y licencia de las alternativas corresponden a sus model cards oficiales, no a una evaluacion directa contra este modelo. El checkpoint aqui descrito es un derivado experimental sin adopcion comunitaria, por lo que su comparacion con modelos oficiales debe tomarse con cautela.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Qwen3.5-4B y del adaptador antes de cualquier despliegue en produccion.
- Model card practicamente vacia: sin informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni sesgos, lo que impide auditar el comportamiento del modelo.
- Riesgo de alucinacion: al ser un ajuste para QA sobre el Hub, puede inventar metadatos de repositorios si se le consulta fuera de su distribucion de entrenamiento.
- Cero descargas y cero "likes": no hay evidencia de uso comunitario ni de validacion independiente del checkpoint.
- Idiomas no documentados: no se puede garantizar un rendimiento multilingue mas alla del que herede del modelo base.
- Capacidad multimodal incierta: aunque el tag `image-text-to-text` aparece en el repositorio, no se documenta si el merge preserva el comportamiento visual.
- Contexto no confirmado: la longitud de contexto efectiva tras el ajuste no esta documentada; asumir la del Qwen3.5-4B base sin verificacion puede provocar errores en produccion.
- Fecha de creacion futura (2026-12-06): conviene tratar los metadatos con cautela y verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-mixed-27b-grpo-v2-hf-hub-qa-pi-160-sft-merged
- Adaptador LoRA de origen: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-cfx-a-mixed-grounded-27b-hf-hub-qa-v2-pi-160-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/agent-distillation-hf
