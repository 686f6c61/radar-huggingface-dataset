# MESHIVEAI/Qwen3.8-Flash-Next-NVFP4-W4A16

## Resumen

Qwen3.8-Flash-Next-NVFP4-W4A16 es una cuantización de solo pesos (weight-only) del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por MESHIVEAI. Se trata de un checkpoint de tipo MoE (mixture of experts) con 48 capas de texto, 512 expertos por capa y enrutamiento top-10, en el que únicamente los expertos enrutados se han comprimido a NVFP4 (4 bits, grupo de 16) manteniendo las activaciones en BF16 (esquema W4A16). El resto de componentes —atención, atención lineal Gated DeltaNet, indexador QSA, expertos compartidos, routers, hyper-connections, tablas PLE de n-gramas, cabeza MTP, torre de visión y `lm_head`— permanece en BF16.

El objetivo de la cuantización es reducir el tamaño del checkpoint de 336 GiB (BF16) a 169 GiB, lo que facilita el despliegue en GPUs de 96 GB como la RTX PRO 6000 Blackwell o en nodos con offload a memoria de host. El modelo base está orientado a tareas image-text-to-text (visión y lenguaje) y su arquitectura experimental `qwen4_exp` cuenta con soporte en SGLang desde el primer día y en vLLM a partir de la versión 0.29.0.

