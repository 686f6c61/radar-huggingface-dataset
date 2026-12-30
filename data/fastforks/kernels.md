# fastforks/kernels

## Resumen

fastforks/kernels es un repositorio de Hugging Face que distribuye kernels CUDA precompilados para los backends `mode="kernels"` de la librería fastforks, desarrollada por el autor kleinicke. No es un modelo de IA propiamente dicho, sino un paquete de artefactos binarios: un fichero por librería, build y arquitectura de GPU, que fastforks descarga bajo demanda.

El repositorio resuelve un problema operativo concreto: evitar que el usuario tenga que compilar kernels CUDA personalizados en su entorno, lo que requiere toolchains de CUDA y compatibilidad estricta entre versión del compilador y arquitectura objetivo (sm_75, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y compute_80). Cada artefacto se verifica contra un SHA-256 declarado en el `manifest.toml` de la librería antes de cargarse, de modo que no se ejecuta nada sin esa comprobación de integridad.

El repositorio ocupa 1,9 GB y contiene aceleraciones para un amplio conjunto de operadores de visión por computador: estéreo y profundidad (Fast-ACVNet, CFNet, CREStereo, FoundationStereo, DepthSplat, RAFT-Stereo, monoculares), segmentación (BiRefNet, Cellpose-SAM), detección y pose (RT-DETR, D-FINE, NMS exacto), seguimiento (CoTracker3), descriptores locales (ALIKED), atención (DAT, channel attention, Cellpose-SAM) y utilidades de remuestreo compatible con OpenCV. Es relevante ahora porque permite ejecutar pipelines de visión con kernels fusionados sin compilación local, con builds para CUDA 12.8 y CUDA 13.0 y cobertura de GPUs desde Turing hasta Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (paquete de kernels CUDA precompilados para la libreria fastforks) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los kernels operan sobre los datos de los modelos que aceleran; el README menciona kernels en float32 en `aliked_stem`) |
| Idiomas soportados | no disponibles |
| Licencia | per-library: codigo de kernels Apache-2.0; builds con cabeceras CUTLASS (hasta v0.5.1) incluyen codigo BSD-3-Clause |
| Formato de pesos | no disponible (artefactos binarios CUDA; un fichero por libreria, build y arquitectura) |

Datos adicionales del repositorio: ID `fastforks/kernels`, autor `fastforks`, libreria `fastforks`, 856 descargas, 0 likes, tamano del repo 1,9 GB, creado el 2026-10-28 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. El contenido son extensiones CUDA compiladas que implementan versiones fusionadas de operadores usados por redes de visión. El README documenta cada librería con su identificador de build, la version de CUDA (12.8 y 13.0), los targets SASS y PTX (`sm_75`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y `compute_80`) y el codigo del que deriva.

Ejemplos representativos de la tabla del README: `acv_volume` (FastForks weighted sampled concatenation para Fast-ACVNet estéreo), `affine_silu` (secuencia afín y SiLU del decoder de Sapiens), `aliked_sddh` y `aliked_stem` (parches SDDH, muestras deformables y stem fusionado en float32 de ALIKED-n16), `birefnet_ops` (convoluciones de `ipt_blk1` y proyección final de BiRefNet), `box_nms` (supresión no máxima voraz exacta sobre cajas de cara y pose presortadas), `cellpose_ops` (operandos de atención por posición relativa de Cellpose-SAM), `cfnet_volume` (volúmenes de coste de CFNet), `cfs` (kernels `tao_qkv` / `tao_post` del transformer de disparidad de su fork FoundationStereo-cfs, sin código de NVIDIA), `cotracker_corr` y `cotracker_window` (gather y correlación separable de la ventana de seguimiento de CoTracker3), `crestereo` (ruta rápida `agcl_corr`), `cv_resample` (remuestreo de imagen separable compatible con OpenCV), `dat_interaction` (interacciones de canal y espaciales de DAT), `deform_conv` (convolución deformable modulada fusionada con GEMM implícito y WMMA), `depthsplat_corr` (correlación bilineal plane-sweep de DepthSplat) y `detr_ops` (atención cruzada deformable de RT-DETR / D-FINE, paso de entrada bilineal exacto a Pillow y ROIAlign sobre niveles de pirámide al estilo de torchvision).

El mecanismo de integridad es parte del diseño: fastforks descarga cada fichero bajo demanda y lo valida contra el SHA-256 del `manifest.toml` de la librería correspondiente. El toolchain y el compilador de host de cada build quedan registrados en su manifiesto, lo que permite auditar con qué se compiló cada binario.

## Capacidades

