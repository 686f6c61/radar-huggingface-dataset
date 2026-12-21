# doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw

## Resumen

`doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw` es un pack de cuantización de terceros del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicado por el usuario doth4580 bajo licencia Apache 2.0. Se trata de una cuantización de precisión mixta que combina una cuantización trellis asimétrica (`Asym-TFQ5`, 4.0000 bits por peso) para las 31.488 matrices MoE enrutadas con un núcleo denso, la columna vertebral, el ViT de visión y el tronco MTP nativo mantenidos en BF16 sin cuantizar, más una tabla PLE/Engram en NVFP4.

El modelo base es una arquitectura híbrida MoE de 35B parámetros totales con 3B activos, que alterna 30 capas GDN y 10 capas QSA, incorpora Hyper-Connection de 4 flujos, una tabla PLE de 128 dimensiones, un ViT de 27 capas y una cabeza MTP nativa, con 256 expertos y top-8, y una ventana de contexto de 1M tokens. El pack reduce el modelo de 105,85 GiB en BF16 a 32,49 GiB en disco (34,88 GB), lo que supone una reducción de 3,26× y permite ejecutarlo en una única DGX Spark (GB10) o en GPUs RTX Blackwell como la RTX 5090 o la RTX PRO 6000.

La relevancia de esta ficha radica en que es un ejemplo de cuantización agresiva con calibración Hessiana y métricas de fidelidad publicadas (KL Top-20 de 0,04274, 96,3 % de Top-1, H_SNR medio de 27,95 dB), lo que permite evaluar el compromiso entre tamaño y calidad en modelos MoE multimodales de gran contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 30× GDN + 10× QSA + Hyper-Connection de 4 flujos + PLE 128-dim + ViT de 27 capas + MTP nativo |
| Parametros totales | 35B (3.325.242.003 parámetros de pesos en metadatos del Hub) |
| Parametros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Asym-TFQ5 trellis 4.0000 bpw (MoE enrutado), NVFP4 (tabla PLE/Engram), INT8_g128 / bf12 / bf16 (núcleo denso en carga) |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (contenedor custom `.tffp5`, `pw_v5_tables.bin`, `ple_ngram_nvfp4.bin`) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es una arquitectura híbrida que combina 30 capas de Gated DeltaNet (GDN) con 10 capas de QSA (atención con query-sparse), Hyper-Connection de 4 flujos, una tabla PLE (Per-Layer Embeddings) de 128 dimensiones, un ViT de 27 capas para visión y una cabeza MTP (Multi-Token Prediction) nativa. El bloque MoE cuenta con 256 expertos y activa los 8 principales por token, con activación SwiGLU. La ventana de contexto es de 1M tokens.

