# Guzzlabs/NemoChonk-Nano-95B-A7B-Derisked-MLX-MXFP4-MXFP8-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Derisked-MLX-MXFP4-MXFP8-MTP es una conversion a MLX para Apple Silicon del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica Guzzlabs y esta pensado para ejecutarse en Mac con Apple Silicon de memoria unificada (probado en un Mac Studio M5 Ultra de 96 GB). Se trata de un transformer MoE con 95B parametros totales y unos 7B activos por token, con ventana de contexto de 1M segun las etiquetas del repositorio.

La conversion emplea cuantizacion MXFP4 y MXFP8 (10 ficheros safetensors, 1.546 tensores, 51,87 GiB) e incluye soporte de decodificacion especulativa mediante MTP (multi-token prediction) nativo con un parche de doble peso para decodificacion MXFP4. Es relevante porque demuestra la ejecucion local de un MoE de 95B en hardware de consumo profesional (Apple Silicon) con velocidades reportadas de 133 a 154 tok/s, algo impracticable con cuantizaciones convencionales en ese tipo de memoria.

El modelo es solo texto, solo en ingles, y su licencia es la Mistral 5 Ecosystem Open-Weight License, con codigo de servicio bajo Apache-2.0 y MIT segun el repositorio acompanante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `moe`, `mistral`), con MTP nativo para decodificacion especulativa |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | ~7B (según nombre del modelo, A7B) |
| Longitud de contexto | 1M (según etiqueta `1m-context` de la model card) |
| Tipos de cuantizacion | MXFP4 y MXFP8 (4-bit y 8-bit microscaling); decodificacion dual-weight MXFP4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, `LICENSE.md`) |
| Formato de pesos | Safetensors (MLX), 10 ficheros, 1.546 tensores, 51,87 GiB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 95B parametros totales y aproximadamente 7B activos por token, con ventana de contexto de 1M. La model card menciona componentes especificos de la arquitectura: proyecciones `decay_proj` y `beta_proj` (recurrencia tipo GDP), un modulo `LightningIndexer` para recuperacion dispersa (sparse retrieval), router MoE con proyecciones `gate` en BF16/FP32 sin perdida, y `lm_head` de verificacion. El nombre y las etiquetas apuntan a una base Mistral (NemoChonk) adaptada por Blackfrost-Research.

La conversion a MLX aplica cuantizacion MXFP4/MXFP8 a las proyecciones del backbone, con un parche de doble peso que usa MXFP4 en decodificacion (T <= 4) y MXFP8 en prefill (T > 4), manteniendo router MoE, `LightningIndexer` y proyecciones de recurrencia sin cambios. El MTP nativo permite decodificacion especulativa con `d=1`. La model card indica que el parche de doble peso es lossy en decodificacion respecto a las proyecciones MXFP8 en disco, y que la comprobacion de paridad bit-exacta SHA-256 (4/4) cubre solo el paso de cuantizacion del draft MTP, no equivalencia matematica universal. No se detallan datos de entrenamiento (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles (`text-generation`, `conversational`).
- Razonamiento en contexto largo: ventana de 1M tokens segun etiqueta `1m-context`.
- Generacion de codigo: la model card reporta throughput medido especificamente en carga de codigo (154,59 tok/s con el parche dual-weight).
- Salida estructurada: carga de JSON estructurado medida (144,88 tok/s).
- Decodificacion especulativa nativa por MTP, con parche de doble peso MXFP4/MXFP8.
- Recuperacion dispersa mediante `LightningIndexer`.
- Arquitectura MoE con 7B activos para menor coste por token.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo solo texto).
- Idiomas distintos del ingles: no disponible.

## Casos de uso

- Asistente local en Mac Studio: el modelo cabe en 96 GB de memoria unificada con 57-58 GiB de RAM cableada y genera 133-138 tok/s en prosa, lo que permite un asistente interactivo en local sin depender de la nube.
- Generacion de codigo en local: con 154,59 tok/s en carga de codigo y ventana de 1M, puede usarse en editores o pipelines sobre repositorios grandes, aprovechando el contexto extendido para incluir ficheros relevantes.
- Extraccion de JSON estructurado: la carga de JSON medida (144,88 tok/s) lo hace util para tareas de extraccion y clasificacion con esquemas fijos generados localmente.
- Analisis de documentos largos: la ventana de 1M permite cargar informes, contratos o expedientes completos y hacer preguntas sobre ellos en un entorno sin conexion.
- Procesamiento por lotes en estacion de trabajo Apple Silicon: el throughput sostenido y la ausencia de coste de API permiten reprocesar corpus en local durante periodos largos.
- Investigacion sobre decodificacion especulativa y cuantizacion microscaling: el repositorio proporciona parches, mediciones y scripts para experimentar con MTP y doble peso MXFP4/MXFP8.
- Prototipado de agentes con contexto largo: la combinacion de MoE con 7B activos y ventana de 1M es adecuada para sesiones multi-turno largas, aunque no se documentan capacidades de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de rendimiento de inferencia en Apple M5 Ultra (96 GB), `mlx 0.32.5`, `mlx-lm 0.32.3` PR #2203, `jundot/omlx` PR #6564 + parche dual-weight, `MTP d=1`:

