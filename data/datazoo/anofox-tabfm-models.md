# datazoo/anofox-tabfm-models

## Resumen

Anofox TabFM models es un repositorio agregador publicado por datazoo que redistribuye pesos en formato de cómputo de doce modelos de aprendizaje automático tabular, agrupados bajo la denominación TabFM. No se trata de un modelo único, sino de una colección curada de arquitecturas especializadas en clasificación y regresión sobre datos tabulares, procedentes de autores distintos (NVIDIA, AWS AutoGluon, Layer 6 AI, Inria, Synthefy, Lexsi Labs). El repositorio actúa como espejo reproducible: cada peso se publica con su licencia original, checksums y registro de revisiones en un `manifest.json`.

El interés del proyecto reside en la estandarización de formatos y la trazabilidad de licencias, no en una innovación algorítmica propia. Los pesos se ofrecen en safetensors y algunos en ggml, con un tamaño total de repositorio de 4,8 GB y modelos individuales que van desde los 83 MB (nori-1-5) hasta los 1,7 GB (kumo-tabular-large). No incluye variantes cuantizadas y no se especifican longitudes de contexto ni idiomas, ya que la mayoría de estos modelos operan sobre filas y columnas, no sobre secuencias de texto.

Es relevante ahora porque el ecosistema de modelos fundacionales para datos tabulares (TabPFN, TabICL, TabDPT, Orion, Mitra) está fragmentado en licencias y formatos; este repositorio unifica la distribución con metadatos verificables, lo que facilita la evaluación y el despliegue en pipelines de ciencia de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: transformers tabulares (TabDPT, TabICL, Mitra), modelos ligeros (Nori, Orion); no se detalla por modelo en la información disponible |
| Parámetros totales | Variable por modelo: desde ~83 MB (nori-1-5) hasta 1,7 GB (kumo-tabular-large) en bytes de pesos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No se incluyen variantes cuantizadas; algunos modelos en formato ggml |
| Idiomas soportados | No disponible (modelos tabulares, no de lenguaje) |
| Licencia | per-model-license (cada modelo conserva su licencia original: openmdw-1.1, apache-2.0, mit, bsd-3-clause) |
| Formato de pesos | safetensors, ggml |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos de terceros. Cada entrada corresponde a una arquitectura distinta. Kumo-tabular (small, medium, large) procede de NVIDIA bajo licencia openmdw-1.1. Mitra y mitra-v2 son de AWS AutoGluon (apache-2.0). TabDPT y tabdpt-v1-3 son de Layer 6 AI / TD Bank (apache-2.0). TabICL v2 es del equipo Soda de Inria (bsd-3-clause). Nori-1-5 y nori-30m son de Synthefy (apache-2.0). Orion-bix y orion-msp son de Lexsi Labs (mit).

No se documentan en la información proporcionada los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) de cada modelo. La contribución técnica del repositorio es la transformación a formato de cómputo con verificación de checksums y la fijación de una revisión inmutable del commit de subida; el manifiesto previo a la subida tiene `hf_revision: null` de forma intencionada. No se incluyen variantes cuantizadas.

## Capacidades

