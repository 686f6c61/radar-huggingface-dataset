# milkboyinchina/Ling-3.0-tiny-EXL3-4.0bpw-mul1

## Resumen

Ling-3.0-tiny-EXL3-4.0bpw-mul1 es una cuantizacion comunitaria no oficial en formato EXL3 del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario milkboyinchina. El modelo base es un MoE disperso de atencion hibrida (KDA + MLA) bajo licencia MIT, con 24 capas, hidden size 1536, 128 expertos enrutados (top-8 activos) mas 1 compartido y una ventana de contexto nativa de 131.072 tokens. La cuantizacion reduce el peso de 15,80 GB en BF16 a 4,10 GiB (4.408.640.918 bytes) en 3 shards safetensors.

El artefacto se presenta explicitamente como un ejercicio de aprendizaje experimental, no como un modelo de produccion, y no publica ningun benchmark de calidad. Su relevancia practica radica en que demuestra que un MoE de este tamano cabe en una iGPU Radeon 680M con 8 GB de memoria unificada, alcanzando 131K de contexto con un pico de 5.061 MB de VRAM, y en que documenta de forma reproducible el flujo completo de cuantizacion con ExLlamaV3 y una comparativa de runtime frente al GGUF oficial Q5_K_M.

La cuantizacion emplea 4,0 bpw uniformes en decoder y expertos enrutados, 5 bits en el `lm_head` y 16 bits en los embeddings, con codebook `mul1`, calibracion de 250 filas x 2.048 columnas y un limite de shard de 2.048 MiB. El proceso completo de cuantizacion llevo aproximadamente 41 minutos en una GPU de Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3ForCausalLM (`bailing_hybrid`: atencion hibrida KDA + MLA, FFN MoE disperso) |
| Parametros totales | 2.202.159.264 (metadatos Hub del artefacto cuantizado); 7.893.392.800 en el modelo base BF16 |
| Parametros activos | 8 de 128 expertos enrutados + 1 compartido (top-8) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`; `rope_scaling: null`) |
| Tipos de cuantizacion | EXL3 `mul1`: 4,0 bpw uniforme en decoder y expertos enrutados, 5 bits en `lm_head`, 16 bits en embeddings |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (3 shards, 36.214 tensores, 9.001 trellises `mul1`) |

Datos adicionales del artefacto: capas 24, hidden size 1536, vocab size 157.184, cuantizador `turboderp-org/exllamav3` en el commit `01194eba7a506a160ec9e05c8e172f2361a0b519`, config de cuantizacion version 1.7.4, out scales siempre activos, precision de origen BF16.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con atencion hibrida: 18 capas KDA (Kimi Delta Attention) y 6 capas MLA (Multi-head Latent Attention), segun la model card del artefacto cuantizado. El FFN es un MoE con 128 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. El vocabulario es de 157.184 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del artefacto cuantizado no los detalla y el modelo base no se ha consultado.

La innovacion tecnica destacable de este artefacto no esta en el entrenamiento sino en el proceso de cuantizacion: se aplico una receta uniforme de 4 bits a todas las capas `model.layers.*`, se mantuvo el `lm_head` a 5 bits y los embeddings a 16 bits para preservar calidad en las partes mas sensibles, y se uso el codebook `mul1` de EXL3. Se realizo una auditoria estatica posterior a la cuantizacion (PASS), una comprobacion de carga con generacion greedy de 64 tokens (PASS, salida coherente) y una prueba de humo en `shifter-680m` con capacidades de 4.096, 32.768 y 131.072 tokens sin fallos de GPU. Se probo decodificacion especulativa con un barrido de K (K=4/6/8/12) que resulto negativa: rendimiento de 0,45-0,77x frente a decodificacion plana con K=0 y un coste adicional de ~5,1 GiB de GTT, por lo que el modelo se sirve con `--spec-k 0`.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en este artefacto.
- Ventana de contexto larga de 131.072 tokens, verificada en runtime con `shifter-680m` a capacidad completa.
- Soporte multilingue: no disponible (los idiomas del modelo base no se detallan en la informacion proporcionada).
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio; la model card indica explicitamente "text-only".
- Compatibilidad de runtime: ExLlamaV3 con soporte `mul1`, `shifter-680m` (Vulkan, RDNA2) y Transformers mediante `trust_remote_code`.

## Casos de uso

- Inferencia local en iGPU con memoria unificada limitada: el artefacto ocupa 4,10 GiB y alcanza 131K de contexto con un pico de 5.061 MB de VRAM en una Radeon 680M con 8 GB de UMA, lo que permite ejecutar un MoE de 7.893 millones de parametros en hardware integrado donde un BF16 de 15,80 GB no cabria.
- Evaluacion y aprendizaje del flujo EXL3: el repositorio documenta paso a paso la cuantizacion con ExLlamaV3 (receta, calibracion, auditoria, shard cap), por lo que sirve como referencia reproducible para quien quiera cuantizar otros MoE con el codebook `mul1`.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto verificado en runtime, el modelo puede resumir o responder preguntas sobre documentos extensos sin fragmentacion agresiva, siempre que se acepte que no hay benchmark de calidad publicado.
- Comparativa de runtimes de cuantizacion: el repositorio incluye una comparativa medida frente a llama.cpp con el GGUF oficial Q5_K_M en la misma maquina, util para decidir entre EXL3 y GGUF en hardware RDNA2.
- Prototipado de asistentes conversacionales offline: el pipeline `text-generation` y el tag `conversational`, junto con la licencia MIT, permiten integrar el modelo en prototipos de chat sin dependencia de red ni coste de API.
- Pruebas de integracion de EXL3 en pipelines propios: la carga con ExLlamaV3 y la generacion greedy de 64 tokens estan verificadas (PASS), lo que permite usar el artefacto como caso de prueba para validar el soporte `mul1` en un runtime propio.
- Experimentos academicos sobre cuantizacion de MoE: al estar documentados los 36.214 tensores, los 9.001 trellises y el reparto 4/5/16 bits, el artefacto sirve para estudiar el impacto de mantener `lm_head` y embeddings a mayor precision en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card indica explicitamente que no hay benchmark de calidad publicado ("no quality benchmark is published").

Los unicos datos de rendimiento disponibles son medidas de runtime en una Radeon 680M (K16, `shifter-680m`, `--capacity 131072 --spec-k 0`, mediana de 3 repeticiones):

| Build | Prompt | Prefill (pp, tok/s) | Decode (tg, tok/s) |
|---|---|---|---|
| Publicado (`da33d19`) | 1K | 447,8 | 31,9 |
| Publicado (`da33d19`) | 3,5K | 249,3 | 24,3 |
| Mejorado (`ling-perf @ 134b917`, mergeado en `master @ 85c15f0`) | 1K | 529,95 | 40,9 |
| Mejorado (`ling-perf @ 134b917`, mergeado en `master @ 85c15f0`) | 3,5K | 408,8 | 39,0 |

Pico de VRAM con 131K de contexto: 5.061 MB de VRAM y 81 MB de GTT, sin fallos de GPU. La decodificacion especulativa con DFlash (K=4/6/8/12) rindio 0,45-0,77x respecto a K=0 y anadio ~5,1 GiB de GTT.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,10 GiB de pesos; pico medido de 5.061 MB de VRAM con 131K de contexto en `shifter-680m` sobre Radeon 680M.
- GPU recomendadas: Radeon 680M (RDNA2, iGPU con 8 GB de UMA) verificada; el modelo base en BF16 ocupa 15,80 GB, por lo que en GPUs dedicadas de 8-12 GB solo es viable esta cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en iGPU Radeon 680M con reparto UMA de 8 GB; en GPUs dedicadas de 8 GB o mas es esperable que quepa, aunque no se han publicado medidas en esas GPUs.
- Opciones de despliegue: ExLlamaV3 (con soporte `mul1`), `shifter-680m` (Vulkan, RDNA2) y Transformers mediante `trust_remote_code`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este artefacto EXL3 concreto.
- Latencia y throughput: prefill de 447,8 tok/s (1K) y 249,3 tok/s (3,5K) con el build publicado; decode de 31,9 tok/s (1K) y 24,3 tok/s (3,5K). Con el build optimizado: prefill 529,95 tok/s (1K) y 408,8 tok/s (3,5K); decode 40,9 tok/s (1K) y 39,0 tok/s (3,5K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-EXL3-4.0bpw-mul1 (este) | 2.202.159.264 en el artefacto; 7.893.392.800 en el base BF16 | 131.072 | EXL3 `mul1`, 4,0 bpw decoder/expertos, 5 bits `lm_head`, 16 bits embeddings; 4,10 GiB | MIT | Hugging Face, 142 descargas, 0 likes |
| inclusionAI/Ling-3.0-tiny (base) | 7.893.392.800 | 131.072 | BF16, 15,80 GB | MIT | Hugging Face, revision `9a98e35fe1c9ee255f78dd64771c7ae15a799481` |
| Ling-3.0-tiny-GGUF Q5_K_M (oficial) | no disponible | no disponible | GGUF Q5_K_M | MIT (heredada) | Usado en la comparativa de runtime del repositorio; no se detallan metricas en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad para ninguno de los tres, por lo que la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Estado experimental: la model card lo describe como "experimental / learning artifact" y "not a production model"; no debe usarse en produccion sin evaluacion propia.
- Sin benchmark de calidad: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, ni comparacion de perplejidad frente al modelo base o al GGUF oficial.
- Solo texto: la model card indica explicitamente "Text-only"; no hay vision ni audio.
- Idiomas no documentados: no se detallan los idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- Decodificacion especulativa desaconsejada: el barrido DFlash dio 0,45-0,77x de rendimiento y ~5,1 GiB extra de GTT; el modelo se sirve con `--spec-k 0`.
- Compatibilidad de runtime restringida: requiere ExLlamaV3 con soporte `mul1` o `shifter-680m`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion de 4 bits sin evaluacion de calidad, el riesgo es desconocido.
- Sesgos conocidos: no disponible.
- Licencia MIT heredada del modelo base, permisiva para uso comercial, pero el artefacto es una cuantizacion comunitaria no oficial de InclusionAI y no cuenta con su respaldo.
- Repositorio con muy poca traccion (142 descargas, 0 likes) y creado en diciembre de 2026, sin historial de mantenimiento mas alla de la actualizacion del 20 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milkboyinchina/Ling-3.0-tiny-EXL3-4.0bpw-mul1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- shifter-680m: https://github.com/milkboyinchina/shifter-680m
- Informe de comparativa EXL3 vs GGUF: `results/20261219-1030-ling-exl3-vs-gguf-runtime-comparison.md` (en el repositorio)
- Informe posterior a optimizacion: `results/20261220-0142-ling-perf-post-comparison.md` (en el repositorio)
