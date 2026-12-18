# Atlas3D/ergo-1t-cleave-atlas

## Resumen

`Atlas3D/ergo-1t-cleave-atlas` es un artefacto de investigacion publicado por Atlas3D sobre el modelo base `Amazon-FMR/Ergo`, un transformer con arquitectura Mixture-of-Experts (MoE) de aproximadamente 1 billon de parametros segun el nombre del repositorio. El repositorio no redistribuye pesos del modelo base: contiene un atlas de interpretabilidad de expertos, scripts de analisis de geometria de representaciones, resultados de barridos de poda ("cleaving") y documentacion de auditoria. El objetivo declarado es demostrar que es posible eliminar el 50% de los expertos enrutados (8.064 expertos sobre 63 capas) manteniendo una divergencia KL baja respecto al modelo original, mediante criterios derivados de la geometria de representaciones en lugar de heuristicas de frecuencia o aleatorias.

La relevancia es metodologica: propone un protocolo falsable con condiciones de refutacion binarias pre-registradas (H1, H2 y conservacion de energia pitagorica) para validar poda de expertos en modelos MoE de gran escala en formato MXFP4. El propio autor declara explicitamente que no hay verificacion end-to-end de hashes desde el repositorio publico, que no se ejecuto un serving real en vLLM/SGLang y que la evaluacion cubre solo 1.200 prompts cortos en ingles (`max_len = 81`) y 24 prompts generativos de 16 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre el modelo base `Amazon-FMR/Ergo`; detalles de capas y atencion no disponibles |
| Parametros totales | No disponible de forma explicita; el identificador del repositorio indica "1t" (aproximadamente 1 billon) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluacion usa `max_len = 81` tokens) |
| Tipos de cuantizacion | MXFP4 (formato nativo del checkpoint base); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXFP4 en checkpoint de 65 shards (`314,88 GiB`) del modelo base, no redistribuido en este repositorio; el repositorio ocupa 2,2 GB y contiene 37 ficheros de analisis |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de `Amazon-FMR/Ergo` con 63 capas y 16.128 expertos totales, de los cuales 16.113 estan activos (15 expertos con `E_total_all == 0.0` no reciben enrutamiento). El trabajo de Atlas3D no entrena el modelo: realiza un analisis de geometria de representaciones por capa, calcula un "atlas" de subespacios de expertos (`expert_cleave_atlas.json`) y evalua politicas de poda mediante `mask_router` en un forward streaming en MXFP4. La innovacion tecnica principal es el criterio `low_orth_cm` / `low_total_cm`, basado en la energia ortogonal y total de cada experto, junto con una tecnica de injerto Woodbury con deflacion de la direccion sink (`U_sink`) para fusionar expertos sin degradar la perplejidad.

Los resultados reportados incluyen: KLD de 0,08736 (`low_total_cm`) y 0,08776 (`low_orth_cm`) frente a 0,12978 de `low_freq_cm`, 9,59 veces mejor que `random` y 43,34 veces mejor que `most_overlapping`; 8 de 8 inversiones de polaridad; y 23/24 aciertos en micro-evaluacion de 24 prompts con `low_orth_cm`. La conservacion de energia pitagorica se verifica con error relativo maximo de 8,35e-07 en profiling y 3,26e-16 en arrays guardados. No se documenta el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre el modelo base `Amazon-FMR/Ergo` (capacidades no evaluadas en este repositorio).
- Poda de expertos MoE mediante `mask_router` con criterios geometricos (`low_total_cm`, `low_orth_cm`, `low_freq_cm`).
- Analisis de interpretabilidad: atlas de subespacios por capa, metricas de CKA, `ccos_raw`, `CKA_gain` y energia ortogonal/total por experto.
- Injerto de expertos con deflacion de sink (`deflated95`, `alpha = 1.0`) y `OrthoMerge SO(k)`.
- Evaluacion de paridad sintetica multi-shard en MXFP4 (`test_01` a `test_04`).
- No se midieron: razonamiento multi-turno, contexto largo, uso de herramientas, comportamiento de seguridad/alineamiento, ni capacidades multilingues fuera del ingles.

## Casos de uso

