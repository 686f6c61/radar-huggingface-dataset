# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-bf16ngram

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a una version pre-cuantizada en 4 bits publicada por danielhanchen (Unsloth), disenada para cargarse directamente con `load_in_4bit=True` en la libreria Unsloth sin necesidad de cuantizar en tiempo de carga, lo que reduce el peso en disco de 113,7 GB (bf16) a 65,9 GB.

La particularidad de esta build es que solo cuantiza los expertos enrutados (routed experts) de las 40 capas del decodificador con bitsandbytes NF4 (bloques de 64, doble cuantizacion), mientras mantiene en bf16 byte a byte la tabla n-gram de Engram/PLE, la atencion completa con indexador QSA, Gated DeltaNet, el experto compartido, el router, las normas, hyper-connections, proyecciones PLE, `embed_tokens`, `lm_head`, la torre de vision y la capa MTP. El resultado es una perdida de calidad muy contenida frente al modelo original: perplejidad de 8,5764 frente a 8,5368 del bf16 en wikitext-2, con un 88,95 % de acuerdo top-1.

Es relevante ahora porque demuestra que es posible hacer fine-tuning LoRA de un MoE multimodal de 35B en GPUs consumer de 16 GB (T4) mediante offloading de capas a RAM del host, manteniendo las perdidas de entrenamiento dentro de 0,03 por paso respecto al modelo bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 40 capas de decodificador, atencion completa con indexador QSA, Gated DeltaNet, hyper-connections, PLE/Engram y capa MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes, blocksize 64, doble cuantizacion) en expertos enrutados; bf16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 65,9 GB (fuente bf16: 113,7 GB) |
| Modelo base | unsloth/Qwen4-35B-A3B |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decodificador. Cada capa combina atencion completa con un indexador QSA, capas Gated DeltaNet (mecanismo de estado recurrente hibrido), hyper-connections, un experto compartido y expertos enrutados. Ademas incorpora una tabla n-gram de Engram/PLE (`ple.ple_embedding.ngram_embedding.shard_*`), una torre de vision para entradas de imagen y una capa MTP (Multi-Token Prediction). Los parametros activos son 3B de un total de 35B, lo que permite inferencia con coste computacional de un modelo de 3B.

En esta build de Unsloth, solo los expertos enrutados (`mlp.experts.gate_up_proj`, `mlp.experts.down_proj`) se almacenan como `Params4bit` con NF4; el resto de componentes permanecen en bf16 byte a byte respecto a la fuente. Los codigos de los expertos son identicos bit a bit a los que produce la cuantizacion on-the-fly de Unsloth. En GPUs float16 (como T4), Unsloth desquantiza los expertos a float16 en tiempo de ejecucion; la activacion maxima medida es 406, muy por debajo del limite de float16. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento multimodal image-text-to-text (torre de vision incluida en bf16).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Fine-tuning LoRA, incluido LoRA sobre los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`).
- Carga pre-cuantizada en 4 bits sin cuantizacion en tiempo de carga mediante Unsloth.
- Offloading de capas a RAM del host (`offload_layers="auto"`) para GPUs pequenas.
- Multi-Token Prediction (capa MTP) y tabla n-gram Engram/PLE para prediccion de tokens.

## Casos de uso

- Fine-tuning LoRA en GPU consumer: con una T4 de 16 GB y `offload_layers="auto"`, el modelo permite entrenar adaptadores LoRA sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` con 10 pasos de entrenamiento a 8,5-10,5 s/paso, manteniendo perdidas dentro de 0,03 por paso respecto al bf16. Adecuado para prototipado de adaptadores sin infraestructura de datacenter.
- Entrenamiento de adaptadores sobre expertos enrutados: en GPUs con mas VRAM (por ejemplo, 2x T4 con 31 GB de RAM o configuraciones con offloading), se puede incluir `gate_proj`, `up_proj`, `down_proj` en `target_modules` para especializar los expertos a un dominio concreto.
- Inferencia multimodal en entornos con RAM limitada: al mantener la torre de vision y el resto de componentes en bf16, el modelo conserva la calidad de la fuente para tareas image-text-to-text mientras reduce el peso en disco a 65,9 GB.
- Despliegue en notebooks de Kaggle o Colab: la build de 45,4 GB (tabla FP8) cabe en el limite de escritura en disco de Kaggle (~50 GB); la build de 65,9 GB no. Util para experimentacion reproducible en entornos gratuitos.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye metricas de KLD y acuerdo top-1 frente al bf16, lo que permite medir el impacto de la cuantizacion de expertos en tareas de generacion antes de adoptar una build en produccion.
- Investigacion sobre MoE hibridos: al combinar atencion completa, Gated DeltaNet y hyper-connections, sirve para estudiar el comportamiento de arquitecturas hibridas con expertos cuantizados y tablas n-gram.

