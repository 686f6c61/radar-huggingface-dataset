# lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT es un ajuste fino (SFT) del modelo base unsloth/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de pequeno tamano (1.235.814.400 parametros, aproximadamente 1,2 mil millones) derivado de la familia Llama 3.2 de Meta, distribuido bajo licencia Apache 2.0. El nombre sugiere un entrenamiento sobre un conjunto de datos denominado MuSiQue (multi-hop question answering) con contexto de 2K tokens, y una posible destilacion o generacion de datos a partir de un modelo mayor (GPT-OSS-120B), aunque la model card no documenta estos detalles.

El modelo resuelve el problema de disponer de un modelo compacto y ajustado para tareas conversacionales y de razonamiento multi-salto, con un coste de inferencia muy bajo. Es relevante para entornos con recursos limitados (CPU, GPU de consumo, edge) donde un modelo de 1B parametros permite despliegue rapido sin infraestructura dedicada. Al estar basado en Llama 3.2 1B Instruct, hereda la arquitectura transformer decoder-only de Meta y su ventana de contexto original.

La informacion publica disponible es muy escasa: la model card es practicamente un esqueleto generado por la plantilla de Unsloth, sin detalles sobre el dataset, hiperparametros, numero de tokens de entrenamiento ni evaluaciones. Cualquier dato no confirmado se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun modelo base |
| Parametros totales | 1.235.814.400 (1,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 1B soporta 131.072 tokens, pero el sufijo "2K" sugiere entrenamiento con contexto de 2.048 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16/fp16, admite cuantizacion posterior a GGUF, AWQ, GPTQ mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint unsloth/Llama-3.2-1B-Instruct, que a su vez es una version optimizada del Llama-3.2-1B-Instruct de Meta. La arquitectura subyacente es un transformer decoder-only con atencion causal, normalizacion RMSNorm y activacion SwiGLU, tipica de la familia Llama 3. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card, lo que implica el uso de tecnicas de entrenamiento eficiente en memoria (posiblemente LoRA o QLoRA, aunque no se especifica).

No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo sugiere el uso del dataset MuSiQue (multi-hop question answering) y una posible generacion de datos sinteticos con un modelo GPT-OSS-120B, pero esto no esta confirmado en la informacion proporcionada. Tampoco se detalla si se realizo merge de adaptadores o entrenamiento completo. No hay innovaciones tecnicas documentadas mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento multi-salto (multi-hop QA), presumiblemente reforzado por el ajuste sobre MuSiQue, aunque no hay evaluacion que lo confirme.
- Respuesta a preguntas y seguimiento de instrucciones basicas.
- Capacidad limitada de generacion de codigo y matematicas, propia de un modelo de 1B parametros.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Llama 3.2 1B Instruct lo soporta de forma limitada, pero no se confirma en este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingue: solo ingles declarado.
- Modo thinking: no disponible.
- Vision y audio: no soportados.

## Casos de uso

- Respuesta a preguntas multi-salto en ingles: el modelo puede encadenar informacion de varias fuentes para responder preguntas complejas, aprovechando el ajuste sobre MuSiQue; adecuado para prototipos de asistentes documentales.
- Clasificacion y extraccion de informacion: con 1,2B parametros puede ejecutarse en CPU o GPU de consumo para tareas de etiquetado, resumen y extraccion de entidades en pipelines de bajo coste.
- Chatbot de atencion al cliente en ingles: modelo ligero para conversaciones multi-turno con latencia baja en hardware modesto, aunque limitado a contextos cortos si el ajuste fue a 2K tokens.
- Generacion de texto asistida en entornos edge: despliegue en dispositivos con poca VRAM (por ejemplo, Raspberry Pi o portatiles sin GPU dedicada) mediante llama.cpp u Ollama.
- Filtrado y moderacion de contenido: modelo pequeno para clasificar o reescribir texto en tiempo real dentro de un pipeline de moderacion.
- Prototipado rapido de aplicaciones LLM: su tamano permite iterar en local con tiempos de carga de segundos, util para pruebas de concepto antes de escalar a modelos mayores.
- Generacion de datos sinteticos o aumentacion: puede usarse como modelo generador en pipelines de destilacion o aumentacion de datasets en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- En cuantizacion de 8 bits: alrededor de 1,3 GB; en 4 bits: alrededor de 0,7-0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (RTX 3050, RTX 4060, T4); para cuantizacion 4 bits basta con 2 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama, LM Studio (previa conversion a GGUF).
- Latencia y throughput estimados: no disponibles; por tamano, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT | 1,2B | no disponible (base: 131.072) | Apache 2.0 | Hugging Face (0 descargas) |
| Llama-3.2-1B-Instruct (Meta) | 1,2B | 131.072 | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, muy popular |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | Hugging Face |

No hay datos de rendimiento comparativo disponibles para este ajuste concreto. Frente al modelo base Llama-3.2-1B-Instruct, la principal diferencia es el ajuste SFT sobre un dataset especifico (presumiblemente MuSiQue), pero sin evaluaciones publicadas no puede afirmarse una mejora medible.

## Limitaciones y advertencias

- Model card extremadamente escasa: no documenta dataset, hiperparametros, numero de tokens ni evaluaciones; dificil de auditar para uso en produccion.
- Riesgo alto de alucinacion, inherente a modelos de 1B parametros y agravado por la falta de evaluaciones.
- Sesgos desconocidos: no se ha documentado el dataset de ajuste ni su composicion, por lo que no puede evaluarse el sesgo introducido.
- Solo ingles: no se declara soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Contexto efectivo posiblemente limitado a 2K tokens segun el nombre del modelo, aunque no confirmado; esto restringe conversaciones largas y documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia de comunidad; conviene verificar la compatibilidad de ambas.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion externa.
- No recomendado para tareas que requieran razonamiento complejo, codigo en produccion o matematicas avanzadas sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- Hugging Face TRL: https://github.com/huggingface/trl
- Dataset MuSiQue (referencia, no confirmado como dataset de entrenamiento): https://huggingface.co/datasets/dgslibisey/MuSiQue
