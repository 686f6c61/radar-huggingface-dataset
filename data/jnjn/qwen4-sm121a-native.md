# jnjn/qwen4-sm121a-native

## Resumen

Este repositorio no contiene un modelo entrenado, sino un conjunto de parches y documentación técnica para habilitar la inferencia nativa de Qwen4-35B-A3B con caché KV en formato NVFP4 sobre una NVIDIA DGX Spark (GB10, compute capability 12.1 / SM121a). El autor, jnjn, publica en Hugging Face un espejo del repositorio canónico alojado en GitHub, que documenta paso a paso cómo cerrar dos brechas de compatibilidad: la ausencia de registro de SM121a en el módulo experimental `cake_qsa_nvfp4` de FlashInfer y el bloqueo explícito de las puertas de capacidad de vLLM para NVFP4 QSA en arquitecturas SM12x.

El modelo objeto de la habilitación es Qwen4-35B-A3B, una variante MoE con atención QSA (Qwen Sparse Attention) y decodificación especulativa MTP. El trabajo permite ejecutar el modelo con caché KV cuantizada en NVFP4 en una instalación nativa de vLLM + FlashInfer (sin Docker ni wheels parcheados), logrando unos 14,5 GiB de caché KV y encaje automático de la ventana completa de 1M de tokens en un único nodo GB10.

La relevancia es práctica: hasta la fecha, la configuración funcional para GB10 se distribuía solo como imagen Docker con dos parches, y este repositorio documenta la ruta nativa equivalente, incluyendo verificación SHA-256 de las fuentes CUDA restauradas y un procedimiento de reaplicación tras actualizaciones de paquetes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA (Qwen Sparse Attention) y decodificación especulativa MTP; el repositorio documenta la habilitación de inferencia, no la arquitectura completa |
| Parámetros totales | 35B (según la nomenclatura Qwen4-35B-A3B) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | 1M tokens (ventana completa con encaje automático en GB10) |
| Tipos de cuantización | NVFP4 para caché KV; índice KV en FP8; pesos en el formato original del modelo (no especificado en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene parches Python, fuentes CUDA y documentación, no pesos) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de Qwen4-35B-A3B ni la composición de su dataset. Lo que documenta es la capa de inferencia: atención QSA con kernels NVFP4 experimentales (`cake_qsa_nvfp4`) en FlashInfer, decodificación especulativa MTP con 2 tokens e index sharing, y caché KV en NVFP4 con índice en FP8. La innovación técnica del repositorio consiste en registrar compute capability (12, 1) como `sm_121a` en el módulo CAKE, recompilar cuatro bibliotecas nativas (decode, decode_whole_tile, decode_coop, merge) con `-gencode=arch=compute_121a,code=sm_121a` y `min_cuda=12.9`, y redirigir la ruta de atención dispersa paginada al backend `cake` en SM12x en lugar del kernel por defecto, que rechaza major > 9.

Las dos ediciones en vLLM son mínimas y están marcadas con `[qwen4-spark-sm121a]`: ampliar la puerta de capacidad de `(8, 9, 10)` a `(8, 9, 10, 12)` en `vllm/models/qwen4_exp/nvidia/qsa.py` y enrutar `qsa_sparse_paged_attention` a `backend="cake"` en `vllm/models/qwen4_exp/nvidia/ops/qsa_nvfp4.py`. Las puertas `is_device_capability_family(100)` se dejan intactas deliberadamente porque los kernels PrimTS son exclusivos de la familia SM100 (tcgen05) y en GB10 deben saltarse.

## Capacidades

