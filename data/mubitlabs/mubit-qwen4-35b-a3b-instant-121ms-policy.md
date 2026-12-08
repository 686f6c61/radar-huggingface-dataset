# MubitLabs/Mubit-Qwen4-35B-A3B-Instant-121ms-Policy

## Resumen

Mubit-Qwen4-35B-A3B-Instant-121ms-Policy es un checkpoint publicado por MubitLabs sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 56,8 mil millones de parametros totales y 3 mil millones activos. El modelo esta especializado en clasificacion de esquemas empresariales no vistos previamente: aprende a mapear entradas a etiquetas de salida nuevas dentro de un vocabulario de 248.320 tokens en un tiempo de adaptacion declarado de 121,07 ms, sin reentrenamiento completo.

La propuesta central es el "policy routing" con salida estructurada: el checkpoint incorpora una politica que enruta la generacion hacia etiquetas de un esquema definido en tiempo de inferencia, logrando segun el autor un 100,0% de exactitud top-1 en la tarea de demostracion (frente al 0,0% del modelo base) y un 89,6% en un benchmark OOD de 8 tareas. Ademas, el autor afirma que se conservan las capacidades generales del modelo base ("zero-forgetting"), con 6/6 puertas de retencion superadas y una divergencia KL fuera de tema de 0,00206 en mediana.

