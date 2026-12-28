# jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo Mixture of Experts desarrollado por Mistral AI, con 95.192 millones de parametros totales y aproximadamente 6,7 mil millones activos por token. Combina una arquitectura hibrida de 32 capas Gated Delta Product (atencion lineal) con 8 capas de atencion dispersa MQA+DSA, un Latent MoE de 512 expertos y una ventana de contexto nativa de 1 millon de tokens. Esta orientado a tareas de ingenieria de software agentica, razonamiento de horizonte largo y comprension de imagen y texto.

La ficha corresponde a los builds GGUF cuantizados publicados por el usuario jdziat, que distribuyen el modelo base en variantes de sub-3 bits (QTIP2 de 28 GiB, GSQ-RCO IQ2_XXS de 26 GiB y MXFP4 de 54 GiB), junto con proyectores de vision Pixtral (mmproj) y drafters MTP alineados por cuantizacion para decodificacion especulativa. Estos builds estan pensados para ejecutarse integramente en una unica GPU de 32 GB sin offload de expertos, algo relevante dado el tamano del modelo.

Su interes actual reside en que demuestra que un MoE de 95B con contexto de 1M puede desplegarse en hardware de consumo profesional (RTX 5090, Radeon R9700) manteniendo resultados competitivos en LiveCodeBench v6 y tareas SWE agenticas, mediante tecnicas de cuantizacion agresiva combinadas con tecnicas de reparacion KL y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas Gated Delta Product + 8 capas sparse MQA+DSA, Latent MoE de 512 expertos, MTP y vision Pixtral |
| Parametros totales | 95.192.439.439 (95,19B) |
| Parametros activos | Aproximadamente 6,7B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | QTIP 2-bit (QTIP2-28G), IQ2_XXS / GSQ-RCO (26G), MXFP4, AllPQ4_1, Q4_K_M, Q6_K, Q8_0, BF16 (mmproj y MTP) |
| Idiomas soportados | Ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo combina capas Gated Delta Product, una variante de atencion lineal con estado recurrente, con capas de atencion dispersa MQA (Multi-Query Attention) y DSA (Dynamic Sparse Attention). El bloque MoE utiliza 512 expertos en espacio latente, de los que se activan aproximadamente 6,7B parametros por token. El contexto nativo es de 1M de tokens. Incluye un modulo MTP (Multi-Token Prediction) para decodificacion especulativa y un proyector de vision Pixtral para entrada de imagenes.

Segun la model card de los builds GGUF, el entrenamiento posterior del modelo base incluye fases de RLVR (aprendizaje por refuerzo con recompensa verificable), TIES y Layer-Wise WiSE-FT para fusion de modelos, ademas de un metodo que el autor denomina Dual-Axis OPDVR+ICEPOP+SimKO. Los builds cuantizados aplican tecnicas adicionales de reparacion: imatrix 3D por experto, error-feedback blockwise GSQ, y pasos de destilacion KL con Top-64 en configuracion distribuida sobre MI325X. Las capas de mayor sensibilidad (0, 1, 38 y 39) se mantienen en mayor precision mediante FLUTE-4b para preservar calidad en el build de 28 GiB.

## Capacidades

- Generacion de texto y razonamiento de horizonte largo, con ventana de 1M tokens.
- Generacion y reparacion de codigo en Python, Rust, Go, JavaScript y Bash.
- Tool calling validado (100% de JSON valido en Agent SWE-20 segun la model card).
- Comportamiento agentico multi-paso para tareas de ingenieria de software.
- Comprension de imagen y texto: OCR de PNG, extraccion de graficos y razonamiento sobre diagramas de arquitectura mediante el proyector Pixtral.
- Decodificacion especulativa con drafters MTP alineados al build objetivo (66,8% top-1 en el drafter Master y 68,4% en el QuantAligned).
- Razonamiento matematico evaluado en MATH-500.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo resuelve tareas de modificar o crear codigo en multiples lenguajes (Python, Rust, Go, JS, Bash), con un 100% de exito reportado en el conjunto Agent SWE-20 del build QTIP2-28G.
- Reparacion de codigo en pipelines de integracion continua: el soporte de tool calling con salida JSON valida permite invocar herramientas de compilacion, ejecutar tests y aplicar parches en bucle agentico.
- Generacion de codigo competitivo y resueltos de programacion: LiveCodeBench v6 al 81,1% en el build MXFP4 flagship sobre el conjunto completo de 175 problemas.
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentacion de producto sin truncar.
- Lectura de documentacion tecnica escaneada: el proyector de vision permite extraer texto de imagenes PNG, graficos y diagramas de arquitectura, util en pipelines de extraccion de conocimiento.
- Despliegue en estaciones de trabajo con una unica GPU de 32 GB: los builds QTIP2-28G y GSQ-RCO-26G caben sin offload de expertos, habilitando entornos de desarrollo con IA local.
- Razonamiento matematico asistido: MATH-500 al 89% en el build MXFP4 flagship, util para herramientas educativas o de analisis cuantitativo.

