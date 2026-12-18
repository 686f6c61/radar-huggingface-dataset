# mitomtuna/Ergo-MXFP4-FLARE

## Resumen

Ergo-MXFP4-FLARE es un paquete de ejecución preparado para el motor NVIDIA FLARE del modelo Amazon-FMR/Ergo, un transformer MoE de 1,1 billones de parámetros totales y 55.000 millones activos, cuantizado en MXFP4 con escalas nativas FP8. Lo publica el usuario mitomtuna como derivado cuantizado (no es un fine-tune) del checkpoint original de Amazon, e incluye pesos cuantizados, kernels CUDA compilados para SM120 y 144 grafos de ejecución capturados por rango.

El paquete está diseñado específicamente para servir sobre 8 GPU NVIDIA SM120 Blackwell de 96 GB de VRAM cada una, con una ventana de contexto de 1.048.576 tokens, chunks de prefill de 8.192 tokens y 32 peticiones concurrentes. Integra además el drafter de decodificación especulativa Ergo-dspark con caché KV en FP8 E4M3 escalada por capa.

Su relevancia radica en que demuestra un formato de distribución alternativo a safetensors/GGUF para modelos de escala frontera: un runtime firmado, con grafos precompilados y cuantización agresiva (MXFP4 en expertos, MXFP8 en proyecciones densas), que no es cargable por Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según model card; detalles internos no disponibles) |
| Parámetros totales | 1,1 T (1.1T) |
| Parámetros activos | 55 B (55B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | MXFP4 (expertos, escalas nativas FP8), MXFP8 (proyecciones densas), FP8 E4M3 (caché KV del drafter) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (etiquetada como "other") |
| Formato de pesos | FLARE (árbol de blobs U8 por rango; `model.safetensors` es solo manifiesto) |

Datos adicionales del paquete: tamaño del repo 1.801,4 GB (la model card indica ~575 GiB de paquete con 554 ficheros), 8 rangos TP8/EP8, 144 grafos por rango, firma Ed25519 del publicador `local-development`.

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE de 1,1 T de parámetros totales con 55 B activos, cuantizado en MXFP4 con escalas FP8 nativas por experto, proyecciones densas en MXFP8, autotuning de MoE disperso con paralelismo de expertos EP8 y solapamiento en prefill entre `attention.reduce`, `o_proj` y el bloque MoE. El paquete añade el drafter Ergo-dspark para decodificación especulativa: cuerpo en MXFP8, cabeza draft compartida en BF16, cabeza Markov en FP8 y caché KV draft en FP8 E4M3 con escalado por capa.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las innovaciones técnicas documentadas son de inferencia, no de entrenamiento: grafos capturados por rango con presupuesto especulativo de 96 y capacidad de 192 tokens, DMA FP8 en anillo para prefill (`B12X_PCIE_DMA_FP8=ring`) y escalas estáticas potencia de 2 para la caché KV del drafter.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 1.048.576 tokens.
- Decodificación especulativa integrada mediante Ergo-dspark (MTP=8, presupuesto de verificación 192).
- Razonamiento multi-paso y generación de código: la model card reporta una prueba en vivo de generación de código (árbol rojo-negro de 1.024 tokens) con 187,9 tok/s, 80,3 % de aceptación depth-1 y 0 errores.
- Servicio concurrente: hasta 32 peticiones simultáneas con pool de caché KV de 143,5 GiB (3.538.944 tokens KV, 27.648 páginas, 2.713 slots de snapshot compartidos).
- Prefill por chunks de 8.192 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite arrastrar historiales largos y documentación de producto sin truncado; con 32 peticiones concurrentes a 28,6–28,9 tok/s por usuario cubre un pool de sesiones simultáneas razonable.
- Generación de código en producción: la prueba en vivo de 1.024 tokens a 187,9 tok/s con 80,3 % de aceptación del drafter indica viabilidad para autocompletado y generación de funciones; se integraría mediante el binario `flare` expuesto por API, no vía vLLM.
- Análisis de repositorios y documentos extensos: el contexto de 1M tokens permite cargar bases de código completas o expedientes largos; el prefill medido de 9.375 tok/s a 32k y 8.209 tok/s a 128k hace viable procesar documentos de cientos de miles de tokens con TTFT de 3,5 s a 16 s.
- Procesamiento por lotes de alto rendimiento: en modo batch con C=32 el sistema sostiene 915,9–926,2 tok/s agregados a 0k–64k de contexto, adecuado para tareas offline de resumen, clasificación o extracción sobre corpus grandes.
- Razonamiento especulativo interactivo: la combinación de decodificación especulativa y grafos capturados mantiene 142,7 tok/s en C=1 a contexto 0k y 117,0 tok/s a 128k, útil para asistentes interactivos de baja latencia.
- Evaluación de técnicas de cuantización e inferencia: el paquete documenta verificaciones de fidelidad (coseno de logits 0,9976, KL media 0,0066, Top-1 96,48 % con MXFP8 en proyecciones), lo que lo convierte en referencia para estudiar el impacto de MXFP4/MXFP8 en modelos de escala frontera.
- Despliegue on-premise de modelos frontera: al estar firmado y con grafos precompilados, encaja en entornos con 8× RTX PRO 6000 Blackwell donde se quiera servir un modelo de 1,1 T sin depender de frameworks Python.

## Benchmarks y rendimiento

Medidas publicadas en la model card sobre 8× RTX PRO 6000 Blackwell con PCIe Gen5 x16:

| Prueba | Resultado |
|---|---|
| Cold prefill C=1, 32k / 64k / 128k | 9.375 / 8.961 / 8.209 tok/s cliente (TTFT 3,50 / 7,31 / 15,97 s) |
| Decode sostenido C=1, 0k / 64k / 128k | 142,7 / 132,7 / 117,0 tok/s |
| Decode sostenido C=8, 0k / 64k / 128k | 448,2 / 485,9 / 426,2 tok/s (56,0 / 60,7 / 53,3 tok/s/usuario) |
| Decode sostenido C=16, 0k / 64k / 128k | 644,3 / 614,3 / 630,0 tok/s (40,3 / 38,4 / 39,4 tok/s/usuario) |
| Decode sostenido C=32, 0k / 64k | 915,9 / 926,2 tok/s (28,6 / 28,9 tok/s/usuario) |
| Generación de código en vivo (1.024 tokens) | 187,9 tok/s, 80,3 % aceptación depth-1, 0 errores |
| Fidelidad MXFP8 en proyecciones (64 capas) | Logit cos 0,997596, KL media 0,006631, Top-1 96,48 %, Top-5 100,00 %, ΔPPL −0,0709 |
| Fidelidad FP8 ring en prefill | KL media 0,00714, Top-1 97,37 %, ΔPPL +0,023 |

Mejoras relativas declaradas: 3,39–3,83× más rápido en prefill que Pure-TP8, +8,5 % a +17,0 % frente a la build CSF previa, +10,4 % en C=32 a 64k frente a CSF b64/cap128. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 96 GB por GPU en 8 GPU SM120 Blackwell (RTX PRO 6000 Blackwell); uso cargado de ~76,21 GiB por GPU con C=32 y 144 grafos por rango, con ~74,42 GiB fijos de núcleo y pool KV de 143,5 GiB.
- GPU recomendadas: 8× NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB). No hay información sobre soporte en A100, H100 u otras generaciones.
- GPU de consumo: no cabe; el requisito de 8 GPU de 96 GB y kernels SM120 lo excluye.
- Despliegue: exclusivamente mediante el motor Rust `flare` de NVIDIA/hyperflare-inference v0.7.4 (1204b6d1), con la build recomendada con el PR #923. No es cargable por Transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: ver tabla de benchmarks; paso de grafo de 17,1–17,4 ms en C=1.
- Almacenamiento: paquete de ~575 GiB y repo de 1.801,4 GB; requiere mantener la estructura de directorios.

