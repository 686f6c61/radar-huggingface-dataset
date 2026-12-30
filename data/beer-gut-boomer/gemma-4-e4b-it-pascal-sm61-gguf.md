# Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E4B-it-Pascal-sm61-GGUF es una reencuadernación en formato GGUF del modelo instructivo google/gemma-4-E4B-it, publicada por el usuario Beer-Gut-Boomer bajo el paraguas de su colección "Pascal Factory". No se trata de un modelo nuevo, sino de una conversión de cuantización dirigida específicamente a GPUs NVIDIA Pascal (arquitectura sm_61, GP108 a GP102), que carecen de Tensor Cores y presentan una tasa nativa de FP16 de 1:64, por lo que las cuantizaciones habituales pensadas para Ampere u Hopper resultan ineficientes.

El paquete ofrece tres variantes lineales (Q4_K_M, Q6_K y Q8_0) con normas y routers en F32, y elimina deliberadamente formatos problemáticos en Pascal como BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, verificando dicha ausencia mediante un script de auditoría propio (pascal_gguf_audit.py) y sumas SHA256. El objetivo es hacer viable la inferencia de un modelo de la familia Gemma 4 en equipos domésticos y estaciones de trabajo antiguas con 4-6 GB de VRAM (GTX 1050 Ti, Quadro P2000/P2200) o con CPUs que solo disponen de AVX1.

El modelo base es un transformer instructivo con una ventana de contexto declarada de 8.192 tokens en modo razonamiento configurable, y esta variante concreta añade un ajuste LoRA orientado a código y llamadas a herramientas, junto con una calibración imatrix con corpus de programación. Con unas 6.606 descargas y un tamaño de repositorio de 19,5 GB, resulta relevante para quien necesite ejecutar Gemma 4 en hardware antiguo sin renunciar a cuantizaciones estándar aceptadas por llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E4B-it); detalles finos no disponibles |
| Parametros totales | No disponible (el recuento del Hub figura como no verificado y no debe inferirse) |
| Parametros activos | No disponible (no se declara que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens (presupuesto oficial declarado en la model card para modo razonamiento configurable) |
| Tipos de cuantizacion | Q4_K_M (4,85 GiB), Q6_K (5,80 GiB), Q8_0 (7,48 GiB); normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente procede de google/gemma-4-E4B-it: un transformer instructivo del que la model card no detalla número de capas, dimensión de atención ni composición del dataset de preentrenamiento. Lo que sí se documenta es el presupuesto de contexto de 8.192 tokens con un modo de razonamiento configurable identificado como etiquetas think, y la presencia de tablas PLE en F32 (PLE corresponde a la familia de embeddings posicionales por capa empleada por Google en Gemma).

Sobre esa base, el autor aplica un ajuste LoRA dirigido a proyecciones de atención (q_proj, k_proj, v_proj, o_proj; rango r=16, lora_alpha=32, tasa de aprendizaje 2e-5 con planificación coseno) durante 120 pasos sobre 3.783 ejemplos de código y etiquetas tool_call verificados por ejecución, sin solapamiento con un conjunto de evaluación reservado (coding_eval_v1). El adaptador se fusiona en BF16 y después se calibra con llama-imatrix sobre un corpus de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA para sm_61, 25 % tool_call y JSON, 20 % matemáticas y razonamiento, 15 % prosa), antes de una única pasada de cuantización a formatos lineales propios de Pascal. La conversión se clasifica como "Tier-1 · Pascal Requant Only": no incluye imatrix acumulada en FP64, ni DoRA, ni poda de expertos REAP, ni ajustes posteriores con KL-DoRA.

## Capacidades

- Generacion de texto conversacional en pipeline text-generation, con el modelo configurado como instructivo (sufijo -it).
- Modo de razonamiento configurable mediante etiquetas think, con un presupuesto de contexto de 8.192 tokens.
- Generacion y edicion de codigo, reforzada de forma explicita por el ajuste LoRA sobre 3.783 ejemplos de codigo verificado por ejecucion (Python, C++17, CUDA sm_61 y JSON).
- Soporte de llamadas a herramientas (tool calling / function calling), con el formato tool_call reforzado en el adaptador y priorizado en el corpus de calibracion imatrix.
- Razonamiento matematico y de multiples pasos, presente como un 20 % del corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card no declara lista de idiomas).
- Capacidades especiales: compatibilidad parcial con los endpoints del Hub (etiqueta endpoints_compatible), aunque no se detalla cuales.

## Casos de uso

