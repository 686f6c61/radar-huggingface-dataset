# mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-3.50bpw-KV8

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-3.50bpw-KV8 es una cuantización EXL3 de 3,50 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario mrv777. El checkpoint parte de una versión "abliterated" del modelo base (eliminación de mecanismos de rechazo mediante ortogonalización de proyecciones residuales) y aplica una receta de cuantización autocalibrada con ExLlamaV3 v1.7.4, fijando las 104 proyecciones de atención `k_proj`/`v_proj` a 8,0 bpw (KV8) y manteniendo en BF16 el codificador de visión de 50 capas, los embeddings y las layer norms.

El resultado ocupa 17,3 GiB en disco (18,6 GB) repartidos en 5 shards safetensors, lo que permite ejecutar un modelo de 30B con capacidades de visión y contexto largo en GPUs de 24 GB o 32 GB. La arquitectura subyacente es un transformer multimodal con decodificador de texto de 52 capas y GQA agresivo (2 cabezas KV por capa), lo que hace que el pinning KV8 tenga un coste adicional de solo ~90 MB.

Su relevancia radica en ofrecer un equilibrio entre compresión agresiva y fidelidad: la model card reporta un incremento de perplejidad de solo +2,19% en WikiText-2 respecto al BF16 abliterated, con 0/30 rechazos en las pruebas de comportamiento y 24/24 tareas frontera a temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + codificador de visión de 50 capas), GQA con 2 cabezas KV por capa |
| Parametros totales | 9.288.123.264 (según metadatos del Hub; el nombre del repo indica 30B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-SC (3,50 bpw objetivo, 3,5027 bpw logrado) con codebook `mul1`; KV8 en proyecciones `k_proj`/`v_proj`; `lm_head` en 6 bits; embeddings, norms y visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un decodificador de texto de 52 capas que emplea atención con query grouping (GQA) de 2 cabezas KV por capa, y un codificador de visión de 50 capas que conserva `use_ij_pos_encoding` y `video_compression_ratio=4`. La versión abliterated se obtuvo aplicando la técnica OpenUncensored `(1+w)` sandwich-norm orthogonalization en FP32 sobre las 104 proyecciones de escritura residual (`o_proj` y `down_proj` de las 52 capas), dejando intactos el tower de visión, `embed_tokens`, `lm_head` y las layer norms. Según la model card, esta edición preserva mejor la distribución que la alternativa `meepen/heretic-v2` (KL medio en WikiText-2 de 0,00749 frente a 0,07502; Top-1 en chat de 83,4% frente a 69,1%).

La cuantización se realizó con ExLlamaV3 v1.7.4 mediante un pipeline `sc_trace` → `sc_measure --shaped` → `sc_optimize` → receta ponderada KV8/NAX → `convert.py`, autocalibrado sobre los pesos BF16 abliterated. Los 416 tensores lineales del texto se asignaron a anchos de bits nativos de Metal 4 NAX (`{2.5, 3.0, 3.5, 4.0, 5.0, 8.0}`): 14 tensores a 2,5 bpw, 49 a 3,0 bpw, 135 a 3,5 bpw, 105 a 4,0 bpw, 9 a 5,0 bpw y 104 a 8,0 bpw (todos los `k_proj` y `v_proj`). El `lm_head` se cuantizó a 6 bits con codebook `mul1` y padding a 202.112 filas.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y vídeo (pipeline `image-text-to-text`, codificador de visión BF16 de 50 capas).
- Razonamiento con esfuerzo configurable (`reasoning_effort="medium"` en las evaluaciones).
- Soporte de tool calling y salida JSON estructurada (4/4 en las pruebas JSON/Tools reportadas).
- Capacidades de codificación y matemáticas (evaluadas en el conjunto de 24 tareas frontera, 24/24 a temperatura 0).
- Contexto largo con recuperación preservada gracias al pinning KV8 en todas las proyecciones de atención.
- Comportamiento sin rechazos (0/30 en las pruebas de refusals), orientado a uso sin censura.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en local para GPUs de 24 GB: el checkpoint cabe en 17,3 GiB y permite conversaciones imagen-texto con un codificador de visión intacto en BF16, adecuado para prototipos de análisis de documentos o capturas.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y JSON (4/4 en las pruebas) permite integrarlo como agente que invoca herramientas de build o consulta APIs.
- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto largo gracias a las proyecciones KV en 8 bits, que preservan la recuperación de información en ventanas extensas.
- Análisis de vídeo y fotogramas: el codificador de visión conserva `video_compression_ratio=4` y la codificación posicional `use_ij_pos_encoding`, lo que permite tareas de descripción o extracción de información sobre clips.
- Investigación sobre alineación y censura: al estar abliterated, sirve para estudiar el efecto de la eliminación de rechazos en modelos multimodales con métricas de KL y perplejidad publicadas.
- Despliegue en estaciones de trabajo con 32 GB de VRAM: la versión de 3,50 bpw deja ~1,5 GiB de margen frente a la de 4,00 bpw, útil cuando se necesita cargar además el codificador de visión y buffers de contexto largo.
- Evaluación comparativa de cuantizaciones: la serie incluye checkpoints de 3,50, 4,00 y 5,00 bpw con métricas de fidelidad publicadas, lo que facilita estudios de compromiso tamaño-calidad.

## Benchmarks y rendimiento

Métricas de fidelidad en WikiText-2 (16 × 2048) frente al BF16 abliterated como fuente de cuantización (PPL del BF16 stock: 6,5752):

| Checkpoint | Tamano safetensors | Wiki2 PPL | Delta PPL | KL medio | Top-1 Match | Hard-10 | 24-Task Frontier (T=0) | Image+Video | JSON/Tools | Refusals |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Abliterated BF16 (fuente) | ~60 GiB | 6,6175 | — | — | — | 8/10 (10/10*) | — | — | — | — |
| 5,00 bpw | 21,69 GiB | 6,6303 | +0,0128 (+0,19%) | 0,00524 | 97,23% | — | 24/24 | 5/5 | 4/4 | 0/30 |
| 4,00 bpw (+KV8) | 18,77 GiB | 6,6871 | +0,0696 (+1,05%) | 0,01503 | 95,50% | 7/10 (9/10*) | 24/24 | 5/5 | 4/4 | 0/30 |
| 3,50 bpw (+KV8) (este) | 17,30 GiB | 6,7626 | +0,1451 (+2,19%) | no disponible (truncado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En la comparativa de abliteración frente a `meepen/heretic-v2`, la model card reporta KL medio en WikiText-2 de 0,00749 frente a 0,07502, KL medio en chat de código/matemáticas de 0,1019 frente a 0,3878, y Top-1 en chat de 83,4% frente a 69,1%.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,3 GiB de pesos en disco más overhead de contexto y buffers; encaja en GPUs de 24 GB y 32 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para el checkpoint de 3,50 bpw; A100/H100 o RTX 6000 Ada (48 GB) para contextos largos o la variante de 5,00 bpw.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con 24 GB, dejando margen para el codificador de visión y KV cache.
- Opciones de despliegue: ExLlamaV3 (librería nativa del checkpoint), y en general backends compatibles con EXL3; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-3.50bpw-KV8 (este) | 30B (9,29B en metadatos Hub) | No disponible | Wiki2 PPL 6,7626; delta +2,19% vs BF16 | Apache 2.0 | Hugging Face, 27 descargas |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-4.00bpw-KV8 | 30B | No disponible | Wiki2 PPL 6,6871; delta +1,05%; 24/24 frontier | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw | 30B | No disponible | Wiki2 PPL 6,6303; delta +0,19%; 24/24 frontier | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw (stock, sin abliterar) | 30B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo (0/30 refusals), lo que puede producir respuestas inapropiadas o fuera de política en producción; requiere filtros externos si se despliega de cara al público.
- Riesgo de alucinación inherente a modelos de 30B cuantizados a 3,50 bpw; la model card recomienda la variante de 4,00 bpw si hay ~1,5 GiB más de margen, por su menor divergencia KL y 24/24 de precisión determinista.
- La cuantización a 3,50 bpw implica una pérdida de fidelidad de +2,19% en perplejidad frente al BF16 abliterated, mayor que en las variantes de 4,00 y 5,00 bpw.
- Los idiomas soportados no están documentados en la información disponible.
- La longitud de contexto no está documentada; el pinning KV8 sugiere uso con ventanas largas, pero no se especifica el máximo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la edición abliterated pueden estar sujetos a condiciones adicionales no detalladas en la información proporcionada.
- El checkpoint está atado a ExLlamaV3 y a anchos de bits nativos de Metal 4 NAX; su portabilidad a otros backends no está garantizada.
- El número de descargas (27) y likes (0) indica un uso muy limitado, sin validación comunitaria extensa.
- Los metadatos del Hub reportan 9.288.123.264 parámetros, en contradicción con el nombre del repo (30B); conviene verificar el conteo real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-3.50bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4,00 bpw (+KV8): https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-4.00bpw-KV8
- Variante 5,00 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw
- Variante 5,00 bpw stock: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw
- Repositorio de referencia de la técnica de abliteración (OpenUncensored): no disponible
- Paper, blog o demo adicionales: no disponibles
