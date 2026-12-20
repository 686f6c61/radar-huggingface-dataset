# Lancer1911/Qwen4-35B-A3B-oQ8e-Q6ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-Q6ngram-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B de Qwen, preparado por el usuario Lancer1911. Se trata de una variante de precisión mixta que combina un backbone de lenguaje cuantizado a 8 bits (oQ8e) con una tabla de n-gramas (Engram) cuantizada a 6 bits, manteniendo el codificador de visión y la cabeza MTP (multi-token prediction) del checkpoint original. El modelo base es un MoE de 35B parámetros totales con 3B activos, orientado a tareas de image-text-to-text en inglés y chino.

Este pack existe para completar una comparativa 2×2 entre precisión del backbone (6 vs 8 bits) y precisión de la tabla de n-gramas (6 vs 8 bits). No se reposiciona como una mejora de calidad: la tabla de 6 bits es más barata en memoria (17,9 GB frente a 23,0 GB) pero menos precisa. El checkpoint completo ocupa 56,93 GB (53,02 GiB) con una media efectiva de 8,016 bits por peso. Es relevante porque permite ejecutar un MoE de 35B con contexto largo en equipos Apple Silicon de memoria unificada alta (96 GB o más), a costa de sacrificar algo de fidelidad en la recuperación de n-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con backbone transformer, codificador de visión y cabeza MTP |
| Parametros totales | 35B (según el nombre del modelo base); tabla de n-gramas de 20,5B parámetros |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ: backbone 8 bits (oQ8e), tabla n-gram 6 bits (oQ6e), group_size 32, cuantización afín |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards + ngram-q6.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parámetros totales y 3B activos por token. Esta variante conserva el backbone, el codificador de visión y la cabeza MTP copiados byte a byte del checkpoint `mlx-community/Qwen4-35B-A3B-oQ8e-mtp`, y sustituye la tabla de n-gramas (Engram) de 8 bits (23,04 GB) por la de 6 bits (17,92 GB) proveniente de `mlx-community/Qwen4-35B-A3B-oQ6e-mtp`. No se recuantizaron pesos: los tensores del backbone se copiaron como bytes crudos y solo se editaron 256 entradas de `config.json` (bits 8 → 6 en 128 shards de n-gramas, manteniendo group_size 32).

La tabla de n-gramas ocupa el 36% de los pesos del checkpoint, por lo que su anchura de bits afecta notablemente al tamaño y de forma medible a la fidelidad de la recuperación, mientras que la velocidad de decodificación apenas debería verse afectada. La cuantización de la tabla es afín estándar de oQ6e (`bits: 6`, `group_size: 32`), no un Q6_K de GGUF. El checkpoint se construyó el 2026-12-15/16 sobre un Mac Studio con Apple M2 Max (38-core GPU, 96 GB unificados), macOS 27.0.1, oMLX 0.8.5 y MLX 0.32.5, con un tiempo de construcción de 57 s. Las revisiones fuente son `a6ecad024f22` (oQ8e) y `d60cd0314fde` (oQ6e), ambas del 2026-12-07.

## Capacidades

