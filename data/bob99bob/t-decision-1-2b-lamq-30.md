# Bob99Bob/T-Decision-1-2B-lamq-30

## Resumen

T-Decision-1-2B-lamq-30 es una cuantizacion del modelo base t-tech/T-Decision-1-2B, un modelo de decision de aproximadamente 2.000 millones de parametros, publicado por el usuario Bob99Bob bajo licencia Apache-2.0. La cuantizacion utiliza el formato LookAtMyQuant (`lamq-1`), un esquema de precision mixta basado en trellis rotados y cuantizacion Lloyd-Max que alcanza 3,00 bits por peso (bpw) manteniendo precisiones protectores en capas criticas.

El objetivo principal es permitir la carga directa del checkpoint tanto en NVIDIA CUDA sobre Linux como en Apple Silicon MLX sin paso de conversion intermedio, algo poco habitual en cuantizaciones multiplyforma. El modelo conserva una torre de vision en BF16 que se cuantiza a 4 bits en carga cuando se activa el modo multimodal, lo que permite inferencia multimodal sobre un modelo de solo 1,5 GB de repositorio.

Es relevante porque demuestra que una cuantizacion agresiva a 3,00 bpw puede mantener un rendimiento del 81,32 % en un conjunto de test multimodal de 2.045 elementos en CUDA y del 81,17 % en Apple Silicon MLX, con una paridad entre plataformas del 96,67 % en acuerdo top-1. La arquitectura del modelo base no esta detallada en la informacion disponible, aunque las etiquetas indican que deriva de la familia Qwen3.5 y que emplea capas Gated DeltaNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas de modelo base: qwen3_5, Gated DeltaNet, multimodal) |
| Parametros totales | no disponible (nombre comercial: 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | lamq-1 (precision mixta de 3,00 bpw); capas lineales en lm5, tr2, tr3, tr4; embeddings en 4-bit group-64 affine; vision tower en 4-bit affine en carga; capas protegidas en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX y CUDA mediante runtime lamq), repo de 1,5 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada de t-tech/T-Decision-1-2B (commit 915165d70a68f7cf89a88b21a375666ddc68d076). No se detalla la arquitectura exacta del modelo base ni los datos de entrenamiento originales; las etiquetas del repositorio mencionan qwen3_5, decision-model y multimodal, y la model card hace referencia explicitamente a capas Gated DeltaNet, lo que sugiere un diseno hibrido de atencion y estado recurrente, aunque no se confirma en la documentacion disponible.

La cuantizacion `lamq-1` se apoya en tres tecnicas: trellis rotados (`RowTrellisCode` con L=12, width=64 y look=8), cuantizacion Lloyd-Max y asignacion de precision por sensibilidad KL medida sobre el split `dev`, sin fuga del split `test`. El reparto de matrices lineales es: 14 en lm5, 58 en tr2, 27 en tr3 y 51 en tr4, con una precision efectiva de 3,000 bpw. Se protegen en BF16 las proyecciones `in_proj_a` e `in_proj_b` de Gated DeltaNet, las normas y `conv1d`, y se mantiene `A_log` en FP32. `embed_tokens` se cuantiza a 4-bit group-64 affine con print identica en CUDA y MLX. El readout usa un New256 en FP32 almacenado en `readout.safetensors` ([256, 2048]). La torre de vision se entrega en BF16 sin cuantizar y se cuantiza a 4-bit affine al cargar si se activa el modo multimodal; se omite en `--text-only`.

## Capacidades

- Tarea principal de toma de decisiones (decision model) segun la etiqueta del repositorio y el nombre del modelo base.
- Inferencia multimodal con torre de vision integrada y activable.
- Modo solo texto (`--text-only`) que omite la carga de la torre de vision.
- Ejecucion multiplataforma sin conversion: Linux NVIDIA CUDA (`vej.runtime.cuda.lamq`) y Apple Silicon MLX (`vej.runtime.mlx_lamq`).
- Salidas probabilisticas a nivel de readout New256 (se mide como probabilidad top-1 en los benchmarks).
- No se confirman en la informacion disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso, ni cobertura multilinguingue.

