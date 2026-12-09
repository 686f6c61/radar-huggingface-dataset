# ferrazzipietro/Llama-3.1-8B-Instruct-cpt-tesi_all_v2

## Resumen

`ferrazzipietro/Llama-3.1-8B-Instruct-cpt-tesi_all_v2` es un modelo derivado de Llama 3.1 8B Instruct, publicado por el usuario ferrazzipietro en Hugging Face. Por el nombre del repositorio ("cpt", "tesi") cabe inferir que se trata de un ajuste por continued pre-training (CPT) sobre el checkpoint instruct oficial de Meta, probablemente como parte de un trabajo de tesis. El modelo conserva el tamano de la familia base: 8.030.261.248 parametros almacenados en safetensors.

El modelo no dispone de model card publica con informacion sobre datos de entrenamiento, licencia, idiomas o pipeline. El repositorio unicamente expone los pesos en formato safetensors con la etiqueta `llama`, y el tamano del repositorio (48,2 GB) es coherente con un checkpoint completo en precision nativa (fp16/bf16), no con una version cuantizada.

Su relevancia practica es limitada: se trata de un experimento academico con 26 descargas y 0 likes, sin documentacion de evaluacion. Resulta util como referencia para estudiar el efecto del continued pre-training sobre un modelo instruct de 8B, pero no como modelo de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia Llama 3.1), segun tags del repo |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 3.1 soporta hasta 128k tokens; no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la licencia de Llama 3.1 de Meta no figura en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activaciones SwiGLU y normalizacion RMSNorm. El checkpoint base es el Instruct oficial de Meta, que incorpora ajuste supervisado y preferencia (RLHF/DPO) sobre el modelo preentrenado.

El autor ha aplicado continued pre-training (CPT) sobre ese checkpoint instruct, segun indica el sufijo `cpt` del nombre. No se especifica en el repositorio el volumen de tokens adicionales, la composicion del corpus, la receta de entrenamiento ni si se realizo un ajuste posterior de instrucciones tras el CPT. Tampoco hay informacion sobre hiperparametros, precision de entrenamiento o si se congelaron capas. El sufijo `tesi_all_v2` sugiere una segunda version de un experimento de tesis, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto y conversacion multi-turno: heredadas del checkpoint Instruct de Llama 3.1 8B, aunque el CPT puede haber alterado el comportamiento instruct original.
- Razonamiento y matematicas basicas: capacidades propias de la familia Llama 3.1 8B, no verificadas en este checkpoint.
- Generacion de codigo: esperable por herencia de la base, sin evaluacion publicada.
- Tool calling / function calling: Llama 3.1 8B Instruct soporta plantillas de tool use; no se confirma que este checkpoint las conserve tras el CPT.
- Capacidades multilingues: no disponibles; la base cubre principalmente ingles y varios idiomas europeos, pero no hay datos de este ajuste.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre continued pre-training: el modelo sirve como punto de comparacion frente al Llama 3.1 8B Instruct original para medir el efecto del CPT en tareas de dominio.
- Experimentos academicos de tesis: adecuado para reproducir o extender el trabajo descrito en el nombre del repositorio, siempre que se documenten las evaluaciones propias.
- Fine-tuning posterior en dominio especifico: el checkpoint puede usarse como inicializacion para LoRA o QLoRA sobre datos propios, dado su tamano manejable en una GPU de 24 GB con cuantizacion 4-bit.
- Generacion de texto offline en ingles: con llama.cpp y una cuantizacion GGUF derivada por el usuario, cabe en GPUs consumer de 8-16 GB, aunque sin garantias de calidad instruct.
- Base para evaluacion comparativa de checkpoints: util en pipelines de evaluacion interna que comparen variantes de Llama 3.1 8B.
- Prototipado de asistentes conversacionales: solo tras validar que el CPT no ha degradado la capacidad de seguir instrucciones y el formato de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache; se recomienda 24 GB o mas (RTX 4090, L40S, A10G 24 GB, A100 40 GB).
- VRAM en cuantizacion 8-bit: en torno a 9-10 GB; cabe en RTX 3080/4070/4080 de 12-16 GB.
- VRAM en cuantizacion 4-bit (GGUF Q4_K_M, AWQ): en torno a 5-6 GB; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y similares.
- Despliegue: vLLM o TGI para serving en fp16 con throughput alto; llama.cpp u Ollama para cuantizaciones GGUF en local; transformers + bitsandbytes para prototipos 8/4-bit.
- Latencia y throughput: no disponibles; dependen del hardware y del backend, sin datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ferrazzipietro/Llama-3.1-8B-Instruct-cpt-tesi_all_v2 | 8,03B | no disponible | no disponible | Hugging Face, 26 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k tokens | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32k tokens | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 128k tokens | Apache 2.0 (mayoria de casos) | Hugging Face |

La comparacion con los modelos oficiales es favorable a estos ultimos en documentacion, licencia clara y evaluaciones publicadas; el checkpoint de ferrazzipietro solo aporta valor si el CPT introduce una mejora medible en el dominio de la tesis, algo que no esta documentado.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos, licencia, idiomas ni evaluacion, lo que impide un uso responsable en produccion.
- Licencia no declarada: no se puede asumir que herede la Llama 3.1 Community License; es necesario contactar con el autor antes de cualquier uso comercial.
- Riesgo de degradacion instruct: el CPT sobre un checkpoint ya ajustado puede deteriorar el seguimiento de instrucciones, el formato de chat y el tool calling originales.
- Riesgo de alucinacion: inherente a los modelos de 8B; sin evaluacion especifica no se puede acotar.
- Sesgos: desconocidos, dado que no se documenta la composicion del corpus de CPT.
- Idiomas: no confirmados; el CPT podria haber desplazado el equilibrio multilingue de la base hacia el dominio del corpus usado.
- Repositorio de 48,2 GB: requiere espacio en disco considerable y descarga lenta; no hay versiones cuantizadas oficiales.
- Fecha de creacion futura (2026-12-03) en los metadatos: conviene verificar la integridad y procedencia del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ferrazzipietro/Llama-3.1-8B-Instruct-cpt-tesi_all_v2
- Modelo base de referencia: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Paper de Llama 3: https://arxiv.org/abs/2407.21783
