# hadeis/customer-support-qwen25-3b-dpo-v3

## Resumen

hadeis/customer-support-qwen25-3b-dpo-v3 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario hadeis, orientado a tareas de atencion al cliente. El modelo parte de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit) y se entrena mediante DPO (Direct Preference Optimization) segun indica el propio nombre del repositorio, aunque la model card no detalla la composicion del dataset ni los hiperparametros empleados.

Con 3.085.938.688 parametros (aproximadamente 3.09 mil millones), se situa en la gama de modelos pequenos, lo que permite su despliegue en hardware de consumo y en entornos de produccion con requisitos moderados de VRAM. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales, un punto relevante para empresas que quieran integrarlo en flujos de soporte automatizado.

El modelo esta etiquetado unicamente para ingles y su pipeline es text-generation. Es relevante ahora porque demuestra el patron habitual de la comunidad: adaptar un modelo base solido (Qwen2.5-3B-Instruct) a un dominio concreto mediante tecnicas de alineacion (DPO) y herramientas de entrenamiento eficiente (Unsloth + TRL), obteniendo un artefacto ligero y desplegable. La informacion publica disponible es escasa: la model card es practicamente la plantilla por defecto de Unsloth y no incluye detalles de entrenamiento, evaluacion ni datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, segun documentacion publica de Qwen; no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el modelo base se distribuye en bnb-4bit y puede convertirse a GGUF/AWQ mediante herramientas estandar |
| Idiomas soportados | en (segun etiquetas del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Qwen2.5-3B-Instruct incorpora mejoras sobre Qwen2 en cuanto a datos de entrenamiento y alineacion, pero la model card de este repositorio no aporta detalles adicionales sobre la configuracion exacta de capas, dimensiones ocultas o cabezas de atencion.

El entrenamiento se realizo mediante fine-tuning supervisado seguido de DPO, segun se deduce del nombre del repositorio ("dpo-v3"), partiendo de la version cuantizada en 4 bits del modelo base de Unsloth. El autor indica que uso Unsloth junto con la libreria TRL de Hugging Face, lo que sugiere entrenamiento con LoRA/QLoRA de bajo rango sobre el modelo cuantizado. No se especifica el numero de tokens de entrenamiento, la composicion del dataset de preferencias, ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se documenta el proceso de evaluacion ni la tasa de aprendizaje, el numero de pasos o el tamano del lote.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas de atencion al cliente.
- Razonamiento basico y respuesta a preguntas, heredado del modelo base Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada en comparacion con modelos mayores).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que este fine-tuning lo conserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun las etiquetas del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno de soporte, gestion de quejas y respuestas a preguntas frecuentes, aprovechando su ajuste especifico en dominio de soporte.
- Clasificacion y enrutado de tickets: dado su tamano reducido, puede desplegarse para etiquetar y priorizar incidencias en tiempo real dentro de un pipeline de helpdesk.
- Generacion de respuestas plantilla personalizadas: redactar borradores de respuesta para agentes humanos, reduciendo el tiempo de gestion por ticket.
- Chatbot embebido en aplicaciones web o moviles: su tamano de 3B permite inferencia en GPU de consumo o incluso CPU con cuantizacion, facilitando despliegues edge.
- Prototipado rapido de asistentes de soporte: util para validar flujos conversacionales antes de escalar a modelos mayores.
- Sistemas de resumen de conversaciones de soporte: condensar hilos de atencion al cliente en resumenes accionables para supervisores.
- Filtrado y moderacion de mensajes: detectar consultas fuera de alcance o escalar a agentes humanos cuando el modelo no tenga confianza suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para pesos (3.09B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 8-10 GB.
- VRAM estimada en cuantizacion 4 bits (bnb-4bit): aproximadamente 1,6-2 GB para pesos, con overhead total de 3-4 GB.
- VRAM estimada en GGUF Q4_K_M: alrededor de 2 GB de pesos, desplegable en GPUs de 4 GB o incluso en CPU con llama.cpp.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para FP16; A100 o H100 no son necesarias para este tamano, aunque pueden usarse para servir en lote.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4070/4090 con cuantizacion, y en GPUs de 8 GB en FP16 con margen ajustado.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 con vLLM y cuantizacion 4 bits se puede esperar un throughput de decenas a cientos de tokens por segundo, pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hadeis/customer-support-qwen25-3b-dpo-v3 | 3.09B | no disponible | Apache 2.0 | Hugging Face | Fine-tuning DPO para soporte, solo ingles |
| Qwen2.5-3B-Instruct (base) | 3.09B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Modelo base generalista, multilingue |
| Llama 3.2 3B Instruct | 3.21B | 128K tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face | Multilingue, requiere aceptar licencia |
| Phi-3.5-mini-instruct | 3.8B | 128K tokens (segun documentacion publica de Microsoft) | MIT | Hugging Face | Multilingue, orientado a razonamiento |

La comparacion se basa en datos publicos de los modelos alternativos; no hay benchmarks de este fine-tuning que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente en modelos de 3B, especialmente en consultas fuera del dominio de soporte o con contexto ambiguo.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto efectiva no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero conviene verificar que el modelo base Qwen2.5-3B-Instruct mantiene la misma licencia (asi es segun su repositorio publico) y que el proceso de cuantizacion de Unsloth no introduce restricciones adicionales.
- Caveats para produccion: la model card no documenta el dataset de entrenamiento ni el proceso de evaluacion, por lo que no hay garantias sobre calidad, seguridad o robustez frente a prompts adversarios. Se recomienda evaluacion propia antes de desplegar en produccion.
- El nombre del repositorio sugiere DPO, pero no se detalla la composicion del dataset de preferencias ni el numero de pasos; la reproducibilidad es limitada.
- El modelo base es una version cuantizada en 4 bits, lo que puede introducir perdida de precision respecto al modelo original en FP16.

## Enlaces

- Hugging Face: https://huggingface.co/hadeis/customer-support-qwen25-3b-dpo-v3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Documentacion de Qwen2.5 (familia base): https://qwenlm.github.io/blog/qwen2.5/
