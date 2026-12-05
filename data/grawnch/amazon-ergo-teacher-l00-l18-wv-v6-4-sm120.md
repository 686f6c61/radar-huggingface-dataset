# Grawnch/Amazon-Ergo-Teacher-L00-L18-WV-v6.4-SM120

## Resumen

Amazon-Ergo-Teacher-L00-L18-WV-v6.4-SM120 es un checkpoint cuantizado del modelo Amazon-FMR/Ergo-bf16, publicado por el usuario Grawnch en Hugging Face. No se trata de un modelo de propósito general, sino de un "teacher" (profesor) destilado de forma parcial: conserva únicamente las 19 primeras capas (L00 a L18, aproximadamente el 29,7 % de la profundidad total del modelo original) y está empaquetado para ejecutarse en una única GPU Blackwell de 96 GB, concretamente una RTX PRO 6000 (arquitectura SM120). Su función declarada es servir como fuente de estados ocultos (H18) para un proceso de destilación de representaciones denominado "IsoWreath Plato's Key", que proyecta dichos estados a un espacio PCA de 256 dimensiones.

El modelo base, Amazon-FMR/Ergo-bf16, es una arquitectura MoE (mezcla de expertos) según las etiquetas del repositorio, con un vocabulario de 262.144 tokens y una dimensión de embedding de 8.192. El checkpoint aquí descrito no incluye la totalidad de los pesos: solo las capas L00 a L18, los embeddings de tokens en BF16 sin tocar y los artefactos de verificación (códices de cuantización, base PCA y manifiestos de validación).

