# ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

## Resumen

M5-Ultra-512-CVQ-Amazon-Ergo-1.1T es una cuantizacion del modelo Amazon Ergo 1.1T (desarrollado por Amazon-FMR) realizada por el usuario ciruai mediante su propio formato propietario CVQ-v2.3 (Ciru Vector Quantization, variante Slab-128 Trellis). No se trata de un modelo entrenado desde cero, sino de una conversion de pesos orientada exclusivamente a hardware Apple Silicon de gama alta (M5 Ultra y M6), empaquetada para el motor de inferencia Ciru RCS. El modelo base es un Mixture-of-Experts de 1,1 billones de parametros declarados con 64 capas, 256 expertos por capa y 8 expertos activos por token.

El interes de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion agresiva (3,120 bits por peso de experto) que reduce el peso en disco a 417,76 GiB frente a los 583 GiB del formato MXFP4 nativo, con una divergencia KL de 0,01743 respecto al oraculo BF16. Por otro, ejemplifica un patron de distribucion muy cerrado: los pesos solo cargan en Ciru RCS sobre Metal 4.1, y no son compatibles con Transformers, MLX ni llama.cpp.

Conviene subrayar que el identificador del repositorio menciona 1.1T, pero el recuento real de parametros en los safetensors es de 445.466.402.816 (unos 445 mil millones), lo que sugiere que el "1.1T" corresponde a parametros totales del modelo MoE antes de algun proceso de poda o que la cifra es nominal. Esta discrepancia debe tenerse en cuenta al planificar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), 64 capas, 256 expertos por capa, 8 activos por token |
| Parametros totales | 445.466.402.816 segun safetensors (nominal 1,1T en la model card) |
| Parametros activos | 8 de 256 expertos por token (fraccion activa no disponible en cifras absolutas) |
| Longitud de contexto | no disponible (la evaluacion usa ventanas de 1.023 posiciones; se menciona soporte de 16K y 65K INT8-KV en pruebas) |
| Tipos de cuantizacion | CVQ-v2.3 Slab-128 Trellis, 3,120 bits por peso de experto, W8 en densos, INT8-KV |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (65 shards, 1.659 tensores), formato interno `ciru_cvq_v23_slab128_sout_w8dense` |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo 1.1T es un transformer con arquitectura Mixture-of-Experts: 64 capas, 256 expertos por capa y 8 expertos activos por token. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La unica informacion sobre el entrenamiento se limita a la evaluacion de fidelidad frente al oraculo BF16 en cuatro dominios (codigo, matematicas, chat y prosa).

La innovacion tecnica relevante esta en la capa de cuantizacion CVQ-v2.3. Se trata de una cuantizacion vectorial con trellis de 1MAD (V=2, L=15), LUT Bennet-Gaussian de 256 bytes, agrupacion en slabs de 128 neuronas y precision variable por slab (R entre 4 y 8 bits, con minimos de 5 bits en proyecciones up y 4 en down). Los pesos densos se almacenan en W8 sin perdida y el mecanismo DSpark permanece activo. El resultado son 3,120 bits por peso de experto y una divergencia KL global de 0,01743 frente al modelo BF16, con un incremento de perplejidad del 0,80 % y un 96,44 % de coincidencia top-1.

## Capacidades

- Generacion de texto conversacional y de prosa, con evaluacion especifica en el dominio de prosa (KL 0,03820).
- Razonamiento matematico, con KL de 0,01506 en el conjunto de evaluacion de matematicas.
- Generacion de codigo, con el mejor KL por dominio del checkpoint (0,00575).
- Generacion en modo "thinking" o razonamiento extendido a traves del motor DSpark (modo hibrido).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar CVQ-v2.3 con SiOQ, CVQ-v1 y CVQ-v2.1 sobre el mismo conjunto de 65.472 tokens, con divergencia KL medida contra el oraculo BF16.
- Inferencia de gran modelo en estacion de trabajo Apple: un unico M5 Ultra de 512 GiB puede cargar los 417,76 GiB con unos 94 GiB de margen, lo que permite ejecutar un MoE de escala de billones en hardware de sobremesa sin GPU dedicada.
- Despliegue distribuido en dos equipos: la configuracion de 2 x 256 GiB sobre Thunderbolt 5 RDMA con Auto-Fit (217,33 / 211,30 GiB fijados) permite servir el modelo con memoria justa y DSpark activo.
- Generacion de codigo interactiva: con 28,16 tok/s en modo hibrido y 25,08 tok/s en matematicas por stream, es viable para asistentes de programacion de un solo usuario con latencia aceptable.
- Servicio conversacional de baja concurrencia: con 8 streams concurrentes se alcanzan 62,74 tok/s en modo plano y 76,83 tok/s en hibrido, adecuado para equipos pequenos o uso interno.
- Procesamiento de prompts largos: el prefill de 1.135,7 tok/s a 4K y 1.111,3 tok/s a 16K (TTFT de 3,61 s y 14,74 s respectivamente) permite resumir documentos extensos o analizar repositorios de codigo en una sola pasada.
- Investigacion en formatos de compresion: el plan por capas (`cvq_v23_plan_h1024_312.json`) y la LUT Bennet-Gaussian son material inspeccionable para estudiar cuantizacion vectorial con trellis en modelos MoE.

