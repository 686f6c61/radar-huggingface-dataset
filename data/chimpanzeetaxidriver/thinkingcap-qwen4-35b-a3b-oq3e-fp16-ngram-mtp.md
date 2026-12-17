# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp es un checkpoint cuantizado con la herramienta oQ (oMLX v0.8.6rc2) a partir de un modelo de arquitectura `qwen4_moe` de 35B parametros totales y 3B activos, segun la nomenclatura del identificador. El autor del repositorio es `chimpanzeetaxidriver` y la libreria declarada es MLX, lo que orienta su uso a hardware Apple Silicon.

El checkpoint combina cuantizacion de precision mixta (predominantemente affine 3-bit con grupo 64, mas capas en 4, 5, 6 y 8 bits) con una tabla de embeddings N-gram en FP16 de 20.480B de pesos logicos que domina el almacenamiento, y una cabeza MTP (multi-token prediction) de 0.859B. El resultado son 56.823B de pesos logicos almacenados en 59.915 GB (55.801 GiB), con una media efectiva de 8.435 bits/peso en el checkpoint completo y 4.172 bits/peso excluyendo la tabla N-gram.

Es relevante porque documenta una receta concreta de cuantizacion mixta para un MoE grande con cabeza especulativa MTP, un patron cada vez mas habitual para servir modelos de razonamiento en equipos de escritorio. No obstante, el repositorio no incluye model card con datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (`qwen4_moe`), con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 35.038B en el modelo de lenguaje; 56.823B incluyendo tabla N-gram, vision y cabeza MTP |
| Parametros activos | 3B (segun la nomenclatura del identificador; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 3/4/5/6-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors para MLX (`mlx`), cuantizacion `oq` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (`qwen4_moe`) con 35.038B de pesos logicos en el modelo de lenguaje y 3B activos segun el nombre del checkpoint. Ademas del cuerpo del LM, el checkpoint incluye un modulo de vision (0.447B, almacenado en FP32, 1.664 GiB), una cabeza MTP de 0.859B (0.458 GiB) para prediccion multi-token y una tabla de embeddings N-gram de 20.480B en FP16 (38.148 GiB), que constituye el 36,083% de los pesos logicos y el 68,4% del almacenamiento.

La distribucion de cuantizacion es mixta y asimetrica: 32.212B de pesos logicos (56,688%) en affine 3-bit grupo 64 (3,50 bits/peso efectivos), 1.086B en 4-bit, 0.385B en 5-bit, 0.677B en 6-bit, 0.129B en 8-bit grupo 128, 1.384B en 8-bit grupo 64, 20.504B en FP16 y 0.447B en FP32. La media efectiva es de 4.172 bits/peso excluyendo la tabla N-gram y 8.435 bits/peso sobre el checkpoint completo. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO; el proceso documentado es exclusivamente de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: el identificador `ThinkingCap` sugiere un modelo afinado para razonamiento con etiquetas think, aunque la model card no lo detalla.
- Codigo y matematicas: no disponible de forma explicita; se infiere del linaje Qwen4, sin datos confirmados.
- Vision: el checkpoint incluye un modulo de vision de 0.447B, por lo que cabe esperar capacidades multimodales de imagen a texto, no verificadas.
- Decodificacion especulativa: la cabeza MTP de 0.859B esta disenada para prediccion multi-token y aceleracion de decodificacion.
- Memoria N-gram: la tabla de embeddings N-gram de 20.480B en FP16 apunta a un mecanismo de recuperacion de secuencias o memorizacion de n-gramas, sin documentacion adicional.
- Tool calling y agentes: no disponible.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: al estar empaquetado en MLX con cuantizacion mixta de 3 bits en el grueso del LM, es adecuado para ejecutar un MoE de 35B en Mac con memoria unificada de 64 GB o mas, dejando el modelo de lenguaje en unos 16,7 GB.
- Decodificacion especulativa acelerada: la cabeza MTP incluida permite generar varios tokens por paso de verificacion, reduciendo la latencia en tareas de generacion larga como resumenes o redaccion.
- Experimentacion con cuantizacion de precision mixta: la tabla de distribucion de bits sirve como referencia reproducible para estudiar el impacto de asignar 3 bits al cuerpo y FP16 a modulos sensibles.
- Procesamiento multimodal local: el modulo de vision permite tareas de descripcion de imagenes o extraccion de informacion de documentos en un flujo totalmente local, siempre que el runtime MLX soporte la parte visual.
- Investigacion sobre memoria N-gram: la tabla de 20.480B permite estudiar mecanismos de recuperacion de n-gramas o memorizacion de dominio en un modelo de razonamiento.
- Evaluacion comparativa de checkpoints cuantizados: util como punto de partida para medir la degradacion de calidad de 3 bits frente al modelo original en tareas de razonamiento, aunque no se publican benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 59.915 GB (55.801 GiB) en disco para el checkpoint completo.
- VRAM o memoria unificada: aproximadamente 55,8 GiB solo para pesos; con overhead de runtime y cache KV se recomienda un minimo de 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con 64 GB o mas (M2 Ultra, M3 Ultra, M4 Max de 64/128 GB). No es un checkpoint pensado para CUDA: la libreria declarada es MLX.
- GPU de consumo: cabe en Mac de gama alta con memoria unificada; no cabe en GPUs de consumo de 24 GB por el tamano del checkpoint, aunque el modelo de lenguaje por si solo ocupa unos 16,7 GB.
- Despliegue: MLX y oMLX (oQ); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp | 35B LM (3B activos), 56,8B con N-gram | no disponible | no disponible | MLX safetensors (oQ) | Cuantizacion mixta 3-bit + MTP + N-gram |
| Modelo base Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | no disponible | Referencia de origen; no se dispone de ficha |
| Alternativas MoE de ~30B en MLX | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar la licencia del modelo base y del checkpoint.
- Cuantizacion agresiva: el 56,688% de los pesos logicos esta en 3 bits, lo que puede degradar tareas sensibles como matematicas o codigo; no hay evaluaciones publicadas.
- Tamano real del checkpoint: 59,9 GB, muy superior a lo que sugiere el nombre "35B", debido a la tabla N-gram en FP16 (38,1 GiB).
- Exclusivo de MLX: no es directamente portable a vLLM o llama.cpp sin conversion.
- Sin datos de contexto, idiomas ni benchmarks: imposible validar calidad o soporte multilingue.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de comunidad ni de validacion externa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones que lo cuantifiquen.
- La model card no documenta el modelo base exacto ni los datos de entrenamiento, lo que dificulta la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ3e-fp16-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
