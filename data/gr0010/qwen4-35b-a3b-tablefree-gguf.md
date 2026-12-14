# gr0010/Qwen4-35B-A3B-TableFree-GGUF

## Resumen

`Qwen4-35B-A3B-TableFree-GGUF` es una cuantización GGUF del modelo `wolledotai/Qwen4-35B-A3B-TableFree`, una variante del Qwen4-35B-A3B (arquitectura MoE con 35.875.202.944 parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B) a la que se ha eliminado la tabla PLE de capa 2 de 41 GB mediante destilación quirúrgica en dos etapas. El autor, `gr0010` (WolleAI / gr.bio), publica versiones cuantizadas con una técnica propia denominada Intact-Teacher Quantization-Aware Distillation (QAD), en lugar de post-entrenamiento cuantizado estándar (PTQ).

El resultado principal es un archivo único de 15,52 GB (`Q3_K_XL`) que se ejecuta en `llama.cpp` estándar sin archivo sidecar ni flag `--ple`, con visión nativa mediante `mmproj-BF16.gguf` (0,90 GB) y MTP (multi-token prediction) intacto. Frente al BF16 original con tabla PLE (112,81 GB en disco y 39,1 GiB de RAM de CPU), el Q3_K_XL reduce el peso 7,3× y el uso de RAM de CPU un 99% (0,40 GiB), con una recuperación del 98,75% en la media de dos suites de evaluación (AIME 2025 y ChartQA).

Es relevante porque demuestra que es posible eliminar la tabla de lookup PLE de Qwen4 sin degradar razonamiento, matemáticas, visión ni código, y porque ofrece un punto de despliegue realista en GPUs de 16 GB y Macs de 24 GB o más, con velocidades de 201,1 tok/s con MTP-2 en una RTX 4090 (1,83× respecto al BF16 original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), sin tabla PLE de capa 2 |
| Parametros totales | 35.875.202.944 (35,875B) |
| Parametros activos | ~3B (según nomenclatura A3B; no se detalla cifra exacta) |
| Longitud de contexto | 65.536 tokens (cap usado en las evaluaciones del autor) |
| Tipos de cuantizacion | Q3_K_XL (15,52 GB), Q4_K_XL (22,08 GB), Q8_K_XL (40,81 GB); mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file) + mmproj-BF16.gguf para visión |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B de arquitectura Mixture-of-Experts con 35,875B parámetros totales y aproximadamente 3B activos. La particularidad de esta variante es la eliminación de la tabla PLE (Layer-2 PLE table) de 41 GB: según el autor, quitarla de forma zero-shot rompe el modelo (perplejidad pasa de 4,6 a 30,8). Para evitarlo se aplicó una destilación quirúrgica en dos etapas que absorbe la tabla en el modelo BF16 `TableFree`, manteniendo intactos el encoder de visión (334 tensores) y el MTP del 7 de diciembre, con perplejidad resultante de 4,76 en BF16.

Sobre ese BF16 se construyeron las cuantizaciones `Q4_K_XL` y `Q3_K_XL` mediante Intact-Teacher QAD progresivo y optimización quirúrgica de tensores, sin tensores de 2 bits. Las perplejidades obtenidas son 4,82 (Q4) y 4,92 (Q3), y el Q8_K_XL alcanza PPL 4,762 con Top-1 del 96,8%. El autor indica que el Q3_K_XL supera al PTQ estándar de 4 bits con el tamaño de un 3 bits. Todo el proyecto (base BF16 table-free, cuantizaciones y benchmarks) se completó con menos de 150 USD de cómputo en RunPod.

## Capacidades

