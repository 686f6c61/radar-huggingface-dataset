# fastforks/kernels

## Resumen

`fastforks/kernels` no es un modelo de IA generativa, sino un repositorio de artefactos de compilación: kernels CUDA precompilados para los backends `mode="kernels"` de la librería fastforks. El autor, fastforks, publica aquí un binario por combinación de librería, build y arquitectura de GPU, que la propia librería descarga bajo demanda y valida contra el SHA-256 declarado en el `manifest.toml` de cada librería antes de cargarlo. El repositorio ocupa 0,6 GB y no contiene pesos de modelo.

El contenido está orientado a acelerar modelos de visión por computador, en particular estereoscopía y profundidad: FoundationStereo, CREStereo, RAFT-Stereo, IGEV, HITNet, Fast-FoundationStereo, MVSAnywhere, MoCha-Stereo, DPT de profundidad monocular y backbones de clasificación (fastbb, fast-vision-models). Cada entrada del catálogo declara su build, versión de CUDA (12.8 o 13.0), arquitecturas objetivo (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y compute_80) y licencia.

Es relevante para desarrolladores que despliegan estos modelos de visión en producción y quieren evitar compilar kernels a mano para cada GPU: el repositorio centraliza binarios ya compilados con CUTLASS v4.7.1 en algunos casos y con licencias Apache-2.0 y BSD-3-Clause combinadas. Al no ser un modelo, las secciones de capacidades, benchmarks y casos de uso se reinterpretan en términos de uso de los kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de kernels CUDA, no un modelo neuronal) |
| Parametros totales | no disponible (no aplica; no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | per-library: Apache-2.0 y Apache-2.0 AND BSD-3-Clause según librería; licencia global `other` |
| Formato de pesos | no disponible; artefactos binarios CUDA (`.cu`/`.so` compilados), un fichero por librería, build y arquitectura |
| Tamano del repositorio | 0,6 GB |
| Versiones de CUDA | 12.8 y 13.0 según entrada |
| Arquitecturas GPU objetivo | sm_80, sm_86, sm_89, sm_90, sm_100, sm_120, compute_80 |
| Toolkit y compilador host | declarados en el `manifest.toml` de cada build |
| Verificación de integridad | SHA-256 por fichero contra el manifiesto de la librería |

Catálogo de librerías incluidas (selección):

| Librería | Build | CUDA | Licencia | Origen |
|---|---|---|---|---|
| `cfs` | ef8fd8e49913 | 12.8 | Apache-2.0 | fork FoundationStereo-cfs (commit c5adca8), kernels tao_qkv / tao_post |
| `crestereo` | 4e3c00b2d395 | 12.8 | Apache-2.0 | CREStereo ad18c8c, agcl_corr; flow_pack nuevo |
| `cudnn_hacc` | ce970bd18524 | 12.8 | Apache-2.0 | wrapper ctypes de la API backend de cuDNN 9 (convs con acumulación fp16) |
| `cutlass_conv` | 988138e042cb | 12.8 | Apache-2.0 AND BSD-3-Clause | forks RAFT-Stereo / IGEV, CUTLASS v4.7.1 |
| `deform_conv` | a38662ea1bfc | 12.8 | Apache-2.0 | convolución deformable modulada fusionada (implicit GEMM, WMMA), matemática de mmdetection |
| `dpt_fused` | 415b13f0e87b | 12.8 | Apache-2.0 AND BSD-3-Clause | fork mono-depth (mfs_fused.cu, mono_kernels.cu), CUTLASS v4.7.1 |
| `fastbb` | 7d058322634d | 12.8 | Apache-2.0 | flash attention head_dim 64, NHWC instance norm, RoPE DINOv3, kernels Restormer |
| `ffs_cutlass` | 645e15d6e6ee | 12.8 | Apache-2.0 AND BSD-3-Clause | fork Fast-FoundationStereo (csrc/ffs_fused.cu), CUTLASS v4.7.1 |
| `fs` | f6f8de2cca1e | 12.8 | Apache-2.0 | fork FoundationStereo (cuda-kernels 683f110) |
| `fs_cutlass` | de5f3c10aa1b | 12.8 | Apache-2.0 AND BSD-3-Clause | fork FoundationStereo, CUTLASS v4.7.1 |
| `fvm_conv` | f1d064e539e1 | 13.0 | Apache-2.0 AND BSD-3-Clause | fast-vision-models fused_conv.cu, CUTLASS v4.7.1 |
| `fvm_conv` | eb4940b53381 | 12.8 | Apache-2.0 AND BSD-3-Clause | fast-vision-models fused_conv.cu, CUTLASS v4.7.1 |
| `fvm_extra` | 3208ce525a91 | 12.8 | Apache-2.0 | fast-vision-models extra.cu |
| `fvm_mb` | 720dd3f29bf7 | 12.8 | Apache-2.0 | fast-vision-models mbconv.cu |
| `fvm_r3` | f54eb890e23c | 12.8 | Apache-2.0 | fast-vision-models r3.cu |
| `fvm_seg` | 739693dff3b4 | 12.8 | Apache-2.0 | fast-vision-models seg_kernels.cu (msda_self_h, ln_gather_h, gather_add_ln_h) |
| `hitnet` | 45145b49dcb1 | 12.8 | Apache-2.0 | fork HITNet (kernels.cu) |
| `hitnet_conv` | e5637e8a93cf | 12.8 | Apache-2.0 AND BSD-3-Clause | fork HITNet (csrc/fused_conv.cu), CUTLASS v4.7.1 |
| `igev` | f075827d68c6 | 12.8 | Apache-2.0 | fork IGEV (25aeee1), defom_lookup, activaciones silu/gelu |
| `igevpp` | df1bb4dbe09a | 13.0 | Apache-2.0 | kernels IGEV++ / GREAT-IGEV, geo_lookup8 |
| `mocha` | 757b90f1dbe1 | 13.0 | Apache-2.0 | fork MoCha-Stereo (08b4e31), lstm_gates |
| `mvsanywhere` | 7fdcb3aafdd8 | 12.8 | Apache-2.0 | fork MVSAnywhere (496243b), fused cost volume y stem pooling |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay un transformer ni un proceso de entrenamiento descrito. Lo que se distribuye son extensiones CUDA compiladas para operaciones específicas de modelos de visión. Entre las operaciones implementadas destacan atención flash con `head_dim` 64 (esquema online-softmax habitual en DINOv2), normalización de instancia en formato NHWC, RoPE in-place para q/k de DINOv3, kernels de Restormer (LayerNorm, depthwise, GELU-gate), convolución deformable modulada fusionada con implicit GEMM y WMMA, atención de ventana fusionada (win_rpe_attn), cost volumes fusionados para estereoscopía y MVS, y rutas rápidas de correlación (agcl_corr en CREStereo, geo_lookup en IGEV).

El proceso de construcción está estandarizado: cada build fija la versión de CUDA (12.8 o 13.0), el toolkit y el compilador host, y genera binarios para un conjunto amplio de arquitecturas (sm_80 a sm_120 más compute_80), lo que cubre desde A100 y H100 hasta RTX 40 y RTX 50. Varias librerías se compilan contra cabeceras de CUTLASS v4.7.1 (BSD-3-Clause), lo que explica la licencia combinada. La integridad se garantiza mediante SHA-256 contra el `manifest.toml` de cada librería; la librería fastforks descarga bajo demanda y no carga nada sin esa comprobación.

## Capacidades

- Aceleración de modelos de estereoscopía: kernels para FoundationStereo, CREStereo, RAFT-Stereo, IGEV, IGEV++, HITNet, Fast-FoundationStereo, MVSAnywhere y MoCha-Stereo.
- Aceleración de profundidad monocular: kernels fusionados para DPT (`dpt_fused`).
- Backbones de visión: flash attention para `head_dim` 64, normalización de instancia NHWC, RoPE de DINOv3, kernels de Restormer.
- Convoluciones optimizadas: convolución deformable modulada fusionada, convolución fusionada con CUTLASS, MBConv, convoluciones con acumulación fp16 vía cuDNN 9.
- Segmentación: kernels `msda_self_h`, `ln_gather_h` y `gather_add_ln_h` en `fvm_seg`.
- Descarga bajo demanda con verificación criptográfica de integridad por fichero.
- Cobertura multiarquitectura: un mismo build sirve para sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120.
- No ofrece generación de texto, razonamiento, código, tool calling ni capacidades multilingües: no es un modelo lingüístico.

## Casos de uso

- Despliegue de FoundationStereo en producción: usar los binarios `fs` o `fs_cutlass` para evitar compilar los kernels de correlación y cost volume en cada máquina, seleccionando la variante CUTLASS cuando se quiera la ruta con cabeceras optimizadas.
- Estereoscopía en tiempo real con CREStereo: el kernel `agcl_corr` y el nuevo `flow_pack` permiten integrar la ruta rápida en pipelines de vídeo sin recompilar para cada GPU del parque.
- Profundidad monocular con DPT: `dpt_fused` agrupa las operaciones fusionadas del fork mono-depth, útil en pipelines de percepción que ya usan DPT y necesitan reducir el número de lanzamientos de kernel.
- Backbones de clasificación y detección: `fastbb` y las librerías `fvm_*` cubren flash attention, MBConv, convolución fusionada y operaciones de segmentación para modelos tipo ConvNeXt, DINOv2/v3 o Restormer.
- MVS y reconstrucción 3D: `mvsanywhere` aporta cost volume y stem pooling fusionados para pipelines de visión multi-vista.
- Esteroscopía ligera en dispositivos: `hitnet` y `hitnet_conv` ofrecen kernels de coste inicial, argmin, SAD por tiles y refinamiento, adecuados para modelos compactos.
- Investigación reproducible: al fijar build, versión de CUDA y arquitecturas objetivo, se pueden reproducir resultados entre máquinas con GPU distintas sin depender de la compilación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente al repositorio; el consumo depende del modelo de visión que consuma estos kernels (no disponible).
- GPU compatibles: cualquier GPU con arquitectura sm_80 (A100), sm_86 (A10, RTX 30), sm_89 (RTX 40, L4), sm_90 (H100), sm_100 (B200) o sm_120 (RTX 50); además hay binarios `compute_80` de respaldo.
- GPU de consumo: sí, los binarios cubren sm_86, sm_89 y sm_120, por lo que caben en RTX 30, RTX 40 y RTX 50.
- Versiones de CUDA requeridas: 12.8 para la mayoría de librerías; 13.0 para `fvm_conv` (build f1d064e539e1), `igevpp` y `mocha`.
- Despliegue: se integra a través de la librería fastforks con `mode="kernels"`; no se describe soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles; dependen del modelo y de la GPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de kernels CUDA precompilados para estos modelos de visión.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no tiene capacidades lingüísticas; cualquier uso como modelo de IA es un error de categoría.
- Licencia global `other` con licencia por librería: Apache-2.0 en la mayoría, pero Apache-2.0 AND BSD-3-Clause en las que compilan contra CUTLASS (`cutlass_conv`, `dpt_fused`, `ffs_cutlass`, `fs_cutlass`, `fvm_conv`, `hitnet_conv`). Hay que revisar `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- Dependencia de la versión de CUDA: mezclar builds de 12.8 y 13.0 en el mismo entorno puede fallar; el toolkit y compilador de cada build están fijados en su manifiesto.
- Cobertura de arquitecturas limitada al conjunto declarado; GPUs fuera de sm_80–sm_120 requerirían compilación propia.
- Los binarios se descargan bajo demanda y se validan por SHA-256; si el manifiesto de la librería cambia, los binarios antiguos dejan de ser válidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.
- Sin información sobre sesgos, alucinación o limitaciones de contexto por no ser un modelo lingüístico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/kernels
- Repositorio de la librería fastforks: https://github.com/kleinicke/fastforks
