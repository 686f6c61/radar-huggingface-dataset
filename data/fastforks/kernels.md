# fastforks/kernels

## Resumen
`fastforks/kernels` es un repositorio de artefactos de compilación (no un modelo entrenado) publicado por `fastforks` en Hugging Face. Contiene kernels CUDA precompilados para los backends `mode="kernels"` de la librería fastforks, organizados como un fichero independiente por librería, build y arquitectura de GPU (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y compute_80). La librería fastforks descarga estos artefactos bajo demanda y verifica cada uno contra el hash SHA-256 incluido en el `manifest.toml` de cada librería antes de cargarlo.

El repositorio, de aproximadamente 1,0 GB, se actualiza con regularidad (última actualización el 20 de diciembre de 2026) y agrupa más de una veintena de librerías orientadas a visión artificial: estimación de disparidad estereoscópica (FoundationStereo, CREStereo, RAFT-Stereo, IGEV, HITNet, MVSAnywhere, MoCha-Stereo), profundidad monocular, segmentación, detección y clasificación. Su relevancia actual radica en que ofrece kernels acelerados para arquitecturas vampiro modernas (Blackwell sm_100 y sm_120) sin necesidad de compilación local, incluyendo implementaciones propias de atención flash, convoluciones fusionadas y bloques de LayerNorm.

