# dbuddha/marin-seed-noise-part7-ckpts

## Resumen

`dbuddha/marin-seed-noise-part7-ckpts` es un repositorio de 167 checkpoints de investigación en BF16 (PyTorch, arquitectura Llama densa) publicados por Deepak Buddha en el marco de un estudio sobre ruido de semilla de entrenamiento (Stanford CS221 / Marin training-seed noise study, diciembre de 2026). No es un modelo listo para producción, sino un conjunto de pesos intermedios y finales de 202 experimentos controlados en los que se fijaron de forma independiente `init_seed` y `data_seed` para medir la variabilidad inducida por la inicialización y por el orden de los datos.

Los checkpoints provienen de tres fases: 7A (rejilla `init x data` de 6x6, controles No-Op nulos y repeticiones de ruido de hardware BF16), 7B50 (comparativas 50/50 frente a 45/55 de mezclas FWE+DCLM con variantes `base`, `slot4555`, `beta2`, `qknorm` y `naive4555`) y 7C (modelos de 160M con 1.200 millones de tokens). Los presets son `d512` (400M tokens, `lr=1e-3`) y `160m` (1,2B tokens, `lr=6e-4`).

Su relevancia es metodológica: permite reproducir y auditar el efecto de las semillas en el preentrenamiento con hashes criptográficos de pesos y de batches (`step0_weight_hash`, `final_weight_hash`, `batch_token_hash`) y métricas de 51 tareas del benchmark OBE Easy, todo archivado en un dataset separado. El repositorio ocupa 36,8 GB y no tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama denso (PyTorch) |
| Parametros totales | No disponible de forma explícita; los presets son `d512` y `160m` (denominación del estudio, no se detalla el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en BF16 y no se ofrecen variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` + `config.json` por checkpoint (PyTorch) |

## Arquitectura y entrenamiento

Arquitectura Llama densa estándar implementada en PyTorch y entrenada con AdamW. El estudio manipula de forma controlada dos fuentes de aleatoriedad: `init_seed` (inicialización de pesos) y `data_seed` (orden y muestreo de los datos). El preset `d512` se entrena con 400 millones de tokens y `lr=1e-3`; el preset `160m` con 1.200 millones de tokens y `lr=6e-4`.

Las tres fases cubren objetivos distintos. La fase 7A incluye una rejilla `init x data` de 6x6 (se publican 9 de 36 celdas, ya que la subida se activó a mitad de fase), 24 checkpoints de control No-Op nulo que comparan atención QKV fusionada frente a separada de forma determinista (`n=12` pares) y 12 repeticiones con ruido de hardware BF16 no determinista. La fase 7B50 compara mezclas de datos 50/50 frente a 45/55 combinando FWE y DCLM en cinco variantes (`base`, `slot4555`, `beta2`, `qknorm`, `naive4555`, con 90 checkpoints). La fase 7C entrena los modelos de 160M con semillas 202 a 209 en las variantes `base`, `noop`, `qknorm` y `slot9010` (32 de 40 checkpoints; `s200` y `s201` se ejecutaron antes de habilitar la subida). No se documenta uso de RLHF, DPO ni instrucción posterior: son modelos de preentrenamiento puro. El autor advierte que los niveles de ruido medidos no son transferibles directamente a las ejecuciones de Marin en JAX.

## Capacidades

- Generación de texto base (modelo de lenguaje preentrenado, sin ajuste de instrucciones documentado).
- Razonamiento y modelado de lenguaje medidos mediante métricas de bits por byte (BPB) en 51 tareas del benchmark OBE Easy.
- Capacidades de código, matemáticas, visión o audio: no disponibles o no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: no disponible (no se declaran idiomas).
- Capacidades especiales: no hay modo de razonamiento ni etiquetas think; el valor del repositorio es la trazabilidad experimental (hashes de pesos y de batches por paso para reproducir semillas).

## Casos de uso

- Reproducción de experimentos de sensibilidad a semilla: cargar pares de checkpoints con el mismo `data_seed` y distinto `init_seed` (o viceversa) para cuantificar la varianza en la pérdida final; es el propósito central del repositorio.
- Auditoría de ruido de hardware BF16: los 12 checkpoints `p7a_hw_*` permiten medir cuánta divergencia introduce el no determinismo de las operaciones BF16 sin cambiar semillas.
- Validación de实现 determinista de atención: los 24 checkpoints `p7a_null_*` (pares QKV fusionado frente a separado) sirven como control A/B para verificar que dos implementaciones equivalentes producen resultados indistinguibles.
- Estudio de mezclas de datos de preentrenamiento: los 90 checkpoints `p7b50_*` permiten comparar proporciones FWE+DCLM 50/50 frente a 45/55 con y sin QK-norm, útil para investigar escalado de datos.
- Análisis de estabilidad en modelos pequeños: el preset `160m` con 1.200 millones de tokens y semillas 202 a 209 sirve para estudiar trayectorias de entrenamiento y su variabilidad entre semillas.
- Base para transferencia de hiperparámetros: los checkpoints de `d512` pueden usarse como punto de partida para experimentos de ajuste fino que requieran comparar condiciones iniciales controladas.
- Benchmarking metodológico de métricas: combinados con el dataset de evaluaciones, permiten replicar el cálculo de BPB en las 51 tareas de OBE Easy y verificar hashes de conjuntos de datos.
- Docencia e investigación en fiabilidad de entrenamiento: sirven para mostrar de forma cuantitativa cómo semillas distintas producen modelos funcionalmente similares pero con pesos criptográficamente distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza 162 evaluaciones exactas de 51 tareas OBE Easy BPB en el dataset `dbuddha/marin-seed-noise-evals`, pero los valores numéricos no aparecen en la model card ni en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con presets `d512` y `160m` en BF16 se espera un consumo modesto (del orden de pocos GB para el preset `160m`), pero no hay cifras publicadas.
- GPU recomendadas: no especificadas; el repositorio no está pensado para inferencia en producción sino para análisis de checkpoints.
- ¿Cabe en GPU de consumo? Probablemente sí para el preset `160m` (el nombre sugiere ~160M de parámetros, lo que en BF16 ocupa ~0,3 GB de pesos), pero no hay confirmación explícita en la información disponible.
- Opciones de despliegue: los checkpoints son PyTorch + safetensors; vLLM, llama.cpp, Ollama o TGI no están documentados ni se ofrecen conversiones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dbuddha/marin-seed-noise-part7-ckpts` | Suite de checkpoints experimentales (estudio de semillas) | Presets `d512` y `160m` | No disponible | Apache 2.0 | Hugging Face (167 checkpoints, 36,8 GB) |
| Modelos Llama base pequeños (p. ej. Llama 3.2 1B) | Modelo de lenguaje general | ~1.200M | 128k | Licencia comunitaria Llama | Hugging Face / Meta |
| Marin (proyecto original) | Modelo de investigación en JAX | No disponible | No disponible | No disponible | Proyecto Marin |

No hay alternativas directamente comparables: este repositorio no es un modelo único sino una colección de puntos de control para medir ruido de semilla. Cualquier comparación de rendimiento frente a modelos listos para uso (Llama, Qwen, Gemma) carece de sentido sin las métricas del dataset de evaluaciones.

## Limitaciones y advertencias

- Son modelos de investigación para medir ruido de semilla; no son modelos instructivos ni aptos para uso directo en producción.
- No se declaran idiomas soportados ni longitud de contexto; se desconoce si están entrenados con datos multilingües o solo en inglés.
- 35 de las 202 ejecuciones del estudio no tienen checkpoint publicado (27 de la rejilla 7A y 8 de la fase 7C) porque el flag de subida se activó después.
- El código y los resultados viven en el repositorio `marin-training`; se recomienda fijar la revisión `e4a2a411a016f412b7341d79910b708d43ebd1f1` al descargar para garantizar reproducibilidad.
- La versión anterior de la model card fijaba un commit del dataset de evaluaciones (`d8ace4b68c7f`) que ya no resuelve tras comprimir el historial; debe usarse el commit `251f71c358e3`.
- Los niveles de ruido medidos no son transferibles directamente a las ejecuciones de Marin en JAX.
- Riesgo de alucinación e sesgos: no evaluados en la documentación disponible (son modelos de preentrenamiento base).
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de pesos de investigación no se ofrecen garantías de calidad, licencia de los datos de entrenamiento ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dbuddha/marin-seed-noise-part7-ckpts
- Repositorio de código: https://github.com/dbuddha/marin-training
- Manifiesto de checkpoints: https://github.com/dbuddha/marin-training/blob/main/experiments/marin_seed_noise/ledger/checkpoints_manifest.csv
- Dataset de evaluaciones: https://huggingface.co/datasets/dbuddha/marin-seed-noise-evals
- Paper, blog o demos adicionales: no disponibles.