## Benchmarks y rendimiento

Datos declarados en la model card (todos sobre los builds GGUF, no sobre el modelo base sin cuantizar):

| Benchmark | MXFP4 flagship (54,02 GiB) | QTIP2-28G | GSQ-RCO-26G |
|---|---|---|---|
| Agent SWE-20 | 95-100% | 100% (20/20) | 75% (15/20) |
| LiveCodeBench v6 (full 175) | 81,1% (142/175) | no disponible | no disponible |
| LiveCodeBench v6 (split 60, 32K) | 86,7% (52/60) | 76,7% (46/60) | no disponible |
| MATH-500 | 89,0% | 87,0% | 86,0% |
| HumanEval / HE+ | 90,9% / 85,4% | no disponible | no disponible |
| WikiText-2 PPL | 6,6967 | 7,536 | no disponible |
| Prefill (Zero-ROCm KILN) | 4.880,1 t/s | 2.181,8 t/s | 4.294,9 t/s |
| Decode (Zero-ROCm KILN) | 139,14 t/s | 95,06 t/s | 135,48 t/s |

Drafters MTP: `MTP-Aligned-BF16-MXFP4.gguf` con 66,81% top-1 (NLL 1,4498) y `MTP-QuantAligned-BF16-MXFP4.gguf` con 68,43% top-1 y 51,8% de aceptacion de draft en el build GSQ-RCO-26G.

## Requisitos de hardware

- GPU unica de 32 GB (RTX 5090, Radeon R9700): builds QTIP2-28G (28,07 GB en GPU) o GSQ-RCO-26G (27,32 GiB), ambos sin offload de expertos.
- GPU de 48 GB o 64 GB de memoria unificada: QTIP2-28G con MTP y mmproj BF16 adicionales (4,76 GiB + 3,14 GiB).
- 64-96 GB de GPU o memoria unificada (Strix Halo de 128 GB): build MXFP4 flagship de 54,02 GiB en dos shards.
- Servidor de 96-128 GB o superior: variantes Q6_K (72,84 GiB) y Q8_0 (94,29 GiB).
- No cabe en GPUs de consumo de 24 GB o menos sin offload.
- Motor de ejecucion: la model card indica que el runtime requerido es Newt (github.com/jdziat/newt), ya que llama.cpp upstream no soporta la arquitectura `nemochonk`, QTIP 2-bit, FLUTE-4b, AllPQ4_1 ni el MTP hermano.
- Throughput declarado en KILN con Zero-ROCm: hasta 4.880 t/s prefill y 139 t/s decode en el flagship.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95,19B | ~6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF via jdziat |
| ISTA-DASLab (cuantizacion IQ2_XXS de referencia) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |
| Modelo base sin cuantizar | 95,19B | aprox. 6,7B | 1M | misma licencia | HF: mistralai/NemoChonk-Nano-95B-A7B-Preview |

La model card compara los builds cuantizados unicamente frente al modelo base y frente a los quantizados de ISTA-DASLab; el Agent SWE-20 del build QTIP2-28G (100%) se situa frente al 45% de ISTA y al 35% del base. No se aportan datos de benchmarks de modelos competidores como Llama, Qwen o DeepSeek en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: no se declara soporte multilingue, lo que descarta su uso directo en castellano u otros idiomas.
- Cualificacion de licencia: licencia "other" (mistral-5-ecosystem-open-weight-license); hay que revisar LICENSE.md antes de uso comercial.
- Los benchmarks son resultados evaluados por el propio autor del build GGUF, sobre conjuntos reducidos en algunos casos (20 problemas en Agent SWE-20, 60 en el split LCB), no validaciones independientes del modelo base.
- Riesgo de alucinacion en tareas agenticas: aunque la generacion de JSON de tool calls se reporta al 100% valido, no hay datos de comportamiento ante herramientas con errores o entradas ambiguas.
- Compatibilidad de runtime muy restringida: depende de Newt; no funciona con llama.cpp upstream, lo que limita opciones de despliegue estandar.
- Variante QTIP2-28G con cuantizacion de 2 bits puede degradar capacidades no evaluadas en la model card (multimodal fino, contextos extremos).
- El proyecto esta en estado "Preview" (fecha de creacion del repo: 21 de diciembre de 2026), con 0 likes y cambios muy recientes; API y nombres de fichero pueden cambiar.
- El repo pesa 840,5 GB por la acumulacion de variantes; no descargar el repo completo sin seleccionar ficheros.

## Enlaces

- Build GGUF: https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Newt: https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
- Licencia: LICENSE.md en el repositorio de Hugging Face (enlace relativo dentro del repo)