| Carga | Baseline sin MTP (C0) | MTP d=1 pristino (A0) | Dual-weight C5a (recomendado) | Delta vs A0 |
|---|---:|---:|---:|---:|
| Prosa (T=0, mediana) | 94,84 tok/s | 120,63 tok/s | 138,40 tok/s | +14,7% |
| Prosa (T=1.0, min_p=0.005, mediana) | — | 114,53 tok/s | 133,06 tok/s | +16,2% |
| Codigo (T=0, mediana) | 94,60 tok/s | 123,21 tok/s | 154,59 tok/s | +25,5% |
| JSON estructurado (T=0, mediana) | — | — | 144,88 tok/s | — |
| Pesos activos de decodificacion | 5,305 GB/tok | 5,305 GB/tok | 3,594 GB/tok | -32,3% |
| RAM cableada en reposo (libre %) | — | 55,59 GiB (32%) | 57,16-58,32 GiB (28-36%) | +1,6-2,7 GiB |

## Requisitos de hardware

- VRAM/memoria unificada: 96 GB o mas en Apple Silicon (probado en Mac Studio M5 Ultra 96 GB); RAM cableada de 57,16-58,32 GiB con el parche dual-weight.
- Pesos en disco: 51,87 GiB (10 safetensors, 1.546 tensores); tamano del repo 11,9 GB segun metadatos.
- GPU compatibles: solo Apple Silicon (requisito de `mlx`); no esta soportado en NVIDIA ni en CPU convencional con estos scripts. Los tags mencionan `m5-ultra` como plataforma de referencia.
- Cabe en GPU de consumo: no en GPUs discretas NVIDIA/AMD segun estos requisitos; en Apple Silicon, requiere 96 GB de memoria unificada (fuera del rango de MacBook Pro de 24-48 GB).
- Despliegue: `mlx-lm` PR #2203 pinneada al commit `2c56535e8779e7258127d7ea384af87b9e3cdc21`, `jundot/omlx` PR #6564 (probado en `bd2ef4683fcadd5255edf4e5312b4e484b820b26`), Python 3.12, `mlx==0.32.5`, parches `mlx-lm-nemochonk-compat.patch` (MIT) y `omlx-nemochonk-dual-weight-mxfp4.patch` (Apache-2.0). No usar releases estandar de oMLX (0.8.6rc2, 0.8.6, 0.8.9).
- Latencia/throughput: 138,40 tok/s en prosa y 154,59 tok/s en codigo (T=0) con el parche dual-weight; 94,84 tok/s sin MTP.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos equivalentes. Comparativa estructural:

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Derisked-MLX-MXFP4-MXFP8-MTP | 95B totales / ~7B activos | 1M | MXFP4/MXFP8 safetensors MLX | Mistral 5 Ecosystem Open-Weight | Hugging Face (0 descargas) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / ~7B activos | no disponible | no disponible | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~7B activos | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue documentado; el uso en castellano no esta garantizado.
- Solo texto: sin vision ni audio.
- Riesgo de alucinacion: no documentado por el autor; el modelo base y la cuantizacion MXFP4 introducen incertidumbre y el parche dual-weight es lossy en decodificacion.
- Paridad verificada restringida: la comprobacion SHA-256 bit-exacta cubre solo el paso de cuantizacion del draft MTP, no equivalencia matematica universal.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License; revisar condiciones de uso comercial en `LICENSE.md`.
- Dependencias fragiles: requiere commits concretos de PRs no mergeadas (mlx-lm #2203, jundot/omlx #6564); el PR #6564 se cerro sin fusion y el PR #6567 (`mistral_large5/`) no se ha probado con este checkpoint.
- No usar releases estandar de oMLX (0.8.6rc2, 0.8.6, 0.8.9); los scripts y parches son necesarios.
- Hardware restringido: solo Apple Silicon con 96 GB+ de memoria unificada; no es viable en GPUs convencionales.
- Repositorio recien publicado (0 descargas, 0 likes); comunidad y soporte limitados.
- Longitud de contexto de 1M: proviene de una etiqueta de la model card; no se documenta el comportamiento de degradacion ni pruebas de recuperacion a esa longitud.
- Tool calling y agentes multi-paso: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Guzzlabs/NemoChonk-Nano-95B-A7B-Derisked-MLX-MXFP4-MXFP8-MTP
- Modelo base (Blackfrost-Research): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked (commit `@d778d18a20a1c8c082427f0445f3b0d8a32ecd5b`)
- Modelo upstream (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de serving: https://github.com/Guzzlabs-hq/omlx-nemochonk-dual-weight
- PR de oMLX: https://github.com/jundot/omlx/pull/6564
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
- Licencia de pesos: `LICENSE.md` en el repositorio Hugging Face
- Licencia de scripts: `LICENSE-APACHE` y `NOTICE` (Apache-2.0); `LICENSE-MIT` (MIT)
