# kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit es una conversion al formato MLX de Apple de un fine-tune del modelo Qwen4-35B-A3B de Qwen, especializado en flujos de trabajo de programacion y depuracion de codigo. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con solo 3.000 millones activos por token, lo que permite una inferencia eficiente en hardware con memoria unificada. El fine-tune se ha realizado sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces mediante LoRA nativa en BF16 durante 1 epoca (r=32, alpha=32), fusionada posteriormente en los pesos base.

La version publicada por kane-mar es una conversion de formato: no se han reentrenado ni modificado pesos mas alla del merge LoRA del autor original. La cuantizacion aplicada es de 3 bits (group_size=64, mode=affine), con un promedio real de 3,505 bits por peso y un tamano de repositorio de 23 GB en safetensors MLX. La relevancia de esta variante radica en que, segun el autor, consigue cargar y generar en un Mac con 36 GB de memoria unificada (verificado en un M4 Max con 36 GB, con aproximadamente 9 GB de swap bajo carga), un espacio donde las variantes de 4 y 8 bits no caben.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (`qwen4_moe`), con atencion, GatedDeltaNet y experto compartido |
| Parametros totales | 35B (segun nombre y model card del base) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible de forma explicita; el autor recomienda una ventana modesta de 8k tokens para esta variante por presion de memoria |
| Tipos de cuantizacion | 3-bit MLX, `group_size=64`, `bits=3`, `mode=affine` (3,505 bits por peso efectivos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (layout multimodal `qwen4_moe`, solo texto, sin torre de vision) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del base Qwen/Qwen4-35B-A3B: 35.000 millones de parametros totales y 3.000 millones activos por token, combinando capas de atencion, bloques GatedDeltaNet y un experto compartido. Una particularidad destacada por el autor es la presencia de una tabla PLE de n-gramas de 20.500 millones de valores, que MLX carga de forma eager en memoria unificada (a diferencia de llama.cpp, que puede delegarla a RAM del sistema mediante `--ple`). Este detalle explica los requisitos de memoria relativamente altos pese a los 3B activos.

El fine-tune original se realizo durante 1 epoca con LoRA nativa en BF16 (r=32, alpha=32) sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, orientado a tareas de programacion y depuracion, y se fusiono en los pesos base antes de la conversion a MLX. La conversion realizada por kane-mar no altera los pesos: transforma la serializacion de safetensors BF16 a safetensors cuantizados MLX y aplica un paso de repack para la disposicion de mlx-vlm (renombrado de claves a `model.language_model.*` y `language_model.lm_head.*`, concatenado y troceado de las tablas PLE en 128 shards bajo `ngram_embedding.shards.*`, y separacion de `block_inject_weight`). No se documenta el uso de RLHF o DPO en la model card.

## Capacidades

- Generacion de texto y asistencia en tareas de programacion y depuracion, segun la especializacion declarada del fine-tune.
- Soporte de inferencia local en macOS mediante `mlx-lm` (API Python y servidor compatible con OpenAI) y carga directa en LM Studio.
- Compatibilidad con el pipeline `text-generation`.
- Razonamiento de codigo en formato conversacional y generacion de funciones a partir de prompts.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta capacidad multimodal activa: aunque el checkpoint usa el layout de pesos multimodal `qwen4_moe` y conserva los archivos `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`, el autor indica explicitamente que el modelo es solo texto y no incluye torre de vision.
- No se documentan capacidades de audio, vision ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Programacion asistida en local sobre Mac Apple Silicon: la variante de 3 bits esta disenada y verificada para cargar en 36 GB de memoria unificada, lo que permite generar y depurar codigo sin depender de servicios en la nube.
- Depuracion de errores en entornos de desarrollo local: el fine-tune se entreno con trazas de depuracion, por lo que puede usarse para analizar mensajes de error y proponer correcciones en un flujo de trabajo sin conexion.
- Autocompletado y generacion de funciones en editores integrados con `mlx-lm.server`, aprovechando la API compatible con OpenAI para conectar el modelo a herramientas existentes.
- Prototipado con LM Studio: al cargar el checkpoint directamente en LM Studio y suministrar los archivos de procesador, se puede usar en una interfaz grafica sin escribir codigo de integracion.
- Investigacion en memoria y despliegue MoE en Apple Silicon: el modelo es util para estudiar el comportamiento de la tabla PLE de n-gramas bajo carga eager en MLX y para comparar variantes de 3, 4 y 8 bits.
- Experimentos de cuantizacion: sirve para evaluar la degradacion de calidad entre la variante de 3 bits (23 GB, cabe en 36 GB con swap) y las de 4 bits (48 GB+) y 8 bits (64 GB+) sobre las mismas trazas de programacion.
- Docencia y demos de tecnicas de Distillation + LoRA merge + conversion MLX, ya que el repositorio de la variante de 4 bits incluye una receta reproducible (`BUILD.md`) del proceso completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para esta variante de 3 bits: ~36 GB de memoria unificada en Mac Apple Silicon; el autor indica que cabe "justo" y usa alrededor de 9 GB de swap bajo carga en un M4 Max de 36 GB.
- Comparativa de memoria por cuantizacion: 3-bit alrededor de 36 GB; 4-bit necesita 48 GB o mas; 8-bit necesita 64 GB o mas.
- Equipos verificados: Apple M4 Max con 36 GB de RAM unificada (carga y generacion extremo a extremo verificadas).
- GPU recomendadas: no se han documentado GPU dedicadas (NVIDIA/AMD); el formato MLX esta orientado a Apple Silicon.
- No cabe en GPU de consumo convencionales con 24 GB (p. ej. RTX 4090) en este formato, ya que la tabla PLE y el resto del modelo requieren del orden de 36 GB en MLX.
- Opciones de despliegue: `mlx-lm` (API Python `load`/`generate` y `mlx_lm.server` con endpoint compatible OpenAI) y LM Studio. Se requiere una version reciente de `mlx-lm` desde `main` que incluya el modulo de arquitectura `qwen4_exp`.
- Latencia y throughput: no disponibles. La model card solo documenta que el modelo carga y genera en M4 Max de 36 GB y recomienda una ventana de contexto modestas de 8k tokens para mantener un margen de memoria razonable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Memoria aproximada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit (este) | 35B totales, 3B activos | No especificado (se recomienda 8k) | 3-bit MLX safetensors | ~36 GB en Mac | Apache 2.0 | Hugging Face, LM Studio |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit | 35B totales, 3B activos | No especificado | 4-bit MLX safetensors | 48 GB+ | Apache 2.0 | Hugging Face (`kane-mar/...-MLX-4bit`) |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit | 35B totales, 3B activos | No especificado | 8-bit MLX safetensors | 64 GB+ | Apache 2.0 | Hugging Face (`kane-mar/...-MLX-8bit`) |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales, 3B activos | No especificado | GGUF | No especificado (llama.cpp permite offload de PLE con `--ple`) | Apache 2.0 | Hugging Face (`banyohavlusu23/...-GGUF`) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No especificado | Safetensors BF16 | No especificado | Apache 2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |

Comparativa de rendimiento: no disponible, ya que la model card no publica metricas de benchmarks para ninguna de las variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos ni composicion del dataset de entrenamiento mas alla del nombre DSFFGFG456/fable-5-coding-and-debugging-traces.
- Riesgo de alucinacion: inherente a modelos de generacion de codigo; no se publican evaluaciones de exactitud ni tasas de error. El uso en produccion requeriria evaluacion propia sobre tareas de codigo.
- Limitaciones de contexto: el autor recomienda una ventana de 8k tokens en esta variante de 3 bits para evitar presion de memoria excesiva; no se documenta la longitud de contexto nativa del modelo base.
- Comportamiento de memoria: la tabla PLE de n-gramas de 20.500 millones de valores se carga de forma eager en MLX, lo que explica un consumo cercano a 36 GB con swap de ~9 GB; en equipos de 32 GB o menos el modelo no cargara con seguridad.
- Idiomas: no disponibles en la model card; no se puede garantizar un rendimiento multilingue fuera del ingles/codigo.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero al ser un modelo derivado conviene verificar las condiciones del dataset de fine-tune (DSFFGFG456/fable-5-coding-and-debugging-traces), cuya licencia no se indica en la informacion disponible.
- Dependencias tecnicas: requiere `mlx-lm` desde `main` (no una version estable necesariamente) con el modulo `qwen4_exp`; en LM Studio se apoya en el motor MLX basado en `mlx-vlm`.
- No hay torre de vision pese a los archivos de procesador incluidos; no debe esperarse capacidad multimodal.
- Recuento de descargas y likes actuales: 191 descargas, 0 likes en el momento de la consulta; comunidad limitada y sin evaluaciones externas publicadas.
- El alcance del recuento de parametros no esta verificado por el autor de esta ficha; las cifras de 35B/3B provienen de la model card y del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit
- Variante 4-bit: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit
- Variante 8-bit: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit
- Fine-tune original GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Documentacion de build (receta reproducible): https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit/blob/main/BUILD.md
- LM Studio: https://lmstudio.ai
