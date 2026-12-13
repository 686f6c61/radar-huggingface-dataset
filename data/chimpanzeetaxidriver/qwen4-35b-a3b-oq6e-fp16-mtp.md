# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-fp16-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ de oMLX v0.8.6rc1, que aplica cuantizacion de precision mixta con un promedio efectivo de 6,984 bits por peso sobre el checkpoint completo. El modelo conserva el pipeline image-text-to-text del original, por lo que mantiene capacidades multimodales de entrada de imagen y salida de texto.

El checkpoint empaqueta 56.823 millones de parametros logicos distribuidos entre el modelo de lenguaje (35,038B), una tabla de embeddings N-gram (20,480B), un codificador de vision (0,447B) y una cabeza MTP (multi-token prediction, 0,859B). El almacenamiento total asciende a 49,61 GB (46,203 GiB), de los cuales aproximadamente dos tercios corresponden al modelo de lenguaje y un tercio a la tabla N-gram, que se guarda en 6 bits afines con grupo 32.

La relevancia de esta ficha radica en que permite ejecutar en hardware Apple Silicon un modelo de ~35B de parametros con cuantizacion agresiva pero selectiva (capas sensibles en 8 bits o FP16, resto en 6 bits), manteniendo la cabeza MTP para decodificacion especulativa. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la model card del checkpoint no detalla los terminos de la cuantizacion en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con vision encoder y cabeza MTP; formato MLX |
| Parametros totales | 56.823.261.843 (logicos, incluyendo N-gram embedding) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128 y 64, FP16, FP32, N-gram affine 6-bit grupo 32; promedio efectivo 6,984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con modulo de vision, segun se deduce de los tags `qwen4_moe` y del pipeline `image-text-to-text`. El checkpoint cuantizado conserva esa estructura y anade una cabeza MTP (multi-token prediction) de 0,859B de parametros, que en la practica habilita decodificacion especulativa: el modelo predice varios tokens por paso y un verificador los acepta o rechaza, reduciendo latencia en inferencia autoregresiva.

La cuantizacion oQ aplicada es de precision mixta y selectiva: el 58,1% de los pesos logicos (33,018B) se guarda en affine 6-bit grupo 64 (6,50 bits/peso efectivos), el 36,0% (20,480B) corresponde a la tabla N-gram en affine 6-bit grupo 32 (7,00 bits/peso), y el resto se reparte entre 8-bit (2,855B), FP16 (0,023B) y FP32 (0,447B, probablemente normas y sesgos). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO; la model card del checkpoint solo documenta el proceso de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de ~35B, por lo que se espera capacidad de razonamiento multi-paso, aunque no hay benchmarks publicados en la informacion disponible.
- Entrada multimodal: pipeline `image-text-to-text`, con codificador de vision de 0,447B de parametros integrado en el checkpoint.
- Prediccion multi-token (MTP): cabeza dedicada de 0,859B que permite decodificacion especulativa y mayor throughput.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno en la ficha de Hugging Face).
- Modo thinking: no disponible.
- Ejecucion en Apple Silicon: formato MLX nativo, optimizado para GPU unificada de chips M-series.

## Casos de uso

- Inferencia local en Mac con GPU unificada: el checkpoint en MLX permite ejecutar un modelo de ~35B en equipos Apple Silicon con 64 GB o 128 GB de memoria unificada, algo inviable con pesos FP16 (que requeririan ~70 GB solo para el LM). Adecuado para desarrolladores que quieren un LLM grande sin depender de la nube.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de captioning, respuesta a preguntas sobre documentos escaneados o analisis de capturas, todo en local.
- Decodificacion especulativa en produccion: la cabeza MTP incluida permite acelerar la generacion token a token en pipelines MLX, reduciendo latencia en tareas de chat o generacion larga.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de oQ 6-bit frente al modelo base en tareas concretas (razonamiento, codigo, vision).
- Fine-tuning ligero o LoRA sobre MLX: el formato safetensors y la estructura MLX facilitan adaptaciones con herramientas del ecosistema Apple (mlx-lm, mlx-examples) para dominios especificos.
- Despliegue en estaciones de trabajo con memoria unificada: estudios de caso y entornos de investigación que necesiten un modelo multimodal de ~35B sin GPU dedicada, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: ~46,2 GiB para los pesos cuantizados; con overhead de KV cache y activaciones, se recomienda al menos 64 GB de memoria unificada para contextos moderados.
- GPU recomendadas: Apple Silicon M2 Ultra, M3 Max (48 GB o superior), M3 Ultra y M4 Max con 64 GB o mas. No es un checkpoint pensado para GPUs NVIDIA (formato MLX).
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 64 GB o superior; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-lm, mlx-examples, oMLX (herramienta de cuantizacion); no compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles; la presencia de la cabeza MTP sugiere mejoras frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-fp16-mtp (este) | 56,8B logicos (35B LM + 20,5B N-gram) | no disponible | MLX safetensors, 6,98 bits/peso | apache-2.0 | Hugging Face, 159 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE) | no disponible | safetensors FP/BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones MLX del mismo base | ~35B | no disponible | MLX 4-bit / 8-bit | segun autor | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables con cifras verificables en la informacion proporcionada; la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion a 6 bits puede degradar el rendimiento en tareas sensibles (matematicas, codigo, razonamiento profundo) frente al modelo base en BF16; no se aportan mediciones.
- El checkpoint esta en formato MLX y solo es utilizable en Apple Silicon; no es portable a CUDA sin conversion.
- La tabla N-gram de 20,5B de parametros representa el 36% de los pesos y esta cuantizada a 6 bits con grupo 32; su impacto en calidad no esta documentado.
- No se especifican los idiomas soportados ni el contexto maximo, lo que impide garantizar comportamiento multilingue o ventanas largas.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La model card advierte de que el checkpoint se re-cuantizo el 2026-12-12 con oMLX v0.8.6rc1; copias anteriores pueden diferir.
- Aunque la licencia del base es Apache 2.0, la ficha del checkpoint no detalla condiciones adicionales del autor de la cuantizacion; conviene verificar antes de uso comercial.
- Solo 1 like y 159 descargas: comunidad muy reducida, sin validacion independiente de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
