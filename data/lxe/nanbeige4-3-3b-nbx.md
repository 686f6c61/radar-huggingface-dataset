# lxe/Nanbeige4.3-3B-nbx

## Resumen

Nanbeige4.3-3B-nbx es un conjunto de cuantizaciones Trellis con formato propietario `.nbxt16` del modelo base Nanbeige/Nanbeige4.3-3B, publicadas por el usuario lxe. No se trata de un modelo nuevo, sino de una distribucion optimizada de pesos cuantizados en 3,0-5,0 bits por peso (bpw) junto con vocabularios draft calibrados para decodificacion especulativa DFlash2. El modelo base es un transformer con 22 capas fisicas que se ejecutan en dos bucles (44 capas logicas efectivas), una variante de "looped transformer" que reutiliza cada capa fisica dos veces por token.

La relevancia de esta publicacion es doble. Por un lado, demuestra una tecnica de cuantizacion consciente del bucle: como cada capa fisica procesa dos distribuciones de activacion distintas (bucle 0 y bucle 1), la calibracion usa Hessianos de 2 bucles exactos, lo que reduce la divergencia KL frente a FP32 en 2,36 veces respecto a la cuantizacion GGUF Q4_K_M de referencia. Por otro, todo el conjunto esta disenado para el motor de inferencia nbx, escrito en Rust puro con kernels CUDA para sm_86, con lo que la utilidad practica queda atada a ese runtime concreto.