- Investigacion en poda de MoE: usar `expert_cleave_atlas.json` y los scripts de barrido para reproducir la eliminacion del 50% de expertos enrutados en `Amazon-FMR/Ergo` rev `5700ec7d...` y verificar las 11 condiciones de H1.
- Auditoria de interpretabilidad: recalcular por capa la conservacion de energia pitagorica (`abs(E_total_all - (E_par_all + E_orth_all)) / E_total_all`) sobre los arrays guardados y comprobar el umbral `<= 1e-4`.
- Estudio de geometria de representaciones: analizar la direccion sink (`U_sink`, `kappa1 = 0.9877` en L31) y su efecto en la fusion de expertos mediante `deflated95` frente a `raw95` y la linea base ingenua.
- Validacion de protocolos falsables: reutilizar el esquema de predicciones pre-registradas (`pre_registered_predictions_ergo_1t.json`) como plantilla para disenar experimentos con condiciones de refutacion binarias en otros modelos MoE.
- Preparacion de despliegue eficiente: evaluar si un checkpoint podado al 50% reduce los requisitos de VRAM de los 314,88 GiB del repack completo antes de invertir en infraestructura multi-GPU.
- Revision de compatibilidad con motores de inferencia: consultar `COMPATIBILITY_AUDIT_vLLM_SGLang.md` para conocer el estado estatico de los PRs de vLLM (`#71117`) y SGLang (`#54467`) que soportarian el formato MXFP4 podado.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KLD `low_total_cm` (50% poda, 63 capas) | 0,08736 | Held-out, 240 prompts |
| KLD `low_orth_cm` | 0,08776 | Held-out, 240 prompts |
| KLD `low_freq_cm` | 0,12978 | Baseline por frecuencia |
| Mejora vs `random` | 9,59x | KLD |
| Mejora vs `most_overlapping` | 43,34x | KLD |
| Micro-evaluacion 24 prompts | 23/24 (`low_orth_cm`), 21/24 (`low_total_cm`) | Generacion greedy de 16 tokens |
| KLD Prose tras poda 50% | 1,30393 (43,6% vs 66,2% next-token accuracy) | Degradacion no objetivo |
| KLD Prose `deflated95` en L31 | 0,00612 | 30,88x vs `raw95` (0,18895) |
| KLD Prose `raw95` | 0,18895 | Baseline sin deflacion |
| KLD Prose naive | 0,42085 | Baseline ingenua |
| `ccos_raw` / `CKA_gain` en `deflated95` | +0,0343 / +0,0615 | L31 |
| `OrthoMerge SO(k)` max abs(CKA) | 1,11e-16 | Umbral `<= 1e-12` |
| Error relativo pitagogico maximo | 8,35e-07 (profiling), 3,26e-16 (arrays) | Umbral `<= 1e-4` |
| Intervalo de Wilson 95% | [64,6%, 98,5%] | 11/12 en evaluacion generativa |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks publicos amplios en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en MXFP4 ocupa 314,88 GiB (65 shards); no se documenta la VRAM tras la poda del 50% de expertos.
- GPU recomendadas: no disponible; el autor no ejecuto serving real en vLLM ni SGLang, solo inspeccion estatica de PRs no fusionados.
- Cabe en GPU consumer: no disponible; 314,88 GiB excede cualquier GPU consumer individual.
- Opciones de despliegue: vLLM (PR `#71117`, no fusionado) y SGLang (PR `#54467`, abierto) segun `COMPATIBILITY_AUDIT_vLLM_SGLang.md`; no se probo ninguno en vivo.
- Latencia y throughput: no disponibles; no se realizaron pruebas de multi-GPU, latencia, throughput ni VRAM/OOM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| `Atlas3D/ergo-1t-cleave-atlas` | ~1T (segun nombre) | No disponible | Apache 2.0 | Solo artefactos de analisis (2,2 GB); no redistribuye pesos | Repositorio de interpretabilidad y poda sobre `Amazon-FMR/Ergo` |
| `Amazon-FMR/Ergo` | ~1T (segun nombre) | No disponible | No disponible | Checkpoint MXFP4 de 314,88 GiB (65 shards) | Modelo base; revision fijada `5700ec7d...` |
| Alternativas MoE de ~1T | No disponible | No disponible | No disponible | No disponible | No se proporcionan comparativas con otros modelos en la informacion |

No se dispone de datos de benchmarks publicos del modelo base ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- `certifies_zero_unknowns: false`: el autor declara explicitamente que no hay repack materializado de 65 shards, ni ejecucion standalone de `test_repack_ergo_cleaved.py` (0/5 tests ejecutables desde el repositorio), ni serving real en vLLM/SGLang.
- No hay verificacion end-to-end de hashes pre-congelacion: `pre_registered_predictions_ergo_1t.json` es una copia publica saneada cuyo SHA-256 difiere del registrado en `results_ergo_1t.json`.
- La tecnica de rescate `U_sink` se valido post-hoc (7/7 metricas H3 superadas) y no se ha probado prospectivamente en otra arquitectura.
- Cobertura estrecha: 1.200 prompts cortos en ingles (`max_len = 81`), 24 prompts generativos de 16 tokens, sin evaluacion de multi-turno, contexto largo, no ingles, tool use ni seguridad.
- Degradacion de prosa no objetivo: eliminar el 50% de expertos reduce la precision next-token de prosa del 66,2% al 43,6% (KLD 1,30393) sin fine-tuning de recuperacion.
- Tolerancias pre-medicion: Gate 0 observo `max_logit_abs_diff = 1.625` en BF16 (umbral inicial `< 1e-2`) y Gate 1 excedio `1e-12` de ortonormalidad en 49/63 capas (max 2,67e-12 en L5).
- No se redistribuyen pesos del modelo base y no se garantiza compatibilidad con revisiones distintas de `5700ec7df58ec686f71aff5705e640c03aa530f9`.
- `SHA256SUMS.txt` cubre 35 ficheros y excluye `.gitattributes` y el propio `SHA256SUMS.txt`; cualquier revision solo de `README.md` invalida su digest.
- Licencia Apache 2.0 en el repositorio de artefactos; la licencia del modelo base `Amazon-FMR/Ergo` no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/ergo-1t-cleave-atlas
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- PR vLLM `#71117` (commit `e21ff01bf2d8...`, no fusionado): no disponible como URL directa en la informacion
- PR SGLang `#54467` (commit `f27c133cb24d...`, abierto): no disponible como URL directa en la informacion
- Ficheros citados en el repositorio: `expert_cleave_atlas.json`, `results_ergo_1t.json`, `ergo_1t_cross_family_and_verdict.json`, `pre_registered_predictions_ergo_1t.json`, `COMPATIBILITY_AUDIT_vLLM_SGLang.md`, `SHA256SUMS.txt`, `test_repack_ergo_cleaved.py`
