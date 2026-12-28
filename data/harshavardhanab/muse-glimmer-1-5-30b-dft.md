# harshavardhanab/Muse-Glimmer-1.5-30B-DFT

## Resumen

Muse-Glimmer-1.5-30B-DFT es un ajuste fino post-entrenamiento, fusionado en un único checkpoint BF16 de 16 bits, del modelo multimodal Muse-Glimmer-1.5-30B publicado por unsloth. Lo desarrolla el usuario de Hugging Face harshavardhanab y su objetivo es mejorar el rendimiento en programación competitiva, generación de kernels de GPU (Triton/CUDA) y ciberseguridad, preservando al mismo tiempo el razonamiento paso a paso nativo (denominado ATEM) y las capacidades de matemáticas de competición del modelo base.

El modelo tiene 29.776.626.688 parámetros (aproximadamente 29,8 B), se distribuye en formato safetensors con pesos en BF16 (el repositorio ocupa 59,6 GB) y mantiene una ventana de contexto de entrenamiento de 16.384 tokens. La técnica central es Dynamic Fine-Tuning (DFT, arXiv:2508.05629), una variante de la función de pérdida que amortigua los gradientes fuera de política para evitar el colapso de la longitud del razonamiento y el olvido catastrófico en matemáticas.

Es relevante porque propone una alternativa reproducible y de licencia Apache 2.0 para especializar un modelo de razonamiento multimodal en dominios técnicos concretos sin degradar sus anclas de razonamiento, y porque publica evaluaciones verificadas por ejecución (LiveCodeBench v6, KernelBench, SecBench, CTIBench, MATH-500) en lugar de juicios con LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tipo `muse_glimmer`, con codificador de visión congelado y capas de atención/MLP de lenguaje; no disponible el detalle de configuración interna |
| Parametros totales | 29.776.626.688 (aprox. 29,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima de secuencia usada en entrenamiento; `--max-model-len 16384` en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 (16 bits) como formato publicado; no se documentan variantes GGUF, AWQ ni GPTQ |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino mediante LoRA en BF16 (`r=32`, `lora_alpha=64`, `lora_dropout=0.0`) aplicado sobre las capas de atención y MLP del modelo de lenguaje, con las capas de visión congeladas, y posteriormente fusionado a BF16. La optimización usó `lr=3e-5` con programación coseno y 5 % de warmup, `adamw_torch_fused`, tamaño de lote efectivo de 16 con `packing=True` y `max_seq_length=16384`, durante 1 época (79 pasos empaquetados) en una H200 con FlashAttention-2. La pérdida de validación DFT final fue 0,01263, con normas de gradiente entre 0,26 y 0,47. El modelo base declara soporte de kernels Triton y ejecución con `trust_remote_code`.

El método DFT (`L_DFT = -stop_grad(p) * log(p)`) se combina con tres decisiones adicionales: enmascaramiento de los tramos de resumen de pensamiento (`labels = -100`) para supervisar solo las soluciones finales verificadas, un conjunto de datos selectivo por dominio de 4.260 filas centrado en ingeniería de software, CLI/terminal, kernels Triton/CUDA y análisis de vulnerabilidades (excluyendo explícitamente SWE-bench Verified), y una mezcla de auto-reproducción con 257 trazas matemáticas limpias generadas por el propio modelo base para anclar el razonamiento matemático de largo alcance.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés, con modo de razonamiento paso a paso nativo (etiquetas think del esquema ATEM `to=self`).
- Generación de código competitivo y resolución de problemas de programación (LiveCodeBench v6 evaluado con `pass@1`).
- Generación de kernels de GPU en Triton y CUDA (evaluado con KernelBench L1+L2).
- Razonamiento matemático de competición y matemáticas de nivel avanzado (MATH-500, AIME).
- Conocimiento y análisis de ciberseguridad: preguntas tipo test (SecBench EN MCQ) y mapeo CVE a CWE (CTIBench RCM).
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), aunque el codificador de visión permanece congelado y no se documentan mejoras específicas de visión.
- Cumplimiento de instrucciones (IFEval) preservado respecto al base.
- No se documenta soporte de tool calling, function calling ni uso de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de kernels de GPU en producción: el modelo puede escribir implementaciones de Triton o CUDA para operaciones como LayerNorm + SiLU (el propio ejemplo de la model card) y validarlas en un harness de ejecución tipo KernelBench, donde el checkpoint completo eleva la tasa de código `ModelNew` completado del 16,7 % al 36,7 %.
- Asistencia en programación competitiva y entrevistas técnicas: con 16.384 tokens de contexto y decodificación con `temperature=0.6` y `top_p=0.95`, el modelo resuelve problemas de LiveCodeBench v6 con un 43,3 % de `pass@1` y un 25 % en la categoría difícil, lo que lo hace útil como generador de soluciones candidatas en pipelines de evaluación.
- Automatización de tareas de terminal y CLI: el ajuste incluye datos de codificación en terminal y CLI, por lo que puede emplearse para generar comandos y scripts de shell en flujos de automatización de operaciones.
- Triaje y enriquecimiento de vulnerabilidades: con un 52 % en CTIBench RCM (CVE a CWE) y un 88 % en SecBench EN MCQ, es adecuado como primer filtro para clasificar avisos de seguridad y proponer la categoría CWE asociada antes de la revisión humana.
- Tutoría y verificación de matemáticas avanzadas: mantiene un 96 % de `exact_match` en MATH-500, por lo que puede usarse para generar soluciones paso a paso de problemas de nivel universitario o de olimpiada, siempre con presupuestos de generación amplios.
- Análisis de documentos e imágenes técnicas: al ser un modelo image-text-to-text, puede recibir capturas de código, diagramas o documentación escaneada junto con una pregunta en texto, aunque el codificador de visión no fue ajustado en este checkpoint.
- Generación de datos sintéticos de código y seguridad: el checkpoint puede producir pares de problema y solución verificables por ejecución para construir datasets de entrenamiento o de evaluación en dominios de programación y ciberseguridad.