- Generación de texto y razonamiento multi-paso (verificado con un problema de pollos y conejos: 35 cabezas, 94 patas → 23 pollos, 12 conejos, con razonamiento coherente).
- Procesamiento image-text-to-text: el checkpoint incluye el codificador de visión del modelo base.
- Decodificación especulativa mediante la cabeza MTP (multi-token prediction) incluida en el checkpoint.
- Capacidades multilingües limitadas a inglés y chino.
- Recuperación de n-gramas (Engram) para memoria de secuencias largas, con precisión reducida a 6 bits en esta variante.
- Compatible con `trust_remote_code` en oMLX; requiere `xgrammar` en el entorno virtual para `tokenization_qwen4.py`.
- Soporte opcional de SSD N-gram Offload (`qwen4_ple_ssd_offload`) para reducir pesos residentes a ~39,0 GB.
- Tool calling / function calling y soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Comparativa controlada de cuantización: este pack permite aislar el efecto de bajar la tabla de n-gramas de 8 a 6 bits manteniendo el backbone en 8 bits, útil para investigadores que estudian el compromiso memoria/fidelidad en modelos MoE con Engram.
- Inferencia local en Apple Silicon de gama alta: con 56,93 GB de pesos cabe en un Mac Studio de 96 GB (aunque el equipo queda casi lleno), permitiendo ejecutar un MoE de 35B sin GPU dedicada.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite medir el impacto del MTP en throughput (se midió 64,7 tok/s en un prompt de 46 tokens con 243 tokens de salida, MTP activado; es una comprobación puntual, no un benchmark controlado).
- Tareas image-text-to-text en inglés y chino: el codificador de visión del modelo base permite describir imágenes, responder preguntas visuales y extraer información de documentos.
- Escenarios con memoria muy ajustada: combinado con SSD N-gram Offload, los pesos residentes bajan a ~39,0 GB, adecuado para equipos de 64 GB que necesitan contexto largo a costa de lecturas SSD por token.
- Reproducción de experimentos de cuantización MLX: el pack documenta exactamente los cambios de configuración (256 ediciones de `bits`) y las revisiones fuente, facilitando la replicación de la comparativa 2×2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una prueba de humo: problema de pollos y conejos resuelto correctamente (23 pollos, 12 conejos) y una medición puntual de 64,7 tok/s de generación con MTP activado sobre un prompt de 46 tokens y 243 tokens de salida. La model card menciona un "Evaluation Report" con una comparativa emparejada frente al pack oQ6e + Q8 n-gram, pero los resultados no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 56,93 GB (53,02 GiB) de pesos en memoria tras la carga; sin swap en un equipo de 96 GB.
- Con SSD N-gram Offload: ~39,0 GB residentes, con lecturas SSD por token.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (verificado en Mac Studio M2 Max, 38-core GPU). No hay datos de ejecución en GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, específico de Apple Silicon.
- Cabe en consumer GPU: no en GPUs de consumo NVIDIA por el formato MLX; en Apple Silicon de 96 GB sí, aunque el equipo queda casi lleno (95 GB usados / 60 GB wired en la verificación).
- Opciones de despliegue: oMLX 0.8.5 con MLX 0.32.5 (verificado), con `trust_remote_code` activado y `xgrammar` instalado en el entorno virtual. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están soportados por el formato MLX.
- Latencia y throughput: 64,7 tok/s de generación en la prueba de humo (MTP activado, M2 Max 38-core GPU); no es un benchmark controlado.

## Comparativa con modelos similares

| Modelo | Backbone | Tabla n-gram | Tamano checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oQ6e | 6 bits | 6 bits | 48,7 GB | apache-2.0 | mlx-community |
| oQ8e | 8 bits | 8 bits | 62,1 GB | apache-2.0 | mlx-community |
| oQ6e-Q8ngram | 6 bits | 8 bits | 53,8 GB | apache-2.0 | Lancer1911 |
| oQ8e-Q6ngram (este) | 8 bits | 6 bits | 56,93 GB | apache-2.0 | Lancer1911 |

Frente al oQ8e, este pack ahorra 5,12 GB (8,2% del checkpoint) a costa de una tabla de n-gramas menos precisa. Frente al oQ6e-Q8ngram, es el espejo: backbone más preciso, tabla menos precisa, y 3,13 GB más grande. El oQ6e-Q8ngram existente se construyó con las subidas del 2026-12-04, por lo que su cabeza MTP es una revisión anterior; para una comparativa estrictamente controlada hay que alinear revisiones o comparar contra el oQ8e actual.

## Limitaciones y advertencias

- Derivado ensamblado a mano: no lo produce el pipeline oQ de oMLX como una unidad; un verificador de integridad estricto podría rechazarlo.
- No es una mejora de calidad: la tabla de n-gramas baja de 8 a 6 bits, por lo que se espera calidad igual o ligeramente peor que oQ8e, con 5,12 GB menos de RAM.
- Tamaño elevado: 56,9 GB dejan un equipo de 96 GB casi lleno tras la carga; para contexto de 128k o superior conviene usar SSD n-gram offload.
- Requiere `trust_remote_code` y `xgrammar` en el entorno virtual de oMLX, lo que implica ejecutar código personalizado del modelo.
- Formato MLX: no es portable a runtimes de GPU NVIDIA ni a GGUF; la cuantización de la tabla es afín oQ6e, no Q6_K de GGUF.
- Idiomas limitados a inglés y chino.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Longitud de contexto máxima: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad y portabilidad descritas aplican igualmente en producción.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Lancer1911/Qwen4-35B-A3B-oQ8e-Q6ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack espejo oQ6e-Q8ngram: https://huggingface.co/Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp
- Backbone oQ8e (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Tabla n-gram oQ6e (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
