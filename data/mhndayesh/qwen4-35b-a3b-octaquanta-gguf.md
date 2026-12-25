# mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF

## Resumen

Qwen4-35B-A3B-OctaQuanta-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicado por el usuario mhndayesh. Incluye cinco variantes cuantizadas en 2 y 3 bits mediante la tecnica propietaria OctaQuanta (ODCE8), que agrupa vectores de pesos en 8 dimensiones sobre la red E8, una retícula de Voronoi, en lugar de redondear los pesos uno a uno. El modelo base es una mezcla de expertos (MoE) del fabricante Qwen, con 56.427.415.424 parámetros totales segun los metadatos del Hub.

El objetivo de estas cuantizaciones es reducir el peso en disco de un modelo MoE de ~56.400 millones de parámetros a un rango de entre 23,97 y 36,37 GB totales, repartidos en dos shards GGUF, de modo que una GPU de 16 GB (en el caso de la variante OQ2_3_Compact) pueda ejecutar el modelo con la mayor parte de los pesos activos residentes en memoria gráfica. Es relevante porque propone una alternativa de cuantizacion de muy bajo bit width (2,03125 y 3,03125 bpw) para modelos MoE grandes, pensada para hardware de consumo.

Las cinco variantes verificadas se empaquetan en subcarpetas independientes del repositorio. La cuantizacion necesita un fork propio de llama.cpp, mhndayesh/octaquanta-llama.cpp, porque stock llama.cpp y LM Studio no pueden cargar los tipos de tensor GGML_TYPE_ODCE8_* personalizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen4-35B-A3B (la model card no detalla más) |
| Parámetros totales | 56.427.415.424 (metadatos del Hub); 35B y 3B activos segun el nombre del modelo base |
| Parámetros activos | no disponible (denominación A3B sugiere ~3B activos, pero no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | OctaveQuanta ODCE8: 2 bits (E8/4E8, 2,03125 bpw) y 3 bits (E8/8E8, 3,03125 bpw), con opcional residual FP16 de bajo rango H-SVD; dense en INT4-class o Q8_0 segun variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded en 2 archivos, por variante) |
| Tamaño total | entre 23,49 GB (OQ3_UltraSmall) y 36,37 GB (OQ3_HQ) por variante; repo 24,0 GB |
| Pipeline / librería | text-generation / gguf |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Compatibilidad de runtime | Requiere fork mhndayesh/octaquanta-llama.cpp (rama octaquanta); stock llama.cpp y LM Studio no son compatibles |

## Arquitectura y entrenamiento

La cuantizacion OctaQuanta (ODCE8) no redondea los pesos de forma independiente: toma conjuntos de 8 coordenadas de pesos y los empaqueta conjuntamente sobre la red E8 de Voronoi. El proceso tiene tres etapas: primero aplica una transformada de Hadamard aleatorizada de Kronecker (RHT) sin materializar matriz, de complejidad O(d log d), que distribuye los valores atípicos ("outliers") por cada bloque; despues codifica los 8 pesos rotados en 24 bits (E8/8E8, 3,03125 bpw) o en 16 bits (E8/4E8, 2,03125 bpw) con realimentación de error de tipo GPTQ; por ultimo, opcionalmente, añade un residual FP16 de bajo rango estimado por SVD (H-SVD) para reconstruir las direcciones singulares dominantes en proyecciones densas sensibles. La evaluacion resultante se formula como y = RHT_inv(W_e8 @ RHT(x)) + A @ B @ x.

La ejecucion es nativa y fusionada: no se materializa el tensor de pesos completo. El fork soporta ROCm/HIP en AMD (WMMA INT8 sobre gfx1201, HIP Graphs y una caché de pesos activos en VRAM de tipo int8 bit-exacta), CUDA en NVIDIA, y CPU universal ("-ngl 0 --no-repack"). Cada variante se divide en dos shards: el primero (00001-of-00002) contiene los pesos activos del modelo más la cabeza MTP de Qwen4; el segundo (00002-of-00002) aloja la tabla de consulta Engram/PLE, que permanece en RAM del host o SSD. No se detallan datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información disponible; este repositorio es solo de cuantización del modelo base Qwen4-35B-A3B.

