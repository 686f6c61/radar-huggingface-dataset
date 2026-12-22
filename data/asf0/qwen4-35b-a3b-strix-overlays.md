# asf0/Qwen4-35B-A3B-Strix-Overlays

## Resumen

`asf0/Qwen4-35B-A3B-Strix-Overlays` es un repositorio de overlays de ejecución (no un modelo completo) para el modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `asf0` y está diseñado específicamente para **libstrix**, el stack de inferencia para AMD Strix Halo (`gfx1151` + NPU XDNA2). Su función es proporcionar un *drafter* MTP (Multi-Token Prediction) destilado en profundidad 5 que acelera la decodificación especulativa del modelo base sin modificar el checkpoint original.

El repositorio ocupa solo 0,1 GB e incluye un único fichero de pesos (`qwen4-mtp-d5.safetensors`, 100 MB). Es compatible con los cinco checkpoints de Qwen4-35B-A3B (`bf16`, `FP8`, `Strix-W8`, `Strix-Mixed16` y `Strix-W4-G16`) y se activa por defecto en las recetas `qwen4-35b-a3b*.yaml` de libstrix a partir de la versión `v0.3.6`.

Su relevancia es acotada pero práctica: para quien despliegue Qwen4-35B-A3B en hardware Strix Halo, este overlay aporta mejoras medidas de throughput de hasta un +10,1 % en decodificación especulativa con `MTP=2` y `n=4`, y hasta 84,0 tok/s con `MTP=3` en `n=1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de drafter MTP (Multi-Token Prediction) destilado, profundidad 5, sobre el modelo base Qwen4-35B-A3B (arquitectura del base: no disponible) |
| Parametros totales | No disponible (el fichero de overlay pesa 100 MB; los parámetros del modelo base Qwen4-35B-A3B no se detallan en la información proporcionada) |
| Parametros activos | No disponible (el nombre del base sugiere 3B activos sobre 35B totales, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con los checkpoints del base: bf16, FP8, Strix-W8, Strix-Mixed16 y Strix-W4-G16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen4-mtp-d5.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo generativo independiente, sino un **overlay de decodificación especulativa**: un drafter MTP destilado a profundidad 5 que se acopla al modelo base `Qwen/Qwen4-35B-A3B` para predecir varios tokens por paso. Se sirve a través de libstrix sobre AMD Strix Halo (`gfx1151` + NPU XDNA2) y funciona con los cinco checkpoints del base sin alterarlos.

No se proporcionan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni detalles de la destilación. La innovación técnica destacable es la propia naturaleza del overlay: permite sustituir la cabeza MTP de serie del checkpoint por un drafter destilado más rápido, con la posibilidad de desactivarlo mediante la variable de entorno `STRIX_QWEN4_MTP_OVERLAY=""` para conservar la cabeza MTP original.

## Capacidades

- Aceleración de decodificación especulativa mediante drafter MTP destilado (profundidad 5).
- Compatibilidad con los cinco checkpoints del modelo base Qwen4-35B-A3B sin modificar el checkpoint.
- Integración automática en las recetas `qwen4-35b-a3b*.yaml` de libstrix desde `v0.3.6`, con descarga automática a `/cache/huggingface` si no está en `$MODELS/overlays/`.
- Desactivación opcional del overlay mediante variable de entorno.
- Capacidades de generación, razonamiento, código o tool calling: heredadas del modelo base, no detalladas en la información proporcionada.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en AMD Strix Halo: el overlay se activa por defecto en las recetas de libstrix y aporta mejoras de throughput sin configuración adicional, lo que simplifica la puesta en producción en este hardware concreto.
- Servicio de inferencia de baja latencia en un único nodo Strix Halo: con `MTP=3` y `n=1` se alcanzan 84,0 tok/s, adecuado para asistentes interactivos en local.
- Procesamiento por lotes con concurrencia moderada: con `MTP=2` y `n=4` se alcanzan 164,1 tok/s (+10,1 % frente a la línea base de 149,1 tok/s), útil para pipelines de generación masiva.
- Evaluación comparativa de decodificación especulativa: el repositorio publica métricas de `spec_speed` para `n=1/4/8` y `MTP=2/3`, lo que permite reproducir y comparar configuraciones de drafter.
- Integración en stacks vLLM sobre ROCm/Strix Halo: el tag `vllm` indica compatibilidad con el servidor de inferencia, útil para equipos que ya operan vLLM en este hardware.
- Conservación de la cabeza MTP original: mediante `STRIX_QWEN4_MTP_OVERLAY=""` se puede desactivar el overlay para depuración o para comparar el rendimiento con la cabeza de serie.

## Benchmarks y rendimiento

Métricas de `spec_speed` (tok/s) publicadas por el autor en el README, sobre `Strix-W4-G16`:

| Configuración | n=1 | n=4 | n=8 | Notas |
|---|---:|---:|---:|---|
| Línea base (`MTP=2`) | 80,5 | 149,1 | 200,2 | — |
| Overlay (`MTP=2`) | 83,3 | 164,1 | 201,2 | +3,5 % / +10,1 % |
| Overlay (`MTP=3`) | 84,0 | 161,2 | 190,4 | 2,91–2,97 tok/step |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el overlay pesa 100 MB y se suma al checkpoint del base elegido (bf16, FP8, Strix-W8, Strix-Mixed16 o Strix-W4-G16).
- Hardware objetivo: AMD Strix Halo (`gfx1151`) con NPU XDNA2.
- GPU recomendadas: no disponible; el diseño es específico para Strix Halo, no para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en el hardware Strix Halo objetivo; no se indica compatibilidad con otras GPUs de consumo.
- Opciones de despliegue: libstrix (Docker Compose con recetas `qwen4-35b-a3b*.yaml`), con tag `vllm`.
- Latencia y throughput: 80,5–84,0 tok/s en `n=1`, 149,1–164,1 tok/s en `n=4` y 190,4–201,2 tok/s en `n=8`, según configuración de MTP.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Es un overlay de decodificación especulativa, no un modelo completo: no puede usarse de forma independiente sin el checkpoint base `Qwen/Qwen4-35B-A3B`.
- Diseñado específicamente para AMD Strix Halo (`gfx1151` + XDNA2) y libstrix; no se declara compatibilidad con otras plataformas.
- Las mejoras de rendimiento publicadas se miden sobre `Strix-W4-G16`; no se detallan resultados para los otros cuatro checkpoints.
- No se proporcionan datos sobre sesgos, riesgo de alucinación ni limitaciones de idioma; estos dependen del modelo base.
- Licencia Apache-2.0 heredada del base; se permite uso comercial, pero el overlay se distribuye sin garantías y con documentación mínima.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El autor no documenta el proceso de destilación ni el dataset empleado, lo que dificulta auditar el comportamiento del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Overlays
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio libstrix: https://github.com/asf0/libstrix
