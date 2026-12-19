# madhajjer/Qwen4-35B-A3B-GTX1050-setup

## Resumen

Este repositorio no contiene pesos de un modelo nuevo, sino una receta probada y reproducible para ejecutar Swift-Qwen4-35B-A3B (y la variante base Qwen4-35B-A3B) en hardware muy limitado: una GTX 1050 Mobile con 4 GiB de VRAM (arquitectura Pascal, `sm_61`) y 14 GiB de RAM. El autor, madhajjer, publica scripts, parches y mediciones para tres rutas de ejecución distintas sobre llama.cpp y Strata, todas ellas compartiendo una re-cuantización de un único tensor (`token_embd.weight` de BF16 a Q4_1) y un shard PLE `ngram-BF16` sin pérdida.

El modelo subyacente es un MoE de 35B parámetros totales con 3B activos por token, distribuido en formato GGUF y orientado a generación de texto. La relevancia de esta ficha radica en que documenta cómo llevar un modelo de ese tamaño a una GPU de gama baja mediante cuantización agresiva (IQ3_XXS), optimizaciones específicas para Pascal y TurboQuant KV, con métricas medidas de throughput, VRAM y calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, según nomenclatura A3B del modelo base |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | 32K (perfil Strata + MTP y llama.cpp upstream); 80K con TurboQuant KV `q8_0/turbo3` |
| Tipos de cuantización | IQ3_XXS (shard 1), Q4_1 en `token_embd.weight`, `ngram-BF16` o `ngram-Q8_0` en shard PLE, KV `k8v4` o `q8_0/turbo3` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia por token propio de un modelo de 3B manteniendo la capacidad de representación de uno de 35B. La variante Swift-Qwen4-35B-A3B-GSQ-RCO es un ajuste derivado de Qwen4-35B-A3B; la model card no detalla el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento, sino en la receta de despliegue: re-cuantización de `token_embd.weight` de BF16 a Q4_1 (reducción de ~700 MB de RAM, KLD de 0.026-0.036 y PPL sin cambios), uso de un shard PLE `ngram-BF16` sin pérdida (0 VRAM adicional), parches para `sm_61` con QSA dispersa fusionada y LUT de centroides con `__shfl_sync`, y un port de TurboQuant KV (`q8_0/turbo3`) que mejora un 18.2% la velocidad a 13K de profundidad y reduce 68 MiB de VRAM frente a `q8_0/q4_0` upstream. La ruta Strata 0.1.79 añade decodificación especulativa con MTP (multi-token prediction).

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp y Strata.
- Razonamiento de múltiples pasos y modo agente (perfil `agent` en los scripts de servicio).
- Contexto largo: hasta 32K en configuración estándar y hasta 80K con TurboQuant KV; validado con pruebas NIAH de 12K (3/3) y prompts de hasta 56K en Driftwood.
- Capacidad matemática medida en AIME25 con la variante base: 28/30.
- Capacidad de seguir instrucciones y resolver tareas de verificación tipo `verify-loop` (102/104 en Full-104 con Strata + MTP).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación de cuantización extrema en hardware de gama baja: el repositorio sirve como banco de pruebas reproducible para medir el impacto de IQ3_XXS + Q4_1 en embeddings sobre calidad (KLD, PPL) y throughput en una GTX 1050.
- Ejecución local de un MoE de 35B en portátiles con 4 GiB de VRAM: la receta permite servir el modelo con 3.7-4.0 GiB de VRAM pico y 6-13.5 GiB de RAM, algo inviable con cuantizaciones estándar de mayor tamaño.
- Agentes de contexto largo en equipos modestos: el perfil `long-tq` con TurboQuant KV habilita 80K de contexto y se valida con NIAH a 12K y prompts de 56K, útil para resumen de documentos extensos o análisis de repositorios.
- Benchmarking de decodificación especulativa con MTP: la ruta Strata 0.1.79 + MTP alcanza 17.5-18.1 t/s de decode en vivo, lo que permite evaluar el beneficio real de MTP en GPUs Pascal.
- Desarrollo de parches para llama.cpp en `sm_61`: los parches de QSA dispersa y LUT de centroides son reutilizables para otros modelos GGUF en GPUs Pascal sin soporte de instrucciones modernas.
- Reproducción de evaluaciones de razonamiento (AIME25, Holdout-43, Driftwood) en local para comparar variantes cuantizadas frente al modelo base.
- Servicio de generación de texto en entornos con restricciones de memoria: el perfil `desktop-safe` con llama.cpp upstream y parche Pascal ofrece 13.1-13.9 t/s a 32K usando solo 6-9 GiB de RAM.

## Benchmarks y rendimiento