- Generación de texto y razonamiento multi-paso (modo de razonamiento con `--reasoning-effort high` en las evaluaciones).
- Razonamiento matemático avanzado (AIME 2025: 90,0% en Q3_K_XL, 96,3% en un seed bonus).
- Comprensión visual image-text-to-text mediante `mmproj-BF16.gguf` (ChartQA: 94,0% en Q3_K_XL).
- Generación de código (LiveCodeBench v6: 56,7% en Q3_K_XL).
- Conocimiento científico (GPQA-Diamond: 84,0%; 86,4% sobre 184 ítems).
- Soporte de tool calling y trabajo agéntico con fundamento en herramientas (el autor indica que se mantiene casi sin pérdida).
- MTP (multi-token prediction) para decodificación especulativa, con 0 MiB de VRAM adicional salvo que se active.
- Capacidades multilingües: no disponible (no se detallan idiomas).
- Etiquetas think: la model card menciona `--reasoning-effort high`, pero no detalla el formato de etiquetas de razonamiento.

## Casos de uso

- Despliegue en GPU de 16 GB: el Q3_K_XL (13,69 GiB de VRAM, 14,06 GiB con MTP-2) permite servir un MoE de 35B en tarjetas como RTX 4080, RTX 4090 o A4000 de 16 GB, algo inviable con el BF16 original de 112,81 GB.
- Estaciones de trabajo Mac de 24 GB o más: el archivo único de 15,52 GB y el bajo consumo de RAM de CPU (0,40 GiB frente a 39,1 GiB) lo hacen adecuado para Mac con memoria unificada de 24 GB o más.
- Asistentes conversacionales con contexto largo: la ventana de 65.536 tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos en una sola pasada.
- Análisis de gráficos y documentos con imagen: con el encoder de visión (`mmproj-BF16.gguf`, 0,90 GB) y un 94,0% en ChartQA, es apto para extraer datos de gráficas, tablas e informes escaneados.
- Razonamiento matemático y científico en pipelines de apoyo: los resultados en AIME 2025 (90,0%) y GPQA-Diamond (84,0–86,4%) lo sitúan como candidato para tutoría técnica, verificación de cálculos y resolución de problemas de nivel avanzado.
- Generación de código asistida y agentes con herramientas: el soporte de tool calling y el 56,7% en LiveCodeBench v6 permiten integrarlo en flujos de revisión de código o agentes que consultan APIs.
- Inferencia de baja latencia en producción: 201,1 tok/s medianos con MTP-2 en una RTX 4090 (1,83× respecto al BF16) y 232 tok/s medianos / 274 de pico reportados para Q3_K_XL, suficiente para servicios interactivos.
- Entorno de desarrollo con `llama.cpp` estándar: al ser un archivo único sin sidecar ni flag `--ple`, simplifica el empaquetado en contenedores y despliegues reproducibles.

## Benchmarks y rendimiento

| Modelo | Disco total | RAM PLE CPU | MTP-2 misma GPU | AIME 2025 (30) | ChartQA Vision (100) | Media 2 suites |
|---|---:|---:|---:|---:|---:|---:|
| Stock Qwen4 BF16 (+41 GB PLE) | 112,81 GB | 39,1 GiB | 110,1 tok/s (1,00×) | 93,3% (28/30) | 93,0% (93/100) | 93,2% |
| TableFree BF16 | 71,81 GB | 0,97 GiB | 161,7 tok/s (1,47×) | no disponible | 93,0% (93/100) | no disponible |
| TableFree Q3_K_XL | 15,52 GB | 0,40 GiB | 201,1 tok/s (1,83×) | 90,0% (27/30) | 94,0% (94/100) | 92,0% (98,75%) |

Datos adicionales del Q3_K_XL: GPQA-Diamond 84,0% (84/100) y 86,4% sobre 184 ítems (frente al 86,9% oficial de Stock); LiveCodeBench v6 56,7% (17/30); AIME bonus seed 96,3% (26/27). El Q4_K_XL obtuvo 91,0% en ChartQA-100 (164,1 tok/s) y 169/200 (84,5%) en la evaluación de 5 suites, frente a 170/200 (85,0%) del Q3_K_XL y 167/200 (83,5%) de un PTQ estándar de 4 bits. El Q8_K_XL reporta PPL 4,762 y Top-1 96,8%.

Las mediciones se realizaron con `llama.cpp` (`9aeaa88`), `--reasoning-effort high`, cap de 65.536, `seed=101` y `gt65k=0`.