Los artefactos se compilan en su mayoría con CUDA 12.8, aunque algunas librerías (`fvm_conv`, `igevpp`, `mocha`) incorporan builds con CUDA 13.0. El código propio es Apache-2.0; los binarios compilados contra cabeceras CUTLASS v4.7.1 heredan BSD-3-Clause.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de kernels CUDA precompilados (no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (artefactos binarios CUDA; no se distribuyen pesos cuantizados) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | per-library: Apache-2.0 para el código propio y Apache-2.0 AND BSD-3-Clause cuando se compila contra CUTLASS v4.7.1 |
| Formato de pesos | Ficheros CUDA precompilados por librería, build y arquitectura, con verificación SHA-256 mediante `manifest.toml` |
| Tamano del repositorio | 1,0 GB |
| Versiones de CUDA | 12.8 (mayoría) y 13.0 (`fvm_conv`, `igevpp`, `mocha`) |
| Arquitecturas GPU objetivo | sm_80, sm_86, sm_89, sm_90, sm_100, sm_120, compute_80 |
| Libreria | kernels |

## Arquitectura y entrenamiento
No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, tokens, RLHF ni DPO. El repositorio agrupa extensiones CUDA especializadas por librería. Entre las destacadas:

- `cfs`: kernels del transformer de disparidad C-FoundationStereo-S (`tao_qkv`, `tao_post`), derivados del fork FoundationStereo-cfs (commit c5adca8).
- `crestereo`: ruta rápida de CREStereo, con `agcl_corr` y un nuevo operador `flow_pack`.
- `cudnn_hacc`: wrapper ctypes de la API backend de cuDNN 9 para convoluciones con acumulación en fp16.
- `cutlass_conv`: forks de RAFT-Stereo e IGEV compilados contra CUTLASS v4.7.1.
- `deform_conv`: convolución deformable modulada fusionada (implicit GEMM, WMMA), con la misma matemática que `modulated_deform_conv` de mmdetection tal y como la usa AANet.
- `dpt_fused`: kernels fusionados de profundidad monocular (`mfs_fused.cu`, `mono_kernels.cu`).
- `fastbb`: kernels de backbone, incluyendo atención flash para `head_dim` 64, normalización de instancia NHWC, RoPE in-place de q/k de DINOv3, LayerNorm/depthwise/GELU-gate de Restormer y atención flash de DINOv2 con esquema online-softmax; además, `win_rpe_attn` de un fork de NMRF.
- `ffs_cutlass`: kernels fusionados de Fast-FoundationStereo.
- `fs` y `fs_cutlass`: kernels de FoundationStereo, propios a partir de los kernels de RAFT/IGEV, sin código de NVIDIA.
- `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `fvm_seg`: kernels de fast-vision-models para convolución fusionada, capas extra, MBConv, r3 y segmentación (`msda_self_h`, `ln_gather_h`, `gather_add_ln_h`).
- `hitnet` y `hitnet_conv`: kernels de HITNet (inicialización de coste por nivel y argmin, SAD por tile, SAD de refinamiento warp, primera convolución y transposición de la cabeza de características).
- `igev` e `igevpp`: kernels para capas de la familia IGEV, incluyendo `defom_lookup`, códigos de activación SiLU/GELU y `geo_lookup8`.
- `mocha`: `lstm_gates` de MoCha-Stereo.
- `mvsanywhere`: volumen de coste fusionado y pooling de stem.

Cada artefacto incluye en su `manifest.toml` la toolkit y el compilador de host utilizados en la compilación, lo que facilita la trazabilidad y la reproducibilidad.

## Capacidades
- Ejecución acelerada en GPU de operadores de visión artificial: convoluciones (estándar, MBConv, deformables, fusionadas), atención flash, normalización, RoPE y operadores de estimación de disparidad/profundidad.
- Cobertura de disparidad estereoscópica con implementaciones para FoundationStereo, CREStereo, RAFT-Stereo, IGEV/IGEV++, HITNet, MVSAnywhere, MoCha-Stereo y DEFOM-Stereo.
- Cobertura de profundidad monocular (DPT), segmentación (fast-vision-models), clasificación, detección y backbones tipo restormer, DINOv2 y DINOv3.
- Verificación de integridad de cada binario mediante SHA-256 desde el `manifest.toml`.
- Descarga bajo demanda: la librería fastforks resuelve el artefacto adecuado según la build y la arquitectura de GPU detectada.
- Acumulación fp16 opcional en convoluciones vía la API backend de cuDNN 9 (`cudnn_hacc`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multimodal.

## Casos de uso
- Estimación de disparidad estereoscópica en tiempo real: usar `fs`, `fs_cutlass`, `cfs`, `crestereo`, `igev`, `hitnet` y `mvsanywhere` directamente desde fastforks sin recompilar, útil en pipelines de robótica o conducción.
- Profundidad monocular en producción: `dpt_fused` acelera redes DPT para generación de mapas de profundidad en streaming, reduciendo kernel launch overhead al fusionar operadores.
- Segmentación eficiente en modelos de visión: `fvm_seg` proporciona kernels `msda_self_h`, `ln_gather_h` y `gather_add_ln_h` para backbones de segmentación con atención.
- Backbones de clasificación acelerados: `fvm_conv`, `fvm_mb`, `fvm_r3` y `fvm_extra` cubren convoluciones, MBConv y capas residuales en clasificación de imágenes.
- Demostración y evaluación en estaciones con GPU reciente: los binarios incluyen sm_100 y sm_120, lo que permite usar Blackwell sin compilar localmente con nvcc.
- Despliegue en entornos aislados: la verificación SHA-256 contra `manifest.toml` permite adoptar los artefactos en infraestructuras con controles de integridad estrictos.
- Aprovechamiento de cuDNN 9 en fp16: `cudnn_hacc` permite convoluciones con acumulación fp16 a través de la librería cuDNN que ya distribuye PyTorch, sin dependencias adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no aporta cifras de latencia, throughput ni comparativas numéricas con otros backends.

## Requisitos de hardware
- GPU compatibles: cualquier GPU con compute capability 8.0 o superior (A100 sm_80, RTX 30xx sm_86, RTX 40xx sm_89, H100 sm_90, B100/B200 sm_100, RTX 50xx sm_120) y, en su defecto, `compute_80` como fallback JIT.
- VRAM: no aplica como requisito fijo; depende del modelo de visión sobre el que se ejecuten los kernels. No se dispone de estimaciones publicadas.
- Arquitecturas no soportadas: sm_75 (Turing), sm_70 (Volta) o anteriores no aparecen en la matriz de `targets` del repositorio.
- Versión de CUDA: los binarios se compilan con CUDA 12.8 (o 13.0 en algunas librerías); se requiere una toolkit y driver compatibles para cargarlos.
- Opciones de despliegue: la librería fastforks con `mode="kernels"` descarga y valida los artefactos automáticamente; su uso con vLLM, llama.cpp, Ollama o TGI no aplica porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. `fastforks/kernels` no es un modelo entrenado, sino un repositorio de kernels CUDA; no existen alternativas equivalentes documentadas en la información proporcionada con las que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias
- No es un modelo de IA: no se le puede pedir generación de texto, razonamiento ni capacidades conversacionales.
- Dependencia estricta de la versión de CUDA y de la toolkit usada en cada build; un driver o runtime incompatible puede impedir la carga del artefacto.
- Solo cubre arquitecturas sm_80 en adelante; GPUs Turing o anteriores no están soportadas.
- Algunos builds combinan código Apache-2.0 con CUTLASS (BSD-3-Clause); es necesario respetar ambas licencias en la redistribución. El usuario debe revisar `THIRD_PARTY_NOTICES.md` antes de integrar los binarios en productos comerciales.
- La licencia declarada es `per-library`, no uniforme; conviene verificar la licencia específica de cada librería consumida.
- Los artefactos solo se pueden cargar a través de fastforks; no se documenta un formato de uso independiente fuera de esa librería.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria pública ni evidencia externa de su estabilidad.
- No hay benchmarks publicados que permitan estimar el rendimiento real de los kernels frente a implementaciones de referencia (PyTorch nativo, TensorRT, etc.).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/fastforks/kernels
- Librería fastforks (GitHub): https://github.com/kleinicke/fastforks
- Repositorio relacionado con fast-vision-models (referenciado en los builds): no disponible en la información proporcionada.
- Repositorios fork referenciados: FoundationStereo, CREStereo, RAFT-Stereo, IGEV, HITNet, MVSAnywhere, MoCha-Stereo, DEFOM-Stereo, NMRF, WAFT-Stereo, Restormer, DINOv2, DINOv3, AANet; no se proporcionan URLs directas en la información disponible.
