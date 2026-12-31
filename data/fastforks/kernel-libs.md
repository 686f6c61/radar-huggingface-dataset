# fastforks/kernel-libs

## Resumen

`fastforks/kernel-libs` no es un modelo de lenguaje, sino un repositorio de librerías de kernels precompilados para GPU publicado por el proyecto fastforks en Hugging Face. Contiene binarios de los backends `mode="kernels"` de la librería fastforks, compilados para NVIDIA (CUDA) y AMD (ROCm/HIP sobre Linux x86-64), con un fichero por librería, build y arquitectura de GPU.

El propósito es evitar la compilación en tiempo de instalación: fastforks descarga bajo demanda el binario correspondiente a la GPU detectada y verifica su integridad contra el hash SHA-256 declarado en el manifiesto de la librería, de modo que nada se carga sin esa comprobación. El repositorio ocupa 2,0 GB y agrupa operadores especializados para tareas de visión por computador (estereomatching, segmentación, detección de puntos clave, atención relativa de Cellpose-SAM) y utilidades como NMS de cajas.

Es relevante ahora porque el ecosistema de inferencia en producción depende cada vez más de kernels fusionados específicos por arquitectura; distribuir binarios precompilados con manifiesto y verificación criptográfica reduce el tiempo de despliegue y elimina la dependencia de toolchains CUDA/HIP completas en el host. El proyecto se actualizó por última vez el 31 de diciembre de 2026 y acumula 877 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de kernels GPU precompilados, no un modelo neuronal) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (binarios compilados nativos CUDA/HIP) |
| Idiomas soportados | No disponible |
| Licencia | `other` / per-library: Apache-2.0 para el código de kernels propio; BSD-3-Clause para componentes CUTLASS (hasta v0.5.1) y para las matemáticas de ALIKED; MIT para porciones derivadas de BiRefNet |
| Formato de pesos | No aplica; se distribuyen binarios de kernel (uno por librería, build y arquitectura) con manifiesto y SHA-256 |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. El repositorio empaqueta kernels escritos para CUDA y para HIP/ROCm, con builds identificados por hash corto (por ejemplo `9665c94fdfba` para CUDA 12.8, `5e01d965dc8d` para HIP 7.17). Los targets CUDA declarados incluyen `sm_75`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y `compute_80`; los targets HIP incluyen `gfx1100`, `gfx11-generic` y `gfx12-generic`. Cada build registra en su manifiesto la versión del toolkit y del compilador de host empleados.

Entre las librerías incluidas figuran `acv_volume` (concatenación muestreada ponderada para estereomatching Fast-ACVNet), `affine_silu` (secuencia afín y SiLU del decodificador de Sapiens), `aliked_sddh` y `aliked_stem` (parches SDDH, muestreo deformable y bloque fusionado float32 de ALIKED), `birefnet_ops` (convoluciones `ipt_blk1` y proyección final de BiRefNet), `box_nms` (supresión no máxima voraz exacta sobre cajas ya ordenadas de cara y pose), `cellpose_ops` (operandos de atención por posición relativa de Cellpose-SAM) y `cfnet_volume` (volúmenes de coste de CFNet con las reglas de muestreo de `stereo_metal`). Algunas librerías presentan builds para CUDA 12.8, CUDA 13.0 y HIP 7.17, lo que indica soporte multi-toolkit.

## Capacidades