Es relevante para equipos que necesitan adaptar un LLM a taxonomias o esquemas de clasificacion propios (variantes genomicas, categorias de producto, codigos internos) sin reentrenar ni desplegar adaptadores. El checkpoint es autonomo, no requiere adapters, archivos de modelado personalizados ni hooks en tiempo de ejecucion, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (backbone MoE de 35B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (publicado en BF16; el repo no lista variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 56,8B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El checkpoint de MubitLabs anade una capa de "policy routing" orientada a clasificacion con salida estructurada sobre un vocabulario de 248.320 tokens, de modo que el modelo puede emitir etiquetas de un esquema definido en tiempo de ejecucion aunque no las haya visto durante el entrenamiento.

Segun la model card, la adaptacion se realiza en 121,07 ms y el resultado es un checkpoint autonomo sin adapters ni archivos de modelado personalizados (`trust_remote_code=False`). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor reporta metricas de retencion de capacidades generales (MMLU/GPQA, coding, IFEval, CUAD y safety) con cero degradacion frente al base, asi como una divergencia KL fuera de tema de 0,00206 en mediana y 0,00431 en p95, que cuantifica cuanto se desvia la distribucion de salida del modelo especializado respecto al base en dominios ajenos a la tarea.

## Capacidades

- Clasificacion con salida estructurada sobre esquemas definidos en tiempo de inferencia, incluyendo etiquetas no vistas durante el entrenamiento.
- Razonamiento y generacion de texto heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de entrada imagen-texto segun el tag `image-text-to-text` del repositorio.
- Retencion declarada de capacidades generales: MMLU/GPQA, coding, IFEval, CUAD y safety al mismo nivel que el base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking, vision o audio: solo vision como entrada segun el tag del repositorio; modo thinking no disponible.

## Casos de uso

- Clasificacion de variantes genomicas en pipelines clinicos: el modelo mapea registros VCF a etiquetas de esquema genomico no vistas previamente, con exactitud top-1 del 100% en la tarea de demostracion y adaptacion en 121 ms, lo que permite incorporar nuevas taxonomias sin reentrenar.
- Normalizacion de datos maestros de producto: asignar SKUs o descripciones a categorias internas de un ERP definidas en tiempo de ejecucion, aprovechando el enrutamiento por politica para mantener consistencia en la salida.
- Etiquetado de tickets de soporte contra taxonomias cambiantes: el modelo puede recibir el esquema de categorias como parte del contexto y clasificar conversaciones multi-turno sin necesidad de fine-tuning por cada cambio de taxonomia.
- Extraccion estructurada en procesos de compliance: mapear documentos regulatorios a codigos internos de riesgo o control, con salida JSON validable y baja divergencia respecto al comportamiento general del modelo.
- Enrutamiento de consultas en asistentes empresariales: clasificar la intencion del usuario contra un arbol de intenciones propio y derivar a la herramienta o flujo correspondiente, con la ventaja de que el arbol puede actualizarse sin reentrenar.
- Moderacion y triaje de contenido con categorias personalizadas: aplicar un esquema de politicas propio sobre entradas de texto o imagen, apoyandose en las metricas de retencion de safety reportadas por el autor.
- Investigacion sobre adaptacion instantanea de LLM: usar el checkpoint como referencia para experimentos de policy routing y medicion de olvido catastrofico mediante divergencia KL.

## Benchmarks y rendimiento

Tarea de demostracion (`ood_sch_genomics_vcf`, etiquetas de salida no vistas sobre vocabulario de 248.320 tokens), evaluado en BF16 sobre 1x NVIDIA H200:

| Modelo | Pairwise Acc | Top-1 exacto | Tiempo de adaptacion | KL fuera de tema (med / p95) | Retencion 6/6 |
|---|---:|---:|---:|---|---:|
| Qwen/Qwen4-35B-A3B (base) | 75,0% | 0,0% | 0,0 ms | 0,00000 / 0,00000 | 6/6 |
| Mubit-Qwen4-35B-A3B-Instant-121ms-Policy | 100,0% | 100,0% | 121,07 ms | 0,00206 / 0,00431 | 6/6 |

Benchmark OOD de 8 tareas estrictamente no vistas (n = 96 consultas, 16 etiquetas no vistas sobre 248.320 tokens):

| Modelo / variante | OOD pairwise | OOD top-1 | Familia vista (pair / top-1) | Tiempo total (ms) | KL fuera de tema (med / p95) | Retencion 6/6 |
|---|---:|---:|---|---:|---|---:|
| Qwen/Qwen4-35B-A3B (base) | 57,3% | 0,0% | 64,6% / 2,1% | 0,00 | 0,00000 / 0,00000 | 6/6 |
| Baseline sin restricciones | 87,5% | 88,5% | 95,8% / 95,8% | 119,47 | 0,19130 / 4,93691 | 5/6 |
| Mubit ruta 120,5 ms | 89,6% | 89,6% | 97,9% / 97,9% | 120,50 | 0,00220 / 0,01225 | 6/6 |

Retencion de capacidades generales reportada por el autor frente al base: MMLU/GPQA 100,0%, coding 91,7%, IFEval 100,0%, CUAD 90,0%, safety 100,0%. No se han publicado resultados de benchmarks estandar (MMLU absoluto, HumanEval, GSM8K) con valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un nodo con al menos 140 GB de memoria GPU.
- GPU recomendadas: NVIDIA H200 (configuracion usada por el autor para la evaluacion), H100 de 80 GB en configuracion multi-GPU (2x u 8x), A100 de 80 GB en multi-GPU.
- No cabe en GPU consumer (RTX 4090 de 24 GB) en BF16; requeriria cuantizacion a 4 bits, no publicada en el repositorio.
- Opciones de despliegue: transformers (requiere `transformers >= 5.27`), vLLM y TGI para serving en BF16; llama.cpp u Ollama solo si se generan pesos GGUF, no disponibles actualmente.
- Latencia y throughput: el autor reporta 120,5 ms de tiempo total para la ruta de policy routing en la tarea de demostracion sobre H200; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Especializacion | Licencia |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-Instant-121ms-Policy | 56,8B | 3B | no disponible | Clasificacion con esquemas no vistos | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | 3B | no disponible | Proposito general | Apache 2.0 |
| Baseline sin restricciones (variante del benchmark) | no disponible | no disponible | no disponible | Clasificacion sin politica | no disponible |

No se dispone de datos publicados de otros modelos comparables en la misma categoria de policy routing para clasificacion de esquemas en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados son del propio autor y se limitan a tareas de clasificacion de esquemas; no hay evaluacion independiente.
- La retencion "zero-forgetting" se mide con puertas internas del autor (MMLU/GPQA, coding, IFEval, CUAD, safety), no con una bateria estandar completa.
- La divergencia KL fuera de tema no es cero (0,00206 mediana, 0,00431 p95 en la tarea de demostracion), por lo que existe un desplazamiento medible respecto al comportamiento del modelo base.
- No se declaran idiomas soportados; el rendimiento en castellano no esta documentado.
- No se publican datos de sesgos, toxicidad ni evaluaciones de alucinacion especificas del checkpoint.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El despliegue en BF16 exige hardware de datacenter; no hay cuantizaciones publicadas para entornos con menos VRAM.
- La especializacion en policy routing puede degradar el comportamiento en tareas generativas abiertas no cubiertas por las puertas de retencion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-Instant-121ms-Policy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
