# BobAIDigger/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold

## Resumen

GLM-5.3-Flash Dense EXL3 K6 TensorFold es un paquete de cuantización complementario (add-on) para el modelo zai-org/GLM-5.3-Flash, publicado por el usuario BobAIDigger. No se trata de un modelo completo, sino de un conjunto de 316 proyecciones lineales densas (attention y shared experts) cuantizadas en EXL3 a 5-6 bits por peso, empaquetadas específicamente para el cargador optativo `TF_GLM_DENSE_EXL3` de TensorFold. El paquete se superpone sobre el checkpoint Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold para sustituir la cuantización RTN en tiempo de ejecución por pesos calibrados.

El problema que resuelve es concreto: en hardware DGX Spark (sm_121), la cuantización densa RTN q4 falla los controles de calidad (NLL de 0.80052, 9/10 preguntas correctas) y q8 penaliza el ancho de banda. Este pack recupera un NLL indistinguible de BF16 y Q8 con mayor throughput de decodificación que q6/q8 y la mitad del espacio de memoria densa. El repositorio ocupa 5.8 GB y contiene únicamente los pesos densos calibrados y el `lm_head`, sin duplicar los expertos MoE enrutados.

El modelo base GLM-5.3-Flash emplea una arquitectura híbrida con capas KDA (atención lineal) y DSA/MLA, con expertos compartidos y enrutados. El pack está pensado para despliegue en 2x DGX Spark con TP=2 sobre ConnectX-7 RoCE, con un pool KV paginado FP8 E4M3 de 512K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Add-on de cuantización EXL3 (trellis + mul1) sobre GLM-5.3-Flash (híbrido KDA + DSA/MLA, MoE con shared experts) |
| Parametros totales | no disponible (el pack contiene 1.264 tensores en 316 módulos; no representa el modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K (según la configuración de despliegue reportada con pool KV paginado FP8) |
| Tipos de cuantizacion | EXL3 K5/K6 (5–6 bpw, codebook `mul1`), media ~5.97 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo, sino que extrae y calibra las proyecciones lineales no-expertas del checkpoint turboderp/GLM-5.3-Flash-exl3 (rama 4.05bpw, codebook `mul1`, licencia MIT). Se cubren 316 módulos: 9 proyecciones de MLP denso en capas 0–2 a 5 bpw, 126 proyecciones de shared experts en capas 3–44 a 6 bpw, 136 proyecciones de atención KDA (q/k/v/o) en 34 capas a 6 bpw, 44 proyecciones de atención DSA/MLA (q_a/q_b/kv_a_proj_with_mqa/o) en 11 capas a 6 bpw, y el `lm_head` a 6 bpw. La `qkv_proj` fusionada de KDA se divide en `q_proj`/`k_proj`/`v_proj` para encajar con el loader de TensorFold.

La innovación técnica clave es el uso de cuantización EXL3 calibrada (trellis + `suh`/`svh`/`mul1` por módulo) en lugar de RTN en tiempo de ejecución, preservando la ejecución byte-exacta y la verificación especulativa de TensorFold. El pack es reproducible mediante `tools/dense_exl3_pack.py` con lecturas HTTP por rangos de bytes sobre el checkpoint original, sin necesidad de descargar el checkpoint completo. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de calibración más allá de la referencia al checkpoint de turboderp.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base GLM-5.3-Flash (no detalladas en la información disponible).
- Generación de código: validada en HumanEval (164 tareas) con 95.5% de acierto en ejecución real y 100% en 8 tareas de código en francés.
- Recuperación en contexto largo: 5/5 aciertos exactos en prueba de 5 agujas sobre 458.7K tokens.
- Razonamiento multi-paso: soportado por el modelo base; el pack preserva la verificación especulativa de TensorFold.
- Capacidades multilingües: el benchmark incluye dominios en inglés, chino y francés, pero no se detalla la cobertura de idiomas del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: el benchmark de código se ejecutó con thinking desactivado, lo que sugiere que el modelo base dispone de él.

## Casos de uso

- Despliegue en 2x DGX Spark con TP=2: el pack está diseñado específicamente para este hardware (GB10 sm_121) con TensorFold Zig v1.3.8+, ofreciendo 104.6 tok/s en decodificación estructurada y 54.7 tok/s en prosa inglesa.
- Sustitución de cuantización RTN en producción: reemplaza los pesos densos q4/q6/q8 generados al vuelo por pesos EXL3 calibrados, recuperando calidad BF16/Q8 sin penalización de ancho de banda.
- Recuperación de contexto largo (RAG y análisis documental): con 512K de contexto y 5/5 de recall en la prueba de agujas a 458.7K tokens, es adecuado para resumir o consultar corpus extensos.
- Generación de código en pipelines de CI/CD: 95.5% en HumanEval con ejecución aislada (`--network none`) y throughput sostenido de 101.5 tok/s con concurrencia c=4.
- Evaluación de calidad de cuantizaciones: el pack incluye scripts de verificación (`nllpaired.py`, `quality.py`) y checksums SHA256, útil para equipos que auditan cuantizaciones antes de desplegar.
- Reproducción y auditoría de pesos: el script `dense_exl3_pack.py` permite reconstruir los tensores densos exactos desde el checkpoint original mediante lecturas HTTP por rangos, sin descargar el modelo completo.
- Servicio de inferencia con KV cache paginado FP8: la combinación con pool KV E4M3 permite servir contexto de 512K en hardware con memoria limitada.

## Benchmarks y rendimiento

NLL emparejado por token (1.051 tokens, 12 dominios):

| Referencia | NLL referencia | NLL de este pack | ΔNLL ± SE | ΔPPL |
|---|---:|---:|---:|---:|
| BF16 dense | 1.50609 | 1.50505 | -0.00104 ± 0.00563 | -0.10% |
| Q8 dense + head | 1.50609 | 1.50505 | -0.00104 ± 0.00563 | -0.10% |
| Q8 head only | 1.50659 | 1.50505 | -0.00154 ± 0.00558 | -0.15% |
| Q6 RTN dense | 1.50565 | 1.50505 | -0.00060 ± 0.00568 | -0.06% |

Puerta de calidad `quality.py` (4 pasajes + 10 preguntas greedy):

| Configuración densa | NLL 4 pasajes | Δ vs Q8 | Greedy 10 preguntas |
|---|---:|---:|---:|
| Q8 referencia | 0.75353 | 0.00000 | 10/10 |
| Este pack | 0.75513 | +0.00160 | 10/10 |
| Q4 RTN (rechazado) | 0.80052 | +0.04699 | 9/10 |

Benchmark de código verificado por ejecución (860 muestras):

| Suite | Muestras | Este pack | BF16 baseline | Δ (IC 95%) |
|---|---:|---:|---:|---:|
| HumanEval | 820 | 95.5% | 96.3% | -0.9 pts [-2.0, +0.1] |
| Código francés | 40 | 100.0% | 100.0% | +0.0 pts |
| Combinado | 860 | 95.7% | 96.5% | -0.8 pts [-1.9, +0.1] |

Throughput en 2x DGX Spark (TP=2, ConnectX-7 RoCE):

| Métrica | Este pack (512K FP8 paged) | MiaAI 1104 (q8) |
|---|---:|---:|
| Decode estructurado | 104.6 tok/s | ~89.7 tok/s |
| Decode prosa EN | 54.7 tok/s | ~34.5–39.5 tok/s |
| Decode código FR | 67.1 tok/s | ~62.0 tok/s |
| Prefill frío 64K | 1.683 tok/s | 1.333–1.396 tok/s |
| Prefill frío 458.7K | 1.576 tok/s (5/5 agujas) | ~1.1 (dato truncado) |

## Requisitos de hardware

- VRAM estimada: el pack denso ocupa 5.45 GiB (5.0 GiB de proyecciones + 455 MiB de `lm_head`); el modelo completo requiere además los expertos MoE enrutados del checkpoint Mia-AiLab, cuyo tamaño no se detalla.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, sm_121) con TP=2 sobre ConnectX-7 RoCE, configuración validada por el autor.
- GPU de consumo: no se reporta compatibilidad con GPUs de consumo; el hardware objetivo es DGX Spark.
- Opciones de despliegue: TensorFold Zig v1.3.8+ con el loader `TF_GLM_DENSE_EXL3` (PR #6249), sobre el checkpoint Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold y con pool KV paginado FP8 E4M3.
- Latencia y throughput: decodificación de 54.7–104.6 tok/s según el tipo de contenido; prefill de 1.683 tok/s a 64K y 1.576 tok/s a 458.7K; throughput agregado sostenido de 101.5 tok/s con concurrencia c=4.

## Comparativa con modelos similares

| Configuración densa | Calidad (NLL 4 pasajes) | Greedy 10 preguntas | Throughput decode estructurado | Memoria densa |
|---|---:|---:|---:|---:|
| Este pack (EXL3 K5/K6) | 0.75513 | 10/10 | 104.6 tok/s | 5.45 GiB |
| Q8 RTN (MiaAI 1104) | 0.75353 | 10/10 | ~89.7 tok/s | mayor (penalización de ancho de banda) |
| Q6 RTN | 1.50565 (NLL por token) | no disponible | no disponible | intermedia |
| Q4 RTN | 0.80052 | 9/10 | no disponible | menor |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint base Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold y el cargador específico de TensorFold; no funciona con vLLM, llama.cpp u Ollama.
- Dependencia de hardware: validado únicamente en 2x DGX Spark (sm_121); el rendimiento en otras GPUs no está documentado.
- Sesgos y alucinaciones del modelo base: no se documentan en la información disponible; deben evaluarse sobre GLM-5.3-Flash.
- Cobertura de idiomas no declarada: la model card no especifica los idiomas soportados más allá de los dominios de benchmark (inglés, chino, francés).
- Sin datos de entrenamiento ni calibración detallados: no se indica el corpus de calibración de EXL3 ni el proceso de selección.
- Licencia MIT declarada, pero los pesos derivan de zai-org/GLM-5.3-Flash y turboderp/GLM-5.3-Flash-exl3; conviene verificar las condiciones de los modelos base antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación independiente de la comunidad.
- El benchmark de prefill a 458.7K en la referencia MiaAI aparece truncado en la información disponible; no se puede comparar con precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobAIDigger/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint EXL3 de referencia: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3
- Checkpoint sobre el que se superpone: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- PR del loader `TF_GLM_DENSE_EXL3`: https://github.com/ashhart/TensorFold/pull/6249
- Receta 2x DGX Spark Zig: https://github.com/Alexbob0/glm53-flash-tensorfold-zig-2x-dgx-spark
- Script de verificación NLL: https://github.com/MiaAI-Lab/GLM-5.3-Flash-DGX-Sparks-1104/blob/main/docs/nllpaired.py