- Inferencia de Qwen4-35B-A3B con caché KV en NVFP4 sobre GB10 (SM121a) en vLLM nativo, sin Docker.
- Decodificación especulativa MTP con 2 tokens e index sharing.
- Atención dispersa QSA con kernels CAKE compilados de forma nativa para `sm_121a`.
- Ventana de contexto completa de 1M tokens con encaje automático en un único nodo GB10.
- Verificación criptográfica de fuentes CUDA restauradas mediante SHA-256 contra `build.json`.
- Procedimiento idempotente y fail-closed de aplicación de parches (`patch_sm121.py` con `--check-only`).
- Recuperación documentada tras actualizaciones de vLLM o FlashInfer.
- No se documentan en el repositorio capacidades de tool calling, agentes, visión o audio del modelo subyacente.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en DGX Spark con vLLM nativo: permite ejecutar el modelo con `--kv-cache-dtype nvfp4` en una venv local sin depender de la imagen Docker de MhaWay/Qwen4-Hybrid-Spark, manteniendo MTP y la ventana de 1M tokens.
- Reproducción de configuraciones de inferencia en hardware GB10: el repositorio sirve como receta verificable (SHA-256, `--check-only`, smoke test JIT) para equipos que necesiten validar que su instalación coincide con la configuración de referencia.
- Recuperación tras actualizaciones de paquetes: el procedimiento de reaplicación (refetch de `csrc/`, parche SM121a, ediciones de puertas vLLM, smoke test, reinicio con `daemon-reload`) está pensado para entornos de producción que actualizan vLLM o FlashInfer con frecuencia.
- Investigación en cuantización de caché KV: el repositorio documenta el comportamiento de NVFP4 frente a FP8 en atención QSA sobre SM12x, útil para estudiar el impacto en memoria y latencia.
- Servicio systemd persistente: la unidad `vllm-qwen4.service` con `--kv-cache-dtype nvfp4` sirve como plantilla para desplegar el modelo como servicio en un nodo GB10.
- Base para portar la habilitación a otras arquitecturas SM12x: los parches y las ediciones de puertas son un punto de partida documentado para adaptar CAKE NVFP4 a otras GPUs de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente reporta métricas operativas: ~14,5 GiB de caché KV, compilación de los 4 módulos `sm_121a` en ~50 s con CUDA 13.5, 8/8 comprobaciones de verificación superadas y encaje automático de la ventana de 1M tokens.

## Requisitos de hardware

- GPU: NVIDIA DGX Spark con GB10 (compute capability 12.1 / SM121a); el repositorio está específicamente orientado a esta plataforma.
- VRAM: no se especifica el total consumido; se reportan ~14,5 GiB de caché KV con NVFP4 y contexto de 1M tokens.
- Toolkit: CUDA 13.5 (compilación nativa de `sm_121a`, `min_cuda=12.9`).
- Software: vLLM `0.35.0rc1.dev318+g281bfa5e3`, FlashInfer `0.7.6.post1`, servicio systemd `vllm-qwen4.service`.
- Despliegue: instalación nativa en venv (`~/vllm`), sin Docker; alternativa documentada en la imagen Docker de MhaWay/Qwen4-Hybrid-Spark.
- Otras GPUs: no se documenta compatibilidad con A100, H100 ni RTX 4090; las puertas PrimTS son exclusivas de SM100 y los kernels CAKE se compilan para `sm_121a`.

## Comparativa con modelos similares

| Aspecto | Este repositorio (jnjn/qwen4-sm121a-native) | MhaWay/Qwen4-Hybrid-Spark | vLLM upstream (sin parches) |
|---|---|---|---|
| Tipo de artefacto | Parches + documentación (espejo de GitHub) | Imagen Docker con dos parches | Framework de inferencia |
| Soporte SM121a | Sí, nativo | Sí, vía Docker | No (falla al cargar NVFP4 QSA) |
| Caché KV NVFP4 en GB10 | Sí | Sí | No (bloqueado por puertas de capacidad) |
| Requiere Docker | No | Sí | No aplica |
| Licencia | Apache-2.0 | Apache-2.0 (según el repositorio) | Apache-2.0 |
| Verificación SHA-256 de fuentes | Sí (8/8) | No documentado | No aplica |

## Limitaciones y advertencias

- El soporte SM121a es experimental según el propio repositorio; no está certificado por NVIDIA ni por FlashInfer.
- El wheel de FlashInfer no incluye las fuentes CUDA de `cake_qsa_nvfp4`; es necesario restaurarlas manualmente desde el tag upstream y verificar sus SHA-256.
- Los parches viven en `site-packages` y se pierden con cada actualización de vLLM o FlashInfer; es obligatorio reaplicarlos.
- Las ediciones de las puertas de capacidad de vLLM son locales y no forman parte del proyecto upstream, por lo que pueden romperse con cambios futuros.
- Los kernels PrimTS (tcgen05) no están disponibles en GB10 y se saltan; la ruta paginada depende del backend `cake`.
- Tras editar la unidad systemd es imprescindible ejecutar `systemctl daemon-reload` antes de reiniciar; el repositorio advierte de que se ha tropezado dos veces con este problema.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo subyacente en la información disponible.
- La licencia Apache-2.0 se aplica al repositorio de parches; la licencia de los pesos de Qwen4-35B-A3B no se especifica en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jnjn/qwen4-sm121a-native
- Repositorio canónico en GitHub: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Repositorio upstream de referencia (Docker + parches): https://github.com/MhaWay/Qwen4-Hybrid-Spark
