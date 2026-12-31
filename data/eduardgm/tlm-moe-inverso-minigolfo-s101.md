# EduardGM/tlm-moe-inverso-minigolfo-s101

## Resumen
`tlm-moe-inverso-minigolfo-s101` es un modelo de lenguaje de tipo Tapered Language Model con arquitectura MoE (mezcla de expertos) entrenado desde cero por EduardGM para el proyecto Parámetro Minigolfo. Emplea un diseño "tapered inverso" en el que el número de expertos por capa crece de forma coseno desde 8 en las primeras capas hasta 24 en las últimas, sumando 256 expertos en 16 capas con 371 millones de parámetros totales y 95,9 millones activos, según la propuesta de Bayat et al. (arXiv:2606.23670).

El modelo se ha entrenado con 500.000 filas (499.968.000 tokens) del conjunto `rubenfb23/parametro-golfo-train`, con 2,877 × 10¹⁷ FLOPs (6ND) y una ventana de contexto de 1.000 tokens, en una única NVIDIA H100 de 80 GB durante 1,14 horas. Está orientado a lenguas ibéricas (castellano, catalán, gallego y euskera) y se distribuye en safetensors bajo licencia Apache 2.0 con código personalizado.

Su interés radica en ser una ablación controlada de arquitecturas MoE a presupuesto de cómputo idéntico: frente al control uniforme 16×16 (1,0471 bpb ponderado) y al taper directo 24→8 (1,0501), la variante inversa 8→24 obtiene 1,0443 bpb, mejorando un 10,65 % respecto a la línea base y demostrando que la distribución de expertos con más capacidad en las capas profundas es la más eficiente en este régimen.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Gated Attention, GQA 10/5, RMSNorm + QK-Norm, Canon Conv1d causal (k=4) y MoE SwiGLU con tapering coseno inverso (8→24 expertos) |
| Parametros totales | 371.161.758 |
| Parametros activos | 95.910.558 |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 7,4 GB) |

## Arquitectura y entrenamiento
El tronco consta de 16 capas con dimensión `d = 640`, atención agrupada GQA con 10 cabezas de consulta y 5 de clave/valor (`head_dim = 64`), y puerta sigmoide de salida en la atención (Gated Attention). Cada capa incorpora RMSNorm y QK-Norm, máscara intra-documento con reinicio de RoPE en `<eos>`, una convolución causal Canon Conv1d de kernel 4 que se limpia en las fronteras `<eos>`, residual aditivo `x0` y residual de valores `v0` acotado por sigmoide. La capa MoE usa SwiGLU con `top_k = 2`, `expert_dim = 640` y un experto compartido (`shared_dim = 640`), con un número de expertos por capa definido por `E(l) = [8, 8, 9, 10, 11, 12, 14, 15, 17, 18, 20, 21, 22, 23, 24, 24]` (256 expertos en total).

El entrenamiento emplea el optimizador NorMuon μP 2D/3D (escalado espectral `sqrt(d_out / d_in)`, normalización por filas, CWD 0,01, `lr = 0,02`) combinado con AdamW para embeddings (`lr = 0,006`) y auxiliares (`lr = 0,003`), calendario WSD `1 − √t`, balanceo dual de router (bias aux-loss-free 0,005 más aux-loss 0,005) y EMA 0,99. Se ejecutaron 3.906 pasos con lote de 128 y contexto de 1.000 tokens sobre 499.968.000 tokens (2,877 × 10¹⁷ FLOPs), completando el entrenamiento en 1,14 horas en una NVIDIA H100 80GB HBM3. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Modelado de lenguaje causal y predicción de siguiente token en castellano, catalán, gallego y euskera.
- Evaluación de perplejidad/bits-per-byte sobre corpus multilingües ibéricos (`spanislm_bpb_heldout` v1.2).
- Segmentación documental mediante máscara intra-documento con reinicio de RoPE en `<eos>` y Conv1d limpia en fronteras.
- Enrutamiento MoE con experto compartido y `top_k = 2`, lo que permite activar solo ~95,9 M de parámetros por token.
- Capacidad de generación de texto libre heredada del preentrenamiento, aunque sin ajuste instruccional declarado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso
- Modelado de lenguaje en lenguas minorizadas ibéricas: usar el modelo como base para puntuación de texto o generación en euskera, gallego y catalán, idiomas con menor cobertura en modelos comerciales y donde el modelo ha sido entrenado explícitamente con una distribución ponderada 40/20/20/20.
- Investigación en arquitecturas MoE eficientes: el modelo sirve como referencia reproducible de tapering inverso a presupuesto fijo (371 M totales, 95,9 M activos, 2,877 × 10¹⁷ FLOPs), útil para comparar distribuciones de expertos en papers y experimentos de escalado.
- Prototipado rápido en CPU o GPU consumer: con 95,9 M parámetros activos y 371 M totales cabe en una RTX 4090 o incluso en GPUs de 8-12 GB en cuantización de 8 o 4 bits, facilitando experimentos de investigación sin clúster.
- Evaluación de perplejidad y bits-per-byte: integrar el modelo en pipelines de `lm-evaluation-harness` o scripts propios para medir bpb en corpus ibéricos con el protocolo `spanislm_bpb_heldout` v1.2 y `prefix_token_id=1`.
- Generación asistida en dominios con vocabulario específico regional: al haberse entrenado sobre `rubenfb23/parametro-golfo-train`, puede usarse como base para fine-tuning en tareas de completado de texto en euskera o gallego, donde los modelos generalistas suelen fallar.
- Base para ablaciones de router MoE: la receta incluye balanceo dual (bias aux-loss-free + aux-loss) y EMA, por lo que resulta útil para reproducir y estudiar el efecto del balanceo de expertos en modelos pequeños.
- Experimentos de destilación o poda: al ser un modelo compacto y con licencia Apache 2.0, puede servir como profesor pequeño o alumno en experimentos de destilación multilingüe sin restricciones de uso comercial.

