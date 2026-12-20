# kemet-ai/atum-1-1.5b-a5

## Resumen

Atum 1 (1.5B-a5) es un modelo de lenguaje pequeno desarrollado por Kemet AI, disenado como asistente conversacional para la aplicacion Semi AI. Se trata de un fine-tuning con LoRA del modelo base Qwen 2.5 1.5B Instruct, entrenado sobre 714 ejemplos curados y posteriormente fusionado (merged) en el repositorio. El objetivo declarado por el autor es ofrecer respuestas cortas y directas, con honestidad sobre aquello que el modelo no puede verificar, en ingles y arabe saudita cotidiano.

Con 1.543.714.304 parametros totales y un tamano de repositorio de 3,1 GB en formato safetensors, el modelo se situa en la categoria de LLM de bolsillo apto para inferencia en GPU de consumo. Su relevancia practica radica en que el repositorio incluye el dataset (`dataset.jsonl`) y el script de entrenamiento (`train.py`), lo que permite reproducir el run completo: una propiedad poco frecuente en fine-tunes publicados.

La arquitectura subyacente es Qwen2 (tag `qwen2` en el Hub), por lo que hereda las caracteristicas del transformer decoder-only de Qwen 2.5 1.5B Instruct, aunque el autor no detalla en la model card las especificaciones tecnicas extendidas del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun tag del Hub) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del base Qwen 2.5 1.5B Instruct |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y arabe saudita cotidiano (segun el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen 2.5 1.5B Instruct, un transformer decoder-only de la familia Qwen2 con atencion causal estandar. Kemet AI aplica un fine-tuning con LoRA sobre 714 ejemplos curados y despues fusiona los adaptadores en los pesos base, produciendo el checkpoint publicado en safetensors. No se especifica en la model card el rango del LoRA, la tasa de aprendizaje, el numero de epocas ni la composicion detallada del dataset, mas alla de que los ejemplos estan orientados a respuestas cortas y directas en ingles y arabe saudita.

Como innovacion practica, el repositorio incluye `dataset.jsonl` y `train.py`, de modo que el proceso de entrenamiento es reproducible. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El prefijo "a5" en el nombre del modelo no se explica en la model card disponible.

## Capacidades

- Generacion de texto conversacional en ingles y arabe saudita cotidiano.
- Estilo de respuesta corta y directa, orientado a asistencia rapida.
- Comportamiento declarado de honestidad ante informacion que no puede verificar (el modelo indica que no puede comprobarlo en lugar de inventar).
- Capacidad multilingue limitada a los dos idiomas indicados por el autor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).
- No se documenta soporte de codigo ni matematicas mas alla de lo heredado del base Qwen 2.5 1.5B Instruct.

## Casos de uso

- Asistente conversacional de la app Semi AI: el modelo esta entrenado especificamente para este producto, con respuestas breves y tono directo, lo que encaja en interfaces de chat movil donde la latencia y la concision importan.
- Atencion al cliente en arabe saudita: al cubrir el dialecto cotidiano, puede gestionar consultas simples de usuarios araboparlantes en un contexto regional concreto.
- Clasificacion y respuestas rapidas en ingles: para tareas de FAQ, resumenes breves o respuestas de una o dos frases en aplicaciones ligeras.
- Prototipado de asistentes en GPU de consumo: con 1,5B parametros y pesos safetensors, es viable ejecutarlo en una RTX 4090 o incluso en GPUs con menos VRAM usando cuantizacion externa.
- Filtro de "no puedo verificarlo": el comportamiento honesto declarado lo hace util en escenarios donde se quiere que el asistente admita incertidumbre en lugar de alucinar, por ejemplo en consultas factuales sin acceso a fuentes.
- Base para nuevos fine-tunes reproducibles: al incluir `dataset.jsonl` y `train.py`, sirve como plantilla para experimentos de LoRA sobre Qwen 2.5 1.5B en otros dominios o dialectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo de pesos, mas overhead de KV cache y activaciones; en la practica entre 4 y 6 GB segun longitud de contexto y batch.
- VRAM estimada con cuantizacion de 8 bits: en torno a 2 GB de pesos; con cuantizacion de 4 bits (si se generara externamente con herramientas tipo llama.cpp), en torno a 1 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, siendo las consumer las mas razonables por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: al ser pesos safetensors de arquitectura Qwen2, es compatible con vLLM, TGI, Transformers, Ollama y llama.cpp (estos dos ultimos requiriendo conversion previa a GGUF, no publicada en el repo).
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atum 1 (1.5B-a5) | ~1,5B | no disponible | no disponible | Hugging Face (kemet-ai) | Fine-tune LoRA de Qwen 2.5 1.5B Instruct, 714 ejemplos, ingles y arabe saudita |
| Qwen 2.5 1.5B Instruct | ~1,5B | 32.768 tokens (segun el base) | Apache 2.0 (segun el base) | Hugging Face (Qwen) | Modelo base; capacidades generales mas amplias, sin especializacion en arabe saudita |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens (segun el base) | Llama 3.2 Community License | Hugging Face (Meta) | Alternativa de tamano similar con contexto mucho mayor y soporte multilingue amplio |

La comparativa se limita a modelos de la misma categoria (LLM de ~1-1,5B). Atum 1 destaca por su especializacion en arabe saudita y por la reproducibilidad del entrenamiento, pero carece de datos publicados de licencia y benchmarks, lo que dificulta una comparacion cuantitativa con Qwen 2.5 1.5B Instruct o Llama 3.2 1B Instruct.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un bloqueo potencial para produccion.
- Entrenado con solo 714 ejemplos: el fine-tune es muy pequeno, por lo que el riesgo de sobreajuste al estilo de Semi AI y de degradacion de capacidades generales del base es alto.
- Idiomas limitados: solo ingles y arabe saudita segun el autor; el rendimiento en otros idiomas o en arabe estandar (MSA) no esta documentado.
- Longitud de contexto no especificada en la model card; debe asumirse la del base Qwen 2.5 1.5B Instruct, pero sin confirmacion del autor.
- Riesgo de alulcinacion: aunque el autor declara honestidad ante lo no verificable, no hay evaluaciones que lo respalden.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al base ni frente a alternativas.
- Sin variantes cuantizadas publicadas: para desplegar en llama.cpp u Ollama hay que convertir los safetensors a GGUF manualmente.
- El prefijo "a5" del nombre no esta explicado; se desconoce si indica una version, un checkpoint intermedio o una configuracion concreta.
- El modelo no documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/kemet-ai/atum-1-1.5b-a5
- Repositorio con dataset y script de entrenamiento: incluidos en el propio repo de Hugging Face (`dataset.jsonl` y `train.py`)
- Modelo base: Qwen 2.5 1.5B Instruct (https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