- Asistencia de programacion en GPU antiguas: el ajuste LoRA sobre codigo verificado por ejecucion y la calibracion con ejemplos de CUDA sm_61 permiten usar el modelo para autocompletar y explicar kernel CUDA en una estacion con GTX 1060 sin sacar el modelo de la VRAM.
- Agentes con llamadas a herramientas sobre 8.192 tokens de contexto: el formato tool_call esta reforzado en el adaptador y ocupa un 25 % del corpus de calibracion, lo que permite encadenar varias invocaciones en una misma conversacion para tareas de automatizacion.
- Evaluacion de modelos en laboratorio de recursos reducidos: con variantes Q4_K_M (4,85 GiB) y Q6_K (5,80 GiB), es posible medir la degradacion de un modelo Gemma 4 en hardware de 4-6 GB de VRAM sin cambiar el codigo de cliente (llama.cpp con backend GGUF estandar).
- Generacion de scripts de automatizacion de sistemas: el 40 % del corpus de programacion cubre Python y C++17, lo que encaja con tareas de procesamiento de ficheros, analisis de codigo y scripts de mantenimiento en estaciones de trabajo antiguas.
- Chat de soporte tecnico en castellano u otros idiomas: no se declara lista de idiomas, pero al heredar el modelo base instructivo es apto como interfaz conversacional en un contexto limitado a 8.192 tokens.
- Integracion en pipelines CI/CD con restricciones de memoria: al ser GGUF y ser compatible con llama.cpp, puede cargarse con Q4_K_M en un runner con 5 GB de RAM para tareas de revision de codigo y generacion de resumenes de cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 4,85 GiB para Q4_K_M, 5,80 GiB para Q6_K y 7,48 GiB para Q8_0, a los que hay que sumar el margen de contexto y las estructuras de ejecucion.
- GPU recomendadas para esta variante (sm_61): GT 1030, GTX 1050 Ti, GTX 1060, Quadro P2000/P2200, GTX 1070/1080, GTX 1080 Ti, Tesla P40 y Quadro P6000, segun la guia del autor.
- Cabe en GPU de consumo: si en tarjetas Pascal de 4 a 6 GB con las cuantizaciones Q4_K_M y Q6_K; no cabe en 2 GB ni en GT 1030 de 2 GB. Para Q8_0 se requiere una tarjeta de 8 GB o mas.
- Requisitos de software: controlador NVIDIA 580 LTS (o nvdriver P2P), CUDA 12.6 a 12.9 (nunca 13.0 o superior) y soporte GGUF v3. En CPU, la coleccion apunta a hosts AVX1 + F16C sin AVX2, FMA ni BMI2.
- Opciones de despliegue: llama.cpp (compatible con todos los ficheros GGUF), con la biblioteca indicada en la model card como gguf; no se declaran configuraciones para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF | No disponible | 8.192 tokens | Apache 2.0 | GGUF en el Hub (6.606 descargas) | Requantizacion especifica para sm_61 con LoRA de codigo y tool calling |
| google/gemma-4-E4B-it | No disponible en la ficha | 8.192 tokens | Declarada Apache 2.0 en los metadatos del derivado | Modelo base oficial | Carece de las cuantizaciones GGUF orientadas a Pascal, del ajuste LoRA y de la calibracion imatrix |
| Otras variantes GGUF de Gemma-4-E4B | No disponible | No disponible | No disponible | Si, existen en el Hub | Segun el autor, suelen estar optimizadas para Ampere/Hopper con formatos IQ*, Q3_K o Q5_K, que penalizan en sm_61 |

## Limitaciones y advertencias

- El dato de parametros totales aparece en el Hub como no verificado por el recuento de parametros; no debe usarse para calcular VRAM de forma independiente.
- Las cuantizaciones Q4_K_M y Q6_K implican perdida de calidad frente a Q8_0, especialmente en el modo de razonamiento con contexto largo, aunque el corpus imatrix esta disenado para mitigarlo.
- El modelo no declara lista de idiomas, por lo que no hay garantia documentada de calidad en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion propio de un modelo instructivo de tamano medio: el ajuste LoRA sobre tool calling puede producir llamadas a herramientas sintacticamente plausibles pero incorrectas; conviene validar la ejecucion y no confiar en el resultado sin comprobacion.
- Contexto limitado a 8.192 tokens: tareas de analisis de repositorios completos o documentos extensos requieren troceado y recuperacion externa.
- Dependencia fuerte del stack declarado: los formatos eliminados (BF16, F16, IQ*, Q3_K, Q5_K) implican que la variante no esta pensada para su uso en GPUs sin soporte de K-quants; ademas, la combinacion recomendada deja fuera CUDA 13.0 o superior.
- Licencia Apache 2.0 heredada para el derivado, pero no se documentan las condiciones de la licencia original de google/gemma-4-E4B-it en la informacion proporcionada; para uso comercial conviene verificar la licencia del modelo base.
- El repositorio procede de un usuario individual (Beer-Gut-Boomer) sin verificacion de autoridad en la organizacion de Google, por lo que la auditoria SHA256SUMS y pascal_gguf_audit.py son responsabilidad del autor.
- No hay resultados de benchmarks publicados en la informacion disponible, de modo que el impacto real del ajuste LoRA y de la cuantizacion sobre tareas estandar no esta cuantificado.

## Enlaces

- https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF
- https://huggingface.co/google/gemma-4-E4B-it
- https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00
- https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