## Benchmarks y rendimiento

Evaluaciones publicadas por el autor, comparando el modelo base con el checkpoint DFT sobre los mismos prompts, temperatura 0,6 y presupuestos de tokens, con harness de coincidencia exacta o verificación por ejecución (sin juez LLM):

| Benchmark | Dominio | Presupuesto | Base | DFT | Delta |
|---|---|---|---:|---:|---:|
| LiveCodeBench v6 (60 preguntas, pass@1) | Código | 8.192 tok | 38,3 % (23/60) | 43,3 % (26/60) | +5,0 pts |
| LiveCodeBench v6 — Hard (20 preguntas) | Código difícil | 8.192 tok | 10,0 % (2/20) | 25,0 % (5/20) | +15,0 pts |
| KernelBench L1+L2 (30 preguntas, fast_1.2) | Kernels GPU | 16.384 tok | 13,3 % (4/30) | 16,7 % (5/30) | +3,4 pts |
| KernelBench — código `ModelNew` completado | Kernels GPU | 16.384 tok | 16,7 % (5/30) | 36,7 % (11/30) | +20,0 pts |
| SecBench EN MCQ (25 preguntas) | Ciberseguridad | 4.096 tok | 84,0 % | 88,0 % | +4,0 pts |
| CTIBench RCM (CVE a CWE, 25 preguntas) | Ciberseguridad | 4.096 tok | 48,0 % | 52,0 % | +4,0 pts |
| MATH-500 (exact_match / sympy) | Matemáticas | 4.096 tok | 96,0 % / 92,0 % | 96,0 % / 92,0 % | 0,0 pts |
| IFEval (raw) | Instrucciones | 4.096 tok | 30,3 % | 30,3 % | 0,0 pts |

El autor señala además dos retrocesos: CTIBench MCQ pasa de 80 % a 76 % (1 de 25 diferencias) y AIME 2025 de 49 % a 44 % en 100 rollouts con un tope de 4K tokens, atribuidos tras inspección por muestra a cortes de `max_tokens=4096` y no a errores de razonamiento. El modelo complementario Muse-Glimmer-1.5-30B-DFT-DPO alcanza un 20,0 % en KernelBench `fast_1.2`, 1,5 veces el base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 59,6 GB, por lo que se necesita del orden de 65-70 GB de VRAM solo para pesos y margen de activaciones y caché KV; con contexto de 16.384 tokens el consumo adicional de la caché KV es significativo.
- GPU recomendadas: H200 (usada en el entrenamiento), H100 de 80 GB o A100 de 80 GB para servir el checkpoint en BF16 con contexto completo; también es viable repartir el modelo en varias GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en BF16; sería necesario cuantizar (no se publican variantes cuantizadas) o usar descarga en CPU y offload, con latencia muy alta.
- Opciones de despliegue: vLLM (`vllm serve` con `--dtype bfloat16 --max-model-len 16384 --trust-remote-code`) y Transformers con `AutoModelForCausalLM` y `trust_remote_code=True`. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFT | 29,8 B | 16.384 | LCB v6 43,3 %; KernelBench 16,7 %; SecBench 88 % | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base, unsloth) | 29,8 B | 16.384 (entrenamiento) | LCB v6 38,3 %; KernelBench 13,3 %; SecBench 84 % | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFT-DPO | 29,8 B | 16.384 | KernelBench `fast_1.2` 20,0 % (1,5× base) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se documenta rendimiento multilingüe.
- El ajuste está especializado en código, kernels de GPU y ciberseguridad; fuera de esos dominios el comportamiento es el del modelo base y no hay evaluación adicional.
- Riesgo de alucinación no cuantificado en la model card; los resultados de código y seguridad se obtuvieron con harness de ejecución, no con juicio humano ni LLM.
- En matemáticas de competición (AIME 2025) se observa una caída de 49 % a 44 % con presupuesto de 4K tokens, atribuida a truncamiento; con presupuestos cortos el rendimiento se degrada.
- El modo de razonamiento nativo requiere presupuestos de generación amplios (8K-16K+ tokens) y muestreo (`temperature=0.6`, `top_p=0.95`); con presupuestos reducidos el razonamiento se corta.
- El codificador de visión está congelado y no se documentan mejoras en tareas de imagen, pese a que el pipeline declarado es image-text-to-text.
- Requiere `trust_remote_code=True` tanto en Transformers como en vLLM, lo que implica ejecutar código remoto en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es posterior a la de la mayoría de referencias públicas; conviene validar el checkpoint en el propio entorno antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/harshavardhanab/Muse-Glimmer-1.5-30B-DFT
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B
- Modelo complementario con DPO: https://huggingface.co/harshavardhanab/Muse-Glimmer-1.5-30B-DFT-DPO
- Paper de Dynamic Fine-Tuning (DFT): https://arxiv.org/abs/2508.05629
