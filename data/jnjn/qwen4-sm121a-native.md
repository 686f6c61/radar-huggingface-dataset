# jnjn/qwen4-sm121a-native

## Resumen

`jnjn/qwen4-sm121a-native` es un repositorio de espejo en Hugging Face que documenta y distribuye una guía de habilitación nativa de vLLM para el modelo Qwen4-35B-A3B (variante MoE de 35.000 millones de parámetros totales, con aproximadamente 3.000 millones activos) en hardware NVIDIA DGX Spark con GPU GB10 (compute capability 12.1 / SM121a). El trabajo principal consiste en hacer funcionar una caché KV cuantizada en NVFP4 con atención QSA (sparse attention) sobre vLLM y FlashInfer instalados de forma nativa, sin Docker ni ruedas parcheadas.

El repositorio no contiene los pesos del modelo, sino la documentación del proceso de habilitación, el plugin `qwen4-dflash-plugin` para decodificación especulativa con el modelo borrador DFlash2, y los enlaces a los dos modelos derivados que sí contienen pesos: `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4` (modelo principal) y `jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim` (borrador para decodificación especulativa). Es relevante porque documenta cómo superar dos bloqueos técnicos concretos —el registro de SM121a en los kernels `cake_qsa_nvfp4` de FlashInfer y el filtrado por compute capability en vLLM— para ejecutar un modelo MoE grande con cuantización FP4 de 4 bits en un dispositivo de escritorio de NVIDIA.

La licencia es Apache 2.0 y el foco está claramente en el despliegue en producción sobre GB10, no en el entrenamiento ni en la publicación de benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atención QSA (sparse attention) |
| Parametros totales | 35B (según nomenclatura del modelo Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura del modelo Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y caché KV); BF16 para capas GDN; salida `out_proj` en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de documentación y plugin; los pesos están en los repos derivados) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La atención utiliza el mecanismo QSA (sparse attention) de Qwen4, y el repositorio menciona capas GDN (probablemente Gated DeltaNet o similar) que se mantienen en BF16 mientras el resto se cuantiza en NVFP4. La cuantización NVFP4 se aplica tanto a los pesos como a la caché KV, lo que reduce de forma significativa la huella de memoria durante la inferencia.

El repositorio documenta el proceso de habilitación técnica, no el entrenamiento del modelo. Los puntos clave son: (1) restaurar los 14 ficheros `.cu` y `cake_ffi_checks.h` que faltan en la rueda de FlashInfer (verificados por SHA-256 contra el `build.json` de la propia rueda); (2) aplicar el parche `patch_sm121.py` para registrar `(12, 1)` como `sm_121a` en `ARCH_BY_CAPABILITY`, `ARCHES`, `DECODE_THREADS`, `DECODE_CTAS_PER_SM` y las listas de arquitecturas, generando 4 bibliotecas nativas con `-gencode=arch=compute_121a,code=sm_121a` y `min_cuda=12.9`; (3) compilar en JIT los 4 módulos `sm_121a` con CUDA 13.5; y (4) instalar el plugin `qwen4-dflash-plugin`, que registra la arquitectura `DFlash2DraftModelVocaTrimJ` con remapeo de vocabulario (`d2t`), inyecta taps de estado oculto en las capas `[19, 23, 27, 31, 35]` y añade una entrada a la lista blanca de configuración de vLLM para el método especulativo `dflash`.