## Benchmarks y rendimiento

Resultados de fidelidad frente al oraculo BF16 en 65.472 posiciones (4 dominios):

| Checkpoint | Tamano en disco | KL global | Top-1 | KL codigo | KL matematicas | KL chat | KL prosa | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CVQ-v1 | 453,74 GiB | 0,04053 | 94,90 % | 0,00981 | 0,04947 | 0,01774 | 0,08509 | +3,12 % |
| CVQ-v2.1 | 422,47 GiB | 0,02662 | 95,93 % | 0,00697 | 0,01973 | 0,01259 | 0,06721 | +1,72 % |
| Ergo-SiOQ | 422,60 GiB | 0,02062 | 96,76 % | 0,00493 | 0,01546 | no disponible | no disponible | no disponible |
| CVQ-v2.3 (este) | 417,76 GiB | 0,01743 | 96,44 % | 0,00575 | 0,01506 | 0,01071 | 0,03820 | +0,80 % |

Rendimiento medido en 2 x M5 Ultra con Thunderbolt 5 RDMA (INT8-KV, DSpark):

| Carga de trabajo | Medido |
|---|---|
| Carga en frio | 49,8-52,0 s |
| Decodificacion, 1 stream, hibrido (codigo / matematicas) | 28,16 / 25,08 tok/s |
| Decodificacion, 1 stream, plano (corto / 4K / 16K) | 21,55-22,20 / 21,45 / 21,01 tok/s |
| Decodificacion, 8 streams (plano / hibrido) | 62,74 / 76,83 tok/s |
| Prefill 4K / 16K | 1.135,7 / 1.111,3 tok/s (TTFT 3,61 s / 14,74 s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 417,76 GiB en disco; en memoria residente 217,33 GiB (rank 0) y 211,30 GiB (rank 1) en configuracion de 2 x 256 GiB con W8 denso sin perdida y DSpark activo.
- Hardware minimo: 1 x Apple M5 Ultra de 512 GiB (macOS 27.2 o superior) o 2 x M5 Ultra de 256 GiB unidos por Thunderbolt 5 RDMA de doble carril.
- No es compatible con GPU NVIDIA (A100, H100) ni con RTX 4090; el formato esta atado a Metal 4.1 y al motor Ciru RCS.
- No cabe en ninguna GPU de consumo convencional ni en Apple Silicon de gama inferior (M1-M4, M5 base o Pro).
- Opciones de despliegue: exclusivamente Ciru RCS (Beta 25 o posterior). No carga en Transformers, MLX ni llama.cpp.
- Latencia y throughput: ver tabla de benchmarks; la carga en frio ronda los 50 s y el TTFT a 16K es de 14,74 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-512-CVQ-Amazon-Ergo-1.1T | 445,5B (nominal 1,1T) | no disponible | CVQ-v2.3, solo Ciru RCS | amazon-ergo-open-weight-license | Hugging Face, 1.083 descargas |
| Ergo-SiOQ | mismo modelo base | no disponible | SiOQ, 422,60 GiB | amazon-ergo-open-weight-license | referencia externa |
| CVQ-v1 (mismo repo, historial) | mismo modelo base | no disponible | CVQ-v1, 453,74 GiB | amazon-ergo-open-weight-license | commit 3879b8fde4 |
| CVQ-v2.1 (mismo repo, historial) | mismo modelo base | no disponible | CVQ-v2.1, 422,47 GiB | amazon-ergo-open-weight-license | historial git |

No hay modelos comparables de otros desarrolladores en la informacion disponible; las alternativas son variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Compatibilidad extremadamente restringida: los pesos solo cargan en Ciru RCS sobre Apple M5 o M6 con Metal 4.1; no funcionan en Transformers, MLX ni llama.cpp, lo que limita su uso a un ecosistema propietario.
- Requiere hardware de gama muy alta (M5 Ultra de 512 GiB o dos de 256 GiB), con un coste de adquisicion elevado y disponibilidad limitada.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; deben revisarse los terminos exactos en LICENSE.md antes de cualquier uso comercial.
- La discrepancia entre el nombre (1.1T) y el recuento real de parametros (445,5B) puede inducir a error en la planificacion de recursos.
- La cuantizacion introduce un incremento de perplejidad del 0,80 % y una divergencia KL de 0,01743; en tareas de codigo el KL (0,00575) es ligeramente superior al de Ergo-SiOQ (0,00493), aunque el global sea mejor.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de Amazon Ergo, que no se detallan.
- Idiomas soportados no especificados; no se puede garantizar un comportamiento multilingue adecuado sin evaluacion previa.
- El throughput por stream (21-28 tok/s) es bajo para aplicaciones interactivas exigentes y el TTFT a 16K supera los 14 s.
- La model card no documenta el proceso de entrenamiento del modelo base ni los datos utilizados, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano DeepSeek-V4.1-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Checkpoint hermano GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
