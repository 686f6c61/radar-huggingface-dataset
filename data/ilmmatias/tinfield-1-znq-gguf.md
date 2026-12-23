# ilmmatias/Tinfield-1-ZNQ-GGUF

## Resumen

Tinfield-1-ZNQ-GGUF es una coleccion de cuantizaciones dinámicas en formato GGUF del modelo Tinfield-1, un modelo de lenguaje de 125.743.653.760 parámetros desarrollado por badtheorylabs y cuantizado por el usuario ilmmatias. La arquitectura es un transformer híbrido MoE de 48 capas que combina Gated Delta Net con atención completa y 512 expertos enrutados, con pesos nativos en BF16. Esta ficha describe específicamente el repositorio de cuantizaciones, no el modelo base original.

La relevancia de este repositorio reside en que ofrece diez niveles de cuantización ZNQ (desde ZNQ7_L hasta ZNQ2_M) con métricas de fidelidad medidas frente a los logits de referencia en BF16, además de una matriz de importancia (imatrix) de covarianza de rango 32 y un shard separado de Per-Layer Embeddings (PLE) que reduce el espacio ocupado en memoria en 58 GB respecto a la versión BF16. Esto permite ejecutar un modelo de 125B parámetros en configuraciones de hardware que de otro modo serían inviables, manteniendo una coincidencia top-1 superior al 90 % incluso en los niveles de 2 bits.

El modelo está publicado bajo licencia Apache 2.0 y requiere un build de llama.cpp con soporte ZNQ (mantenido por el mismo autor de la cuantización). El repositorio completo ocupa 1.323,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: Gated Delta Net + Full Attention, 48 capas, 512 expertos enrutados |
| Parámetros totales | 125.743.653.760 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ZNQ dinámico en 10 niveles: ZNQ7_L, ZNQ6_L, ZNQ5_L, ZNQ5_M, ZNQ4_L, ZNQ4_M, ZNQ3_L, ZNQ3_M, ZNQ2_L, ZNQ2_M; más BF16 de referencia y PLE en ZNQ7_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shard PLE separado, imatrix GGUF y logits de referencia en `.kld` |

Tamaños de los ficheros principales (GiB / GB):

| Fichero | Tamaño (GiB / GB) | Descripción |
|---|---:|---|
| `Tinfield-1-ZNQ7_L.gguf` | 115,57 / 124,09 | Casi sin pérdida (97,58 % top-1, KLD 0,00649) |
| `Tinfield-1-ZNQ6_L.gguf` | 99,75 / 107,11 | Alta precisión (97,58 % top-1, KLD 0,00678) |
| `Tinfield-1-ZNQ5_L.gguf` | 87,35 / 93,79 | Punto dulce de 5 bits (97,26 % top-1, KLD 0,00874) |
| `Tinfield-1-ZNQ5_M.gguf` | 80,51 / 86,45 | 5 bits equilibrado (97,06 % top-1, KLD 0,00954) |
| `Tinfield-1-ZNQ4_L.gguf` | 72,22 / 77,55 | 4 bits de alta fidelidad (96,60 % top-1, KLD 0,01165) |
| `Tinfield-1-ZNQ4_M.gguf` | 66,46 / 71,36 | 4 bits compacto (96,06 % top-1, KLD 0,01667) |
| `Tinfield-1-ZNQ3_L.gguf` | 58,36 / 62,66 | 3 bits eficiente (95,30 % top-1, KLD 0,02270) |
| `Tinfield-1-ZNQ3_M.gguf` | 52,19 / 56,04 | 3 bits compacto (93,98 % top-1, KLD 0,03581) |
| `Tinfield-1-ZNQ2_L.gguf` | 46,44 / 49,87 | 2 bits por debajo de 50 GB (92,53 % top-1, KLD 0,05255) |
| `Tinfield-1-ZNQ2_M.gguf` | 42,19 / 45,30 | 2 bits ultrac compacto (90,96 % top-1, KLD 0,07556) |
| `Tinfield-1-ple-ZNQ7_S.gguf` | 41,72 / 44,80 | Shard PLE cuantizado (ahorra 58 GB frente a `ple-BF16`) |
| `Tinfield-1-imatrix.gguf` | 5,41 / 5,81 | Matriz de importancia de covarianza rango 32 (722 chunks sobre `imatrix-5M-chatml.txt`) |
| `Tinfield-1-BF16.kld` | 127,0 / 136,4 | Logits de referencia BF16 + ple-BF16 sobre `eval-500K-chatml.txt` |

Incluidos además: `Tinfield-1-BF16.gguf` (235 GiB), `Tinfield-1-ple-BF16.gguf` (96 GiB), `Tinfield-1-mtp-BF16.gguf` (7,3 GiB), `Tinfield-1-mmproj-BF16.gguf` (866 MiB), `imatrix-5M-chatml.txt` y `eval-500K-chatml.txt`.

## Arquitectura y entrenamiento