La decodificación especulativa se realiza con el modelo borrador `Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim`, que es una variante NVFP4 con vocabulario recortado del `RadixArk/Qwen4-35B-A3B-Dflash2`.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas del modelo Qwen4 original).
- Decodificación especulativa mediante el borrador DFlash2 con remapeo de vocabulario (`d2t`) y taps de estado oculto en cinco capas del modelo objetivo.
- Caché KV cuantizada en NVFP4 para reducir memoria y aumentar el throughput en GB10.
- Atención sparse QSA con kernels NVFP4 `cake_qsa_nvfp4` compilados para SM121a.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende de las capacidades del modelo base Qwen4-35B-A3B, no documentadas aquí).
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en un DGX Spark (GB10) con vLLM nativo: el repositorio permite ejecutar el modelo con caché KV en NVFP4 sin Docker ni ruedas parcheadas, usando el servicio systemd `vllm-qwen4.service` con `--model` apuntando al modelo principal y `--speculative-config` al borrador DFlash2.
- Inferencia de bajo consumo de memoria en hardware de escritorio NVIDIA: la combinación de pesos NVFP4, caché KV NVFP4 y capas GDN en BF16 reduce la huella de VRAM lo suficiente para caber en una GPU GB10, algo inviable con el modelo en BF16 completo.
- Aceleración de la generación mediante decodificación especulativa: el borrador DFlash2 con vocabulario recortado y taps de estado oculto en las capas 19, 23, 27, 31 y 35 permite predecir varios tokens por paso y validarlos contra el modelo objetivo.
- Reproducción de entornos de investigación: el repositorio documenta versiones exactas (vLLM `0.35.0rc1.dev438+g3b3ffc977`, FlashInfer `0.7.6.post1`, CUDA 13.5) y verificaciones SHA-256, lo que facilita reproducir el entorno en otras máquinas GB10.
- Integración en pipelines de CI/CD para validar kernels SM121a: el script `patch_sm121.py` es Python plano, fail-closed, con comprobaciones de anclas y SHA-256, y admite `--check-only` con 8/8 comprobaciones, lo que permite usarlo como test de regresión en integración continua.
- Base para portar la habilitación a otras GPUs SM12x: las ediciones de compuerta de capacidad en vLLM y el registro de `sm_121a` en FlashInfer sirven de referencia para habilitar NVFP4 QSA en futuras GPU con compute capability 12.x.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio está orientado a NVIDIA DGX Spark con GPU GB10, que dispone de memoria unificada. La cuantización NVFP4 de pesos y caché KV reduce la huella frente a BF16, pero no se publican cifras concretas.
- GPU recomendadas: NVIDIA DGX Spark / GB10 (compute capability 12.1, SM121a). El repositorio menciona explícitamente que las compuertas de vLLM cubren major 8/9/10 y que la ruta NVFP4 QSA se enruta a Triton para device capability >= 110.
- GPU consumer: no disponible; el foco es GB10, no se documenta compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: vLLM nativo (versión nightly `0.35.0rc1.dev438+g3b3ffc977` o superior), FlashInfer `0.7.6.post1`, CUDA 13.5, plugin `qwen4-dflash-plugin` instalado con `pip install -e plugin/`, servicio systemd `vllm-qwen4.service`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se menciona que la compilación JIT de los 4 módulos `sm_121a` tarda aproximadamente 50 segundos y que los artefactos se cachean en `~/.cache/flashinfer/0.7.6.post1/121a/cached_ops/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jnjn/qwen4-sm121a-native (este repo) | 35B totales / ~3B activos (Qwen4-35B-A3B) | no disponible | Apache 2.0 | Hugging Face (espejo) y GitHub |
| MhaWay/Qwen4-Hybrid-Spark | 35B totales / ~3B activos (Qwen4-35B-A3B) | no disponible | no disponible | GitHub (imagen Docker con dos parches) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (modelo borrador) | no disponible | no disponible | Hugging Face |

La diferencia principal frente a `MhaWay/Qwen4-Hybrid-Spark` es el método de distribución: este último empaqueta la configuración NVFP4-KV + DFlash2 en una imagen Docker con dos parches, mientras que `jnjn/qwen4-sm121a-native` lo hace sobre un entorno virtual nativo (`~/vllm`) sin Docker ni ruedas parcheadas. Frente al borrador original `RadixArk/Qwen4-35B-A3B-Dflash2`, la variante de `jnjn` añade cuantización NVFP4, recorte de vocabulario y soporte para vLLM.

## Limitaciones y advertencias

- El repositorio es un espejo de documentación y plugin; no contiene los pesos del modelo. Para usarlo hay que descargar `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4` y `jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim` por separado.
- Requiere versiones muy concretas y recientes: vLLM nightly `0.35.0rc1.dev438+g3b3ffc977` o superior, FlashInfer `0.7.6.post1`, CUDA 13.5. Las versiones anteriores (como `dev318`) necesitan aplicar las dos ediciones de compuerta de capacidad manualmente; las nightlies recientes ya las cubren de forma nativa.
- La rueda de FlashInfer no incluye los ficheros `.cu` de `cake_qsa_nvfp4`; hay que restaurarlos desde el tag `v0.7.6.post1` de upstream y verificar sus SHA-256 contra el `build.json` de la rueda. Sin este paso, el JIT y el script de parche fallan.
- El parche `patch_sm121.py` genera bibliotecas con `-gencode=arch=compute_121a,code=sm_121a` y `min_cuda=12.9`, por lo que no funciona en GPUs con compute capability inferior.
- El modelo está orientado exclusivamente a GB10 / SM121a; no se documenta compatibilidad con otras GPU (A100, H100, RTX 4090, etc.).
- No se publican benchmarks, longitud de contexto, idiomas soportados ni datos de entrenamiento del modelo base en la información disponible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias (vLLM nightly, FlashInfer, CUDA 13.5) tienen sus propias licencias y condiciones que deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08, por lo que no hay historial de uso comunitario ni validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jnjn/qwen4-sm121a-native
- Fuente canónica en GitHub: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo principal derivado: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio de referencia con Docker y parches: https://github.com/MhaWay/Qwen4-Hybrid-Spark
- Modelo borrador original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
