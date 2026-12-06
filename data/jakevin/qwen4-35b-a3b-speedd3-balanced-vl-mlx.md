# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX es una distribucion cuantizada del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Jakevin. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje, y esta version concreta aplica una receta de cuantizacion mixta bautizada como Speed-D3, optimizada para reducir el ancho de banda de memoria durante la decodificacion en hardware Apple Silicon mediante el framework MLX.

La innovacion principal de esta ficha es la receta de precision mixta: los expertos enrutados se cuantizan a 4 bits, las capas de atencion y el lm_head a 6 bits, las conexiones hiperbolicas y los embeddings a 8 bits, y la tabla n-gram PLE de 20B parametros a 3 bits, mientras que el codificador visual se mantiene integro en BF16. El resultado es un payload de safetensors de 30,5 GB (8 shards) que conserva la torre de vision completa, a diferencia de su hermano solo-texto.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE multimodal de gran tamano en equipos Apple con memoria unificada, ya que reduce el peso a la mitad aproximadamente respecto a los pesos BF16 originales y mantiene una perplejidad cercana a la referencia (7,43 frente a 7,26). No obstante, se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados del modelo base en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (qwen4_moe) |
| Parametros totales | 55.964.573.296 (55,96 mil millones) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 3, 4, 6 y 8 bits (mode=affine, group_size=64); vision tower en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 8 shards, 30,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con modulo de vision. La receta de cuantizacion Speed-D3 documentada en esta version detalla la asignacion de precision por componente: los expertos enrutados usan 4 bits con group_size=64 en modo affine; las proyecciones de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj), las proyecciones QSA (q/k/v/o_proj) y el lm_head usan 6 bits; las conexiones hiperbolicas (hc_*), las proyecciones in_proj_a/b de DeltaNet y embed_tokens usan 8 bits; los expertos compartidos usan 4 bits; y la tabla n-gram PLE de 20B parametros se comprime a 3 bits (8,96 GB frente a 11,52 GB en 4 bits). Los routers, normas, conv1d y el indexador QSA se mantienen en BF16/F32.

La torre de vision (model.vision_tower.*, 333 tensores) se conserva integra en BF16 sin cuantizar, lo que anade 0,89 GB respecto al repositorio hermano solo-texto. El modelo no incluye pesos MTP y no requiere trust_remote_code. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card de esta distribucion no los detalla.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y respuesta texto-imagen (pipeline image-text-to-text), con prompt multimodal mediante etiquetas vision_start, image_pad y vision_end.
- Procesamiento conjunto de imagen y texto en el mismo contexto.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con mlx-lm estandar en modo solo-texto (ignora la torre de vision) y con la version mlx-lm#2141 para entrada multimodal.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Modo thinking o razonamiento extendido: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripcion de imagenes en local sobre Apple Silicon: el modelo acepta una imagen y un prompt multimodal y genera una descripcion textual, adecuado para prototipos de vision por computador sin depender de la nube.
- Asistente conversacional multimodal en escritorio: gracias a la ventana de contexto del modelo base (no confirmada en esta ficha) y a la torre de vision en BF16, puede mantener dialogos con referencias a imagenes adjuntas.
- Analisis de documentos con capturas o diagramas: combinacion de texto e imagen en un mismo prompt para extraer informacion de figuras tecnicas o pantallazos.
- Evaluacion de modelos MoE multimodal en hardware de consumo: util para investigadores que quieran medir el impacto de la cuantizacion mixta frente a los pesos BF16 originales.
- Desarrollo y depuracion de pipelines MLX: el repositorio sirve como referencia de una receta de cuantizacion por capas reproducible con group_size=64.
- Procesamiento de texto en ingles y chino: tareas de generacion y resumen en ambos idiomas con el modelo cargado en modo solo-texto mediante mlx-lm estandar.
- Prototipado de agentes con vision: base para experimentos de razonamiento multi-paso sobre imagenes, siempre que se valide previamente el soporte de tool calling.

## Benchmarks y rendimiento

La model card reporta mediciones propias en un Apple M4 Pro, no benchmarks estandar de MMLU o HumanEval. Los resultados comparan los pesos cuantizados con los logits de referencia del modelo original.

| Metrica | Valor |
|---|---|
| Payload de safetensors | 30,503 GB (8 shards) |
| Bytes activos por token (decodificacion texto) | 2555,7 MB |
| Perplejidad (WikiText-2, chunks 0-19) | 7,4288 |
| Perplejidad de referencia | 7,2608 |
| KL medio frente a referencia | 0,097781 |
| Coincidencia Top-1 | 87,71% |
| Prefill (512 tokens de texto) | 656,37 tok/s |
| Decodificacion (128 tokens de texto) | 43,67 tok/s |
| Verificacion VL: carga estricta | 8,81 s |
| Verificacion VL: prompt (232 tokens) | 240,98 tok/s |
| Verificacion VL: decodificacion | 53,12 tok/s |
| Memoria MLX maxima (VL) | 31,431 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: en torno a 31,4 GB de memoria MLX maxima para inferencia multimodal, segun la medicion reportada en M4 Pro.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (M4 Pro validado); se desconoce el comportamiento en M1/M2/M3 y en GPUs NVIDIA.
- Cabe en GPU de consumo: si, en configuraciones Apple Silicon de 32 GB o mas; no hay datos para RTX 4090 u otras GPUs de consumo con 24 GB, que probablemente no sean suficientes para el payload de 30,5 GB.
- Opciones de despliegue: mlx-lm estandar (solo texto) y mlx-lm#2141 (imagen y texto). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 656,37 tok/s y decodificacion de 43,67 tok/s en texto; 240,98 tok/s de prompt y 53,12 tok/s de decodificacion en multimodal, medidos en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | 55,96B totales | No disponible | Apache-2.0 | Safetensors MLX | Vision en BF16, cuantizacion mixta 3-8 bits |
| Qwen4-35B-A3B-SpeedD3-Balanced-MLX (hermano) | 55,96B totales | No disponible | Apache-2.0 | Safetensors MLX | Solo texto, sin torre de vision, ~0,89 GB menos |
| Qwen/Qwen4-35B-A3B (base) | 55,96B totales | No disponible | Apache-2.0 | Safetensors BF16 | Pesos originales sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- Repositorio con cero descargas y cero likes: no ha sido validado por la comunidad y carece de pruebas independientes.
- La perplejidad cuantizada (7,4288) es superior a la de referencia (7,2608), con una coincidencia Top-1 del 87,71%, lo que implica una degradacion medible respecto a los pesos BF16.
- El uso multimodal requiere instalar una version especifica de mlx-lm (PR #2141); con mlx-lm estandar la torre de vision se ignora y el modelo funciona solo como texto.
- No incluye pesos MTP, lo que puede limitar tecnicas de decodificacion especulativa.
- Requiere hardware Apple Silicon con memoria unificada abundante (medido con 31,4 GB de pico en M4 Pro).
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de vision si la imagen no se procesa correctamente.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones de la receta de cuantizacion.
- No hay datos sobre sesgos conocidos ni sobre el comportamiento en idiomas distintos del ingles y el chino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Repositorio hermano solo-texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm para soporte multimodal: https://github.com/ml-explore/mlx-lm/pull/2141