## Requisitos de hardware

- VRAM estimada: Q3_K_XL 13,69 GiB (14,06 GiB con MTP-2); Q4_K_XL 19,61 GiB; Q8_K_XL 37,05 GiB; encoder de visión `mmproj-BF16` 0,84 GiB.
- GPU recomendadas: RTX 4090 (16/24 GB) para Q3_K_XL; GPUs de 24 GB para Q4_K_XL; GPUs de 48 GB o más (A6000, A100 80 GB, H100) para Q8_K_XL.
- Cabe en GPU de consumo: sí, Q3_K_XL en GPUs de 16 GB (RTX 4080, RTX 4090, A4000) y Q4_K_XL en GPUs de 24 GB (RTX 3090, RTX 4090).
- Mac: Q3_K_XL en Mac de 24 GB o más; Q4_K_XL en Mac de 32 GB o más; Q8_K_XL en Mac de 64 GB o más.
- Opciones de despliegue: `llama.cpp` estándar (single-file, sin `--ple`); el autor menciona que el BF16 safetensors base sirve para vLLM, transformers, fine-tuning y RL.
- Latencia y throughput: 201,1 tok/s medianos con MTP-2 en una RTX 4090 para Q3_K_XL (232 tok/s medianos y 274 de pico reportados); 164,1 tok/s para Q4_K_XL; 161,7 tok/s para TableFree BF16; 110,1 tok/s para el BF16 original.
- RAM de CPU: 0,40 GiB para Q3_K_XL frente a 39,1 GiB del BF16 original (reducción del 99%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2025 | ChartQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Stock BF16 | 35,875B (MoE) | no disponible | 93,3% | 93,0% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-TableFree BF16 | 35,875B (MoE) | no disponible | no disponible | 93,0% | Apache 2.0 | Hugging Face (wolledotai) |
| Qwen4-35B-A3B-TableFree Q3_K_XL (este) | 35,875B (MoE) | 65.536 | 90,0% | 94,0% | Apache 2.0 | Hugging Face (gr0010) |
| PTQ estándar de 4 bits (referencia del autor) | 35,875B (MoE) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo Qwen4-35B-A3B porque la model card no referencia otros modelos de la misma categoría. El Q3_K_XL sacrifica 3,3 puntos en AIME 2025 respecto al BF16 original a cambio de reducir el peso 7,3× y aumentar 1,83× la velocidad, y supera ligeramente al original en ChartQA (94,0% frente a 93,0%).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan sesgos específicos).
- Riesgo de alucinación: la eliminación de la tabla PLE degrada el conocimiento de nombres propios en modo cerrado; el autor reporta TriviaQA de 80,2% a 57,3% en BF16, por lo que la precisión en datos factuales memorizados es menor.
- Limitaciones de contexto: las evaluaciones usan un cap de 65.536 tokens; no se documenta comportamiento más allá de ese límite.
- Idiomas: no disponible; no se especifica la cobertura multilingüe del modelo.
- Licencia: Apache 2.0, lo que permite uso comercial con atribución y aviso de cambios; el modelo base también es Apache 2.0.
- Caveat de producción: la cuantización Q3_K_XL está optimizada para GPUs de 16 GB; si la aplicación requiere máxima fidelidad factual, conviene usar Q4_K_XL o Q8_K_XL, con mayor consumo de VRAM.
- El MTP consume 0 MiB de VRAM salvo que se active; al activarlo, el uso sube de 13,69 a 14,06 GiB en Q3_K_XL.
- Los benchmarks provienen del autor y se midieron con una configuración concreta de `llama.cpp`; no se han replicado de forma independiente en la información disponible.
- La model card no detalla datos de entrenamiento ni composición del dataset del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base BF16: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree
- WolleAI: https://wolle.ai
- gr.bio: https://gr.bio
- Hilo en X: https://x.com/grdotbio/status/2131421996013490547
- Qwen team en Hugging Face: https://huggingface.co/Qwen