## Capacidades

- Generación de texto conversacional (tag conversational).
- Razonamiento matemático y lógico: las pruebas de verificación incluyen 4 prompts de matemáticas y 2 de lógica, todos superados en la suite de 16 prompts.
- Generación de código: la suite incluye 8 pruebas unitarias de Python en vivo, superadas en las cinco variantes.
- Generación de SQL y JSON.
- Decodificación especulativa con la cabeza MTP nativa: se lanza con --spec-type draft-mtp --spec-draft-n-max 2 y alcanza hasta 99,93 t/s en OQ2_3_Compact.
- Soporte de modo "thinking" del modelo base desactivado en las pruebas (enable_thinking=False); no se detalla si funciona habilitado.
- Ejecución parcial en CPU: soporta CPU universal con -ngl 0 --no-repack.
- Soporte de API OpenAI a través de llama-server, con interfaz web integrada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servidor de chat de desarrollo local en una GPU de 16 GB: usar la variante OQ2_3_Compact con -ngl 99 -c 4096 en una sola Radeon RX 9070 XT; los 22,32 GiB totales (con el shard de tabla en RAM) permiten mantener los pesos activos en VRAM y servir conversaciones a través de llama-server con API OpenAI.
- Generación de código en pipelines de desarrollo: con 16/16 en la suite de pruebas (8 tests unitarios de Python), el modelo es apto para asistencia de código local sin salida a la nube; la velocidad de 70-72 t/s de generación (tg128) es suficiente para autocompletado interactivo.
- Evaluación rápida de modelos MoE en estaciones de trabajo con VRAM limitada: permite comparar calidad de cuantización 2-bit/3-bit sin necesidad de dos GPU; la variante OQ3_HQ llega a 85,63 t/s en tg128 y es la de mayor calidad.
- Despliegue edge en máquinas con SSD como memoria de intercambio: el shard 2 con la tabla Engram/PLE permanece en RAM/SSD, mientras que solo los pesos activos se cargan en GPU; útil para servidores con poca VRAM.
- Investigación en técnicas de cuantización de bajo bit width: el repo sirve como banco de pruebas de la cuantización ODCE8 (E8 Voronoi + RHT + H-SVD) frente a GGUF convencional Q4_K_M.
- Razonamiento matemático y lógico offline: los 16 prompts (4 matemáticas, 2 lógica) se superan sin bucles, apto para entornos sin conexión con requisitos de privacidad.
- Prototipado de aplicaciones con OpenAI API sobre hardware propio: llama-server expone el endpoint OpenAI y la variante OQ3_HQ mantiene latencias comparables a un Q4_K_M en dos GPU, pero en una sola.

## Benchmarks y rendimiento

Datos de la model card, evaluados en 1× AMD Radeon RX 9070 XT 16 GB (gfx1201), frente a Unsloth UD-Q4_K_M en 2× RX 9070 XT. Misma suite de 16 prompts (greedy, temp=0, sin thinking).

