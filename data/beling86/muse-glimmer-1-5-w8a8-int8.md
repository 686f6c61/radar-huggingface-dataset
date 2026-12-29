# Beling86/Muse-Glimmer-1.5-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-W8A8-INT8 es un checkpoint cuantizado a 8 bits (pesos y activaciones, W8A8) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario Beling86 en Hugging Face. Se trata de una cuantizacion de solo texto que convierte las siete proyecciones lineales de cada capa del decodificador a INT8 con GPTQ secuencial mediante factorizacion de Cholesky en Triton, combinada con una rotacion ortogonal de Hadamard por bloques de 512 elementos (`H_512`) aplicada en linea sobre las activaciones. El resultado son 27.854.780.928 parametros almacenados en un repositorio de 30,6 GB, sin capas W8A16 ni capas de decodificador en BF16.

La relevancia de esta ficha radica en que demuestra una cuantizacion W8A8 completa (no hibrida) que mantiene una divergencia KL media de 0,012141 frente al profesor BF16 sobre 40.932 tokens de evaluacion, con una tasa de acuerdo Top-1 del 98,00 % y una perplejidad practicamente identica (7,184 en BF16 frente a 7,178 en cuantizado). Ademas, el checkpoint esta orientado a ejecucion en GPU SM80 (Ampere) mediante nucleos CUTLASS INT8 Tensor Cores y kernels CUDA fusionados de Hadamard, con soporte para vLLM.

El modelo esta pensado para despliegues de inferencia de alto rendimiento en hardware Ampere o superior, donde la reduccion de huella de memoria y el aumento de throughput de prefill y decode compensan la perdida minima de calidad respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (deducido de las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y RMSNorm sandwich); detalles completos no disponibles |
| Parametros totales | 27.854.780.928 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se evalua con secuencias de hasta 32k tokens en prefill, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | W8A8 INT8 (pesos per-channel + activaciones dinamicas per-token simetricas), con rotacion ortogonal Hadamard `H_512` en las 7 proyecciones; embeddings, RMSNorm final, RMSNorm sandwich y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors), 30,6 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de aproximadamente 28 mil millones de parametros. La cuantizacion aplicada por Beling86 convierte las siete proyecciones lineales de cada capa del decodificador (`q_proj`, `k_proj`, `v_proj`, `output_gate_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`) a INT8 tanto en pesos como en activaciones, ejecutandose sobre CUTLASS INT8 Tensor Cores nativos de SM80. Los pesos se cuantizan por canal y las activaciones de forma dinamica, simetrica y por token. Como tecnica de mitigacion de outliers, se aplica una rotacion ortogonal de Sylvester Walsh-Hadamard en linea con tamano de bloque 512 (`hadamard_block_size: 512`, `hadamard_o_down: true`), lo que distribuye la energia de las activaciones antes de la cuantizacion.

El proceso de cuantizacion emplea GPTQ con Cholesky secuencial implementado en Triton. Segun la model card, no queda ninguna capa W8A16 ni ninguna capa del decodificador en BF16; unicamente los embeddings, las RMSNorm (final y sandwich) y la cabeza de salida `lm_head` permanecen en BF16. No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos extremos deben considerarse no disponibles.

## Capacidades

- Generacion de texto en modo solo texto (el checkpoint es explicitamente text-only).
- Razonamiento: la model card reporta evaluacion por dominios que incluye razonamiento, con KL medio de 0,00134 y mediana de 0,000020.
- Generacion de codigo: dominio evaluado con KL medio de 0,01438 y mediana de 0,000061.
- Conversacion multi-turno (chat): dominio evaluado con KL medio de 0,03310 y mediana de 0,000779.
- Contexto largo: evaluado con secuencias de 4k y prefill hasta 32k tokens, con KL medio de 0,00436 y mediana de 0,001231 en el dominio "Long (4k)".
- Prosa general: KL medio de 0,00175 y mediana de 0,000359.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el checkpoint es text-only.

## Casos de uso

- Servicio de inferencia de alto throughput en GPU Ampere: el checkpoint esta optimizado para SM80 con CUTLASS INT8 Tensor Cores y kernels fusionados, alcanzando 4.785 tok/s de prefill a ~4k y 931 tok/s de decode con batch 24, lo que lo hace adecuado para servir cargas concurrentes en GPUs como A100 o CMP 170HX.
- Despliegue con vLLM en produccion: la model card documenta flags de servicio concretos (`--max-num-batched-tokens 4480`, `--max-num-seqs 24`) alineados con olas de 70 SM, lo que permite configurar un servidor vLLM con latencias predecibles por peticion (38,8 tok/s por peticion con batch 24).
- Reduccion de huella de memoria en inferencia: al mantener todas las proyecciones en INT8 y solo embeddings, RMSNorm y `lm_head` en BF16, el checkpoint ocupa 30,6 GB en disco y evita capas W8A16, lo que simplifica la planificacion de VRAM frente a cuantizaciones hibridas.
- Evaluacion de calidad de cuantizacion: los datos de divergencia KL por dominio (razonamiento, prosa, codigo, chat, contexto largo) permiten usar el checkpoint como referencia para validar pipelines de cuantizacion GPTQ con rotacion Hadamard en modelos de ~28B.
- Generacion de codigo asistida: el dominio de codigo presenta una mediana de KL de 0,000061, lo que indica que la cuantizacion preserva la distribucion de salida en tareas de programacion, adecuado para asistentes de codigo en entornos con GPU Ampere.
- Procesamiento de documentos largos: el prefill sostenido de 4.231 tok/s a ~32k tokens permite alimentar contextos extensos en tareas de resumen o extraccion, aunque la ventana maxima no esta declarada.
- Chat conversacional: el dominio de chat muestra la mayor divergencia (KL medio 0,03310), por lo que es el escenario donde conviene validar con mas cuidado la calidad percibida antes de produccion.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si una evaluacion de divergencia KL de vocabulario completo frente al profesor BF16 sobre 40.932 tokens (24x1024 + 4x4096):