## Benchmarks y rendimiento
Resultados oficiales en `spanislm_bpb_heldout` v1.2 (`prefix_token_id=1`), menos es mejor:

| Corte | Tokens | ES (40 %) | CA (20 %) | GL (20 %) | EU (20 %) | Ponderado | Δ vs Baseline |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ck_010` | 50,05 M | 1,3113 | 1,4622 | 1,5494 | 1,7024 | 1,4673 | -0,3870 |
| `ck_025` | 125,12 M | 1,0744 | 1,2065 | 1,2634 | 1,4024 | 1,2042 | -0,2086 |
| `ck_050` | 250,24 M | 1,0025 | 1,1143 | 1,1726 | 1,2928 | 1,1169 | -0,1481 |
| `ck_075` | 375,42 M | 0,9682 | 1,0752 | 1,1367 | 1,2506 | 1,0798 | -0,1178 |
| `ck_100` | 499,97 M | 0,9392 | 1,0401 | 1,0980 | 1,2048 | 1,0443 | -0,1245 (+10,65 %) |

Ablación simétrica a presupuesto exacto (371,16 M totales / 95,91 M activos / 2,877 × 10¹⁷ FLOPs):

| Variante | bpb ponderado | Δ vs uniforme |
|---|---:|---:|
| Directo 24→8 | 1,0501 | +0,0030 |
| Uniforme 16×16 (control) | 1,0471 | 0,0000 |
| Inverso 8→24 (este repositorio) | 1,0443 | −0,0028 |

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 7,4 GB en safetensors, lo que sugiere pesos en precisión alta (fp32 o bf16 con estados adicionales). En bf16 necesitaría ~0,75 GB de pesos; en fp32, ~1,5 GB; a ello hay que sumar caché KV para contexto de 1.000 tokens, que es pequeña (del orden de decenas de MB).
- GPU recomendadas: NVIDIA H100 80GB (usada para entrenamiento); para inferencia bastan GPUs consumer como RTX 4090, RTX 3090 o incluso RTX 3060 de 12 GB.
- Cabe en GPU consumer: sí, con margen amplio, incluso en GPUs de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: el modelo usa `custom_code` y una arquitectura con Gated Attention, Canon Conv1d y MoE con tapering, por lo que no es compatible directamente con vLLM, llama.cpp u Ollama sin implementar esas capas. Requiere cargar con `trust_remote_code=True` en Transformers o adaptar el código a un servidor TGI personalizado.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia de entrenamiento, 3.906 pasos con lote 128 y contexto 1.000 se completaron en 1,14 horas en una H100, lo que da una idea del orden de magnitud del cómputo por token, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (bpb ponderado) | Disponibilidad |
|---|---|---|---|---|---|
| `tlm-moe-inverso-minigolfo-s101` (este) | 371 M tot / 95,9 M act | 1.000 | Apache 2.0 | 1,0443 | Hugging Face |
| Control uniforme 16×16 (misma receta) | 371 M tot / 95,9 M act | 1.000 | no disponible | 1,0471 | no publicado como repo separado |
| Taper directo 24→8 (misma receta) | 371 M tot / 95,9 M act | 1.000 | no disponible | 1,0501 | no publicado como repo separado |
| Otros modelos ibéricos pequeños (p. ej. RoBERTa/BERTin) | 100-400 M | 512 | variable | no disponible | Hugging Face |

Los dos comparadores directos son las variantes simétricas de la misma ablación, que comparten parámetros, cómputo y datos de entrenamiento, por lo que la comparación es estricta.

## Limitaciones y advertencias
- Contexto limitado a 1.000 tokens: no sirve para tareas de contexto largo, RAG con documentos extensos ni conversaciones multi-turno largas.
- Entrenamiento puramente de preentrenamiento: no se documenta fine-tuning por instrucciones, RLHF o DPO, por lo que la calidad de seguimiento de instrucciones y la alineación son inciertas.
- Riesgo de alucinación y de generar texto plausible pero incorrecto, especialmente por el tamaño reducido (95,9 M parámetros activos) y el número limitado de pasos (3.906).
- Cobertura lingüística restringida a es, ca, gl, eu; el rendimiento en otros idiomas no está evaluado y probablemente sea pobre.
- Desequilibrio entre idiomas: el euskera presenta bpb notoriamente peor (1,2048 frente a 0,9392 del castellano), lo que refleja menor disponibilidad de datos y menor calidad en esa lengua.
- Requiere `custom_code` y `trust_remote_code=True`: es necesario revisar el código del repositorio antes de ejecutarlo en entornos de producción, ya que se ejecuta código del autor.
- Compatibilidad limitada con runtimes estándar (vLLM, llama.cpp, Ollama): habrá que adaptar kernels o usar Transformers con código personalizado, lo que puede afectar al rendimiento y a la mantenibilidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo es un artefacto de investigación con 0 descargas y 0 likes en el momento de redactar esta ficha, sin validación comunitaria ni soporte.
- La tabla de ablación solo reporta bpb ponderado; no hay métricas estándar como MMLU, HumanEval o GSM8K, por lo que no se puede comparar con modelos de propósito general.

## Enlaces
- Hugging Face: https://huggingface.co/EduardGM/tlm-moe-inverso-minigolfo-s101
- Paper de Tapered Language Models: https://arxiv.org/abs/2606.23670
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`)
