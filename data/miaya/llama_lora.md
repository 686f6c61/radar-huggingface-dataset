# miaya/llama_lora

## Resumen

`miaya/llama_lora` es un ajuste fino (fine-tuning) del modelo `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, publicado por el usuario miaya en Hugging Face. Se trata de un derivado de Llama 3.2 de 3B parametros en su variante Instruct, que a su vez es una version cuantizada en 4 bits (bnb-4bit) preparada por Unsloth para entrenamiento eficiente en memoria. El modelo se ha entrenado con la libreria Unsloth, que segun la model card permite un entrenamiento "2x mas rapido" que el flujo estandar de Hugging Face.

La relevancia de esta publicacion es limitada: el repositorio no incluye informacion sobre el dataset de entrenamiento, el objetivo del ajuste, los hiperparametros utilizados ni evaluaciones de ningun tipo. La model card es practicamente la plantilla autogenerada por Unsloth al exportar un modelo entrenado con su framework, sin anadir detalles especificos del caso de uso. El tamano del repositorio (0,1 GB) sugiere que los pesos publicados corresponden a un adaptador LoRA o a una version cuantizada de baja precision, no a un checkpoint completo en fp16 (que rondaria los 6 GB para un modelo de 3B).

Por tanto, esta ficha debe leerse como una descripcion del modelo base Llama 3.2 3B Instruct con la salvedad de que el ajuste concreto realizado por miaya no esta documentado. Cualquier uso en produccion requeriria una evaluacion propia del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2 3B Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | Base en bnb-4bit; el repo publica pesos en safetensors (posiblemente adaptador LoRA); no se documentan otras cuantizaciones |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Llama 3.2 3B emplea un vocabulario de 128 256 tokens y fue entrenado por Meta con datos multilingues (aunque el checkpoint aqui referenciado declara solo ingles). La variante Instruct incorpora ajuste supervisado (SFT) y optimizacion por preferencias (RLHF/DPO) por parte de Meta.

Sobre el ajuste especifico de miaya no hay informacion: la model card no indica el numero de tokens de entrenamiento, la composicion del dataset, si se uso LoRA o QLoRA, el rango del adaptador, la tasa de aprendizaje ni el numero de pasos. Solo se confirma que el entrenamiento se realizo con Unsloth sobre el checkpoint `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, que es una version pre-cuantizada en 4 bits pensada para QLoRA en GPUs de consumo. No se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento basico y respuesta a instrucciones, heredados de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas a nivel de modelo pequeno (3B), sin garantias de calidad tras el ajuste no documentado.
- Soporte de tool calling / function calling: no confirmado en este checkpoint; el modelo base Llama 3.2 Instruct lo soporta de forma nativa, pero el ajuste podria haberlo alterado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en este modelo (Llama 3.2 3B es solo texto).

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Experimentacion academica con QLoRA: al derivar de un checkpoint Unsloth bnb-4bit, sirve como punto de partida para estudiar el efecto de ajustes finos sobre Llama 3.2 3B.
- Generacion de texto en entornos con recursos limitados: 3B parametros y cuantizacion 4 bits permiten ejecucion en GPUs de 8-12 GB de VRAM, util para demos y entornos de desarrollo.
- Clasificacion y extraccion de informacion en ingles: tareas de etiquetado, resumen o extraccion de entidades sobre textos cortos donde un modelo de 3B es suficiente.
- Base para ajustes especificos de dominio: si el ajuste de miaya esta orientado a un dominio concreto (no documentado), podria reutilizarse como punto de partida, previa evaluacion.
- Evaluacion comparativa de pipelines de fine-tuning: util para investigadores que quieran reproducir o contrastar el flujo Unsloth frente a otros frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de ningun tipo (ni MMLU, ni HumanEval, ni GSM8K, ni evaluaciones cualitativas). Tampoco se dispone de comparaciones con el modelo base para medir el impacto del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: aproximadamente 2-3 GB para los pesos, mas overhead de contexto; en la practica 4-6 GB con ventanas de contexto moderadas.
- VRAM estimada en fp16: alrededor de 6-7 GB para los pesos, mas KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cabe en GPUs de consumo con 8 GB o mas en cuantizacion 4 bits.
- Despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF). El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| miaya/llama_lora | 3B | 128k (heredado, no verificado) | apache-2.0 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | Llama 3.2 Community License | Hugging Face, ampliamente soportado |
| Qwen2.5-3B-Instruct | 3B | 32k (128k en variantes) | Apache 2.0 | Hugging Face, vLLM, Ollama |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face, ampliamente soportado |

No se dispone de datos de rendimiento del checkpoint de miaya para comparar numericamente con estas alternativas. La comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar el sesgo introducido ni la calidad del ajuste.
- Riesgo elevado de alucinacion, inherente a modelos de 3B y agravado por la falta de evaluaciones.
- Idioma limitado al ingles segun la model card; no se garantiza un comportamiento correcto en castellano.
- El modelo base es una version cuantizada en 4 bits de Llama 3.2 3B Instruct; la cuantizacion puede degradar ligeramente la calidad respecto al checkpoint original en fp16.
- Aunque la licencia declarada es apache-2.0, el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License de Meta; conviene verificar la compatibilidad de licencias antes de un uso comercial.
- Sin likes ni descargas y con una unica version publicada: no hay evidencia de uso comunitario ni de validacion externa.
- No apto para produccion sin una evaluacion propia exhaustiva (calidad, sesgos, seguridad y robustez).
- La fecha de creacion del repositorio (2026-12-03) es posterior a la fecha actual en la mayoria de contextos; conviene verificar la integridad y procedencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miaya/llama_lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
