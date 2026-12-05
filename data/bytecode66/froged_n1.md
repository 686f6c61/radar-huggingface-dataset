# bytecode66/Froged_N1

## Resumen

Froged_N1 es un modelo de lenguaje de tipo transformer decoder-only derivado de Qwen2.5-0.5B-Instruct mediante fine-tuning QLoRA, publicado por el usuario bytecode66 bajo el identificador `bytecode66/Froged_N1`. El repositorio no es solo un conjunto de pesos: empaqueta un "NeuroN Engine" orientado a privacidad, con un fichero `privacy.json` como fuente unica de reglas, un dataset sanitizado de 1.000 ejemplos (900 de entrenamiento y 100 de validacion), scripts de validacion, construccion de dataset, entrenamiento y fusion de adaptadores, y utilidades de RAG.

El modelo resuelve un problema acotado: servir como base conversacional para un pipeline de datos con guardrails de privacidad centralizados, de modo que chat, dataset, entrenamiento y RAG lean las mismas reglas desde un unico punto. Por su tamano (630.167.424 parametros) y su contexto heredado de Qwen2.5, esta pensado para despliegues ligeros, entornos con recursos limitados y escenarios donde la trazabilidad de las reglas de privacidad importa mas que el rendimiento bruto.

Es relevante ahora como ejemplo de publicacion de "modelo + tooling" en Hugging Face: el autor no solo sube pesos, sino todo el flujo reproducible de QLoRA y un conjunto de artefactos de configuracion. Conviene tratarlo con cautela, ya que la model card esta mayoritariamente en indonesio, no documenta benchmarks ni idiomas soportados, y el propio autor advierte de que el indice RAG de 109.817 fragmentos referenciado no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-0.5B-Instruct, fine-tuning QLoRA) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de la base Qwen2.5, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (el repo incluye tag `gguf`, pero no se detallan variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) y tag `gguf` en el repo |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El autor aplica fine-tuning QLoRA sobre esa base con un dataset propio de 900 ejemplos de entrenamiento y 100 de evaluacion, generado a partir de un corpus fuente filtrado por `privacy.json`. El flujo documentado incluye `validate_dataset.py` (comprobacion de JSON, duplicados y terminos bloqueados), `build_full_dataset.py` (construccion y filtrado), `train_qlora.py` (entrenamiento con una epoca) y `merge_lora.py` (fusion del adaptador en el modelo base).

No se documentan el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento posterior. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La innovacion declarada es de proceso, no de arquitectura: centralizar las reglas de privacidad en un unico fichero `privacy.json` en modo publico `STRICT`, consumido por los componentes de chat, dataset, training y RAG, con `features/features.json` deliberadamente vacio para evitar duplicar la logica de privacidad.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de la base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,5B parametros.
- Generacion de codigo y matematicas sencillas, sin garantias de robustez en tareas complejas.
- Soporte de tool calling / function calling: no documentado en la model card; probablemente heredado de la base, pero no confirmado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; la model card esta en indonesio, pero no se declaran idiomas soportados.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.
- Integracion con un pipeline RAG con filtrado de resultados por `privacy.json` (codigo de consulta incluido, indice no incluido).

## Casos de uso

- Asistente conversacional con guardrails de privacidad: el modelo se usaria como capa de respuesta en un chat cuyo filtrado de entradas y salidas se delega en `privacy.json`, garantizando que las reglas no se dupliquen entre componentes.
- Prototipado rapido de pipelines QLoRA: los scripts `train_qlora.py` y `merge_lora.py` permiten reproducir el fine-tuning sobre una GPU NVIDIA con CUDA en una sola epoca, util para validar flujos antes de escalar a modelos mayores.
- Generacion aumentada por recuperacion (RAG) con filtrado estricto: el codigo de consulta incluido en `rag/` filtra los resultados contra `privacy.json`, adecuado para bases documentales donde ciertos terminos no deben aparecer en la respuesta.
- Despliegue en entornos con recursos limitados: con 630 millones de parametros, el modelo cabe en GPUs de consumo y en CPU con cuantizacion, lo que permite ejecutarlo en estaciones de trabajo sin aceleradores dedicados.
- Validacion y curado de datasets: `validate_dataset.py` y `build_full_dataset.py` sirven para auditar JSONL, detectar duplicados y bloquear terminos antes de incorporar datos a un entrenamiento.
- Base para experimentos academicos de privacidad en LLM: el diseno de fuente unica de reglas facilita estudiar como se propaga el filtrado a traves de chat, dataset, training y RAG en un sistema pequeno y reproducible.
- Chatbot de soporte interno con contexto acotado: para preguntas frecuentes y flujos guiados donde la latencia y el coste importan mas que la profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,7 GB para pesos; en 4 bits, alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano y permitiran lotes grandes o mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama si se generan pesos GGUF (el repo incluye el tag `gguf`, pero no se detallan las variantes), vLLM y TGI para servir en GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.
- Entrenamiento: el autor indica que el fine-tuning QLoRA requiere GPU NVIDIA con CUDA para ser practico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Froged_N1 | 630.167.424 | no disponible | Apache 2.0 | Hugging Face (250 descargas, 1 like) | Fine-tuning QLoRA de Qwen2.5-0.5B-Instruct con tooling de privacidad |
| Qwen2.5-0.5B-Instruct | 0,49B aprox. | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base; Froged_N1 hereda su arquitectura |
| Qwen2.5-1.5B-Instruct | 1,5B aprox. | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Alternativa de mayor capacidad dentro de la misma familia |
| SmolLM2-360M-Instruct | 360M aprox. | 8.192 tokens (segun documentacion de Hugging Face) | Apache 2.0 | Hugging Face | Alternativa de tamano comparable orientada a dispositivos |

Los datos de contexto y parametros de los modelos comparables provienen de su documentacion publica; los de Froged_N1 no estan confirmados en la model card. No hay benchmarks publicados de Froged_N1 que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos de su base y de los 900 ejemplos de fine-tuning, cuya composicion no se detalla.
- Riesgo de alucinacion elevado por el tamano reducido (0,5B) y por un entrenamiento de una sola epoca sobre un dataset pequeno.
- Longitud de contexto e idiomas soportados no estan declarados; no se debe asumir el contexto nativo de Qwen2.5 sin verificacion empirica.
- La model card esta mayoritariamente en indonesio y no incluye informacion de evaluacion, lo que dificulta la validacion previa a produccion.
- El indice RAG SQLite de 109.817 fragmentos referenciado no se incluye en el repo; el codigo de consulta existe, pero sin corpus no es funcional de serie.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que solo se usen datos y objetivos propios o explicitamente autorizados; la responsabilidad sobre el cumplimiento de privacidad recae en el usuario.
- El repo ocupa 29 GB, desproporcionado para un modelo de 630M parametros, lo que sugiere artefactos adicionales no documentados; conviene revisar el contenido antes de descargarlo completo.
- No hay garantias de soporte, mantenimiento ni actualizaciones; el numero de descargas (250) y likes (1) indica una adopcion muy baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytecode66/Froged_N1
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