El repositorio ocupa 6,1 GB e incluye cuatro cuerpos cuantizados (k10, k8, k7, k6) y dos vocabularios draft en JSON. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (22 capas fisicas ejecutadas en 2 bucles = 44 capas logicas) |
| Parametros totales | 3B (heredados del modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 65.536 tokens en la configuracion de servicio mostrada (Q4_K_M a 64K; T16 k8 a 32K en las pruebas) |
| Tipos de cuantizacion | Trellis T16 Hadamard-128 en 3,007 / 3,507 / 4,007 / 5,007 bpw (formatos `.nbxt16`) |
| Idiomas soportados | no disponible (la model card solo menciona cobertura de vocabulario para chino, `zh`, en el draft vocab) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nbxt16` (formato propietario del motor nbx); vocabularios draft en JSON |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con reutilizacion de capas: 22 capas fisicas que se ejecutan dos veces por token, dando 44 capas logicas. Esta publicacion no entrena el modelo, sino que cuantiza los pesos existentes. La innovacion tecnica central esta en la calibracion: dado que el bucle 0 y el bucle 1 presentan distribuciones de activacion distintas sobre las mismas matrices de pesos, los checkpoints se calibraron con Hessianos de 2 bucles exactos (H = X_loop0^T X_loop0 + X_loop1^T X_loop1), con 48 secuencias de calibracion y 39.846 filas por capa fisica.

La cuantizacion usa un codebook EXL3 T16 (0x3A2F) con transformada de Hadamard de dimension 128. Las dimensiones implicadas (3072, 6144, 8192, 10752) son multiplos exactos de 128, por lo que no hay relleno de dimensiones. Ademas del cuerpo cuantizado, se incluyen vocabularios draft calibrados para DFlash2, un mecanismo de decodificacion especulativa que reduce el `lm_head` del drafter de 419 MB a 85 MB con el vocabulario de 49.152 tokens, manteniendo cobertura del 98,96% en codigo, 94,79% en prosa, 94,00% en XML de herramientas y 85,19% en chino.

No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable (`enable_thinking`), con la posibilidad de descartar el contenido de razonamiento (`preserve_thinking = False`).
- Generacion de codigo, con un caso de evaluacion especifico (`code_think`) y un throughput de 327,9 tok/s en decodificacion especulativa con el checkpoint k8.
- Procesamiento de documentos largos, con un caso de evaluacion `long_doc` sobre ventanas de contexto extendidas.
- Tool calling en formato XML (`tool_call_format = "xml"`), con un caso de evaluacion `tool_xml` que alcanza el 100% de top-1 en todos los checkpoints.
- Flujos agenticos con preservacion del razonamiento entre turnos (`preserve_thinking = True`).
- Decodificacion especulativa mediante el drafter DFlash2 y los vocabularios calibrados incluidos.
- Capacidad multilingue: no disponible con detalle; solo se documenta cobertura de vocabulario para chino.

## Casos de uso

- Servicio de chat con razonamiento en produccion: el checkpoint k10 ofrece una divergencia KL de 0,01374 frente a FP32 con un cuerpo de 1,97 GB, adecuado cuando la fidelidad respecto al modelo original es prioritaria y se dispone de GPU con al menos 24 GB.
- Despliegue en GPU de consumo con restriccion de VRAM: el checkpoint k8 ocupa 1,58 GB y supera a Q4_K_M en top-1 global (93,49% frente a 93,20%) siendo un 21% mas pequeno, lo que permite servir el modelo en tarjetas de 8-12 GB junto con el drafter y el contexto.
- Generacion de codigo en pipelines automatizados: el modo `code_think` con k10 alcanza un 97,4% de top-1 y la decodificacion especulativa llega a 327,9 tok/s en el caso `code` con k8, lo que lo hace viable para tareas de completado y revision en CI.
- Agentes con tool calling: el formato XML de llamadas a herramientas obtiene un 100% de top-1 en todos los checkpoints, con un throughput de 702,4 tok/s en streaming XML sobre dos RTX 3090 con Q4_K_M.
- Procesamiento de documentos largos: con contexto de hasta 65.536 tokens y un KL de 0,0084 en el caso `long_doc` con k10, es adecuado para resumen y extraccion sobre documentos extensos.
- Despliegue de alta concurrencia en multi-GPU: el modo `nbx serve --devices 0,1` escala de 483,4 a 716,8 tok/s en suma de decodificacion con dos RTX 3090 y Q4_K_M, util para servir varios usuarios simultaneos.
- Entornos con recursos muy limitados: el checkpoint k6 de 1,18 GB (3,0 bpw) mantiene un 87,13% de top-1 y permite ejecutar el modelo en GPUs de gama baja o en escenarios donde el tamano del binario es critico.

## Benchmarks y rendimiento

Evaluacion `nbx eval --reference ref/fp32`, 707 filas y 5 casos, sobre RTX 3090 con limite de 230 W:

| Cuantizacion | bpw medio | Tamano | KL medio (menor es mejor) | Top-1 | KL/top-1 `code_think` | KL/top-1 `long_doc` | KL/top-1 `tool_xml` | tok/s simple | Paso especulativo | Media especulativa codigo |
|---|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| Q4_K_M (referencia GGUF) | 5,06 | 1,993 GB | 0,03236 | 93,20% | 0,0153 / 95,8% | 0,0158 / 94,3% | 0,0025 / 100% | 138,1 | 9,71 ms | 253,7 tok/s (333,5) |
| t16-k10 | 5,007 | 1,971 GB | 0,01374 | 95,90% | 0,0056 / 97,4% | 0,0084 / 96,4% | 0,00038 / 100% | 85,4 | 13,95 ms | 186,3 tok/s (263,4) |
| t16-k8 | 4,007 | 1,577 GB | 0,04929 | 93,49% | 0,0222 / 95,3% | 0,0306 / 94,3% | 0,0038 / 100% | 105,8 | 11,57 ms | 215,9 tok/s (327,9) |
| t16-k7 | 3,507 | 1,380 GB | 0,07843 | 89,96% | 0,0415 / 90,6% | 0,0449 / 90,6% | 0,0026 / 98,0% | 107,7 | 12,68 ms | 193,5 tok/s (262,1) |
| t16-k6 | 3,007 | 1,184 GB | 0,15105 | 87,13% | 0,0992 / 85,9% | 0,0801 / 91,7% | 0,0333 / 100% | 115,4 | 12,03 ms | 203,9 tok/s (275,2) |

Throughput multi-replica con 2x RTX 3090 a 230 W por GPU y `nbx serve --devices 0,1`:

| Configuracion | Contexto | 1 GPU | 2 GPU (T=0,0) | 2 GPU (T=0,6) | 2 GPU (T=1,0) | TTFT cacheado |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 64K | 483,4 tok/s | no disponible | 716,8 tok/s | 675,2 tok/s | 8,7 ms |
| T16 k8 | 32K | 371,3 tok/s | 602,7 tok/s | 555,8 tok/s | no disponible | 12,2 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,18 GB (k6) y 1,97 GB (k10) para el cuerpo cuantizado; a esto hay que sumar el drafter DFlash2, el vocabulario draft (85 MB con el de 49.152 tokens) y la cache KV segun el contexto configurado.
- GPU recomendadas: RTX 3090 (sm_86) es la plataforma de referencia y la unica arquitectura CUDA mencionada explicitamente en la compilacion (`CUDA_ARCHS=86`); tambien cabe en RTX 4090 y en GPUs de centro de datos con sm_86 o superior, aunque no se documentan pruebas en A100 ni H100.
- Cabe en GPU de consumo: si, todos los checkpoints caben en tarjetas de 8 GB o mas, incluyendo el drafter y contexto moderado.
- Opciones de despliegue: exclusivamente el motor nbx (Rust + CUDA), compilado con `cargo build --release`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.nbxt16`.
- Latencia y throughput: 138,1 tok/s en decodificacion simple con Q4_K_M en una RTX 3090; entre 85,4 y 115,4 tok/s con los checkpoints T16 en modo simple; hasta 716,8 tok/s en suma de decodificacion con dos RTX 3090 y Q4_K_M. El paso especulativo oscila entre 9,71 y 13,95 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-nbx (k10) | 3B | hasta 64K | 5,007 bpw Trellis | Apache 2.0 | `.nbxt16` / nbx |
| Nanbeige4.3-3B-nbx (k8) | 3B | hasta 32K en pruebas | 4,007 bpw Trellis | Apache 2.0 | `.nbxt16` / nbx |
| Nanbeige4.3-3B Q4_K_M (GGUF) | 3B | 64K | 5,06 bpw | Apache 2.0 | GGUF / llama.cpp y derivados |
| Nanbeige/Nanbeige4.3-3B (FP32) | 3B | no disponible | sin cuantizar | Apache 2.0 | safetensors / transformers |

Frente a Q4_K_M, el checkpoint k10 reduce el KL medio un 57,5% (de 0,03236 a 0,01374) y sube el top-1 2,7 puntos, con un tamano practicamente identico. El k8 es un 21% mas pequeno que Q4_K_M y aun asi mejora el top-1 global en 0,29 puntos, aunque empeora el KL medio (0,04929 frente a 0,03236). La contrapartida es la dependencia total del runtime nbx y de GPUs con sm_86.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks miden fidelidad respecto a FP32, no veracidad.
- El checkpoint k6 degrada notablemente la calidad (KL 0,15105, top-1 87,13%) y no deberia usarse en produccion donde la fidelidad importe.
- El checkpoint k8 tiene peor KL medio que Q4_K_M pese a mejorar el top-1; la eleccion depende de si prima la distribucion completa o la precision de la prediccion mas probable.
- La cobertura del vocabulario draft en chino es del 85,19%, inferior a la de codigo (98,96%) y prosa (94,79%), lo que puede penalizar la decodificacion especulativa en ese idioma.
- Dependencia total del motor nbx y del formato `.nbxt16`: no hay conversion documentada a GGUF ni soporte en ecosistemas estandar, lo que limita la portabilidad.
- La compilacion esta pensada para `sm_86`; no se documenta compatibilidad con otras arquitecturas CUDA ni con ROCm o CPU.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lxe/Nanbeige4.3-3B-nbx
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Drafter DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Motor de inferencia nbx: https://github.com/lxe/nbx