Tinfield-1 es un modelo MoE híbrido de 48 capas con 512 expertos enrutados y pesos nativos en BF16. La arquitectura combina capas de Gated Delta Net (del ámbito de los modelos de estado espacio, SSM) con capas de atención completa, lo que produce un modelo híbrido secuencial en lugar de un transformer denso puro. Según la model card, el 96,02 % de los parámetros principales residen en los expertos enrutados `ffn_gate_up_exps` y `ffn_down_exps` repartidos en las 48 capas.

El repositorio no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada. Lo que sí documenta es el proceso de cuantización: todas las variantes ZNQ se generan con un imatrix de covarianza de direcciones frecuentes (rango 32) aplicando `Woodbury Block-32 GPTQ` con dos barridos de `Block-32 CD` y tres barridos de `CD` elemento a elemento. Se protegen tensiones sensibles (`ffn_gate_inp`, `ffn_gate_inp_shexp`, `ssm_conv1d`, `indexer.*`, `hc_*`, `output_hc_*`, `ple_key`, `ple_value` en F32; `ssm_beta_alpha` en BF16) y se aplica tiering asimétrico por capa porque las capas finales e iniciales presentan una curtosis de activación extrema (hasta un ratio de pico de 17.201× en `blk.47.ffn_down_exps`). Se identifican 6 capas de pico (`blk.41, 42, 44, 45, 46, 47`) y 10 capas calientes (`blk.0, 2, 10, 34, 36, 37, 38, 39, 40, 43`) en `ffn_down_exps`.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational` y `endpoints_compatible`).
- Cuantización de alta fidelidad en múltiples niveles de precisión (2 a 7 bits) con métricas de fidelidad medidas frente a BF16.
- Despliegue mediante llama.cpp con perfilado offload/mmap del shard PLE mediante `--shard Tinfield-1-ple-ZNQ7_S.gguf`.
- Ejecución de un modelo de 125B parámetros en configuraciones de memoria reducida gracias a las cuantizaciones de 2 y 3 bits.
- Soporte de multimodalidad parcial derivado del fichero `Tinfield-1-mmproj-BF16.gguf` (proyector mmproj incluido; las capacidades concretas de visión no están detalladas en la model card).
- Soporte de predicción multi-token (MTP) mediante `Tinfield-1-mtp-BF16.gguf`, si bien no se documenta si está integrado en el flujo de llama.cpp.
- Capacidades de razonamiento, código, matemáticas, tool calling y agentes: no detalladas en la información proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Despliegue de un modelo de 125B en una única GPU de inferencia: las variantes ZNQ2_L (49,87 GB) y ZNQ2_M (45,30 GB) permiten cargar el modelo en GPUs de 48 GB (por ejemplo, A6000 o RTX 6000 Ada) o en configuraciones multi-GPU consumer, a costa de un KLD entre 0,05 y 0,075.
- Servicio de chat conversacional con llama.cpp: el repositorio está etiquetado como `endpoints_compatible` y `conversational`, y se puede exponer mediante el servidor de llama.cpp usando el shard PLE separado para mantenerlo mmap'd.
- Evaluación de la degradación de calidad por cuantización: el fichero `Tinfield-1-BF16.kld` y los scripts `eval-500K-chatml.txt` permiten reproducir con `llama-perplexity --kl-divergence` la medición de PPL y KLD de cualquier variante.
- Investigación en cuantización MoE: el imatrix de covarianza de rango 32 y la receta de tiering asimétrico por capa sirven como referencia reproducible para cuantizar otros MoE con curtosis de activación extrema.
- Prototipado en entornos con VRAM limitada: la variante ZNQ3_M (56,04 GB) o ZNQ3_L (62,66 GB) ofrece un equilibrio entre tamaño y fidelidad (KLD 0,036 y 0,023 respectivamente) para pruebas de calidad antes de pasar a una variante mayor.
- Despliegue con offload de PLE: el diseño de shard PLE separado permite mantener los embeddings (44,80 GB en ZNQ7_S) fuera de la VRAM y evitar los 96 GiB que ocupa en BF16.
- Integración en pipelines que requieran un modelo de gran escala con licencia permisiva: Apache 2.0 permite uso comercial sin restricciones de copyleft, siempre que se use un build de llama.cpp con soporte ZNQ.

## Benchmarks y rendimiento

Evaluación sobre el corpus `eval-500K-chatml.txt` (267 chunks × 2.048 tokens) con `llama-perplexity --kl-divergence` frente a `Tinfield-1-BF16.gguf` + `Tinfield-1-ple-BF16.gguf` (PPL media de referencia: 3,100588 ± 0,012047):

| Cuant | Tamaño (GiB / GB) | PPL media | ΔPPL (%) | KLD media | Top-1 igual |
|---|---:|---:|---:|---:|---:|
| BF16 + ple-BF16 (referencia) | 234,34 / 251,62 (+96,0 GiB PLE) | 3,1006 | 0,000 % | 0,00000 | 100,00 % |
| ZNQ7_L | 115,57 / 124,09 | 3,1071 | +0,209 % | 0,00649 | 97,58 % |
| ZNQ6_L | 99,75 / 107,11 | 3,1074 | +0,220 % | 0,00678 | 97,58 % |
| ZNQ5_L | 87,35 / 93,79 | 3,1093 | +0,280 % | 0,00874 | 97,26 % |
| ZNQ5_M | 80,51 / 86,45 | 3,1083 | +0,250 % | 0,00954 | 97,06 % |
| ZNQ4_L | 72,22 / 77,55 | 3,1023 | +0,055 % | 0,01165 | 96,60 % |
| ZNQ4_M | 66,46 / 71,36 | 3,1222 | +0,698 % | 0,01667 | 96,06 % |
| ZNQ3_L | 58,36 / 62,66 | 3,1133 | +0,410 % | 0,02270 | 95,30 % |
| ZNQ3_M | 52,19 / 56,04 | 3,1104 | +0,317 % | 0,03581 | 93,98 % |
| ZNQ2_L | 46,44 / 49,87 | 3,1321 | +1,017 % | 0,05255 | 92,53 % |
| ZNQ2_M | 42,19 / 45,30 | 3,1678 | +2,167 % | 0,07556 | 90,96 % |

Todos los niveles ZNQ se evaluaron con `--shard Tinfield-1-ple-ZNQ7_S.gguf`.

## Requisitos de hardware

- VRAM estimada para inferencia: según el tamaño del fichero más el shard PLE (44,80 GB) y el margen de contexto/KV cache. Los niveles ZNQ7_L (~169 GB en total) y ZNQ6_L (~152 GB) requieren configuraciones multi-GPU o nodos con más de 160 GB de memoria; ZNQ5_L (~139 GB), ZNQ5_M (~131 GB) y ZNQ4_L (~122 GB) son aptos para dos GPUs de 80 GB; ZNQ4_M (~116 GB) y ZNQ3_L (~107 GB) caben en dos A100/H100 de 64-80 GB; ZNQ3_M (~101 GB), ZNQ2_L (~95 GB) y ZNQ2_M (~90 GB) se aproximan a una o dos GPUs de 48-80 GB.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) en configuraciones de una o dos unidades según nivel; RTX 4090 (24 GB) no permite cargar el modelo completo y exige offload a RAM/almacenamiento con el shard PLE mmap'd.
- RAM/almacenamiento: el shard PLE (44,80 GB en ZNQ7_S) puede permanecer mmap'd fuera de VRAM; el repositorio completo ocupa 1.323,2 GB.
- Opciones de despliegue: llama.cpp con build ZNQ (https://github.com/ilmmatias/llama.cpp), usando `--shard Tinfield-1-ple-ZNQ7_S.gguf`. No se documenta compatibilidad con vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El único punto de comparación disponible es el propio modelo base `badtheorylabs/Tinfield-1` en BF16 (225,74 GB de pesos, 235 GiB), del que este repositorio es una versión cuantizada con pérdida media de PPL entre +0,055 % (ZNQ4_L, 77,55 GB) y +2,167 % (ZNQ2_M, 45,30 GB) y coincidencia top-1 entre 96,60 % y 90,96 %. No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) del modelo base ni de alternativas.

## Limitaciones y advertencias

- Los datos de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) no están disponibles; la única evaluación publicada es de perplejidad y divergencia KL sobre un corpus concreto de chatml, lo que no garantiza el rendimiento en otras tareas.
- Los datos de entrenamiento, idiomas soportados, longitud de contexto y alineación (RLHF/DPO) del modelo base no están documentados en esta información.
- Las cuantizaciones ZNQ requieren un build de llama.cpp específico (fork con soporte ZNQ de ilmmatias); no funcionan en builds estándar de llama.cpp ni en otras herramientas que no soporten este formato.
- El shard PLE separado debe cargarse explícitamente con `--shard`; omitirlo producirá errores de carga o resultados incorrectos.
- La calidad degrada de forma notable en los niveles bajos: ZNQ2_M presenta un ΔPPL de +2,167 % y solo un 90,96 % de coincidencia top-1, lo que puede afectar a tareas sensibles al detalle.
- Los pesos de referencia y los logits `.kld` requieren más de 250 GB de almacenamiento para reproducir la evaluación.
- La licencia Apache 2.0 permite uso comercial con atribución y aporte de cambios; no existen restricciones de copyleft, pero conviene verificar los términos del modelo base `badtheorylabs/Tinfield-1`.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al no haber evaluación de tareas, no es posible cuantificar el riesgo de alucinación en producción.
- Las capacidades multimodales (proyector mmproj incluido) y MTP no están documentadas en cuanto a su integración en el flujo de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/ilmmatias/Tinfield-1-ZNQ-GGUF
- Modelo base: https://huggingface.co/badtheorylabs/Tinfield-1
- Fork de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
