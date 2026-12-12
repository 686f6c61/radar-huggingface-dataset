# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta variante, publicada por el usuario Jakevin, aplica una receta de precision mixta denominada Speed-D3 sobre los pesos BF16 oficiales y anade una capa de abliteration (L20, alpha=1.5) que reduce los rechazos de seguridad del modelo base. El resultado es un checkpoint de 26,7 GB pensado para inferencia eficiente en Apple Silicon mediante la libreria `mlx-lm`.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo con memoria unificada limitada, sacrificando parte de la fidelidad numerica (PPL 7,79 frente a 7,28 de la referencia Q8_0) a cambio de un tamano en disco tres veces menor que la referencia GGUF. La receta combina cuantizacion de 4 bits en expertos enrutados y proyecciones de atencion, 6 bits en `lm_head`, 8 bits en conexiones residuales y embeddings, y 2 bits en la tabla n-gram PLE de 20B parametros.

Es relevante ahora porque demuestra una estrategia de compresion selectiva por capas que mantiene un rendimiento de decodificacion de 47 tok/s en un M4 Pro, con una perdida de perplejidad acotada y una tasa de rechazo de seguridad del 3,1% en pruebas internas. Su licencia Apache-2.0 y su compatibilidad con `mlx-lm` estandar lo hacen accesible para experimentacion, aunque su naturaleza "uncensored" limita su uso responsable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA), hiper-conexiones y tabla n-gram PLE |
| Parametros totales | 55.518.002.048 (~55,5B) segun safetensors; etiquetado comercial como 35B-A3B |
| Parametros activos | ~3B (denominacion A3B); no se detalla el reparto exacto en la informacion disponible |
| Longitud de contexto | no disponible (se menciona verificacion de decodificacion con presupuesto QSA >2048 tokens) |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados, atencion, expertos compartidos), 6-bit (`lm_head`), 8-bit (hiper-conexiones, `in_proj_a/b`, `embed_tokens`), 2-bit (tabla PLE), BF16/F32 (routers, norms, conv1d, indexer QSA); `group_size=64`, `mode=affine` |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 26,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mecanismos de atencion hibridos: capas Gated DeltaNet (una forma de atencion lineal con estado recurrente) combinadas con capas QSA (atencion con indexado). Incorpora hiper-conexiones (`hc_*`) para el flujo residual y una tabla n-gram PLE (probabilistic lookup embedding) de 20B parametros que actua como memoria de n-gramas. La variante Speed-D3 conserva esta topologia y solo altera la precision de los pesos, sin tocar la estructura.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la documentacion proporcionada. La innovacion tecnica de esta ficha es la receta de cuantizacion selectiva: cuantizar agresivamente la tabla PLE (2 bits, 6,40 GB frente a 11,52 GB en 4 bits) y los expertos enrutados (4 bits), mientras se preservan en mayor precision las capas sensibles (hiper-conexiones y embeddings en 8 bits, `lm_head` en 6 bits). La abliteration se aplica como overlay BF16 sobre la capa L20 con alpha=1.5, identica a la del modelo base sin cuantizar.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, no verificadas con benchmarks en esta ficha).
- Modo thinking: la model card menciona evaluacion con "thinking off", lo que implica soporte de etiquetas think en el modelo base.
- Reduccion de rechazos de seguridad: tasa de rechazo medida de 1/32 (3,1%) en pruebas internas con 32 prompts daninos, modo thinking desactivado y decodificacion greedy.
- Compatibilidad con `mlx-lm` estandar para carga e inferencia.
- No incluye torre de vision ni MTP en esta variante concreta (text-only); existe una variante VL separada en la misma familia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration sobre las tasas de rechazo en un MoE grande, comparando con la variante original de la misma familia (PPL 7,81 frente a 7,79).
- Inferencia local en Apple Silicon: con 26,7 GB en disco y 27,73 GB de pico de memoria MLX, se puede ejecutar en Macs con 32 GB o mas de memoria unificada, cubriendo asistentes personales y prototipos sin GPU dedicada.
- Generacion de texto en ingles y chino: util para pipelines bilingues de resumen, redaccion o traduccion asistida donde no se requiera vision.
- Experimentacion con cuantizacion selectiva: la receta Speed-D3 sirve como referencia para estudiar el impacto de precisiones por capa en la perplejidad y la velocidad de decodificacion.
- Evaluacion de fidelidad de cuantizaciones: los datos de KL (0,176) y mismo top-1 (83,35%) frente a la referencia Q8_0 permiten calibrar tecnicas de compresion en otros MoE.
- Despliegue en entornos de investigacion controlados: con licencia Apache-2.0 y pesos abiertos, se puede auditar el comportamiento del modelo ante prompts sensibles sin restricciones de acceso.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro con `mlx-lm` estandar, sobre WikiText-2 (chunks 0-19, `c=512`, 5.100 tokens evaluados) frente a la referencia GGUF Q8_0 abliterada (`ppl_ref=7,2751`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2.232,6 MB |
| Pico de memoria MLX | 27,73 GB |
| Tiempo de primera carga | 7,83 s |
| Perplejidad (PPL) | 7,7882 |
| KL media vs referencia | 0,176094 |
| Mismo top-1 | 83,35% |
| Prefill (512 tokens) | 657,31 tok/s |
| Decodificacion (128 tokens) | 47,02 tok/s |
| Prueba de contexto largo | Superada (decodificacion con presupuesto QSA >2048 verificada) |
| Tasa de rechazo (32 prompts) | 1/32 (3,1%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 27,73 GB de pico de memoria MLX en inferencia; 26,7 GB en disco. Requiere Mac con memoria unificada de 32 GB o superior para evitar swapping.
- GPU recomendadas: Apple Silicon M-series (medido en M4 Pro). No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada; no en GPUs NVIDIA de consumo de 24 GB o menos por el pico de memoria.
- Opciones de despliegue: `mlx-lm` estandar (unico soportado en esta variante concreta); para `llama.cpp` existen variantes GGUF de la misma familia (19,52 GB con MTP, 15,74 GB en version v2 de 16 GB).
- Latencia y throughput: prefill de 657,31 tok/s y decodificacion de 47,02 tok/s en M4 Pro; primera carga en 7,83 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Velocidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX (esta ficha) | ~55,5B totales | no disponible | 7,79 | 47,0 tok/s (M4 Pro) | Apache-2.0 | MLX safetensors, 26,7 GB |
| Qwen4-35B-A3B-uncensored-GGUF (referencia Q8_0) | ~55,5B totales | no disponible | 7,28 | no disponible | Apache-2.0 | GGUF, 60,9 GB |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | ~55,5B totales | no disponible | 7,79 | 55,6 tok/s con MTP | Apache-2.0 | GGUF, 19,52 GB (+0,90 GB mmproj) |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX | ~55,5B totales | no disponible | 7,58 | 50,0 tok/s | Apache-2.0 | MLX, 15,83 GB |

Las alternativas de otras familias (Llama, Mistral, DeepSeek) no estan cubiertas en la informacion proporcionada, por lo que no se incluyen datos comparativos con ellas.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad se han reducido deliberadamente (3,1% de rechazo medido), lo que implica que puede generar contenido danino. La model card lo marca como "research use only".
- Alucinacion: no hay datos especificos de tasas de alucinacion; la cuantizacion introduce una divergencia respecto a la referencia (83,35% de mismo top-1, KL 0,176), lo que puede aumentar ligeramente la deriva en generaciones largas.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada; solo se verifica decodificacion con presupuesto QSA >2048 tokens, sin cifra oficial de ventana maxima.
- Compatibilidad restringida a Apple Silicon y `mlx-lm`; no funciona en CUDA ni en `vLLM`/`TGI` de forma nativa.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El nombre comercial "35B-A3B" no coincide con los 55,5B parametros totales reportados por safetensors; conviene verificar el reparto real de parametros activos antes de dimensionar infraestructura.
- No incluye torre de vision ni MTP en esta variante; para vision hay que usar las variantes VL de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante VL de esta receta: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF v2 de 16 GB (uncensored): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 de 16 GB (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF de 12 GB (192E): https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 de 16 GB (uncensored): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Variante MLX v2 de 16 GB (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX Balanced VL (uncensored): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX Balanced VL (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX Fast VL (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia GGUF Q8_0 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