## Benchmarks y rendimiento

Resultados de wikitext-2 test (64 x 1024 tokens), KLD de distribuciones next-token frente a bf16:

| Modelo | Tamano | PPL | KLD mean | KLD p99 | Top-1 agreement |
|---|---|---|---|---|---|
| bf16 source | 113,7 GB | 8,5368 | - | - | - |
| Experts-only NF4, bf16 n-gram table (esta build) | 65,9 GB | 8,5764 | 0,0777 | 0,875 | 88,95 % |
| Experts-only NF4, FP8 n-gram table | 45,4 GB | 8,5710 | 0,0777 | 0,849 | 89,04 % |
| Unsloth default on-the-fly `load_in_4bit` | - | 8,7840 | 0,1467 | 1,432 | 84,33 % |

Resultados en T4 (fp16, 10 pasos LoRA en q/k/v/o, luego generacion):

| Setup | Modelo | Colocacion | VRAM pico | RAM host | s/paso tras warm-up | Perdidas vs bf16 |
|---|---|---|---|---|---|---|
| Kaggle 2x T4 (31 GB RAM) | FP8-table build | 2 GPUs, 4 de 40 capas en RAM host | 12,3 / 13,3 GiB | 19,0 GiB pico | 8,5 a 9,9 | dentro de 0,03 por paso |
| Colab T4 high-RAM (51 GB RAM) | bf16-table build | 1 GPU, 25 de 40 capas en RAM host | 12,6 GiB | 35,5 GiB pico (22 GiB cache reclamable) | 9,1 a 10,5 | dentro de 0,034 por paso |

En float16 (T4), PPL 8,582 con tabla FP8 y 8,584 con tabla bf16. En 10 pasos LoRA (atencion + compartido + expertos enrutados, misma semilla y datos): perdida final 1,300 en esta build, 1,278 en el bf16 y 1,363 en la carga 4-bit on-the-fly por defecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; en entrenamiento LoRA con 10 pasos sobre T4 se midio 12,3-12,6 GiB de VRAM pico con offloading de capas a RAM.
- GPU recomendadas: T4 de 16 GB (con `offload_layers="auto"` y `target_modules` limitado a `q_proj`, `k_proj`, `v_proj`, `o_proj`), 2x T4 en Kaggle (31 GB RAM) para la build FP8, Colab T4 high-RAM (51 GB RAM) para la build bf16.
- Cabe en GPU consumer: si, en T4 de 16 GB con offloading; en una T4 de 16 GB no hay espacio para LoRA sobre los stacks de expertos.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained(..., load_in_4bit=True)`, version 2026.12.9 o superior para el reparto en 2x T4 con `offload_layers="auto"`). Plain transformers + bitsandbytes no puede cargar los stacks de expertos 4-bit (error de shape mismatch).
- Latencia y throughput: 8,5 a 10,5 s/paso en entrenamiento LoRA de 10 pasos tras warm-up en T4; no disponible para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (bf16 n-gram table) | 35B totales / 3B activos | no disponible | 8,5764 | no disponible | Hugging Face, 65,9 GB |
| Experts-only NF4, FP8 n-gram table | 35B / 3B | no disponible | 8,5710 | no disponible | Hugging Face, 45,4 GB |
| Unsloth default on-the-fly 4-bit | 35B / 3B | no disponible | 8,7840 | no disponible | generado en carga |
| bf16 source (unsloth/Qwen4-35B-A3B) | 35B / 3B | no disponible | 8,5368 | no disponible | Hugging Face, 113,7 GB |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo es una cuantizacion del base y no se han publicado evaluaciones de alucinacion.
- Limitaciones de contexto o idioma: no disponible; no se especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: no disponible; la licencia no aparece en la informacion proporcionada, por lo que debe verificarse antes de uso comercial.
- Plain transformers + bitsandbytes no puede cargar esta build (error de shape mismatch en los stacks de expertos 4-bit); es obligatorio usar Unsloth.
- En una T4 de 16 GB no hay espacio para LoRA sobre los expertos enrutados; hay que limitar `target_modules` a `q_proj`, `k_proj`, `v_proj`, `o_proj`.
- El limite de escritura en disco de Kaggle (~50 GB) impide descargar esta build de 65,9 GB; solo cabe la de 45,4 GB.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Es una build de pruebas ("Testing build"), no una release estable.
- La cuantizacion NF4 de expertos introduce una degradacion medible: KLD mean 0,0777 y acuerdo top-1 del 88,95 % frente al bf16.

## Enlaces

- Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-bf16ngram
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Build alternativa (tabla FP8): https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
