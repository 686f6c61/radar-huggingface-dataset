# Asukaa02/smollm2-1.7b-distilled-gpt-oss-20b

## Resumen

SmolLM2-1.7B Distilled from GPT-OSS-20B es un modelo de lenguaje de 1.711 millones de parametros (~1,7 B) publicado por el usuario Asukaa02 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo instructivo SmolLM2-1.7B-Instruct de HuggingFaceTB, entrenado mediante destilacion de conocimiento (knowledge distillation) a partir de OpenAI gpt-oss-20b. La idea es transferir parte del comportamiento del modelo profesor de 20 B a un alumno de 1,7 B para obtener un modelo pequeno, desplegable en hardware modesto.

El modelo mantiene la arquitectura Llama de SmolLM2 (transformer decoder-only) y se distribuye en formato safetensors con licencia Apache 2.0. El repositorio ocupa 24,0 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales. No hay informacion publicada sobre el dataset de destilacion, el numero de tokens de entrenamiento ni resultados de evaluacion.

Su relevancia es limitada y experimental: no registra descargas ni likes, no incluye model card detallada y el autor no ha publicado benchmarks. Es un artefacto de investigacion util para explorar tecnicas de destilacion sobre modelos pequenos, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, heredada de SmolLM2) |
| Parametros totales | 1.711.376.384 (~1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (SmolLM2-1.7B-Instruct base soporta 8.192 tokens, pero no se confirma para este finetune) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo; no hay GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only de la familia Llama con 1.711 millones de parametros, y se somete a un proceso de destilacion de conocimiento usando gpt-oss-20b como profesor. La model card no especifica la metodologia exacta: no se indica si la destilacion es sobre logits (KL divergence), sobre respuestas generadas (sequence-level distillation) o una combinacion, ni el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales.

No se documentan innovaciones tecnicas propias. El unico dato relevante del entrenamiento es el tag `knowledge-distillation` y la referencia al profesor gpt-oss-20b. El tamano del repositorio (24,0 GB) frente al tamano esperado de los pesos en bf16 (~3,4 GB) indica que el repo contiene artefactos adicionales (posiblemente checkpoints intermedios u optimizer states), aunque no se detalla su contenido.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de mensajes (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones generales, heredadas del modelo base SmolLM2-1.7B-Instruct.
- Capacidad de codigo y matematicas basica, limitada por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el modelo base SmolLM2 esta orientado principalmente a ingles).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el modelo cabe en una GPU de consumo y permite iterar sobre prompts y plantillas de chat sin coste de API, usando la plantilla de mensajes documentada en la model card.
- Experimentos de destilacion de conocimiento: sirve como referencia para investigadores que quieran reproducir o comparar tecnicas de destilacion desde un profesor de 20 B a un alumno de 1,7 B.
- Evaluacion de la transferencia de capacidades del profesor: util para medir cuanto del comportamiento de gpt-oss-20b se conserva tras la destilacion en tareas de razonamiento, codigo o matematicas.
- Generacion de texto en entornos con recursos limitados: al ser un modelo de 1,7 B, puede ejecutarse en CPU o en GPUs de 8 GB con cuantizacion, aunque no hay GGUF publicado y habria que generarlo.
- Fine-tuning posterior como base para tareas especificas de dominio: su licencia Apache 2.0 permite adaptarlo y redistribuirlo sin restricciones comerciales.
- Docencia y formacion: ejemplo practico de pipeline de destilacion con transformers y de uso de `apply_chat_template` para modelos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,5-4 GB para los pesos, mas overhead de activaciones y KV cache (dependiente de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: ~2 GB; en 4 bits: ~1,2-1,5 GB (estimaciones teoricas, no hay GGUF oficial publicado).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para bf16; A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM, y en CPU con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). Para llama.cpp u Ollama habria que convertir los pesos a GGUF manualmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Asukaa02/smollm2-1.7b-distilled-gpt-oss-20b | 1,7 B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| HuggingFaceTB/SmolLM2-1.7B-Instruct (modelo base) | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, benchmarks publicados |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, benchmarks publicados |

Frente al modelo base SmolLM2-1.7B-Instruct, este finetune anade la destilacion desde gpt-oss-20b pero carece de documentacion y evaluacion publica. Frente a Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct, ofrece menos contexto documentado y no tiene benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de SmolLM2, es previsible que herede sesgos del modelo base y del profesor, pero no hay analisis publicado.
- Riesgo de alucinacion: alto, como en cualquier modelo de 1,7 B sin evaluacion publicada; no hay datos de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta confirmada para este finetune y los idiomas soportados no estan documentados (el modelo base esta orientado al ingles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo no tiene descargas ni likes, no incluye benchmarks ni model card detallada, y el repo de 24,0 GB contiene artefactos no documentados. No se recomienda su uso en produccion sin evaluacion propia previa.
- La model card referencia el identificador `sidcraftscode/smollm2-1.7b-distilled-gpt-oss-20b`, distinto del ID del repo (`Asukaa02/...`), lo que puede indicar un fork o un renombrado; conviene verificar la procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Asukaa02/smollm2-1.7b-distilled-gpt-oss-20b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio referenciado en la model card: https://huggingface.co/sidcraftscode/smollm2-1.7b-distilled-gpt-oss-20b