## Comparativa con modelos similares

No disponible. La información proporcionada solo menciona comparaciones internas frente a Pure-TP8 y builds CSF del mismo modelo, sin identificar alternativas de otros autores con las que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Licencia: amazon-ergo-open-weight-license, etiquetada como "other"; las condiciones exactas de uso comercial están en `LICENSE.md` y no se detallan en la información disponible.
- Formato propietario: el paquete FLARE no es compatible con los runners estándar; obliga a compilar el binario Rust `flare` y a mantener la estructura de árbol de 554 ficheros.
- Firma: el paquete está firmado por el publicador de desarrollo `local-development`; para ejecutarlo hay que pasar `--publisher-keys` y `--dangerously-approve-key` con la huella indicada, lo que implica aceptar explícitamente una clave de desarrollo.
- El badge de parámetros de Hugging Face no es significativo: `model.safetensors` es un manifiesto de blobs U8, no los pesos.
- Límite de capacidad: con C=32 y contexto de 128k la carga excede el pool KV (32 × (128k + 8k) = 4,46 M tokens frente a 3,54 M disponibles), por lo que ese escenario queda limitado por capacidad.
- Hardware restringido: los kernels compilados son SM120; no hay garantía de funcionamiento en otras arquitecturas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor es un particular y no el publicador oficial del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mitomtuna/Ergo-MXFP4-FLARE
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Notas de ejecución y benchmarks: https://github.com/tunamitom/ergo-run-note
- Motor FLARE: https://github.com/NVIDIA/hyperflare-inference (v0.7.4, commit 1204b6d1)
- PR #923 del motor: https://github.com/NVIDIA/hyperflare-inference/pull/923
- Fork recomendado: https://github.com/tunamitom/flare-local-inference (rama `pr/tagged-json-strict-and-repair`)
- Recetas de fidelidad: https://github.com/local-inference-lab/hyperflare-recipes/pull/138 y https://github.com/local-inference-lab/hyperflare-recipes/pull/370
