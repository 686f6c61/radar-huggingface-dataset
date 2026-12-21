# k3dani/Qwen4-35B-A3B-hu-MLX-4bit

## Resumen

Qwen4-35B-A3B-hu-MLX-4bit es una cuantización MLX de 4 bits del ajuste fino en húngaro k3dani/Qwen4-35B-A3B-hu-FP8 (v2), derivado a su vez de Qwen/Qwen4-35B-A3B. Lo publica un equipo independiente (usuario k3dani) y no es un lanzamiento oficial de Qwen ni está respaldado por el equipo de Qwen ni por Apple. Está pensado para ejecutarse en Apple Silicon mediante mlx-vlm y para tareas de image-text-to-text con foco en húngaro e inglés.

El modelo es un MoE (mixture of experts) con 35B parámetros totales y 3B activos, según el identificador, e incluye torre de visión y una arquitectura híbrida con atención, Gated DeltaNet y proyecciones hyper-connection. La receta de cuantización es deliberadamente mixta: los expertos enrutados y la tabla de embeddings n-gram van a 4 bits (grupo 64), mientras que el resto de capas cuantizables (atención, Gated DeltaNet, expertos compartidos, gates, embeddings y lm_head) se mantienen a 8 bits, lo que reduce la pérdida frente a la receta por defecto de 4 bits a costa de unos 2 GB extra.