- Aceleración de kernels CUDA para operadores de visión por computador: coste estéreo, correlación, muestreo bilineal, convoluciones deformables, NMS.
- Aceleración de atención: atención cruzada deformable (RT-DETR/D-FINE), atención por posición relativa (Cellpose-SAM), atención de canal (DAT).
- Segmentación de imagen y de células mediante los kernels de BiRefNet y Cellpose-SAM.
- Seguimiento de puntos y correlación temporal con los kernels de CoTracker3.
- Extracción de descriptores locales con los kernels de ALIKED.
- Profundidad monocular y estéreo con los kernels de RAFT-Stereo, CFNet, CREStereo, FoundationStereo, DepthSplat y el fork de profundidad monocular.
- Utilidades de preprocesado compatibles con OpenCV (remuestreo separable).
- Verificación de integridad por SHA-256 de cada artefacto antes de su carga.
- Cobertura multiarquitectura mediante SASS específico y PTX `compute_80`.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- **Estéreo y profundidad en producción**: desplegar pipelines de Fast-ACVNet, CFNet, CREStereo, FoundationStereo o DepthSplat usando los kernels `acv_volume`, `cfnet_volume`, `crestereo`, `cfs` y `depthsplat_corr` sin compilar CUDA en el servidor de inferencia, evitando dependencias de toolchain y reduciendo el tiempo de arranque del contenedor.
- **Segmentación de imagen y biología celular**: usar `birefnet_ops` y `cellpose_ops` para carga y segmentación de imágenes y de células respectivamente, con operandos de atención fusionados que ahorran lanzamientos de kernel y tráfico de memoria intermedio.
- **Detección de objetos y matting de cajas**: integrar `detr_ops` (atención cruzada deformable, ROIAlign) y `box_nms` en modelos tipo RT-DETR / D-FINE o en pipelines de detección de caras y poses con supresión de cajas exacta sobre predicciones presortadas.
- **Seguimiento de puntos en vídeo**: emplear `cotracker_corr` y `cotracker_window` para el gather de ventana y la interpolación de correlación separable de CoTracker3 en tareas de seguimiento a lo largo del tiempo.
- **Extracción de características locales para SLAM o emparejamiento**: utilizar `aliked_stem` y `aliked_sddh` para calcular mapas de descriptores normalizados y muestras deformables de ALIKED con el stem fusionado en float32.
- **Preprocesado de imagen en pipelines de visión**: usar `cv_resample` para remuestreo separable con semántica compatible con OpenCV, útil cuando se migra código de OpenCV a GPU manteniendo resultados equivalentes.
- **Distribución interna air-gapped**: alojar el repositorio en un espejo privado y dejar que fastforks descargue y verifique los kernels contra el `manifest.toml`, garantizando reproducibilidad y trazabilidad del binario cargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README no incluye cifras de latencia, throughput ni speedup frente a implementaciones de referencia; solo documenta librerías, builds, versiones de CUDA, targets y procedencia del código.

## Requisitos de hardware

- GPU con arquitectura compatible con alguno de los targets SASS: Turing (`sm_75`), Ampere (`sm_80`, `sm_86`), Ada (`sm_89`), Hopper (`sm_90`), Blackwell (`sm_100`, `sm_120`) o, en su defecto, PTX `compute_80` para compilación JIT en tiempo de carga.
- VRAM estimada: no disponible en el README; depende del modelo de visión que consuma cada kernel. Los kernels en sí son extensiones de bajo consumo y el peso de 1,9 GB del repo corresponde a todos los builds agregados, no a la memoria residente en ejecución.
- GPUs recomendadas: cualquier tarjeta cubierta por los targets anteriores. Las builds `sm_75` cubren T4 y GTX 16xx; `sm_86` cubre RTX 30xx; `sm_89` cubre RTX 40xx; `sm_90` cubre H100 y H200; `sm_100` y `sm_120` cubren Blackwell. No se documentan recomendaciones específicas por modelo.
- Cabe en GPU de consumidor: sí, al menos RTX 30xx y RTX 40xx (`sm_86` y `sm_89` están entre los targets de todos los kernels listados).
- Herramientas de despliegue: la librería fastforks con `mode="kernels"` es la vía de carga prevista. El README no menciona vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un paquete de kernels de visión.
- Requiere CUDA 12.8 o CUDA 13.0 según el build seleccionado; cada build declara su toolchain y compilador de host en el manifiesto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se describen en la información proporcionada alternativas equivalentes a este repositorio de kernels; los paquetes comparables serían compilaciones propias con nvcc/CUTLASS o librerías como FlashAttention o torchvision, pero no hay datos en la fuente para construir la comparación.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no debe evaluarse como tal ni existe pipeline de inferencia asociado.
- Licencia `per-library`: el código propio de kernels es Apache-2.0, pero los builds con cabeceras CUTLASS (hasta v0.5.1) incorporan código BSD-3-Clause sujeto a sus propios términos, recogidos en `THIRD_PARTY_NOTICES.md`. Es necesario revisar los avisos de terceros antes de redistribuir.
- Varias librerías derivan de implementaciones externas con su propia licencia (por ejemplo ALIKED BSD-3-Clause, BiRefNet MIT); el uso comercial hereda esas condiciones.
- Dependencia fuerte de la arquitectura y de la versión de CUDA: un build compilado para CUDA 12.8 no es intercambiable sin más con CUDA 13.0, y la falta de un target SASS adecuado obliga a compilar PTX `compute_80` por JIT, con penalización en el primer arranque.
- Riesgo de incompatibilidad con controladores CUDA antiguos o con compiladores de host distintos de los documentados en el manifiesto.
- El repositorio pesa 1,9 GB; la descarga bajo demanda mitiga el coste, pero exige conectividad y almacenamiento local.
- No se documentan benchmarks ni verificaciones funcionales frente a las implementaciones de referencia en el material disponible; la equivalencia numérica es una afirmación del autor que debe validarse en el caso de uso concreto.
- No hay datos de sesgos, idiomas ni alucinación porque no aplica a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/kernels
- Repositorio GitHub de fastforks: https://github.com/kleinicke/fastforks
