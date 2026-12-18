# Ho-Jin-93/NemoChonk-Nano-95B-A7B-Preview-oMLX-Compatible

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oMLX-Compatible es una conversión no oficial del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Ho-Jin-93 en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es un reempaquetado de pesos orientado a la compatibilidad con el runtime oMLX, que emplea el layout `mistral_large5`. El objetivo es permitir la carga del checkpoint original en oMLX sin re-cuantización ni pérdida de precisión.

El modelo base es un Mixture of Experts (MoE) de 95B parámetros totales con aproximadamente 7B activos por token, según indica su nombre. La conversión mantiene los pesos originales: los expertos enrutados conservan el formato MXFP4 (valores E2M1, escalas E8M0, grupo de 32) y el resto de tensores permanecen en BF16, salvo unos pocos tensores pequeños convertidos de forma exacta a F32. El repositorio ocupa 63,2 GB.

Su relevancia es acotada pero técnica: sirve a desarrolladores que quieran ejecutar el modelo base en oMLX en hardware Apple. La model card advierte explícitamente de que la generación real no ha sido verificada todavía, aunque la comprobación estricta de claves y formas del cargador oMLX (carga perezosa) sí pasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), layout `mistral_large5` |
| Parametros totales | 95B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~7B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (E2M1, escalas E8M0, grupo 32); BF16 en el resto; F32 en tensores pequeños |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repo | 63,2 GB (63.120.671.612 bytes / 58,79 GiB de datos de tensores) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión `734979ee6f2e51b194a223139ce58b00f7a6dde2`) |
| Runtime | oMLX (commit `89611ae6` o posterior) |

## Arquitectura y entrenamiento

El checkpoint corresponde a un transformer MoE con 28 bloques MoE más una capa MTP (multi-token prediction). Los expertos enrutados (`w1` y `w2`) se almacenan en formato MXFP4 y se reempaquetan sin cambios: por proyección, los 512 expertos se apilan en orden en un tensor `weight` (vista U32 de los bytes empaquetados) y un tensor `scales` (U8). El tronco, los embeddings, el `lm_head`, la torre de visión y el tronco MTP conservan los pesos BF16 originales. Solo los tensores pequeños que el runtime mantiene en float32 (`*_logit`, `A_log`, `dt_bias`, `router_biases`) se convierten a F32, de forma exacta. Las proyecciones de atención y visión se fusionan o reordenan al layout del runtime mediante movimientos de bytes. Se eliminan los 112 tensores `qscale_weight` del release original.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. Esta conversión no aplica fine-tuning, merging ni re-cuantización: es exclusivamente un cambio de nombres y layout de tensores.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base MoE, no verificadas en esta conversión.
- Procesamiento multimodal: la conversión incluye torre de visión (vision tower), lo que indica soporte de entrada de imagen en el modelo base.
- Multi-token prediction (MTP): el checkpoint incluye una capa MTP, lo que sugiere decodificación especulativa o predicción multi-token.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Ejecución local en Apple Silicon: cargar el modelo en oMLX en un Mac con memoria unificada suficiente (el repo ocupa 63,2 GB) para inferencia local sin depender de la nube. Adecuado porque la conversión está pensada específicamente para el runtime oMLX.
- Experimentación con MoE de 95B en hardware de consumo: el formato MXFP4 reduce el peso de los expertos y permite explorar el modelo en estaciones de trabajo con memoria unificada alta, algo inviable con pesos BF16 completos.
- Validación de pipelines oMLX: usar el checkpoint para probar la carga perezosa, la verificación de claves y formas y el layout `mistral_large5` en integraciones propias.
- Investigación sobre decodificación especulativa: la presencia de una capa MTP permite estudiar técnicas de predicción multi-token sobre el modelo base.
- Prototipado multimodal: la torre de visión incluida permite experimentar con tareas imagen-texto una vez verificada la generación.
- Evaluación comparativa de cuantizaciones: sirve como referencia de pesos originales (sin re-cuantizar) frente a versiones cuantizadas del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica además que la generación real no ha sido verificada todavía.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 63,2 GB (58,79 GiB de datos de tensores); se necesita memoria unificada o VRAM al menos de ese orden para cargar el checkpoint completo.
- GPU recomendadas: no disponible (el runtime objetivo es oMLX, orientado a Apple Silicon con memoria unificada).
- Cabe en GPU de consumo: no disponible; el tamaño de 63,2 GB excede la VRAM de GPUs de consumo típicas.
- Opciones de despliegue: oMLX (commit `89611ae6` o posterior); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oMLX-Compatible | 95B totales / ~7B activos (sin verificar) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (conversión no oficial) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos (sin verificar) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base oficial) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Mistral AI ni revisada por ella; el autor lo indica explícitamente.
- Generación no verificada: la model card señala que la comprobación de carga pasa, pero la generación real no se ha probado.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license; debe leerse `LICENSE.md` antes de usar o redistribuir, y conservar el aviso de copyright en todas las copias.
- Sin datos de sesgos, alucinación, idiomas ni contexto: no disponibles.
- Recuento de parámetros sin verificar: el tamaño de 95B/7B procede del nombre del modelo y no ha sido confirmado.
- Dependencia de versión: requiere oMLX desde el commit `89611ae6`; versiones anteriores no leen el layout `mistral_large5`.
- Eliminación de tensores `qscale_weight`: los 112 tensores del release original se descartan, lo que puede afectar a runtimes que los esperen.

## Enlaces

- Hugging Face: https://huggingface.co/Ho-Jin-93/NemoChonk-Nano-95B-A7B-Preview-oMLX-Compatible
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime oMLX: https://github.com/jundot/omlx