La relevancia de esta ficha es acotada: no es un modelo para desplegar en producción como asistente, sino una pieza de infraestructura para investigación en destilación y análisis de representaciones internas. Su interés técnico radica en el esquema de cuantización agresivo (hasta 2,0 bits por peso en el interior del modelo) con el que se consigue mantener una similitud coseno de 0,9927 frente al modelo BF16 original en la capa 18, todo ello en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | No disponible (solo se publican 19 capas de un modelo mayor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SWZ8_G32 (8,5 bpw), VQ-4096 (3,3125 bpw), VQ8 (2,25 bpw), 4c32 (1,75 bpw), FP32 para routers y normas, BF16 para embeddings |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (por capas: `layers/layer_00.safetensors` … `layer_18.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint es una versión cuantizada post-entrenamiento (PTQ) del modelo Amazon-FMR/Ergo-bf16, del que solo se conservan las capas L00 a L18. La cuantización se organiza en tres regímenes según la posición de la capa: las capas densas (L00 y componentes `wqkv`, `wo`, `shared_up`, `shared_down` de L01 a L18) usan un esquema SWZ8_G32 de 8,5 bits por peso con GPTQ de lazo cerrado y transformada FWHT-128; el preludio (L01–L05) y el final (L15–L18) usan una mezcla de VQ-4096 a 3,3125 bpw y VQ8 a 2,25 bpw; y el interior (L06–L14) usa VQ8 a 2,25 bpw más 4c32 a 1,75 bpw, alcanzando 2,0 bpw efectivos. Los routers, RMSNorms y puertas residuales se mantienen en FP32 exacto.

El proceso de cuantización incluye una fase de refinamiento denominada "Arm B3" y una verificación de paridad contra el modelo BF16 original sobre 32.768 tokens ciegos. Los resultados reportados muestran una similitud coseno de 0,992742 en H18 tras la recarga en frío, con un MSE relativo de 0,0277573. El checkpoint incluye además una base PCA de 256 dimensiones (`ergo_l18_pca256_basis.safetensors`) calculada en FP64 sobre los estados H18 del modelo BF16 puro, junto con la media `mu_18`, para permitir la proyección de estados ocultos al espacio V_256. No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de estados ocultos en la capa 18 (H18) para destilación de representaciones.
- Proyección de H18 a un espacio PCA de 256 dimensiones (V_256) mediante la base incluida.
- Producción de claves compactas ("Plato's Key") en INT8 o FP8 con escalas por token.
- Ejecución en una sola GPU Blackwell SM120 (RTX PRO 6000 96 GB) con presupuesto de VRAM verificado.
- Soporte de caché VRAM con política LFU+LRU (`WvDmaSession`) para las capas frías L08–L14.
- Verificación de sanidad de memoria CUDA (`compute-sanitizer`) superada en `sm_120a`.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Destilación de representaciones internas: el checkpoint sirve como profesor para entrenar modelos estudiantes que imiten los estados H18 del Ergo original, con la ventaja de que cabe en una sola GPU de 96 GB en lugar de requerir el modelo completo.
- Investigación en compresión de modelos: permite estudiar el impacto de esquemas de cuantización mixtos (SWZ8, VQ, 4c32) sobre la calidad de las representaciones, comparando las métricas de similitud coseno y MSE publicadas.
- Análisis de subespacios PCA: la base V_256 y la media `mu_18` permiten proyectar estados ocultos y analizar qué direcciones del espacio latente se preservan tras la cuantización.
- Generación de cachés de claves compactas: el modelo puede producir claves INT8 o FP8 de 256 dimensiones para conjuntos de hasta 100 millones de tokens (aproximadamente 26 GB), útiles en pipelines de búsqueda semántica o recuperación sobre representaciones internas.
- Validación de kernels CUDA en SM120: los artefactos de verificación (`compute-sanitizer`, `sm_120a` gate) sirven como referencia para desarrolladores que porten kernels de cuantización a Blackwell.
- Reproducción de experimentos de paridad BF16 vs. cuantizado: los manifiestos `armb3_teacher19l_report.json` y `teacher19l_sm120_gate_report.json` permiten replicar las mediciones de similitud y latencia.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de paridad de representaciones, no benchmarks de tareas (MMLU, HumanEval, GSM8K no están disponibles).

| Metrica (vs BF16 H18) | Post-PTQ | Post-Arm-B3 Cold-Reload | Live sm_120a |
|---|---:|---:|---:|
| Similitud coseno H18 | 0,992512 | 0,992742 | 0,992674 |
| MSE relativo H18 | 0,0286792 | 0,0277573 | 0,0284901 |
| Coseno proyectado V_256 | 0,992349 | 0,993394 | 0,993305 |
| Coseno clave INT8 256-dim | — | — | 0,993147 |
| Solapamiento subespacio PCA top-256 | 0,981727 | 0,982925 | 0,98347 |
| VRAM en G4 (94,97 GiB) | — | — | 84,669 GiB torch / 87,817 GiB driver |
| Throughput prefill + PCA | — | — | 355,8 tok/s |

No se han publicado resultados de benchmarks de tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM: 87,817 GiB de driver en una GPU de 96 GB (94,97 GiB utilizables), con 7,154 GiB libres. El "packed wire" ocupa 86,21 GiB.
- GPU recomendada: NVIDIA RTX PRO 6000 96 GB (Blackwell, SM120). El checkpoint está compilado específicamente para `sm_120a`.
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) por el tamaño del repo (189,5 GB) y el presupuesto de VRAM requerido.
- Los embeddings de tokens se mantienen en RAM de host fijada (pinned), sin ocupar VRAM.
- Opciones de despliegue: el autor menciona un runner propio (`WvErgoRunner`) y una sesión de DMA (`WvDmaSession`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 355,8 tok/s en prefill más proyección PCA en la configuración verificada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint es una pieza específica de un pipeline de destilación y no un modelo de propósito general, por lo que la comparación con alternativas de la misma categoría no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amazon-Ergo-Teacher-L00-L18-WV-v6.4-SM120 | No disponible (19 capas) | No disponible | Apache 2.0 | Hugging Face |
| Amazon-FMR/Ergo-bf16 (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint solo contiene 19 capas (29,7 % de la profundidad), por lo que no puede usarse como modelo completo para generación de texto.
- Está compilado para `sm_120a` (Blackwell); no funcionará en arquitecturas anteriores sin recompilación.
- El esquema de cuantización es agresivo (hasta 1,75 bpw en capas interiores), con un MSE relativo de aproximadamente 0,028 frente al BF16 original; no es una réplica exacta.
- Las capas frías L08–L14 dependen de una caché VRAM con política LFU+LRU, lo que introduce complejidad operativa y posible variabilidad en latencia.
- No se documentan sesgos, idiomas soportados ni comportamiento en tareas generativas, por lo que no es posible evaluar riesgos de alucinación en ese sentido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Amazon-FMR/Ergo-bf16) puede tener condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 257 descargas y 0 likes, lo que sugiere una adopción muy limitada y poca validación externa.
- No se proporcionan datos sobre el dataset de entrenamiento original ni sobre el proceso de alineación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Amazon-Ergo-Teacher-L00-L18-WV-v6.4-SM120
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
