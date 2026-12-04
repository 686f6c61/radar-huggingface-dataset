# MistVVK/Qwen3.8-27B-QSA-Twindex

## Resumen

Qwen3.8-27B-QSA-Twindex no es un modelo de lenguaje en sentido estricto, sino un artefacto de calibración offline en formato `.twx` (formato `TWX1` v1) para el modelo `higa2515/Qwen3.8-27B-QSA-BF16` y todas sus variantes que compartan los mismos pesos del indexador QSA. Lo publica el usuario MistVVK bajo licencia Apache 2.0 y su función es alimentar el motor de inferencia XeStrata con una caché de índices comprimida en VRAM para la selección coarse-to-fine de bloques en atención dispersa (QSA) sobre contextos largos.

El fichero contiene, para cada una de las 16 capas de atención completa QSA (capas físicas 3, 7, 11, ..., 63), un vector medio y dos matrices de proyección de 64 x 128 ajustadas mediante PCA con ecualización de Hadamard sobre la métrica de query (D = 128 -> 64, regularización 1e-6). El artefacto va indexado por el SHA-256 de los pesos canónicos del indexador, de modo que el motor lo carga automáticamente cuando detecta esa huella en el modelo.

Su relevancia es práctica: permite reducir el coste de memoria y acelerar el prefill en contextos de 64K y 128K sin degradar la calidad de forma significativa (KL media de 0,000131 a 64K y 0,003447 a 128K en las pruebas del autor), con aceleraciones de prefill superiores al 24% a 128K en una NVIDIA L4. Es, por tanto, una pieza de infraestructura para quien despliegue Qwen3.8-27B con atención dispersa en XeStrata, no un checkpoint entrenado de forma convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | artefacto de calibración (no es un modelo neuronal); asociado a transformer Qwen3.8-27B con atención dispersa QSA |
| Parametros totales | no disponible (el artefacto pesa 1.056.832 bytes; el modelo base declara 27B en el nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica al artefacto; el modelo base se evalúa hasta 131.072 tokens |
| Tipos de cuantizacion | el artefacto es independiente de la cuantización; validado con fp32, bf16, fp16, int8 y nvfp4 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.twx` (formato `TWX1` v1); el script de calibración es 0BSD |

## Arquitectura y entrenamiento

El artefacto se genera con el script `twindex_fit.py` del repositorio `MistVVK/llm-weight-tools` y consiste en un ajuste PCA con ecualización de Hadamard sobre la métrica de query de cada capa QSA. Para cada una de las 16 capas se almacena un vector medio y dos matrices de 64 x 128 que proyectan las queries de dimensión 128 a un espacio de 64 dimensiones, con regularización 1e-6. El ajuste se realizó sobre 131.072 tokens repartidos en dos particiones disjuntas: 32.768 bloques agrupados por 15.872 queries de cabeza por capa en las 16 capas QSA.

Los resultados de la calibración reportados por el autor son una energía compartida media del 55,2% (rango 26,5%-87,5%) y una varianza explicada media de la PCA sobre la métrica de query del 98,74% (rango 95,93%-99,58%). El fichero se generó dos veces con `OMP_NUM_THREADS=1` y `OPENBLAS_NUM_THREADS=1` y ambas copias se compararon byte a byte con `cmp`, lo que aporta reproducibilidad determinista. No hay entrenamiento con RLHF ni DPO: es un ajuste estadístico offline sobre activaciones del modelo base.

## Capacidades

- Proporciona al motor XeStrata una caché de índices comprimida en VRAM para la selección coarse-to-fine de bloques en atención dispersa QSA sobre contextos largos.
- Mantiene una caché caliente dinámica en GPU junto a la caché comprimida, reduciendo el consumo de VRAM en inferencia con contextos de 64K y 128K.
- Compatible con GGUFs embebidos (`higa2515/Qwen3.8-27B-QSA-GGUF`), con indexadores sidecar (`qsa-indexers.safetensors` emparejados con cualquier GGUF `Qwen3.8-27B`) y con ejecuciones `Looped-Qwen3.8-27B` + QSA con T = 2 y T = 3, que comparten las 16 capas físicas QSA.
- Validado con cuantizaciones fp32, bf16, fp16, int8 y nvfp4 del modelo base, con recall@1280 y attention-mass@1280 superiores al 99% en 64K y 128K.
- Carga automática por coincidencia de SHA-256 del indexador (`49b87f80c3b5aa169c222dded7a4f8d530bca63076e32700a693384fff332866`), lo que evita configuraciones manuales.
- Modos de operación `Auto` (activa solo si hay presión de VRAM) y `ForceOn` (fuerza la ruta dispersa), con verificación de identidad bit a bit cuando `Auto` no se activa.

## Casos de uso

- Despliegue de Qwen3.8-27B con contextos de 128K en GPUs con VRAM ajustada: el artefacto permite que `Auto` active `mode=auto-vram` y libere 203,1 MiB de VRAM en una L4, doblando el tamaño de chunk de prompt de 512 a 1.024 tokens y acelerando el prefill un 24,6% (de 424,8 a 529,2 tok/s).
- Inferencia de larga duración con decodificación especulativa: en 64K con `--spec-follow` de 64 filas, `ForceOn` mantiene 64/64 tokens de seguimiento exactos y una KL media de 0,000131, adecuado para pipelines de generación con verificación.
- Servicio de chat con documentos extensos: la recall@1280 del 99,30% a 128K y del 99,87% a 64K garantiza que la selección de bloques no pierda contexto relevante en tareas de retrieval aumentado.
- Evaluación comparativa de motores de atención dispersa: sirve como referencia reproducible (hash determinista, doble generación con `cmp`) para validar implementaciones de QSA en distintas GPUs (L4, RTX 4070, Arc Pro B70, RX 9060 XT).
- Ejecución en hardware consumer y profesional variado: el artefacto se ha validado en NVIDIA L4 (23.034 MiB), RTX 4070, Intel Arc Pro B70 y AMD Radeon RX 9060 XT, con KL media nula a 4K en todos ellos.
- Experimentación con `Looped-Qwen3.8-27B` + QSA: con T = 3 a 32K comparte el mismo SHA-256 del indexador, expande las 16 capas a 24/24 visitas de atención, ahorra 48,9 MiB de VRAM y mantiene 32/32 tokens greedy idénticos.
- Integración en pipelines de CI para modelos: el script de calibración es reproducible y el hash del fichero (`0636cb0f82a96c2ae859564551bcd04e82a1bc03edb831e34df12470c5144734`) permite verificar artefactos en integración continua.

## Benchmarks y rendimiento

Datos de validación publicados por el autor (no son benchmarks estándar de calidad de modelo, sino métricas de fidelidad y rendimiento del artefacto):

| Escenario | Métrica | Resultado |
|---|---|---|
| Held-out 128K (32.119 bloques) | recall@1280 fp32/bf16/fp16/int8 | 99,30% |
| Held-out 128K | recall@1280 nvfp4 | 99,15% |
| Held-out 128K | attention-mass@1280 fp32/bf16/fp16/int8 | 99,61% |
| Held-out 128K | attention-mass@1280 nvfp4 | 99,56% |
| Held-out 64K (16.384 bloques) | recall@1280 fp32/bf16/fp16/int8 | 99,87% |
| Held-out 64K | recall@1280 nvfp4 | 99,84% |
| Held-out 64K | attention-mass@1280 fp32/bf16/fp16/int8 | 99,96% |
| Held-out 64K | attention-mass@1280 nvfp4 | 99,95% |
| Autochequeo offline vs GPU `sel_blocks` | coincidencia exacta | 100,0000% (1.888 + 2.048 queries) |
| L4, 64K, ForceOn | VRAM liberada / KL media / PPL | 85,2 MiB / 0,000131 / 1,2359 -> 1,2375 (+0,130%) |
| L4, 128K, Auto | VRAM liberada / prefill | 203,1 MiB / 424,8 -> 529,2 tok/s (+24,6%) |
| L4, 128K, ForceOn | prefill / KL media / PPL | 530,4 tok/s (+24,9%) / 0,003447 / 2,0947 -> 2,1208 (+1,241%) |
| Arc Pro B70, 4K y 128K | KL media / top-1 | 0,000000 / 100,00% |
| RX 9060 XT, 4K | KL media / top-1 | 0,000000 / 100,00% |
| Looped T = 3 + QSA, 32K | VRAM liberada / top-1 | 48,9 MiB / 100,00% |

## Requisitos de hardware

- VRAM del artefacto: 1.056.832 bytes en disco; en VRAM ocupa una caché comprimida por capa, con ahorros medidos de 48,9 MiB a 85,2 MiB en 64K y de 203,1 MiB a 128K según el caso.
- GPUs validadas por el autor: NVIDIA L4 (23.034 MiB, sm_89), NVIDIA RTX 4070, Intel Arc Pro B70 y AMD Radeon RX 9060 XT. No se han publicado pruebas en A100, H100 ni en GPUs consumer de gama alta distintas de la RTX 4070.
- Cabe en GPUs consumer: RTX 4070 con `contrib-llvm` a 4K (87,7 tok/s prefill, 5,71 tok/s decode) y RX 9060 XT a 4K (169,3 tok/s prefill, 10,54 tok/s decode).
- Motor de despliegue: exclusivamente XeStrata (`https://github.com/MistVVK/XeStrata`), invocado con `--native` y `--qsa-indexer`, y variables `XESTRATA_TWINDEX` / `XESTRATA_TWINDEX_DIR`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia en L4: 699,6 tok/s prefill y 13,71 tok/s decode a 4K; 695,4 / 13,51 tok/s a 64K; 529,2 / 13,18 tok/s a 128K con `Auto`.
- En Intel Arc Pro B70: 1.343,3 / 24,60 tok/s a 4K y 1.150,4 / 23,81 tok/s a 128K.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje y no existen alternativas públicas equivalentes de calibración Twindex para QSA documentadas en la información proporcionada. La comparación natural sería contra la ejecución nativa QSA sin Twindex, que el propio autor reporta en las tablas de rendimiento anteriores (por ejemplo, 424,8 frente a 529,2 tok/s de prefill a 128K en L4).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base `higa2515/Qwen3.8-27B-QSA-BF16` o una variante con el mismo SHA-256 de indexador; con otra huella no se carga.
- Solo funciona con el motor XeStrata; no hay soporte documentado en otros runners.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB según la ficha de Hugging Face, lo que sugiere un artefacto muy reciente y sin validación independiente por parte de la comunidad.
- Las métricas de calidad (KL, PPL, top-1) son autoinformadas por el autor; no se han publicado evaluaciones de terceros.
- El modo `ForceOn` introduce degradación medible: a 128K la PPL sube un 1,241% y el top-1 baja al 98,44%; no es recomendable en tareas sensibles a la fidelidad exacta.
- El modo `Auto` no se activa si no hay presión de VRAM (a 4K y 64K en L4 permanece inactivo), por lo que el beneficio solo aparece en contextos largos o GPUs con poca memoria.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo base en la información proporcionada.
- La licencia Apache 2.0 cubre el artefacto, pero el uso comercial del modelo base depende de la licencia de `higa2515/Qwen3.8-27B-QSA-BF16`, que no se detalla en la información disponible.
- El identificador del modelo (`Qwen3.8-27B`) y las fechas de creación (2026-11-30) no se corresponden con ningún modelo Qwen publicado oficialmente según la información disponible; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MistVVK/Qwen3.8-27B-QSA-Twindex
- Modelo base: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- GGUF embebido: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de calibración: https://github.com/MistVVK/llm-weight-tools
- Paper de referencia: arXiv:2611.25078 (citado en los tags)
