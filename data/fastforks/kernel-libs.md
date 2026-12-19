# fastforks/kernel-libs

## Resumen

`fastforks/kernel-libs` es un repositorio de Hugging Face que distribuye kernels CUDA precompilados para los backends `mode="kernels"` del proyecto fastforks. No es un modelo de lenguaje ni una red neuronal entrenada: es un contenedor de artefactos binarios (un fichero por librería, build y arquitectura de GPU) que la herramienta fastforks descarga bajo demanda y valida contra un SHA-256 declarado en el `manifest.toml` de cada librería antes de cargarlos.

El repositorio agrupa kernels para tareas de visión por computador, en particular estereoscopía y profundidad (FoundationStereo, CREStereo, RAFT-Stereo, IGEV, HITNet, MVSAnywhere, MoCha-Stereo), junto con primitivas de backbone y convolución (fastbb, deform_conv, cutlass_conv, fvm_conv) y un wrapper de la API backend de cuDNN 9. La mayoría de builds apuntan a CUDA 12.8, con algunos en CUDA 13.0, y cubren los targets sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y compute_80.

Su relevancia es práctica: evita compilar kernels CUDA desde cero en cada entorno, algo especialmente costoso en pipelines de visión por computador con dependencias de CUTLASS. El tamaño del repositorio es de 0,7 GB y la licencia se declara como "per-library", con código propio bajo Apache-2.0 y componentes derivados de CUTLASS bajo BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (coleccion de kernels CUDA precompilados, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | per-library: Apache-2.0 para codigo propio, Apache-2.0 AND BSD-3-Clause en builds contra headers de CUTLASS |
| Formato de pesos | No disponible (artefactos binarios CUDA; validacion por SHA-256 via `manifest.toml`) |
| Librerias incluidas | cfs, crestereo, cudnn_hacc, cutlass_conv, deform_conv, dpt_fused, fastbb, ffs_cutlass, fs, fs_cutlass, fvm_conv, fvm_extra, fvm_mb, fvm_r3, fvm_seg, hitnet, hitnet_conv, igev, igevpp, mocha, mvsanywhere |
| Versiones de CUDA | 12.8 y 13.0 |
| Targets de GPU | sm_80, sm_86, sm_89, sm_90, sm_100, sm_120, compute_80 |
| Tamano del repositorio | 0,7 GB |
| Libreria de carga | kernels |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, dataset ni proceso de RLHF que describir. El repositorio contiene código CUDA compilado para distintas arquitecturas de GPU, generado a partir de forks propios de fastforks sobre proyectos de visión por computador y de primitivas reutilizables. Cada entrada del manifiesto documenta la librería, el hash del build, la versión de CUDA, los targets soportados, la licencia y el proyecto del que deriva.

Entre las innovaciones técnicas destacables del contenido figuran: atención flash para `head_dim` 64 y RoPE in-place de DINOv3 en `fastbb`; convolución deformable modulada fusionada con GEMM implícito y WMMA en `deform_conv`; kernels de coste y argmin por nivel, SAD por tiles y refinamiento warp SAD en `hitnet`; y kernels de gates LSTM en `mocha`. Los builds que dependen de CUTLASS v4.7.1 incorporan código BSD-3-Clause, documentado en `THIRD_PARTY_NOTICES.md`.

## Capacidades

- Distribución de kernels CUDA precompilados para múltiples arquitecturas de GPU (Ampere, Ada, Hopper, Blackwell y compute_80).
- Descarga bajo demanda desde la herramienta fastforks con verificación de integridad SHA-256 mediante `manifest.toml`.
- Kernels de estereoscopía y estimación de disparidad: FoundationStereo (`fs`, `fs_cutlass`, `ffs_cutlass`, `cfs`), CREStereo, RAFT-Stereo, IGEV, IGEV++, HITNet, MVSAnywhere y MoCha-Stereo.
- Kernels de profundidad monocular y transformers de visión: `dpt_fused`, `fastbb` (atención flash, instance norm NHWC, RoPE, LayerNorm, depthwise, GELU-gate, atención de ventana fusionada).
- Convoluciones fusionadas: `deform_conv` (convolución deformable modulada), `cutlass_conv`, `fvm_conv`, `hitnet_conv`.
- Wrapper ctypes de la API backend de cuDNN 9 para convoluciones con acumulación fp16 (`cudnn_hacc`).
- Kernels de segmentación y clasificación de fast-vision-models (`fvm_seg`, `fvm_mb`, `fvm_r3`, `fvm_extra`).
- No se declaran capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo, por no ser un modelo de lenguaje.

## Casos de uso

- Inferencia estereoscópica en producción: cargar los kernels `fs` o `fs_cutlass` para ejecutar FoundationStereo sobre GPUs Ampere o superiores sin compilar CUDA en el servidor, reduciendo el tiempo de arranque de contenedores.
- Estimación de profundidad monocular: usar `dpt_fused` en pipelines de percepción para vehículos o robótica, aprovechando los kernels fusionados de `mfs_fused.cu` y `mono_kernels.cu`.
- Backbones de visión de alto rendimiento: emplear `fastbb` para atención flash con `head_dim` 64, RoPE de DINOv3 y LayerNorm/depthwise/GELU-gate de Restormer en modelos de clasificación y segmentación.
- Segmentación con atención de ventana: integrar `win_rpe_attn` de `fastbb` en modelos tipo NMRF para tareas de segmentación densa con ventanas deslizantes.
- Convoluciones deformables en detección: usar `deform_conv` como sustituto acelerado de `modulated_deform_conv` de mmdetection en arquitecturas como AANet.
- Convoluciones fp16 con acumulación: aprovechar `cudnn_hacc` para acelerar convoluciones en modelos de visión que ya dependen de la libcudnn incluida en PyTorch.
- Despliegue reproducible en CI/CD: verificar los hashes SHA-256 de cada kernel en `manifest.toml` durante la construcción de imágenes para garantizar que los binarios cargados coinciden con los builds auditados.
- Investigación en visión estéreo: reutilizar los kernels de IGEV, HITNet, MVSAnywhere y MoCha-Stereo en experimentos comparativos sin recompilar cada fork.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo de visión que consuma los kernels, no del repositorio en sí).
- GPUs compatibles: arquitecturas sm_80 (A100), sm_86 (RTX 3090, A10), sm_89 (RTX 4090, L40), sm_90 (H100), sm_100 (B200) y sm_120 (RTX 50xx), además de compute_80 para JIT.
- Cabe en GPU consumer: sí, en tarjetas con compute capability 8.6 o 8.9 (RTX 3090, RTX 4090) y 12.0 (RTX 50xx), siempre que el modelo de visión asociado quepa en VRAM.
- Opciones de despliegue: carga mediante la herramienta fastforks (`mode="kernels"`), que descarga el binario adecuado y valida su SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Targets CUDA | Licencia | Distribucion |
|---|---|---|---|---|
| fastforks/kernel-libs | Kernels CUDA precompilados para visión | sm_80 a sm_120 y compute_80 | per-library (Apache-2.0 / BSD-3-Clause) | Hugging Face, descarga bajo demanda |
| Compilacion local de forks (FoundationStereo, IGEV, etc.) | Codigo fuente CUDA | Depende del entorno | Segun cada fork | Repositorios GitHub |
| Wheels de PyTorch con extensiones CUDA | Binarios Python + CUDA | Depende del build | BSD-3-Clause | PyPI / indices de PyTorch |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o similares.
- La licencia es "per-library": cada kernel puede tener condiciones distintas (Apache-2.0, o Apache-2.0 AND BSD-3-Clause si se compiló contra CUTLASS). Es obligatorio revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- Los kernels solo cubren las arquitecturas listadas; GPUs fuera de sm_80 a sm_120 o compute_80 no están soportadas por los binarios precompilados.
- La mayúscula parte de las builds usan CUDA 12.8; solo `fvm_conv`, `igevpp` y `mocha` tienen build en CUDA 13.0, lo que puede limitar la compatibilidad con entornos más recientes.
- Dependencia de la herramienta fastforks y de su verificación SHA-256: cargar los binarios fuera de ese flujo elimina la garantía de integridad.
- El repositorio no documenta idiomas, sesgos ni riesgos de alucinación por no ser un modelo generativo.
- El tamaño de 0,7 GB puede crecer con nuevas builds y arquitecturas; conviene fijar versiones concretas en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/kernel-libs
- Proyecto fastforks en GitHub: https://github.com/kleinicke/fastforks
