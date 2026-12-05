# MubitLabs/Mubit-Qwen4-35B-A3B-CartanPolar-512

## Resumen

Mubit-Qwen4-35B-A3B-CartanPolar-512 es un checkpoint derivado de Qwen/Qwen4-35B-A3B publicado por MubitLabs. No es un fine-tuning convencional: el autor ha compilado 512 ediciones secuenciales de pesos (16 lotes de 32) en una unica matriz de proyeccion de salida de atencion, concretamente `model.language_model.layers.39.self_attn.o_proj.weight` con forma `[2048, 4096]`, que representa 1 de las 33 shards del repositorio. El resto del modelo permanece intacto: los 256 expertos MoE enrutados por capa, los 40 routers MoE, las 30 capas Gated DeltaNet, la tabla N-gram de 20B del nivel 2 y el `lm_head` no se modifican.

La relevancia del checkpoint es metodologica: sirve como banco de pruebas de edicion de pesos a largo horizonte ("long-horizon weight editing") y del objetivo declarado de "zero-forgetting". Segun la model card, el checkpoint supera 6 de 6 puertas de retencion en dominios alejados, con un 99,8% de recall acumulado (511/512), un 100,0% de retencion del lote mas antiguo (Batch #1) y una divergencia KL fuera de tema de 0,0143 en mediana y 0,0415 en p95. Frente a cuatro solvers alternativos evaluados en el mismo banco, es el unico que combina retencion completa con latencia de resolución de 5,43 ms por lote.

El modelo hereda la arquitectura y el tamano del base Qwen4-35B-A3B, pero el repositorio declara 56.823.261.843 parametros totales en safetensors, un tamano de repo de 113,7 GB y licencia Apache 2.0. Se distribuye en formato BF16 safetensors estandar, con carga nativa mediante `trust_remote_code=False` y sin hooks en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet y tabla N-gram de nivel 2 (heredada de Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen4-35B-A3B y conserva su estructura: 40 capas con enrutamiento MoE (256 expertos enrutados por capa y 40 routers), 30 capas Gated DeltaNet, una tabla N-gram de nivel 2 de 20B y el `lm_head` original. La unica modificacion es la matriz `o_proj` de la capa 39, de dimensiones `[2048, 4096]`, sobre la que se compilan las 512 ediciones secuenciales agrupadas en 16 lotes de 32. El autor describe el metodo como "CartanPolar" y lo presenta como un solver de edicion de pesos con latencia de 5,43 ms por lote e independencia del historial.

No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las 512 ediciones son, segun la model card, codigos empresariales sinteticos de tipo clave-valor ("synthetic canonical key-value enterprise codes") usados como banco de pruebas de estabilidad a largo horizonte, no como corpus de conocimiento general. La model card reporta una paridad top-1 del 100,0% en la compilacion BF16 en vivo (KL p95 = 0,03159 en replay completo de 40 capas sin padding) y un 75,0% de acuerdo top-8 en el router MoE de la capa 39.

## Capacidades

- Generacion de texto y conversacion: pipeline declarado `text-generation` con uso conversacional.
- Edicion de pesos a largo horizonte: 512 ediciones secuenciales compiladas en una sola matriz con retencion acumulada del 99,8%.
- Retencion en dominios alejados: sin caida declarada (0,0 pp) en Coding, IFEval, MMLU/GPQA, CUAD y Safety.
- Carga nativa sin codigo remoto: `trust_remote_code=False` con transformers >= 5.27.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el repositorio.
- Capacidades multimodales: el tag `image-text-to-text` aparece en los metadatos del repositorio, aunque la model card no detalla su alcance.
- Tool calling, function calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en edicion de pesos: usar el checkpoint como referencia reproducible de un solver que alcanza 6/6 puertas de retencion a T = 512, comparando contra los baselines publicados (Static Input-Nullspace, Soft-RLS, Dual-Curvature K-FAC, Pure Orthogonal Rotation).
- Evaluacion de olvido catastrofico: medir la caida de rendimiento en Coding, IFEval, MMLU/GPQA, CUAD y Safety tras inyectar conocimiento sintetico en una unica matriz, usando las metricas de KL fuera de tema (mediana 0,0143, p95 0,0415) como umbral de aceptacion.
- Benchmarking de solvers de edicion: reproducir el shootout a T = 512 sobre una H200 con las latencias declaradas (5,43 ms por lote para CartanPolar frente a 0,84 ms de Soft-RLS o 14,33 ms de Dual-Curvature K-FAC) para validar la relacion coste-retencion.
- Estudio de localizacion funcional: analizar por que una unica matriz `o_proj` de la capa 39 absorbe 512 ediciones manteniendo un 75,0% de acuerdo top-8 en el router MoE, y contrastarlo con ediciones distribuidas en varias capas.
- Pruebas de regresion en pipelines de despliegue: al cargar con `trust_remote_code=False` y sin hooks, el checkpoint puede integrarse en pipelines de validacion que comprueben paridad top-1 y KL frente al base antes de promover una edicion a produccion.
- Docencia y divulgacion tecnica: ilustrar de forma concreta que es una edicion de pesos secuencial, como se mide la retencion por lotes y por que la divergencia KL fuera de tema es una metrica mas informativa que la accuracy agregada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el shootout a T = 512 ediciones secuenciales sobre Qwen/Qwen4-35B-A3B, matriz `L39.self_attn.o_proj`, 1x NVIDIA H200:

| Solver (T = 512) | Lote actual | Batch #1 | Acumulado (512) | Acuerdo top-8 router L39 | KL fuera de tema (med / p95) | Retencion 6/6 | Latencia / lote |
|---|---:|---:|---:|---:|---:|:---:|---:|
| Static Input-Nullspace | 100,0% | 100,0% | 99,6% | 70,8% | 0,01616 / 0,05338 | 5/6 | 7,79 ms |
| Soft-RLS Recursive | 100,0% | 100,0% | 99,8% | 66,7% | 0,01739 / 0,05501 | 5/6 | 0,84 ms |
| Dual-Curvature K-FAC | 100,0% | 12,5% | 30,3% | 70,8% | 0,00722 / 0,03911 | 6/6 | 14,33 ms |
| Pure Orthogonal Rotation | 0,0% | 3,1% | 0,2% | 75,0% | 0,01303 / 0,02700 | 6/6 | 4,38 ms |
| Mubit-Qwen4-35B-A3B-CartanPolar-512 | 100,0% | 100,0% | 99,8% (511/512) | 75,0% | 0,01426 / 0,04149 | 6/6 | 5,43 ms |

Retencion por dominio del checkpoint (caida de 0,0 pp declarada):

| Dominio | Resultado |
|---|---:|
| Coding | 91,7% |
| IFEval | 100,0% |
| MMLU/GPQA | 100,0% |
| CUAD | 90,0% |
| Safety | 100,0% |
| KL fuera de tema (mediana) | 0,01426 |
| KL fuera de tema (p95) | 0,04149 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K absolutos del checkpoint; las cifras anteriores son relativas al banco de retencion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de gran memoria.
- GPU recomendadas: NVIDIA H200 (usada por el autor para el shootout), H100 80GB en configuracion multi-GPU, A100 80GB multi-GPU. No se documenta despliegue en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 5090 en BF16; requeriria cuantizacion agresiva no publicada por el autor.
- Opciones de despliegue: `transformers >= 5.27` con `trust_remote_code=False` y `device_map="auto"`; el repositorio esta marcado como `endpoints_compatible`. No se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la unica cifra publicada es la latencia de resolucion del solver (5,43 ms por lote de 32 ediciones), no la latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CartanPolar-512 | 56,8B (safetensors) | no disponible | Edicion de pesos secuencial (512) en una matriz | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible en esta ficha | no disponible | Modelo base MoE hibrido | Apache 2.0 | Hugging Face |
| MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512 | no disponible | no disponible | Memoria N-gram para recall de parafrasis no vistas (90,5%) | Apache 2.0 | Hugging Face |

La comparativa con modelos de la misma categoria general (MoE de ~35B activos) no esta disponible en la informacion proporcionada; los unicos puntos de referencia documentados son el modelo base y el checkpoint hermano de memoria N-gram del mismo autor.

## Limitaciones y advertencias

- El propio autor acota el alcance: las 512 ediciones son codigos sinteticos de empresa clave-valor usados como banco de pruebas, no conocimiento general utilizable en produccion.
- El recall de parafrasis no vistas sobre una unica matriz a T = 512 es solo del 6,1%; para ese caso el autor remite al checkpoint NGram-Memory-512 (90,5%).
- La modificacion se concentra en una sola matriz (`L39.self_attn.o_proj`); no hay evidencia de que el metodo escale a ediciones distribuidas en multiples capas o matrices.
- El acuerdo top-8 del router MoE de la capa 39 es del 75,0%, lo que implica que una cuarta parte de las decisiones de enrutamiento local no coinciden con el base.
- Las metricas de retencion son autoinformadas por el autor en su propio banco; no se han publicado evaluaciones independientes.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion especificas del checkpoint; se heredan las consideraciones del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a las consideraciones de la model card del base; conviene revisarlas antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-05): no hay historial de uso en produccion.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CartanPolar-512
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano de memoria N-gram: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512