Su relevancia radica en que documenta con mediciones propias (bits por carácter, NLL frente al modelo FP8) por qué la cuantización por defecto de mlx-vlm degrada el húngaro entre un 6 % y un 9 %, y demuestra que una receta selectiva lo reduce a menos del 1 % con un tamaño de repo de 33,6 GB. Es un artefacto de investigación orientado a Apple Silicon, con 48 descargas y sin likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: atención + Gated DeltaNet + hyper-connection projections; incluye torre de visión |
| Parámetros totales | 35B (según identificador; recuento sin verificar) |
| Parámetros activos | 3B (según identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: 4-bit affine (grupo 64) en expertos enrutados y tabla n-gram; 8-bit affine (grupo 64) en el resto de capas cuantizables; torre de visión en BF16 sin cuantizar |
| Idiomas soportados | húngaro (hu), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 32 GiB / 33,6 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, según el identificador del repositorio. La model card describe una arquitectura híbrida que combina capas de atención con Gated DeltaNet, proyecciones hyper-connection, expertos enrutados (40 capas × 256 expertos con gate/up/down), expertos compartidos y una tabla de embeddings n-gram (PLE). Incluye además una torre de visión para la tarea image-text-to-text y un MTP draft head que no se incluye en esta conversión.

El origen es el checkpoint FP8 v2 k3dani/Qwen4-35B-A3B-hu-FP8, con los pesos FP8 desquantizados a BF16, el LoRA húngaro ya fusionado y el arreglo de `lm_head` aplicado. La conversión se hizo con mlx-vlm 0.8.5 usando un predicado de cuantización personalizado: los expertos enrutados (`.switch_mlp.`) y la tabla n-gram (`ngram_embedding.shards.`) se cuantizan a 4 bits con grupo 64, y el resto de módulos cuantizables a 8 bits con grupo 64. La torre de visión queda en BF16 sin cuantizar y sin probar. También se eliminaron las entradas `auto_map` y los archivos Python de tokenizer/video processor para evitar dependencias de `tiktoken.model` que el checkpoint no incluye; el tokenizer carga desde `tokenizer.json` y, según el autor, produce los mismos token ids que el original en 400 documentos de prueba.

El autor probó además un AWQ propio consciente de MoE sobre los expertos enrutados (escalas por canal plegadas en la norma hyper-connection y en las proyecciones up de los expertos, calibrado con texto húngaro e inglés), pero la diferencia quedó por debajo de la variación entre conjuntos de prueba, por lo que no se incluye en esta versión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste húngaro.

## Capacidades

- Generación de texto conversacional en húngaro e inglés, con plantilla de chat que soporta modo thinking activado y desactivado (etiquetas think).
- Procesamiento image-text-to-text: el pipeline declarado es image-text-to-text y la torre de visión está presente, aunque sin cuantizar y sin probar en esta build.
- Razonamiento multi-paso mediante el modo thinking del chat template.
- Escritura en húngaro fluido: en una prueba de humo (carta a proveedor, explicación de nómina, thinking off) el autor reporta respuestas fluidas sin caracteres chinos.
- Extracción de información y respuestas de negocio en húngaro (conjuntos de evaluación de respuestas comerciales cotidianas y de ámbito jurídico).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de audio.

## Casos de uso

- Atención al cliente en húngaro: el modelo está ajustado sobre respuestas comerciales cotidianas en húngaro (conjunto de 200 respuestas held-out) y mantiene fluidez sin deriva a otros alfabetos, lo que lo hace adecuado para conversaciones multi-turno en soporte de pymes húngaras.
- Redacción de correspondencia comercial: la prueba de humo del autor incluye una carta a proveedor con resultados fluidos; puede usarse para generar borradores de correos, cartas y comunicaciones internas en húngaro.
- Documentación jurídica y administrativa: el conjunto de evaluación de negocio y legal húngaro es aproximadamente un 45 % legislación, lo que indica que el ajuste cubre ese dominio; útil para resúmenes y explicaciones de normativa.
- Explicación de nóminas y conceptos laborales: la prueba de humo incluye una explicación de nómina en húngaro, escenario típico de RRHH y gestoría.
- Asistente local en Apple Silicon: al ser una conversión MLX de 32 GiB, se puede ejecutar en un Mac con 64 GB de memoria unificada (un tester externo reportó 52 token/s en un M3 Max con 64 GB usando el código de la model card sin cambios).
- Investigación sobre cuantización de MoE: el repositorio documenta la receta de cuantización mixta y las mediciones de bits por carácter, por lo que sirve como referencia reproducible para estudiar el impacto de la cuantización selectiva en modelos MoE multilingües.
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text y la torre de visión está incluida en BF16, aunque el autor indica que no está probada; su uso en producción requeriría validación previa.

## Benchmarks y rendimiento

El autor publica mediciones de bits por carácter (menor es mejor) y la pérdida en NLL total frente al modelo FP8 de referencia, sobre los primeros documentos de sus conjuntos de prueba, con los mismos documentos y recuentos de tokens por fila. Todas las ejecuciones se hicieron en una NVIDIA GB10 con MLX 0.32.5 (backend CUDA); las filas FP8 y NVFP4 son de vLLM.

| Modelo | Tamaño | Wikipedia húngara (30 docs, 28.064 tokens) | Respuestas comerciales húngaras (40 docs, 9.689 tokens) | Negocio y legal húngaro (30 docs, 19.257 tokens) | Wikipedia inglesa (20 docs, 13.011 tokens) |
|---|---:|---:|---:|---:|---:|
| v2 FP8 (referencia) | 60 GB | 0,8523 | 0,8815 | 0,8151 | 0,6451 |
| NVFP4 del autor | 46,9 GB | +0,47 % | +0,57 % | +0,35 % | no disponible |
| MLX 8-bit (no publicado) | 56 GiB | −0,01 % | no disponible | no disponible | no disponible |
| **Este modelo** | **32 GiB** | **+0,88 %** | **+0,59 %** | **+0,56 %** | **+0,54 %** |
| Igual con MoE-AWQ (no publicado) | 32 GiB | +0,80 % | +0,82 % | +0,54 % | +0,43 % |
| Receta MLX 4-bit por defecto (no publicado) | 30 GiB | +6,35 % | +9,20 % | +6,95 % | +6,35 % |
| 4-bit por defecto con tabla n-gram a 8 bits (no publicado) | 40 GiB | +6,36 % | +8,09 % | +6,87 % | +6,06 % |

No se midieron en esta build el juicio ciego de escritura, las pruebas legales y de RAG ni la extracción de facturas. En la prueba de humo en la GB10 se reportaron unos 30 tokens por segundo; en Mac, un tester externo reportó 52 token/s en un M3 Max de 64 GB.

## Requisitos de hardware

- VRAM/memoria: 32 GiB de pesos (repo de 33,6 GB). Con overhead de ejecución, se recomienda al menos 40 GB de memoria unificada en Apple Silicon; el tester externo lo ejecutó en un M3 Max de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M3 Max 64 GB verificado por un tercero). El autor midió en una NVIDIA GB10 (DGX Spark) con el backend CUDA de MLX.
- Cabe en GPU de consumo: no hay datos de ejecución en GPU de consumo NVIDIA; el formato MLX está orientado a Apple Silicon. No se dispone de datos para RTX 4090.
- Opciones de despliegue: mlx-vlm 0.8.5 (probado), biblioteca mlx. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: 52 token/s en M3 Max 64 GB (tester externo, código sin cambios); unos 30 token/s en NVIDIA GB10 (prueba de humo del autor).
- Nota: el recuento de parámetros del identificador no está verificado y no debe usarse para inferir el tamaño de pesos ni la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-MLX-4bit (este) | 35B totales / 3B activos (sin verificar) | no disponible | 32 GiB (33,6 GB) | Apache 2.0 | Hugging Face, MLX |
| k3dani/Qwen4-35B-A3B-hu-FP8 (base) | 35B totales / 3B activos (sin verificar) | no disponible | 60 GB | Apache 2.0 | Hugging Face, FP8 |
| NVFP4 del autor (no publicado) | 35B totales / 3B activos (sin verificar) | no disponible | 46,9 GB | Apache 2.0 | no publicado |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye modelos de otra familia con los que contrastar. La diferencia clave entre las variantes es el compromiso tamaño/pérdida: el FP8 de referencia ocupa 60 GB, el NVFP4 46,9 GB con pérdidas de +0,35 % a +0,57 %, y esta conversión MLX 4-bit ocupa 32 GiB con pérdidas de +0,54 % a +0,88 %, frente al +6 % a +9 % de la receta MLX 4-bit por defecto.