| Metrica | SmoothQuant W8A8 | Hibrido `H_512` (`o+down` W8A16) | `H_512-ALL` (100 % W8A8 INT8) |
|---|---:|---:|---:|
| KL media (±SEM) | 0,021114 ± 0,001005 | 0,008228 ± 0,000629 | 0,012141 ± 0,000943 |
| KL mediana | 0,001014 | 0,000278 | 0,000388 |
| P99 / P99.9 | 0,3691 / 3,2363 | 0,0876 / 1,4063 | 0,1419 / 2,1999 |
| Acuerdo Top-1 | 96,99 % | 98,33 % | 98,00 % |
| PPL (BF16 → cuantizado) | 7,184 → 7,181 | 7,184 → 7,174 | 7,184 → 7,178 (`ΔNLL = -0,00087`) |

Desglose por dominio (KL media / mediana) para `H_512-ALL`:

| Dominio | KL media | KL mediana |
|---|---:|---:|
| Razonamiento | 0,00134 | 0,000020 |
| Prosa | 0,00175 | 0,000359 |
| Long (4k) | 0,00436 | 0,001231 |
| Codigo | 0,01438 | 0,000061 |
| Chat | 0,03310 | 0,000779 |

Rendimiento en vivo con vLLM sobre NVIDIA CMP 170HX SM80 (250 W TDP), con DFlash2-W4W8 y kernels fusionados SM80 FWHT512:

| Escenario | Throughput |
|---|---:|
| Prefill ~4k | 4.785 tok/s |
| Prefill ~8k | 4.770 tok/s |
| Prefill ~16k | 4.556 tok/s |
| Prefill ~32k | 4.231 tok/s |
| Decode BS=1 (DFlash2 K=15/7/4) | 88–136 tok/s |
| Decode BS=8 | 531 tok/s (66,4 tok/s por peticion) |
| Decode BS=24 | 931 tok/s (38,8 tok/s por peticion) |

El prefill reporta una mejora del 45–48 % frente a la variante hibrida W8A16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 30,6 GB; con pesos INT8 de ~28 GB mas overhead de activaciones, KV cache y runtime de vLLM, se recomienda al menos 32 GB de VRAM, y con contexto largo o batch elevado, 40–48 GB o mas.
- GPU recomendadas: el checkpoint esta optimizado para SM80 (Ampere), es decir, A100 (40/80 GB) y CMP 170HX; tambien deberia funcionar en GPUs SM80 o superiores con soporte de CUTLASS INT8, aunque no se documentan pruebas en H100 ni en RTX 4090.
- Cabe en consumer GPU: no se indica compatibilidad con GPUs de consumo; por tamano, una RTX 4090 de 24 GB no puede alojar los 30,6 GB de pesos sin tecnicas adicionales de offload, que no se documentan.
- Opciones de despliegue: vLLM con el parche y los kernels CUDA fusionados SM80 de Beling86Quants (`kernels/sm80_muse_fused`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill de 4.231–4.785 tok/s segun longitud; decode de 88–136 tok/s con batch 1, 531 tok/s con batch 8 (66,4 tok/s por peticion) y 931 tok/s con batch 24 (38,8 tok/s por peticion), medidos en CMP 170HX a 250 W.
- Flags de servicio recomendados: `--max-num-batched-tokens 4480` (35 x 128) y `--max-num-seqs 24`, alineados con olas de 70 SM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa interna disponible es frente a otras variantes de cuantizacion del mismo modelo base:

| Variante | Tipo | KL media | Acuerdo Top-1 | PPL |
|---|---|---:|---:|---:|
| SmoothQuant W8A8 | W8A8 sin Hadamard | 0,021114 | 96,99 % | 7,181 |
| Hibrido `H_512` (`o+down` W8A16) | W8A8/W8A16 mixto | 0,008228 | 98,33 % | 7,174 |
| `H_512-ALL` (este checkpoint) | 100 % W8A8 INT8 | 0,012141 | 98,00 % | 7,178 |
| Profesor BF16 | BF16 | referencia | referencia | 7,184 |

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus terminos en la informacion disponible; antes de uso comercial es imprescindible revisar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del checkpoint cuantizado.
- El checkpoint es solo texto; no soporta vision, audio ni otras modalidades.
- No se declara la longitud maxima de contexto soportada, aunque se haya evaluado prefill hasta 32k tokens.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- El dominio de chat presenta la mayor divergencia frente al profesor BF16 (KL media 0,03310), por lo que conviene validar la calidad en produccion para ese caso de uso.
- El despliegue requiere el parche de vLLM y los kernels CUDA fusionados SM80 del repositorio Beling86Quants; no es un checkpoint plug-and-play en runtimes genericos.
- La cuantizacion esta orientada a SM80 (Ampere); el rendimiento en otras arquitecturas (H100, RTX 4090) no esta documentado.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Los datos de throughput se midieron en una CMP 170HX con TDP limitado a 250 W y con kernels adicionales (DFlash2-W4W8), por lo que no son directamente extrapolables a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Muse-Glimmer-1.5-W8A8-INT8
- Repositorio de kernels y parche vLLM: https://github.com/beling86/Beling86Quants/tree/main/kernels/sm80_muse_fused
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (no se proporciona URL directa en la informacion disponible)
