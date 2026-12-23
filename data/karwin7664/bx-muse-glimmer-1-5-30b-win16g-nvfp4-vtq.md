# karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ es un paquete GGUF híbrido (NVFP4 + VTQ) derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario karwin7664 para el runtime BlackwellXceed-Dense (`bxd`). Su objetivo es permitir que un modelo de 30B de parametros, junto con un drafter especulativo DFlash-2 y una cache KV en INT8, quepa al 100 % en la VRAM de GPUs consumer Blackwell de 16 GB (RTX 5060 Ti 16GB, RTX 5080 16GB) bajo Windows WDDM, donde el espacio utilizable real ronda los 14,0-14,5 GiB.

La cuantizacion combina capas de atencion, LM head y embeddings en NVFP4 bit-exacto respecto al QAT oficial de Meta, mientras que las capas FFN de las 52 capas usan VTQ_T3P5 (3,85 bpw efectivos, SQNR medio de 18,93 dB). El paquete incluye ademas un encoder de vision QAT en MXFP8/NVFP4 y dos variantes de drafter DFlash-2. Es relevante porque demuestra una receta reproducible para servir modelos de ~28B parametros en hardware consumer de 16 GB sin offload a CPU ni trafico PCIe, con decodificacion especulativa activada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `blackwellxceed-dense`), con encoder de vision de 50 capas y drafter especulativo DFlash-2 de 5 capas |
| Parametros totales | 27.854.794.502 (metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 100K en Windows WDDM y 208K en Linux con VRAM completa usando el drafter VTQ_T3; 40K en Windows / 148K en Linux con el drafter NVFP4 |
| Tipos de cuantizacion | NVFP4 (atencion, LM head, embeddings, bit-exacto), VTQ_T3P5 (FFN, 3,85 bpw efectivos), VTQ_T3 (drafter), MXFP8/NVFP4 (vision), cache KV INT8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros: modelo principal 12,50 GiB, drafter NVFP4 1,65 GiB, drafter VTQ_T3 1,24 GiB, vision 1,61 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con modulo de vision de 50 capas. La receta de cuantizacion de este paquete preserva de forma bit-exacta el NVFP4 QAT oficial de Meta en atencion, LM head y embeddings, y re-cuantiza unicamente las FFN con VTQ_T3P5 para reducir el peso total de 14,61 GiB (NVFP4 puro) a 12,50 GiB. El encoder de vision usa MXFP8/NVFP4 QAT y procesa imagenes de 512x512 en 430 ms sobre una RTX 5060 Ti.

La inferencia se acelera con decodificacion especulativa DFlash-2: un drafter de 5 capas con atencion de ventana deslizante (`cap=2600`, 50,8 MiB de KV fija) que permite alcanzar factores de aceptacion E[τ] de hasta 15,94 en salidas estructuradas. El prefill usa VTQ convertido a MXFP8 para Tensor Cores y atencion NVFP4 de dos terminos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue.
- Razonamiento y generacion de codigo (verificado con tareas como `binary_search` y mapas hash).
- Salida JSON libre y guiada por JSON Schema (modo schema-lossless).
- Capacidades de vision mediante el encoder QAT MXFP8/NVFP4 incluido (entrada 512x512).
- Decodificacion especulativa con DFlash-2 (hasta 15,94 tokens aceptados por paso en salidas estructuradas).
- Servidor compatible con la API de OpenAI y Web UI mediante `bxd serve`.
- Modo de vision en streaming para mantener 0 VRAM en reposo.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente local en GPU de 16 GB: el paquete completo (modelo + drafter + vision) ocupa 13,90 GiB, por lo que se puede ejecutar en una RTX 5060 Ti o RTX 5080 sin offload a CPU, algo inviable con el NVFP4 puro de 14,61 GiB en Windows WDDM.
- Generacion de codigo en IDE local: con E[τ] de 14,50 en tareas de codigo y 255 tok/s en `code_c1`, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Salidas estructuradas para pipelines de datos: el modo `json_guided_c1` con JSON Schema alcanza 133,68 tok/s (EN) y 186,84 tok/s (KO) de forma schema-lossless, util para extraccion de campos y validacion de respuestas.
- Procesamiento de documentos con vision: el encoder MXFP8/NVFP4 a 512x512 en 430 ms permite OCR ligero, descripcion de imagenes y extraccion de informacion de capturas o formularios.
- Atencion al cliente multilingue EN/KO: el contexto de hasta 100K en Windows WDDM (208K en Linux) y el throughput de prefill de 1.598 tok/s a 4K permiten conversaciones multi-turno con historial largo.
- Servidor OpenAI-compatible en estacion de trabajo: `bxd serve` expone API y Web UI con vision en modo stream, adecuado para prototipado interno o demos sin coste de nube.
- Evaluacion de decodificacion especulativa: los benchmarks publicados (E[τ] por tipo de tarea) sirven como referencia reproducible para comparar drafters y recetas de cuantizacion en hardware consumer.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti 16GB (448 GB/s), `T=0.0`, best-of-3, 13,90 GiB de VRAM y 0 % de offload.

| Benchmark | Idioma | Modo | Lossless (tok/s) | E[τ] | Adaptive Relax (tok/s) |
|---|---|---|---:|---:|---:|
| Pure AR (`--drafter none`) | EN | `to=user` | 27,34 | 1,00 | — |
| `structured_c1` (1→200) | EN | `to=user` | 275,78 | 15,94 | — |
| `code_c1` (`binary_search`) | EN | `to=user` | 255,01 | 14,50 | 257,16 |
| `prose_c1` (hash map) | EN | `to=self` | 72,28 | 3,86 | 82,75 |
| `json_c1` (JSON libre) | EN | `to=user` | 131,09 | 7,29 | 137,34 |
| `json_guided_c1` (JSON Schema) | EN | `to=user` | 133,68 | 7,73 | — |
| `structured_c1` | KO | `to=user` | 272,74 | 15,94 | — |
| `code_c1` | KO | `to=user` | 194,85 | 10,88 | 250,46 |
| `prose_c1` | KO | `to=self` | 56,36 | 2,97 | 57,33 |
| `json_c1` | KO | `to=user` | 152,78 | 8,79 | 142,46 |
| `json_guided_c1` (JSON Schema) | KO | `to=user` | 186,84 | 11,09 | — |

Prefill puro (VTQ → MXFP8 Tensor Core + atencion NVFP4):

| Contexto | Latencia (best-of-3) | Throughput |
|---:|---:|---:|
| 4.096 tok | 2.563,27 ms | 1.598,0 tok/s |
| 16.384 tok | 10.934,78 ms | 1.498,3 tok/s |
| 32.768 tok | 23.362,07 ms | 1.402,6 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,90 GiB en total con el drafter VTQ_T3, el modelo principal (11,78 GiB) y el encoder de vision en modo stream (0 VRAM en reposo). Con el drafter NVFP4 el total sube a ~14,9 GiB.
- GPUs recomendadas: RTX 5060 Ti 16GB y RTX 5080 16GB (Blackwell, `sm_120a`). Para NVFP4 puro (14,61 GiB) se recomienda RTX 5090 32GB o Linux con 16GB.
- Cabe en GPU consumer: si, en modelos Blackwell de 16 GB; no esta disenado para GPUs sin soporte NVFP4/sm_120a.
- Despliegue: runtime `bxd` (BlackwellXceed-Dense), con `bxd run` para CLI y `bxd serve` para servidor OpenAI-compatible y Web UI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 27,34 tok/s en autoregresivo puro; hasta 275,78 tok/s con decodificacion especulativa en salidas estructuradas; prefill de 1.598 tok/s a 4K y 1.402,6 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | 27,85B | hasta 100K Win / 208K Linux | GGUF hibrido NVFP4+VTQ | Apache-2.0 | Blackwell 16 GB |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | 27,85B | no disponible | NVFP4 safetensors | Apache-2.0 | Blackwell 16 GB Linux / 32 GB |
| NVFP4 puro generado con `convert_hf_muse_glimmer_blackwell.py --preset nvfp4` | 27,85B | 40K Win / 148K Linux con drafter NVFP4 | GGUF NVFP4 | Apache-2.0 | 14,61 GiB, RTX 5090 o Linux 16 GB |

No se dispone de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete depende del runtime BlackwellXceed-Dense (`bxd`) y de instrucciones `sm_120a`; no es portable a GPUs Ampere o Ada sin re-cuantizacion.
- La cuantizacion VTQ_T3P5 en FFN introduce perdida respecto al QAT original (SQNR medio 18,93 dB); el NVFP4 puro de 14,61 GiB es la opcion bit-exacta.
- La ventana de contexto efectiva depende del drafter elegido y del sistema operativo (100K/208K con VTQ_T3 frente a 40K/148K con NVFP4).
- Bajo Windows WDDM el espacio de VRAM utilizable es de ~14,0-14,5 GiB, por lo que no cabe el paquete con NVFP4 puro ni con el drafter NVFP4 en configuraciones de 16 GB.
- Solo se documentan ingles y coreano; el rendimiento en otros idiomas del tag `multilingual` no esta medido.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la receta de cuantizacion deben verificarse contra la licencia de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado ni de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ/blob/main/README.ko.md
- Runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