## Casos de uso

- Clasificacion multimodal en produccion: usar las probabilidades del readout New256 para tareas de decision sobre entradas imagen-texto, aprovechando la torre de vision cuantizada a 4-bit y el modelo de 1,5 GB.
- Inferencia local en macOS con Apple Silicon: el formato lamq-1 carga directamente en MLX sin pasos de conversion, habilitando modelos multimodales de 2B en portatiles con memoria unificada.
- Despliegue en servidores Linux con GPU NVIDIA pequenas: un checkpoint de 3,00 bpw cabe en GPUs de gama media y mantiene una precision del 81,32 % en el conjunto de test multimodal.
- Pipelines de decision en dispositivos periféricos: la combinacion de tamano reducido y protecciones BF16/FP32 en capas sensibles permite ejecutar inferencia en entornos con presupuesto de memoria limitado.
- Validacion cruzada de cuantizaciones: la paridad CUDA-MLX (96,67 % de acuerdo top-1, diferencia maxima de probabilidad de 0,07692) sirve como referencia para verificar despliegues en ambas plataformas.
- Modo solo texto en entornos sin vision: con `--text-only` se omite la torre de vision y se reduce el consumo de memoria para tareas de decision puramente textuales.

## Benchmarks y rendimiento

| Metrica | CUDA | Apple Silicon MLX |
|---|---|---|
| Test multimodal completo (2.045 items, 17 sets, vision_bits=4) | 81,32 % | 81,17 % |
| Paridad CUDA vs MLX (60 items estratificados, acuerdo top-1) | 58/60 (96,67 %) | – |
| Diferencia maxima de probabilidad entre plataformas | 0,07692 | – |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Huella del checkpoint: 1,5 GB en disco segun el tamano del repositorio.
- VRAM estimada: no disponible; con 3,00 bpw y activaciones en BF16/FP32, el modelo probablemente cabe en GPUs de consumo con 4-8 GB, pero el dato no esta confirmado.
- GPUs recomendadas: no especificadas; soporta NVIDIA CUDA en Linux y Apple Silicon MLX.
- Despliegue: runtime propietario `vej.runtime.cuda.lamq` y `vej.runtime.mlx_lamq`; no consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Decision-1-2B-lamq-30 (este) | ~2B (nombre) | no disponible | 81,32 % (test multimodal), CUDA y MLX | Apache-2.0 | Hugging Face |
| t-tech/T-Decision-1-2B (base) | ~2B (nombre) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| LookAtMyQuant referencia | no disponible | no disponible | no disponible | MIT (herramental) | GitHub |

No se identifican en la informacion otros modelos comparables del mismo tamano o tarea.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo base ni sobre el impacto de la cuantizacion en subgrupos.
- Riesgo de alucinacion: no evaluado especificamente; la metrica del 81,32 % corresponde a un test de decision, no a generacion abierta.
- La cuantizacion a 3,00 bpw introduce diferencias entre plataformas (hasta 0,07692 en probabilidad y un 3,33 % de desacuerdo top-1 en la muestra de paridad).
- La longitud de contexto, los idiomas soportados y las capacidades de tool calling no estan documentadas.
- El uso de `vej.runtime.*.lamq` implica dependencia de un runtime especifico no estandar, lo que puede limitar la portabilidad a otros motores de inferencia.
- La licencia Apache-2.0 permite uso comercial, pero el formato y los kernels de referencia provienen de LookAtMyQuant (MIT); conviene conservar los avisos de atribucion.
- El modelo no ha sido validado en despliegues de produccion a gran escala; el repositorio tiene 0 descargas y 0 likes en el momento de la publicacion.

## Enlaces

- Modelo: https://huggingface.co/Bob99Bob/T-Decision-1-2B-lamq-30
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-2B
- LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
