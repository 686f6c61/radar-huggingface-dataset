# fastforks/kernel-libs

## Resumen

`fastforks/kernel-libs` no es un modelo de lenguaje, sino un repositorio de artefactos binarios: los kernels CUDA precompilados que alimentan los backends `mode="kernels"` de la librería [fastforks](https://github.com/kleinicke/fastforks). Cada archivo corresponde a una librería concreta, una build determinada y una arquitectura de GPU concreta, de modo que la librería descarga en tiempo de ejecución el binario que coincide con el hardware del usuario y lo verifica contra el SHA-256 registrado en el `manifest.toml` de la librería antes de cargarlo.

El contenido cubre kernels de visión por computador y estereoscopía: disparidad y flujo óptico (FoundationStereo, CREStereo, RAFT-Stereo, IGEV, IGEV++, HITNet, MoCha-Stereo, DEFOM-Stereo, Fast-FoundationStereo, MVSAnywhere, NMRF), profundidad monocular (DPT), atención flash y normalizaciones para backbones (DINOv2, DINOv3, Restormer) y convoluciones fusionadas para clasificación y segmentación. Todas las builds del repositorio se compilan con CUDA 12.8 o 13.0 y apuntan a los mismos targets: `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y `compute_80`, es decir, desde A100 hasta Blackwell y RTX 50, pasando por RTX 30 y RTX 40.

Su relevancia es de infraestructura: evita al usuario compilar CUTLASS y código CUDA propio, y fija por contrato de hash exactamente qué binario se ejecuta. El repositorio ocupa 1,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es "per-library" (Apache-2.0 en la mayoría de librerías, y Apache-2.0 AND BSD-3-Clause cuando la build enlaza cabeceras de CUTLASS v4.7.1), por lo que no existe una licencia única para el conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo neuronal): kernels CUDA precompilados para arquitecturas sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y compute_80 |
| Parametros totales | No disponible (no es un modelo con pesos entrenados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica; los kernels operan en fp16/fp32 segun la libreria, p. ej. `cudnn_hacc` usa convoluciones con acumulacion fp16) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | per-library: Apache-2.0 en la mayoria de librerias; Apache-2.0 AND BSD-3-Clause en las que enlazan cabeceras CUTLASS v4.7.1 (`cutlass_conv`, `dpt_fused`, `ffs_cutlass`, `fs_cutlass`, `fvm_conv`, `hitnet_conv`) |
| Formato de pesos | No disponible (artefactos binarios CUDA, un archivo por libreria, build y arquitectura de GPU; verificacion SHA-256 contra `manifest.toml`) |
| Tamano del repositorio | 1,0 GB |
| Versiones de CUDA | 12.8 (mayoria) y 13.0 (`fvm_conv` build f1d064e539e1, `igevpp`, `mocha`) |
| Librerias incluidas | 20 builds: `cfs`, `crestereo`, `cudnn_hacc`, `cutlass_conv`, `deform_conv`, `dpt_fused`, `fastbb`, `ffs_cutlass`, `fs`, `fs_cutlass`, `fvm_conv` (x2), `fvm_extra`, `fvm_mb`, `fvm_r3`, `fvm_seg`, `hitnet`, `hitnet_conv`, `igev`, `igevpp`, `mocha`, `mvsanywhere` |
| Libreria de carga | kernels (campo `libreria` del repo) |

## Arquitectura y entrenamiento

No hay red neuronal ni entrenamiento: el repositorio distribuye código CUDA compilado. El inventario de builds y su procedencia es el siguiente: `cfs` (disparidad C-FoundationStereo, kernels `tao_qkv` y `tao_post`, código propio sin código de NVIDIA); `crestereo` (ruta rápida de CREStereo, `agcl_corr` y `flow_pack`); `cudnn_hacc` (envoltorio ctypes de la API backend de cuDNN 9 para convoluciones con acumulación fp16, usando la libcudnn que ya distribuye PyTorch); `cutlass_conv` (forks propios de RAFT-Stereo e IGEV); `deform_conv` (convolución deformable modulada fusionada con GEMM implícito y WMMA, con la matemática de `modulated_deform_conv` de mmdetection tal como la usa AANet); `dpt_fused` (fork de profundidad monocular, `mfs_fused.cu` y `mono_kernels.cu`); `fastbb` (kernels de backbone: flash attention con `head_dim` 64, instance norm NHWC, RoPE q/k de DINOv3 en sitio, kernels LayerNorm, depthwise y GELU-gate de Restormer, y `win_rpe_attn`, la atención de ventana fusionada del fork de NMRF); `ffs_cutlass` (fork de Fast-FoundationStereo); `fs` y `fs_cutlass` (fork de FoundationStereo escrito sobre los kernels propios de RAFT/IGEV); `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3` y `fvm_seg` (convoluciones fusionadas, extra, mbconv, r3 y kernels de segmentación `msda_self_h`, `ln_gather_h`, `gather_add_ln_h` de fast-vision-models); `hitnet` y `hitnet_conv` (fork de HITNet: coste de inicialización por nivel y argmin, SAD por tiles, SAD de refinamiento por warp, primera convolución y convolución transpuesta de la cabeza de características); `igev` (capas de la familia IGEV, `defom_lookup` del fork de DEFOM-Stereo y códigos de activación silu/gelu del fork de WAFT-Stereo); `igevpp` (rutas de kernels de IGEV++ / GREAT-IGEV, con `geo_lookup8` que extiende `geo_lookup` de igev); `mocha` (fork de MoCha-Stereo, `lstm_gates`); y `mvsanywhere` (fork de MVSAnywhere con volumen de coste fusionado y pooling del stem, código propio sin código de Niantic ni Adobe).

El modelo de integridad es parte central del diseño: fastforks descarga el binario bajo demanda y comprueba cada archivo contra el SHA-256 del `manifest.toml` de la librería, de forma que nada se carga sin esa verificación. Cada manifest registra además la cadena de herramientas (toolkit CUDA y compilador de host) empleada en su build. Las builds que compilan contra cabeceras CUTLASS v4.7.1 incluyen código de CUTLASS bajo BSD-3-Clause, documentado en `THIRD_PARTY_NOTICES.md`; el código propio de los kernels es Apache-2.0.

## Capacidades

- Distribución de kernels CUDA precompilados con descarga bajo demanda y verificación obligatoria de integridad por SHA-256 antes de la carga.
- Cobertura multiarquitectura en una misma build: `sm_80` (A100), `sm_86` (RTX 30), `sm_89` (RTX 40, L40), `sm_90` (H100), `sm_100` (B200 y familia Blackwell数据中心), `sm_120` (RTX 50) y `compute_80` como fallback PTX.
- Kernels de estereoscopía y flujo óptico: correlación y volumen de coste, búsqueda, refinamiento y postprocesado para FoundationStereo, CREStereo, RAFT-Stereo, IGEV, IGEV++, HITNet, MoCha-Stereo, Fast-FoundationStereo, DEFOM-Stereo y MVSAnywhere.
- Kernels de profundidad monocular y segmentación: `mfs_fused`, `msda_self_h`, `ln_gather_h`, `gather_add_ln_h`.
- Kernels de atención y normalización para backbones: flash attention con `head_dim` 64, esquema de online-softmax estilo DINOv2, RoPE de DINOv3 en sitio, LayerNorm/depthwise/GELU-gate de Restormer y atención de ventana fusionada con RPE.
- Convoluciones optimizadas: convolución fusionada con CUTLASS, convolución deformable modulada con GEMM implícito y WMMA, mbconv y convoluciones r3.
- Aceleración de cuDNN sin compilación propia: envoltorio ctypes sobre cuDNN 9 para convoluciones con acumulación fp16.
- Trazabilidad de build: versión de CUDA, commit de origen, toolkit, compilador y licencia por librería.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión de extremo a extremo, tool calling, agentes, capacidades multilingües ni modos de pensamiento. Este repositorio no expone ninguna de esas funciones; solo aporta kernels que otras librerías invocan.

## Casos de uso

- Estereoscopía de alta resolución en producción: `fs`, `fs_cutlass` y `ffs_cutlass` entregan las rutas aceleradas de FoundationStereo y Fast-FoundationStereo para pipelines de disparidad densa; el usuario evita compilar CUTLASS y obtiene binarios para su SM concreto con verificación de hash.
- Visión robótica y automoción con profundidad monocular: `dpt_fused` proporciona los kernels fusionados de un fork de DPT (`mfs_fused.cu`, `mono_kernels.cu`) que reducen lanzamientos de kernel en inferencia por frame.
- Segmentación y detección con atención deformable: `fvm_seg` y `deform_conv` cubren `msda_self_h` y la convolución deformable modulada que usa AANet, útiles en modelos tipo Mask2Former o detectores con muestreo deformable.
- Clasificación y backbones en tiempo real: `fvm_conv`, `fvm_mb`, `fvm_r3`, `fvm_extra` y `fastbb` sustituyen convoluciones y normalizaciones genéricas por versiones fusionadas en NHWC, con kernels específicos para DINOv2/DINOv3 y Restormer.
- Reconstrucción 3D multi-vista: `mvsanywhere` aporta el volumen de coste fusionado y el pooling del stem para MVSAnywhere, y `igevpp` cubre las rutas de IGEV++/GREAT-IGEV con `geo_lookup8`.
- Esteroscopía en tiempo real embebida o de borde: `crestereo` (ruta rápida con `agcl_corr`) y `hitnet` (coste por niveles, SAD por tiles y por warp) están pensados para presupuestos de latencia ajustados.
- Aceleración de convoluciones fp16 sin toolchain propia: `cudnn_hacc` permite invocar la API backend de cuDNN 9 desde Python con la libcudnn que ya viene con PyTorch, sin necesidad de compilar nada.
- Flujo óptico y video: `igev` y `mocha` incluyen kernels de capas recurrentes (`lstm_gates`) y `defom_lookup`, aplicables a estimación de movimiento y seguimiento.
- Integración en CI/CD de visión: al estar versionadas por build y hash, las builds se pueden fijar en un pipeline y auditar la cadena de herramientas registrada en cada manifest.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU compatible obligatoria: el repositorio solo contiene código para `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y `compute_80`. GPUs anteriores a Ampere (sm_75 y previas) no están cubiertas por estos binarios.
- VRAM: no disponible. El repositorio no incluye pesos de modelos; el consumo de memoria depende del modelo que invoque cada kernel (estereoscopía densa, DPT, segmentación, etc.) y no se documenta aquí.
- GPUs objetivo: A100 y A30 (`sm_80`), RTX 30 y A40/A10 (`sm_86`), RTX 40, L40 y L4 (`sm_89`), H100/H200 (`sm_90`), B200 y Blackwell de centro de datos (`sm_100`), RTX 50 (`sm_120`). `compute_80` actúa como fallback PTX.
- Cabe en GPU de consumo: sí, en RTX 30 y RTX 40 (sm_86 y sm_89) y en RTX 50 (sm_120), siempre que el modelo que use los kernels quepa en la VRAM de la tarjeta. No hay datos de VRAM por kernel.
- Requisitos de software: toolkit CUDA 12.8 para la mayoría de builds y CUDA 13.0 para `fvm_conv` (build f1d064e539e1), `igevpp` y `mocha`. La cadena de herramientas y el compilador de host exactos de cada build están en su manifest.
- Opciones de despliegue: carga a través de la librería fastforks (`mode="kernels"`, verificación SHA-256 contra `manifest.toml`), que descarga el binario bajo demanda. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Dependencias: `cudnn_hacc` requiere la libcudnn 9 que distribuye PyTorch; `cutlass_conv`, `dpt_fused`, `ffs_cutlass`, `fs_cutlass`, `fvm_conv` y `hitnet_conv` se compilan contra cabeceras CUTLASS v4.7.1.
- Latencia y throughput: no disponible. No se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la información recibida. Como referencia estructural, el repositorio cumple una función análoga a la de los paquetes de kernels precompilados de librerías como flash-attention o xFormers (distribuir binarios por arquitectura de GPU en lugar de obligar a compilar), pero no hay datos que permitan una comparación cuantitativa con ellos, y el alcance aquí es específicamente visión y estereoscopía.

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, tokenizer, pipeline ni capacidades de generación. Cualquier ficha que lo trate como modelo de lenguaje sería incorrecta.
- Licencia heterogénea: el conjunto es `per-library`. La mayoría de librerías son Apache-2.0, pero seis builds incorporan CUTLASS bajo BSD-3-Clause y dependen de `THIRD_PARTY_NOTICES.md`. Hay que revisar la licencia de cada librería concreta antes de su uso comercial y no asumir una licencia única para el repositorio.
- Dependencia crítica de la verificación de integridad: la librería no carga nada sin comprobar el SHA-256 contra `manifest.toml`. Si un manifest se modifica o un binario se sustituye, la carga fallará; no se debe desactivar ese control en producción.
- Cobertura de hardware restringida: sin soporte para GPUs anteriores a Ampere (sm_75 o inferiores) ni para aceleradores no NVIDIA.
- Fragmentación por versión de CUDA: conviven builds de 12.8 y 13.0. Un entorno con una sola versión de toolkit puede no ser compatible con todas las librerías (`igevpp`, `mocha` y una build de `fvm_conv` requieren 13.0).
- Ausencia de métricas: no hay benchmarks, latencias ni consumos de memoria publicados, por lo que el rendimiento real no puede evaluarse a partir de esta ficha.
- Repositorio sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, y proyecto de autor único, lo que implica un riesgo de mantenimiento y de soporte a tener en cuenta.
- Acoplamiento a forks propios: la procedencia de cada kernel es un fork del autor con un commit concreto. Los cambios en los repositorios originales (RAFT, IGEV, HITNet, MVSAnywhere, DINOv3, Restormer) no se incorporan automáticamente.
- Sin documentación de idiomas ni de sesgos: no aplica y no hay información al respecto; no debe interpretarse como ausencia de sesgo en los modelos que consuman estos kernels.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/kernel-libs
- Librería fastforks en GitHub: https://github.com/kleinicke/fastforks
- Licencia del código propio de los kernels: `LICENSE` (Apache-2.0) dentro del repositorio
- Avisos de terceros y CUTLASS (BSD-3-Clause): `THIRD_PARTY_NOTICES.md` dentro del repositorio
- Manifiestos de build con SHA-256, toolkit y compilador: `manifest.toml` de cada librería en la librería fastforks
- Hilos del autor y forks citados en la model card (no se han proporcionado URL completas): FoundationStereo-cfs (commit c5adca8), CREStereo (pinned/CREStereo ad18c8c), RAFT-Stereo / IGEV (`cuda-kernels` 683f110, 25aeee1), DPT/mono-depth (`attempt/trtgap` 2171802), Fast-FoundationStereo (`attempt/trtgap` c9f070b), HITNet (efe9fb7), DEFOM-Stereo (0bd7847), WAFT-Stereo (8dec350), MoCha-Stereo (08b4e31), MVSAnywhere (496243b)
