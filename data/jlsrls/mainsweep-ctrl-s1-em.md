# jlsrls/mainsweep-ctrl-s1-em

## Resumen

`mainsweep-ctrl-s1-em` es un ajuste fino (fine-tuning) supervisado del modelo `unsloth/Llama-3.2-1B-Instruct`, publicado por el usuario jlsrls en Hugging Face. Se trata de un modelo derivado de la familia Llama 3.2 de Meta, en su variante Instruct de 1.000 millones de parametros, entrenado con la libreria TRL (Transformer Reinforcement Learning) de Hugging Face y el stack de Unsloth para eficiencia en el entrenamiento. El repositorio ocupa 2,5 GB y los pesos estan en formato safetensors, lo que sugiere un guardado en precision completa (fp32) o bf16 con optimizador incluido.

El modelo resuelve, en principio, una tarea de especializacion concreta mediante SFT, aunque la model card no documenta el dataset de entrenamiento ni el objetivo funcional especifico. El nombre del proyecto en Weights & Biases ("clarifying-em") apunta a un posible enfasis en clarification questions o reformulacion de consultas, pero no hay confirmacion oficial en la informacion disponible. Es relevante ahora por su caracter de ejemplo reproducible de un pipeline de fine-tuning con TRL 0.24 y Transformers 5.5, y por su compatibilidad declarada con endpoints.

Al estar construido sobre Llama-3.2-1B-Instruct, hereda la arquitectura transformer decoder-only de Meta, con un contexto nominal de 128.000 tokens en el modelo base (aunque no se confirma que el fine-tuning lo preserve) y una ventana practica mucho menor en despliegues reales. La ausencia de licencia explicita y de datos de evaluacion limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B Instruct) |
| Parametros totales | 1.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el fine-tuning; el modelo base declara 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Libreria | transformers |
| Modelo base | unsloth/Llama-3.2-1B-Instruct |
| Metodo de entrenamiento | SFT (supervised fine-tuning) con TRL 0.24.0 |
| Framework de entrenamiento | Unsloth + TRL + Transformers 5.5.0 + PyTorch 2.11.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, disenado por Meta para inferencia en dispositivo. El ajuste fino se realizo con SFT usando TRL 0.24.0 sobre el stack de Unsloth, que aplica tecnicas de optimizacion de memoria y velocidad (kernels fusionados, posiblemente LoRA o QLoRA, aunque la model card no especifica si los pesos publicados son fusionados o adaptadores). El entorno de entrenamiento incluye Transformers 5.5.0, PyTorch 2.11.0, Datasets 4.3.0 y Tokenizers 0.22.2.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se detalla si se aplico enmascaramiento de perdida solo en las respuestas del asistente o en toda la secuencia, ni la configuracion de hiperparametros (learning rate, epochs, batch size). El run de Weights & Biases referenciado (`rezvani-portland-state-university/clarifying-em/runs/t3pg24qy`) contiene presumiblemente las curvas de entrenamiento, pero no se ha verificado su contenido. No hay innovaciones tecnicas declaradas mas alla del uso del pipeline estandar de TRL.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct.
- Razonamiento basico y respuesta a preguntas en formato chat, con plantilla de roles (`user`, `assistant`).
- Posible especializacion en clarification questions o reescritura de consultas ambiguas, segun sugiere el nombre del proyecto en W&B (no confirmado).
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card, aunque el modelo base Llama 3.2 Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este fine-tuning.
- Capacidades multilingues: no disponibles; el modelo base cubre varios idiomas, pero no se confirma que el fine-tuning los preserve.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el modelo cabe en una GPU consumer y permite iterar rapidamente sobre prompts y plantillas de chat antes de escalar a modelos mayores. Su tamano de 1B reduce el coste por token en entornos de desarrollo.
- Generacion de preguntas aclaratorias en formularios o chatbots: si el fine-tuning efectivamente entrena clarification questions (segun el nombre del run), podria usarse para reformular consultas ambiguas de usuarios antes de pasarlas a un sistema de recuperacion o a un modelo mayor.
- Clasificacion y reescritura de texto en pipelines de preprocesamiento: con 1B parametros y contexto suficiente, sirve como etapa barata de normalizacion de consultas antes de un RAG.
- Fine-tuning adicional como base de experimentacion: al estar publicado con safetensors y compatibilidad con Transformers, es un punto de partida para experimentos de SFT con Unsloth en una sola GPU.
- Despliegue en entornos con recursos limitados: 1B parametros permite inferencia en GPUs de 8-16 GB con cuantizacion, aunque el repo no incluye versiones GGUF.
- Evaluacion comparativa de pipelines de entrenamiento: util para reproducir y auditar el flujo TRL 0.24 + Unsloth + Transformers 5.5 en condiciones controladas.
- Generacion de respuestas cortas en tareas de soporte interno: con `max_new_tokens` bajo (128 en el ejemplo de la model card), encaja en respuestas breves y deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2-2,5 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB para secuencias cortas.
- VRAM estimada en cuantizacion 8 bits: alrededor de 1,5-2 GB; en 4 bits, alrededor de 1-1,5 GB (estimaciones para 1B parametros, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas; en 4 bits podria caber en GPUs de 4-6 GB.
- Opciones de despliegue: Transformers con `pipeline` (segun la model card), vLLM y TGI para serving, llama.cpp/Ollama si se convierte a GGUF (no incluido en el repo), y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles; para 1B parametros en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo en bf16, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jlsrls/mainsweep-ctrl-s1-em | ~1B | no disponible (base: 128k) | no disponible | Hugging Face | Fine-tuning SFT de Llama-3.2-1B-Instruct |
| unsloth/Llama-3.2-1B-Instruct | 1B | 128k (nominal) | Llama 3.2 Community License | Hugging Face | Modelo base; Instruct oficial |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128k (nominal) | Llama 3.2 Community License | Hugging Face | Version oficial de Meta |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

La comparativa con Qwen2.5-1.5B-Instruct es relevante por tamano y por licencia mas permisiva, aunque no hay datos de rendimiento de este fine-tuning para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin detallar terminos, lo que impide confirmar el uso comercial. Ademas, al derivar de Llama 3.2, estaria sujeto a la Llama 3.2 Community License del modelo base.
- Riesgo de alucinacion: inherente a un modelo de 1B parametros; la capacidad de razonamiento y factualidad es limitada en comparacion con modelos mayores.
- Sesgos conocidos: no documentados para este fine-tuning; hereda los sesgos del corpus de entrenamiento del modelo base.
- Datos de entrenamiento no publicados: no se conoce el dataset, su composicion ni su procedencia, lo que impide evaluar sobreajuste o contaminacion.
- Contexto efectivo incierto: aunque el modelo base declara 128k tokens, no se confirma que el fine-tuning preserve esa ventana ni que el rendimiento sea util en contextos largos.
- Idiomas no confirmados: no hay declaracion de idiomas soportados; el fine-tuning podria haber degradado capacidades multilingues del modelo base.
- Sin benchmarks ni evaluacion: no hay metricas publicadas, lo que hace arriesgado su uso en produccion sin una evaluacion propia.
- Repositorio de 2,5 GB para 1B parametros: sugiere pesos en fp32 o con estados de optimizador, lo que puede complicar el despliegue directo sin conversion.
- Modelo de autor individual y sin descargas: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jlsrls/mainsweep-ctrl-s1-em
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Run de Weights & Biases: https://wandb.ai/rezvani-portland-state-university/clarifying-em/runs/t3pg24qy
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: https://github.com/unslothai/unsloth