## Limitaciones y advertencias

- Artefacto no oficial: no es un lanzamiento de Qwen ni está respaldado por el equipo de Qwen ni por Apple; el autor lo etiqueta como research-artifact.
- La torre de visión está en BF16 sin cuantizar y sin probar; el uso image-text-to-text en producción requeriría validación.
- El MTP draft head no está incluido, por lo que no se puede usar decodificación especulativa con ese cabezal.
- Pérdida medida frente al FP8 de referencia de hasta +0,88 % en bits por carácter (Wikipedia húngara) y +0,59 % en respuestas comerciales; aceptable para muchos usos, pero no es idéntico al modelo de referencia.
- Evaluaciones incompletas: no se midieron el juicio ciego de escritura, las pruebas legales y de RAG ni la extracción de facturas en esta build.
- Idiomas limitados a húngaro e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible en la información proporcionada; no se debe asumir una ventana concreta.
- El recuento de parámetros del identificador no está verificado; no debe usarse para estimar VRAM.
- Dependencia de Apple Silicon y mlx-vlm: no hay datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Se eliminaron las entradas `auto_map` y los archivos Python del tokenizer; el tokenizer carga desde `tokenizer.json` y, según el autor, coincide con el original en 400 documentos, pero no se ha validado de forma independiente.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgo ni tasas de alucinación en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión no oficial conviene revisar también las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-MLX-4bit
- Modelo base (FP8 v2): https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados del tester externo en M3 Max: https://gist.github.com/karolyp/b96ae37aae8afba21e8e72fe733300a3
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