| Configuración (todas IQ3_XXS-Q4_1emb) | Contexto | Prefill | Decode | VRAM / RAM pico | Métrica clave |
|---|---|---|---|---|---|
| Swift-Qwen4 + `ngram-BF16` (Strata 0.1.79 + MTP) | 32K (`k8v4`) | 85.3 t/s | 17.5-18.1 t/s | 4.020 MiB / ~13.5 GiB | Full-104 102/104 (98.1%); Holdout-43 41/43 |
| Swift-Qwen4 + `ngram-BF16` (llama.cpp b13405 + TurboQuant `sm_61`) | 80K (`q8_0/turbo3`) | 78.2-89.7 t/s (13K) | 10.72 t/s (13K); 11.17 t/s media 5 turnos | 3.873 MiB / ~6-9 GiB | NIAH 12K 3/3; Driftwood 12/12 |
| Swift-Qwen4 + `ngram-BF16` (llama.cpp b13405 upstream) | 32K / 80K | 143.7 t/s (2.1K) / 79.3 t/s (13K) | 13.1-13.9 t/s (32K) / 9.07 t/s (13K) | 3.672-3.941 MiB / ~6-9 GiB | Desktop-safe |
| Base Qwen4 + `ngram-Q8_0` (llama.cpp f6c2b72) | 32K / 80K | 127.5 t/s (2.1K) | 11.5-12.9 t/s (32K) | 3.779 MiB / ~7.8 GiB | AIME25 28/30; Holdout-43 37/43 |

Hardware de las mediciones: GTX 1050 Mobile 4 GiB `sm_61`, Intel i7-7700HQ, 14 GiB RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.672-4.020 MiB según la ruta (medido en GTX 1050 Mobile 4 GiB).
- RAM del sistema: 6-9 GiB en perfiles desktop-safe y TurboQuant; ~13.5 GiB en la ruta Strata + MTP con aplicaciones de escritorio cerradas.
- GPU recomendadas: GTX 1050 Mobile 4 GiB (objetivo de la receta); cualquier GPU Pascal `sm_61` con ≥4 GiB; en GPUs modernas (RTX 4090, A100, H100) el modelo cabe holgadamente y el cuello de botella pasa a ser la RAM/VRAM disponible para contexto.
- Cabe en GPU de consumo: sí, en GTX 1050 4 GiB y superiores, siempre que se use IQ3_XXS + Q4_1emb.
- Opciones de despliegue: llama.cpp (b13405 upstream con parche Pascal), llama.cpp con TurboQuant KV (`q8_0/turbo3`), Strata 0.1.79 con CUDA12 y MTP. Los scripts `build-llama.sh`, `serve.sh`, `serve-strata.sh` y `quantize-q4_1emb.sh` automatizan el despliegue.
- Latencia y throughput: decode de 9.07 a 18.1 t/s según ruta y contexto; prefill de 78.2 a 143.7 t/s. La ruta Strata + MTP es la más rápida en decode; llama.cpp upstream es la más rápida en prefill a 2.1K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (esta receta) | 35B totales / 3B activos | 32K-80K | 17.5-18.1 t/s decode (Strata); Full-104 102/104 | Apache-2.0 | GGUF en HF (shards separados) |
| Qwen4-35B-A3B base | 35B totales / 3B activos | 32K-80K | 11.5-12.9 t/s decode; AIME25 28/30 | Apache-2.0 | GGUF en HF |
| Modelos MoE de ~30-40B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las dos variantes documentadas en la model card; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no aloja pesos: solo contiene receta, scripts y parches. El usuario debe descargar los shards de `ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF` e `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` por separado.
- La cuantización IQ3_XXS + Q4_1emb introduce pérdida de calidad medible (KLD 0.026-0.036), aunque el autor reporta PPL sin cambios.
- La ruta Strata + MTP requiere ~13.5 GiB de RAM libre, lo que obliga a cerrar aplicaciones de escritorio; no es adecuada para entornos con memoria compartida.
- Los parches para `sm_61` y TurboQuant son específicos de Pascal y de la versión `b13405` de llama.cpp; su aplicabilidad a otras versiones o arquitecturas no está garantizada.
- El shard 2 (PLE) debe colocarse junto al shard 1 con el nombre `<stem>-00002-of-00002.gguf`; un error de nomenclatura impide la carga.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni tasas de alucinación en la información disponible.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y los términos de los modelos base deben respetarse.
- Los benchmarks reportados (Full-104, Holdout-43, Driftwood, NIAH) son conjuntos internos del autor, no estándares de la comunidad; deben interpretarse con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/madhajjer/Qwen4-35B-A3B-GTX1050-setup
- Repositorio GitHub con receta y scripts: https://github.com/madhajjer/qwen4-gtx1050-setup
- Informe KLD de la re-cuantización Q4_1emb: https://github.com/madhajjer/qwen4-gtx1050-setup/blob/main/notes/report-2026-12-12-q4_1emb-kld.md
- Informe PLE BF16 vs Q8: https://github.com/madhajjer/qwen4-gtx1050-setup/blob/main/notes/report-2026-12-14-qwen4-ple-bf16-vs-q8.md
- Informe Strata + MTP: https://github.com/madhajjer/qwen4-gtx1050-setup/blob/main/notes/report-2026-12-14-strata-q4lite-cuda12-swift-gtx1050.md
- Modelo base Swift-Qwen4: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Qwen4: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Port TurboQuant para llama.cpp: https://github.com/TheTom/llama-cpp-turboquant