- Distribución de kernels GPU precompilados para NVIDIA (CUDA) y AMD (ROCm/HIP en Linux x86-64).
- Descarga bajo demanda desde fastforks según GPU y arquitectura detectadas.
- Verificación de integridad SHA-256 de cada binario contra el manifiesto antes de cargarlo.
- Operadores de visión: estereomatching (`acv_volume`, `cfnet_volume`), detección de puntos clave (`aliked_sddh`, `aliked_stem`), segmentación (`birefnet_ops`, `cellpose_ops`) y post-procesado (`box_nms`).
- Soporte de múltiples versiones de CUDA (12.8, 13.0) y HIP (7.17) en un mismo repositorio.
- No ofrece generación de texto, razonamiento, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de pipelines de visión por computador sin toolchain CUDA en el host: el entorno de producción descarga el binario de `birefnet_ops` o `cellpose_ops` correspondiente a la GPU y verifica su SHA-256, evitando instalar `nvcc` o compilar desde fuentes.
- Estereomatching en tiempo real: `acv_volume` y `cfnet_volume` proporcionan la construcción de volúmenes de coste optimizada para GPUs `sm_75` a `sm_120` o `gfx1100`, adecuada para sistemas de conducción o robótica con pares estéreo.
- Extracción de características locales para SLAM y reconstrucción 3D: `aliked_stem` y `aliked_sddh` fusionan el bloque inicial y el muestreo deformable de ALIKED, reduciendo lanzamientos de kernel en pipelines de emparejamiento de puntos clave.
- Segmentación biomédica: `cellpose_ops` implementa los operandos de atención por posición relativa de Cellpose-SAM, útil en flujos de segmentación celular sobre imágenes de microscopía.
- Post-procesado de detección de caras y poses: `box_nms` aplica supresión no máxima voraz exacta sobre cajas preordenadas, un cuello de botella habitual en pipelines de detección en tiempo real.
- Imágenes de gran formato con decodificadores tipo Sapiens: `affine_silu` fusiona la secuencia afín y SiLU del decodificador, reduciendo el coste de memoria intermedia en resolución alta.
- Portabilidad entre proveedores: los mismos operadores están disponibles para CUDA y para ROCm/HIP (`gfx1100`, `gfx11-generic`, `gfx12-generic`), lo que facilita migrar cargas de NVIDIA a AMD sin reescribir el código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con arquitectura `sm_75` (Turing) o superior: `sm_80` (A100), `sm_86` (RTX 30), `sm_89` (RTX 40 / L40), `sm_90` (H100), `sm_100` (Blackwell de centro de datos) y `sm_120` (Blackwell consumer). También se incluye `compute_80` como target PTX.
- GPU AMD con arquitectura `gfx1100` (Radeon RX 7900 / RDNA 3) y targets genéricos `gfx11-generic` y `gfx12-generic`; el soporte HIP está limitado a Linux x86-64.
- No se especifica VRAM mínima: al tratarse de librerías de kernels, el consumo depende del modelo de visión que los invoque, no del repositorio en sí. El tamaño del repositorio es de 2,0 GB, pero la descarga es por fichero individual.
- El repositorio está pensado para ser consumido por la librería fastforks (`mode="kernels"`), no para carga directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras comparativas frente a implementaciones de referencia.

## Comparativa con modelos similares

| Proyecto | Tipo | Targets GPU | Verificación de integridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/kernel-libs` | Kernels precompilados CUDA/HIP para visión | sm_75–sm_120, compute_80, gfx1100, gfx11-generic, gfx12-generic | SHA-256 por fichero en manifiesto | Apache-2.0 con componentes BSD-3-Clause y MIT | Hugging Face, 877 descargas |
| FlashAttention (repositorio de wheels) | Kernels de atención precompilados | Familias Ampere/Ada/Hopper | No documentado en la información disponible | BSD-3-Clause | PyPI y GitHub |
| xFormers | Librería de kernels de atención y bloques transformer | Ampere, Ada, Hopper | No aplica (compilación o wheels) | BSD-3-Clause | PyPI y GitHub |
| Triton (kernels precompilados) | Lenguaje y caché de kernels | NVIDIA y AMD | No aplica | MIT | PyPI y GitHub |

La comparación es aproximada: los tres alternativas cubren atención y bloques transformer, mientras que `fastforks/kernel-libs` se centra en operadores de visión (estereomatching, segmentación, puntos clave) y en un esquema de verificación SHA-256 explícito. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; cualquier ficha de modelo generativo es inaplicable.
- La licencia no es única: el código propio es Apache-2.0, pero algunas librerías incorporan código CUTLASS (BSD-3-Clause) en builds hasta v0.5.1 y matemáticas de ALIKED (BSD-3-Clause); `birefnet_ops` deriva de BiRefNet (MIT). Es obligatorio revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- El soporte HIP está restringido a Linux x86-64 y a un conjunto limitado de arquitecturas (`gfx1100`, `gfx11-generic`, `gfx12-generic`); no hay builds para Windows ni para GPUs AMD anteriores a RDNA 3.
- Los targets CUDA cubren desde `sm_75`, pero no se garantiza compatibilidad con GPUs anteriores (Volta o inferiores).
- No se publican idiomas ni casos de uso textuales: el repositorio no procesa lenguaje natural.
- No hay benchmarks ni métricas de latencia publicadas, por lo que el beneficio frente a compilar desde fuentes no está cuantificado en la información disponible.
- El repositorio depende de la librería fastforks para resolver la descarga y el manifiesto; los binarios no están pensados para carga manual.
- El número de likes es 0 y el proyecto tiene 877 descargas: la adopción es baja, con el riesgo de soporte y mantenimiento que ello implica.
- El campo `pipeline` no está disponible, lo que confirma que Hugging Face no lo indexa como modelo inferible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/kernel-libs
- Repositorio de la librería fastforks en GitHub: https://github.com/kleinicke/fastforks