| Variante | Shard 1 / 2 (GB) | Total GiB | GPU | Aciertos | pp128 (t/s) | pp512 (t/s) | tg128 (t/s) | MTP(2) dec (t/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OQ2_3_Compact | 12,45 / 11,52 | 22,32 | 1 | 16/16 (0 bucles) | 1045,81 | 1515,03–1722,45 | 70,26–72,28 | 99,93 |
| OQ3_UltraSmall | 15,49 / 8,00 | 21,87 | 1 | 16/16 (0 bucles) | 797,58 | 1361,64 | 63,24 | 70,56 |
| OQ3_Light | 14,98 / 11,52 | 24,68 | 1 | 16/16 (0 bucles) | 922,18 | 1570,21 | 66,38 | 63,08 |
| OQ3_Balanced | 15,49 / 11,52 | 25,15 | 1 | 16/16 (0 bucles) | 918,41 | 1569,47 | 65,09 | 74,38 |
| OQ3_HQ | 15,89 / 20,48 | 33,87 | 1 | 16/16 (0 bucles) | 964,44–1241,29 | 1596,76–1957,39 | 81,18–85,63 | 81,16 |
| UD-Q4_K_M (baseline) | — | 32,77 | 2 | 16/16 (0 bucles) | 742,69 | 1260,75 | 62,29–74,19 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; solo la suite interna de 16 prompts.

## Requisitos de hardware

- VRAM para inferencia: con OQ2_3_Compact (shard 1 de 12,45 GB) cabe en una GPU de 16 GB con contexto de 4K; OQ3_HQ requiere ~15,89 GB para el shard 1 y necesita además -ctk q8_0 -ctv q8_0 en 16 GB (la model card lo indica).
- GPU recomendadas: AMD Radeon RX 9070 XT 16 GB (gfx1201) es la referencia de las pruebas; soporte CUDA en NVIDIA y ROCm en AMD, así como CPU universal.
- Consumo de disco: entre 23,49 GB (OQ3_UltraSmall) y 36,37 GB (OQ3_HQ) por variante; el shard 2 con la tabla Engram/PLE puede quedarse en RAM o SSD.
- Despliegue: solo con el fork mhndayesh/octaquanta-llama.cpp (CMake con -DGGML_HIP=ON -DGGML_HIP_GRAPHS=ON -DAMDGPU_TARGETS=gfx1201); llama-server, llama-cli y llama-bench; CPU con -ngl 0 --no-repack.
- Throughput medido: 63–86 t/s de generación (tg128) y 797–1241 t/s de prefill corto (pp128) en 1× RX 9070 XT 16 GB. El baseline en 2 GPU alcanza 62,29–74,19 t/s, similar o inferior al OQ2 en una sola GPU.
- Latencia: la decodificación especulativa MTP(2) sube a 99,93 t/s en OQ2_3_Compact frente a ~70 t/s sin ella.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OctaQuanta-GGUF (OQ2_3_Compact) | ~56,4 B totales / ~3 B activos | no disponible | 16/16 en suite interna; tg128 ~70 t/s en 1× 16 GB | Apache 2.0 | Repo GGUF + fork llama.cpp |
| Unsloth UD-Q4_K_M (baseline del repo) | ~56,4 B totales / ~3 B activos | no disponible | 16/16; tg128 62–74 t/s en 2× 16 GB | Apache 2.0 (base) | llama.cpp estándar |
| Qwen/Qwen4-35B-A3B (original) | ~56,4 B totales / ~3 B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de cuantización E8 o con alternativas de distinto fabricante porque no figuran en la información disponible.

## Limitaciones y advertencias

- Requiere un fork no oficial de llama.cpp; stock llama.cpp y LM Studio no cargan los tipos GGML_TYPE_ODCE8_* y fallarán al abrir con librería estándar.
- Verificación limitada a 16 prompts internos en una única GPU; no hay resultados en benchmarks públicos (MMLU, HumanEval, GSM8K), sehingga su rendimiento relativo a otros modelos no está establecido.
- La cuantización de 2 bits es agresiva: la variante OQ2_3_Compact mezcla expertos de 2 y 3 bits, por lo que es la más susceptible de degradación en tareas sensibles aunque pase la suite.
- La cabeza MTP y la tabla Engram/PLE están separadas en dos shards; el shard 2 permanece en RAM/SSD y su disponibilidad afecta al rendimiento y al arranque.
- Sin datos de idiomas soportados ni de ventana de contexto en la información disponible.
- Repositorio recién creado (25/12/2026) con 0 descargas y 0 likes; comunidad no consolidada.
- La licencia Apache 2.0 del modelo base no garantiza derechos sobre el método de cuantización OctaQuanta si este tuviera términos propios no detallados; no figura aviso legal adicional en la model card.
- Riesgo habitual de alucinación y sesgos del modelo base Qwen4-35B-A3B; no se documentan ni evaluaciones de sesgo ni salvaguardas específicas.
- En GPU de 16 GB con OQ3_HQ es obligatorio activar KV cache q8_0; de lo contrario puede no caber.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp (rama octaquanta)
- Toolkit de cuantización: https://github.com/mhndayesh/OctaQuanta
- Colección OctaQuanta en Hugging Face: https://huggingface.co/collections/mhndayesh/octaquanta
- Paper de investigación ODC: https://github.com/mhndayesh/AtomODM-on-demand-construct
