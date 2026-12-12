# Grawnch/Qwen4-35B-A3B-3.95bpw-Weave

## Resumen

Qwen4-35B-A3B-3.95bpw-Weave es una cuantizacion vectorial del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Grawnch bajo el esquema propietario Weave WV-v6.6. El modelo base es un transformer MoE multimodal con torre de vision, 56,82B parametros totales (de los cuales 20,5B corresponden a una tabla de embeddings por capa, PLE) y una ventana de contexto que el runtime explota hasta 128k-180k tokens. La cuantizacion comprime los pesos para que el modelo quepa integramente en una GPU de 24 GB o mas, con 18,55 GiB de pesos activos residentes en VRAM.

La relevancia de esta ficha es practica: demuestra que un MoE multimodal de gran tamano puede servirse en hardware de gama alta de consumo profesional (RTX PRO 6000 Blackwell, A100-80GB) manteniendo una fidelidad cercana al BF16. El autor reporta una divergencia KL de 0,04823 frente al profesor BF16 en cuatro dominios y un 92,27% de acuerdo Top-1, ademas de 29/30 aciertos en AIME 2025 con esfuerzo de razonamiento xhigh.

El paquete incluye componentes adicionales: un drafter especulativo DFlash2 SWZ4, una capa MTP (multi-token prediction) oficial del 7 de diciembre y una tabla PLE de 20,5B parametros cuantizada a Q8_0 que se mantiene fuera de la VRAM (en RAM del host o NVMe). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de vision, capa MTP y drafter especulativo DFlash2 |
| Parametros totales | 56,82B (incluye tabla PLE de 20,5B) |
| Parametros activos | 3B (denominacion A3B del modelo base; MoE con 4B38 / VQ4096 en la capa enrutada) |
| Longitud de contexto | Hasta 128k verificado en la variante 3.95bpw; 180k en la variante 2.32bpw; maxima del modelo base no disponible |
| Tipos de cuantizacion | Weave WV-v6.6: 3,955 bpw en MoE enrutado (4B38 / VQ4096 + SVD-8), SWZ8 (8,5 bpw) en nucleo denso, torre de vision y embeddings, SWZ4 en drafter, Q8_0 (compatible Q4_0) en tabla PLE |
| Idiomas soportados | No disponible en la model card; la evaluacion OOD cubre zh, ja, de, es, fr, rust, c++, ts/js/sql/go y JSON |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards en disco; tablas PLE en `ple_q8_0.safetensors` y `ple_q4_0.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal, ya que el paquete cuantizado incluye una torre de vision de 27 bloques y un comprobante de VQA con 100 tokens visuales. La cuantizacion Weave WV-v6.6 no reentrena el modelo: transforma los pesos BF16 en representaciones vectoriales (VQ4096) y matrices SVD-8 para la capa enrutada, y en formatos SWZ8/SWZ4 para el resto de componentes. La tabla PLE (per-layer embedding) de 20,5B parametros se cuantiza a Q8_0 y se mantiene fuera de la VRAM, transmitiendose por UVA zero-copy desde RAM del host o por acceso directo a NVMe con O_DIRECT.

El autor anade al paquete un drafter DFlash2 SWZ4 (`b_draft=8`) y una capa MTP de una capa fechada el 7 de diciembre, que permiten decodificacion especulativa. En la evaluacion con `wv_runtime v1.5.12` y batching continuo B=30 se observan 7,944 tokens propuestos por ronda y 4,271 tokens aceptados por ronda (AL), con cero errores en los problemas no truncados por longitud. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento controlable mediante `reasoning_effort` (niveles como `xhigh`).
- Razonamiento matematico de competicion: 29/30 en AIME 2025 con esfuerzo xhigh.
- Generacion y comprension de codigo en Rust, C++, TypeScript, JavaScript, SQL y Go, con buena fidelidad de cuantizacion en estos dominios.
- Capacidad multimodal de vision: la torre de vision (SWZ8, coseno 0,9997) permite responder preguntas sobre imagenes (VQA).
- Tool calling y salida estructurada JSON, con dominio `json_toolcall` evaluado en la auditoria OOD.
- Capacidades multilingues: la evaluacion OOD cubre chino, japones, aleman, espanol y frances, ademas de codigo poliglota.
- Decodificacion especulativa integrada (DFlash2 + MTP) para acelerar la generacion.
- Soporte de contexto largo (hasta 128k verificado) con KV cache paginada en q8.

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de competicion tipo AIME con 29/30 de acierto, por lo que es adecuado para tutoria matematica avanzada, verificacion de demostraciones y generacion de problemas con solucion.
- Generacion de codigo en produccion: soporta tool calling y salida JSON estructurada, lo que permite integrarlo en pipelines de CI/CD, generacion de tests y revision automatizada de parches en Rust, C++ o TypeScript.
- Asistente multimodal de documentacion: con la torre de vision puede procesar capturas, diagramas y documentos escaneados y responder preguntas sobre ellos, util en soporte tecnico o analisis de incidencias con imagenes.
- Atencion al cliente multi-turno: la ventana de 128k tokens permite mantener conversaciones largas con historial extenso y contexto de producto sin truncar.
- Agente autonomo con razonamiento multi-paso: el modo `reasoning_effort` y el tool calling permiten construir agentes que planifican, invocan APIs y validan resultados en tareas de automatizacion.
- Analisis de codigo poliglota: la auditoria OOD muestra baja divergencia en Rust, C++, TypeScript, SQL y Go, por lo que sirve para revision de repositorios heterogeneos y migraciones entre lenguajes.
- Despliegue en estacion de trabajo con una sola GPU de 24 GB: al residir los 18,55 GiB activos en VRAM y quedar la tabla PLE en RAM del host, encaja en equipos con RTX PRO 6000 Blackwell o similares para prototipado e inferencia local.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente al profesor BF16 (4 dominios, 49.120 tokens):

| Modelo / tier | VRAM | KLD | Top-1 |
|---|---:|---:|---:|
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% |
| RadixArk NVFP4 (FP8) | 25,32 GiB | 0,07762 | 90,24% |
| EXL3 3.65bpw | 16,69 GiB | 0,05524 | 91,47% |
| Unsloth UD-Q3_K_XL (IQ4_NL) | 18,87 GiB | 0,05116 | 91,54% |
| Weave 3.95bpw (Q4_0) | 18,55 GiB | 0,05063 | 92,05% |
| Unsloth UD-Q3_K_XL (Q8_0) | 18,87 GiB | 0,04952 | 91,77% |
| Weave 3.95bpw (Q8_0) | 18,55 GiB | 0,04823 | 92,27% |
| EXL3 4.17bpw | 18,83 GiB | 0,04083 | 92,46% |

Auditoria OOD multilingue y de codigo (32.744 tokens):

| Modelo / tier | KLD OOD | Top-1 | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2.87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2.32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

AIME 2025 (30 problemas, `reasoning_effort="xhigh"`, B=30):

| Modelo / tier | Aciertos | Precision | AIME I | AIME II | tok/s |
|---|---:|---:|---:|---:|---:|
| Weave 3.95bpw (128k) | 29/30 | 96,67% | 14/15 | 15/15 | 537,6 |
| Weave 2.87bpw (128k) | 28/30 | 93,33% | 14/15 | 14/15 | 405,4 |
| Weave 2.32bpw (180k) | 27/30 | 90,00% | 13/15 | 14/15 | 630,9 |

Rendimiento en un solo flujo (B=1, Blackwell): 179,3 tok/s en greedy puro, 345,4 tok/s con MTP K=3 (AL=2,93), 372,4 tok/s con MTP K=4 (AL=3,36) y 368,0 tok/s con MTP K=5 (AL=3,59). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,55 GiB de pesos activos residentes en GPU; el modelo esta disenado para GPUs de 24 GB o mas.
- GPU recomendadas: RTX PRO 6000 Blackwell (verificado para 3.95bpw y 2.32bpw), A100-80GB (verificado para 2.87bpw); cabe en RTX 4090 de 24 GB segun el diseno, aunque no se aporta verificacion explicita.
- RAM del host: ~20,3 GiB para la tabla PLE en Q8_0, o ~10,1 GiB con `--ple-precision q4_0` (KLD 0,05063). Alternativa en NVMe con O_DIRECT y anillo LRU de hasta 1 GiB.
- Opciones de despliegue: runtime propio `wv-serve` / `wv_runtime` v1.5.12 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 537,6 tok/s con B=30 en RTX PRO 6000 Blackwell; 372,4 tok/s con MTP K=4 en B=1.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | KLD (4 dominios) | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Weave 3.95bpw (Q8_0) | 56,82B totales / 3B activos | 18,55 GiB | 0,04823 | 92,27% | Apache 2.0 | Hugging Face |
| Unsloth UD-Q3_K_XL (Q8_0) | mismo base | 18,87 GiB | 0,04952 | 91,77% | Apache 2.0 | Hugging Face |
| EXL3 4.17bpw | mismo base | 18,83 GiB | 0,04083 | 92,46% | Apache 2.0 | Hugging Face |
| RadixArk NVFP4 (FP8) | mismo base | 25,32 GiB | 0,07762 | 90,24% | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha se basa exclusivamente en la model card del autor; no hay verificacion independiente de los resultados KLD, AIME ni de las cifras de rendimiento.
- El paquete depende de un runtime propietario (`wv-serve` / `wv_runtime` v1.5.12+) y de formatos de cuantizacion Weave no estandar; no es compatible directamente con vLLM, llama.cpp u Ollama.
- La tabla PLE debe residir en RAM del host o NVMe; si la RAM es escasa, el rendimiento puede degradarse por el streaming de la tabla.
- El modelo base Qwen4-35B-A3B no aporta en esta ficha datos de sesgos, dataset de entrenamiento ni evaluaciones de seguridad; se desconoce el riesgo de alucinacion medido.
- Los idiomas soportados no se declaran explicitamente; la evaluacion OOD cubre cinco idiomas y codigo, pero no garantiza cobertura completa.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del modelo original antes de uso comercial.
- El rendimiento en contexto largo (128k) se ha verificado con KV cache q8 y batching B=30; no se documentan pruebas con contextos superiores a 180k.
- El repo ocupa 42,7 GB en disco, lo que exige almacenamiento NVMe suficiente para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Benchmark AIME 2025: https://huggingface.co/datasets/MathArena/aime_2025