El pack VeloQ2 aplica cuantización trellis asimétrica `Asym-TFQ5` con calibración Hessiana (`L = 16` bitshift trellis) a las 31.488 matrices MoE enrutadas (gate, up, down) a un bitrate uniforme de 4.0000 bpw, con `CMPQ` (lambda = 0.05), doble pasada `JointQ` (99,91 % de aceptación media) y permutación de signos Hadamard aprendida `GHA` sin coste en runtime (arXiv:2612.01389). El núcleo denso (1.256 tensores no-MoE: GDN, QSA, mixers HC, routers, expertos compartidos, embeddings, lm_head, tronco MTP y ViT de 27 capas) se mantiene en BF16 sin cuantizar en disco (6,19 GiB) y se empaqueta en carga a INT8_g128 con kernels HC fusionados de 4 flujos y cuBLAS W8A16 en prefill, dejando lm_head, Layer-1 `.ple.{key_proj,value_proj}` y `mtp.fc_*` en bf12 sin pérdida. La tabla PLE/Engram se almacena en NVFP4 (160.003.584 × 128 filas, 72 B/fila), lo que reduce el pack en ~32 GiB frente a PLE en BF16.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante ViT de 27 capas.
- Generación de código y matemáticas (etiqueta `code` en idiomas).
- Soporte multilingüe limitado a inglés, chino y código.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think, según la model card del modelo base).
- Capacidad de especulación integrada mediante la cabeza MTP nativa, sin descarga adicional de drafter.
- Compatibilidad con drafters externos de decodificación especulativa (DotH-DWarp-v2, Dflash2).
- Contexto largo de hasta 1M tokens para conversaciones multi-turno y documentos extensos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentos de referencia sin truncar.
- Generación de código en producción: al soportar la etiqueta `code` y razonamiento multi-paso, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` y el ViT de 27 capas permiten extraer información de capturas, diagramas y documentos escaneados combinados con texto.
- Asistentes de razonamiento en local: con 32,49 GiB en disco y ~29,4 GiB en RAM de pesos, cabe en una DGX Spark (GB10) dejando ~90 GiB para KV de contexto largo y concurrencia, lo que lo hace adecuado para despliegues on-premise.
- Investigación en cuantización: las métricas publicadas (H_SNR 27,95 dB, KL Top-20 0,04274, 96,3 % Top-1) permiten usarlo como referencia para estudiar el impacto de la cuantización trellis en MoE.
- Despliegue en RTX Blackwell: pensado para RTX 5090 y RTX PRO 6000, útil para prototipado y evaluación de modelos multimodales en estaciones de trabajo.
- Generación especulativa de bajo coste: la cabeza MTP nativa incluida permite acelerar la decodificación sin descargar un drafter adicional.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Werkbank 0.4.0 (full-v2) | 72,45 (41/57 resueltos) | T=1.0, top_p=0.95, top_k=20, DWarp-v2 sin pérdida |
| Coding | 100,0 % | Werkbank |
| Security | 85,7 % | Werkbank |
| Tiempo por resuelto | 707,9 s | Werkbank |
| KL Top-20 | 0,04274 | Frente a BF16 |
| Top-1 | 96,3 % | Frente a BF16 |
| H_SNR medio | 27,95 dB | Rango 26,84–30,87 dB en L00..L39 + MTP.0 |
| W_SNR medio | 22,18 dB | Mínimo global 18,25 dB en 31.488 matrices |
| Aceptación JointQ | 99,91 % | Mínimo 98,24 % |
| SNR tabla PLE/Engram | 21,21 dB | NVFP4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~29,4 GiB de pesos en runtime (32,49 GiB en disco).
- GPU recomendadas: NVIDIA DGX Spark (GB10), RTX 5090, RTX PRO 6000.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y en GB10; con margen limitado para KV en RTX 5090.
- Opciones de despliegue: librería custom del autor (contenedor `.tffp5`, `pw_v5_tables.bin`, `ple_ngram_nvfp4.bin`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible (solo se reporta 707,9 s por problema resuelto en Werkbank).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ2-4.00bpw | 35B (3B activos) | 1M | Werkbank 72,45; KL Top-20 0,04274 | Apache 2.0 | Pack público (0 descargas, 0 likes) |
| Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple | 35B (3B activos) | 1M | Werkbank 77,51 (44/57) | Apache 2.0 | Pack público, 64,59 GiB en disco |
| Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple | 35B (3B activos) | 1M | Werkbank 70,75 | Apache 2.0 | Pack público, 61,47 GiB en disco |
| Qwen4-35B-A3B-VeloQ1-2.26bpw | 35B (3B activos) | 1M | No disponible | Apache 2.0 | Pack público, 24,84 GiB en disco |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | 1M | Referencia (105,85 GiB) | Apache 2.0 | Modelo base público |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; la cuantización a 4 bpw puede incrementar la deriva respecto a BF16 (KL Top-20 de 0,04274).
- Limitaciones de idioma: solo inglés, chino y código; no se declara soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el pack depende de la licencia del modelo base Qwen4-35B-A3B.
- Caveat de producción: la librería es `custom` y el formato `.tffp5` no es estándar; no se indica compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración directa.
- El pack tiene 0 descargas y 0 likes en el Hub, por lo que no hay validación comunitaria.
- El núcleo denso se empaqueta a INT8_g128 en carga por defecto; para precisión 100 % sin pérdida en denso hay que usar `--dense-dtype bf12` o `bf16`.
- La tabla PLE/Engram en NVFP4 tiene SNR de 21,21 dB, inferior a la del MoE, lo que puede afectar a tareas dependientes de embeddings por capa.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sibling 4.50bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Sibling 3.67bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple
- Sibling VeloQ1 2.26bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Drafter DotH-DWarp-v2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DotH-DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Paper GHA: arXiv:2612.01389
- Papers adicionales citados en tags: arXiv:2612.02036, arXiv:2611.22019