La relevancia de esta ficha radica en que documenta una cuantización NVFP4 de expertos MoE aplicada a un modelo de ~125B parámetros principales más 51,2B parámetros en tablas PLE, con detalles de reproducción y advertencias explícitas del autor sobre la falta de validación end-to-end del serving.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal Gated DeltaNet, indexador QSA, hyper-connections y cabeza MTP; torre de visión incluida |
| Parámetros totales | ~125B en el modelo principal (120,8B en expertos enrutados) + 51,2B en tablas PLE de n-gramas |
| Parámetros activos | No disponible (enrutamiento top-10 sobre 512 expertos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 W4A16 (pesos 4 bits, grupo de 16, activaciones BF16) en expertos enrutados; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (Qwen Community License) |
| Formato de pesos | safetensors (transformers) |
| Tamaño del repo | 181,2 GB |
| Tamaño del checkpoint | 169 GiB (frente a 336 GiB en BF16) |
| Herramienta de cuantización | NVIDIA TensorRT Model Optimizer 0.46.0 |
| Calibración | Data-free (`algorithm: max`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con 48 capas de texto, dimensión oculta 2560, 512 expertos por capa con enrutamiento top-10 y `moe_intermediate_size` de 640. Los expertos enrutados se almacenan como tensores 3D fusionados: `mlp.experts.gate_up_proj` con forma (512, 1280, 2560) y `mlp.experts.down_proj` con forma (512, 2560, 640), sumando 120,8B de los ~125B parámetros del modelo principal (96,6%). Adicionalmente, las tablas PLE de n-gramas por capa constan de 128 shards de forma (2500012, 160), lo que equivale a 51,2B parámetros y 97,7 GiB en BF16; estas tablas no se cuantizan y se copian byte a byte del checkpoint original.

La cuantización se realizó con `modelopt` usando `NVFP4_EXPERTS_ONLY_CFG`, modificado para desactivar los cuantizadores de entrada de expertos y mantener las activaciones en 16 bits. El proceso emplea carga con offload de accelerate para que `export_hf_checkpoint` use el escritor en streaming de modelopt, aplica `mtq.compress` antes de la exportación y excluye las tablas PLE del export para restaurarlas después desde los shards originales. Todo el trabajo se ejecutó en un único nodo con una GPU de 96 GB y 160 GB de RAM. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento multimodal image-text-to-text mediante torre de visión (pipeline `image-text-to-text`).
- Arquitectura MoE con 512 expertos por capa y enrutamiento top-10, lo que permite activar solo una fracción de los parámetros por token.
- Atención lineal Gated DeltaNet e indexador QSA, orientados a eficiencia en contextos largos.
- Hyper-connections y cabeza MTP (multi-token prediction) para decodificación especulativa.
- Tablas PLE de n-gramas por capa (per-layer embedding) para memorización de secuencias.
- Soporte de serving en SGLang (soporte day-0 para `qwen4_exp`) y vLLM desde v0.29.0.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Despliegue en GPU única de 96 GB: con las tablas PLE (97,7 GiB) descargadas a RAM de host mediante `VLLM_PLE_CPU_OFFLOAD=1` o `cpu_offload=true` en `--engram-config`, los pesos en GPU se reducen a aproximadamente 60 GiB, lo que permite servir el modelo en una RTX PRO 6000 Blackwell.
- Inferencia multimodal en producción: el pipeline image-text-to-text permite tareas de descripción de imágenes, VQA y razonamiento sobre documentos visuales integrando la torre de visión en BF16.
- Evaluación de cuantización NVFP4 en expertos MoE: el checkpoint sirve como referencia reproducible para medir el impacto de W4A16 en calidad frente al modelo BF16 original.
- Investigación en arquitecturas híbridas: el uso de Gated DeltaNet, QSA y hyper-connections lo hace adecuado para estudiar el comportamiento de atención lineal frente a atención estándar en tareas de contexto largo.
- Servicio conversacional con SGLang: el soporte day-0 de `qwen4_exp` en SGLang permite levantar el modelo en entornos de investigación sin esperar a versiones posteriores de vLLM.
- Integración en pipelines de vLLM: a partir de v0.29.0 (PR #53896) se puede desplegar con el stack estándar de vLLM y aprovechar el offload UVA de PLE introducido en v0.30.0 (PR #54371).
- Benchmarking de decodificación especulativa: la cabeza MTP incluida en BF16 permite experimentar con multi-token prediction sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que aún no ha validado el serving end-to-end y que publicará las configuraciones medidas (GPU, tamaño de tensor-parallel, `max-model-len` alcanzable y flags requeridos) cuando las haya ejecutado.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 169 GiB; con las tablas PLE (97,7 GiB) descargadas a RAM de host, los pesos en GPU son aproximadamente 60 GiB.
- RAM de host: el autor indica que la cuantización se ejecutó en un nodo con 160 GB de RAM; para serving con offload de PLE se necesita RAM suficiente para alojar los 97,7 GiB de tablas.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para serving en GPU única con offload de PLE; el proceso de cuantización se realizó en una sola GPU de 96 GB.
- Cabe en consumer GPU: no disponible; el tamaño de pesos en GPU (~60 GiB con offload) excede la VRAM de GPUs de consumo habituales.
- Opciones de despliegue: SGLang (soporte day-0 para `qwen4_exp`), vLLM desde v0.29.0 con offload UVA de PLE desde v0.30.0 (`VLLM_PLE_CPU_OFFLOAD=1` o `--engram-config cpu_offload=true`).
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVFP4-W4A16 (este) | ~125B principales + 51,2B PLE | No disponible | NVFP4 W4A16 en expertos MoE | qwen-community-1.0 | Hugging Face, 69 descargas |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~125B principales + 51,2B PLE | No disponible | BF16 (336 GiB) | qwen-community-1.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada en la información proporcionada es frente al checkpoint BF16 original, del que este modelo deriva: reduce el tamaño de 336 GiB a 169 GiB manteniendo el resto de componentes en BF16. No se dispone de datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que no ha validado el serving end-to-end; las configuraciones medidas (GPU, tensor-parallel, `max-model-len`, flags) no están publicadas.
- El recuento de parámetros que muestra la barra lateral de Hugging Face se deriva de los tensores empaquetados y subestima el total real; no debe usarse para inferir tamaño de pesos ni VRAM.
- Las tablas PLE (51,2B parámetros, 97,7 GiB) no están cuantizadas y deben copiarse íntegras, lo que impone requisitos altos de RAM de host para serving en GPU única.
- Solo se cuantizan los expertos enrutados; el resto de componentes permanece en BF16, por lo que el ahorro de memoria es parcial (de 336 GiB a 169 GiB).
- La cuantización se realizó con calibración data-free (`algorithm: max`), lo que puede afectar la calidad en dominios específicos; no se han publicado evaluaciones de degradación.
- La licencia qwen-community-1.0 es una licencia comunitaria con condiciones específicas; deben revisarse los términos antes de uso comercial.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni longitud de contexto.
- El soporte de la arquitectura `qwen4_exp` depende de versiones concretas de SGLang (day-0) y vLLM (v0.29.0 para arquitectura, v0.30.0 para offload UVA de PLE); versiones anteriores no funcionarán.
- El modelo tiene 69 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MESHIVEAI/Qwen3.8-Flash-Next-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- PR de vLLM para soporte de arquitectura: https://github.com/vllm-project/vllm/pull/53896
- PR de vLLM para offload UVA de PLE: https://github.com/vllm-project/vllm/pull/54371
- Meshive GPU Pods: https://meshive.ai/pods?utm_source=huggingface&utm_medium=model_card&utm_campaign=Qwen3.8-Flash-Next-NVFP4-W4A16
- Documentación de Meshive para pods vLLM y SGLang: https://docs.meshive.ai/documentation/vllm-pods/