- Clasificación tabular: predicción de etiquetas categóricas a partir de features numéricas y categóricas.
- Regresión tabular: predicción de variables continuas.
- Aprendizaje en contexto (in-context learning) en los modelos de la familia TabPFN/TabICL/TabDPT, que permite predecir sin reentrenamiento a partir de un conjunto de ejemplos.
- Soporte de formatos ggml para algunos modelos (orion, nori), lo que habilita inferencia en CPU.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Clasificación de riesgo crediticio: usar tabdpt o tabicl-v2 sobre datasets de solicitudes con features numéricas y categóricas, aprovechando el aprendizaje en contexto para evitar reentrenamiento por cada nueva cartera.
- Predicción de churn en SaaS: desplegar kumo-tabular-medium con inferencia en GPU para puntuar clientes por probabilidad de baja, dado su equilibrio entre tamaño (496 MB) y capacidad.
- Detección de fraude transaccional: emplear orion-bix en formato ggml sobre CPU en el edge para scoring de baja latencia sin dependencia de GPU.
- Regresión de precios inmobiliarios: usar mitra-v2 de AWS AutoGluon sobre tablas de features de inmuebles, integrándolo en pipelines de AutoML existentes.
- Clasificación de imágenes médicas tabuladas: aplicar tabicl-v2 de Inria sobre features extraídas de estudios, con licencia BSD-3-Clause compatible con uso comercial.
- Segmentación de clientes en marketing: desplegar nori-30m por su reducido tamaño (117 MB) para scoring masivo en lotes sobre CPU.
- Benchmarking de modelos tabulares: usar el repositorio como suite de evaluación reproducible para comparar kumo, mitra, tabdpt y tabicl bajo un mismo manifiesto y checksums.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de accuracy, F1, RMSE ni comparativas numéricas entre los modelos redistribuidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; por tamaño de pesos, los modelos pequeños (nori, orion) caben en menos de 1 GB, mientras que kumo-tabular-large requiere alrededor de 2 GB en fp32 o ~1 GB en fp16.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer (RTX 3060 en adelante) es suficiente para los modelos individuales.
- Cabe en GPU consumer: sí, todos los modelos individuales caben en GPUs consumer de gama media.
- Opciones de despliegue: no se documentan explícitamente; el formato ggml sugiere compatibilidad con llama.cpp u otros runners ggml, y safetensors con frameworks de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Autor | Parámetros (bytes de pesos) | Licencia | Formato |
|---|---|---:|---|---|
| kumo-tabular-large | NVIDIA | 1.717.759.293 | openmdw-1.1 | safetensors |
| mitra-v2 | AWS AutoGluon | 609.494.856 | apache-2.0 | safetensors |
| tabdpt-v1-3 | Layer 6 AI | 252.233.296 | apache-2.0 | safetensors |
| tabicl-v2 | Inria | 224.692.632 | bsd-3-clause | safetensors |
| orion-msp | Lexsi Labs | 335.545.028 (original) / 111.629.240 (espejo) | mit | safetensors, ggml |
| nori-1-5 | Synthefy | 83.189.556 | apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo único: evaluar cada componente por separado antes de usarlo en producción.
- Licencias heterogéneas: openmdw-1.1, apache-2.0, mit y bsd-3-clause conviven; verificar la licencia de cada submodelo para uso comercial.
- No se incluyen variantes cuantizadas, lo que limita el despliegue en entornos con restricciones de memoria.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma por modelo.
- Los modelos tabulares pueden degradarse ante distribuciones de datos distintas a las de entrenamiento (data drift); no se documentan mecanismos de calibración.
- El manifiesto previo a la subida tiene `hf_revision: null`; la reproducibilidad depende de la revisión inmutable fijada en la extensión.
- TabPFN, Google TabFM, Causilo, LimiX y EXAONE no están incluidos en el espejo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/datazoo/anofox-tabfm-models
- Licencia: https://huggingface.co/datazoo/anofox-tabfm-models/blob/main/LICENSE
- Submodelo kumo-tabular-large: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/kumo-tabular-large
- Submodelo kumo-tabular-medium: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/kumo-tabular-medium
- Submodelo kumo-tabular-small: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/kumo-tabular-small
- Submodelo mitra: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/mitra
- Submodelo mitra-v2: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/mitra-v2
- Submodelo nori-1-5: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/nori-1-5
- Submodelo nori-30m: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/nori-30m
- Submodelo orion-bix: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/orion-bix
- Submodelo orion-msp: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/orion-msp
- Submodelo tabdpt: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/tabdpt
- Submodelo tabdpt-v1-3: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/tabdpt-v1-3
- Submodelo tabicl-v2: https://huggingface.co/datazoo/anofox-tabfm-models/tree/main/tabicl-v2
