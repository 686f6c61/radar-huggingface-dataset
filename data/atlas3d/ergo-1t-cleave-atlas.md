# Atlas3D/ergo-1t-cleave-atlas

## Resumen

`Atlas3D/ergo-1t-cleave-atlas` es un repositorio de investigación publicado por Atlas 3D bajo licencia Apache-2.0. No es un modelo de lenguaje en sentido estricto: es un atlas de representaciones, un conjunto de "cartuchos" de puente entre linajes (`platos_key_v1`) y un kit de herramientas de repacking MXFP4 diseñado para operar sobre el modelo base `Amazon-FMR/Ergo`, un MoE de 1.105,55B parámetros de Amazon Frontier Model Research.

El repositorio contiene 37 ficheros (2,10 GiB / 2,25 GB): rankings de energía por capa para los 16.128 expertos enrutados (`expert_cleave_atlas.json`), una base de proyección Woodbury con deflación de sumideros (`sink_woodbury_basis.npz`), estados FP16 y matrices de Gram sobre 1.200 anclas, 11 cartuchos de puente `platos_key_v1` (22 ficheros, 1,61 GiB), predicciones pre-registradas con veredictos auditados (21/29 PASS, 8/29 FALSIFIED), un repacker MXFP4 en streaming (`repack_ergo_cleaved.py`), una suite de tests y una auditoría estática de compatibilidad con vLLM/SGLang.

Su relevancia radica en que documenta evidencia empírica pre-registrada sobre "cleaving" de expertos MoE en subespacios ortogonales y grafting Woodbury con deflación de sumideros, además de proporcionar el repacker físico sin recuantización que genera el checkpoint derivado `Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4`. Se ejecuta localmente en Python 3 contra una copia de solo lectura de `Amazon-FMR/Ergo`, sin GPU para el repacking.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de artefactos de análisis y repacking para un MoE objetivo) |
| Parámetros totales | No disponible (el modelo base `Amazon-FMR/Ergo` tiene 1.105,55B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 físico (E2M1 uint8 + escalas UE8M0 uint8) y BF16 para router/norm; sin dequantización en el repacking |
| Idiomas soportados | Inglés (anclas de diagnóstico en inglés) |
| Licencia | Apache-2.0 (los checkpoints derivados de `Amazon-FMR/Ergo` quedan sujetos a la Amazon Ergo Open-Weights License) |
| Formato de pesos | JSON, NPZ, safetensors (artefactos); no distribuye pesos del modelo base |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que analiza y reempaqueta el MoE `Amazon-FMR/Ergo` (revisión `5700ec7df58ec686f71aff5705e640c03aa530f9`). El perfilado se realizó sobre 1.200 anclas de diagnóstico en inglés (960 de entrenamiento / 240 held-out; `max_len = 81`; 4.862 tokens de Code+Math y 2.076 de Prose) más un micro-eval disjunto de 24 prompts (12 Code+Math / 12 Prose, greedy de 16 tokens). Las predicciones pre-registradas se congelaron el 2026-12-01T18:47:00Z sin haber descargado ningún shard de pesos.

Las innovaciones técnicas documentadas son: (1) cleaving de expertos MoE en subespacios ortogonales, con `H1` 11/11 PASS y un 50% de cleave con KLD de 0,08776 en Code+Math; (2) grafting Woodbury con deflación de sumideros, `H2` 10/11 PASS; (3) el repacker `repack_ergo_cleaved.py`, que corta físicamente MXFP4 empaquetado en orden ascendente de índice con cero dequantización y protege `up_proj_scale` en dim-2 (`hidden_size // 32`). El fallo `0/7` de `H3` sin deflación se atribuye a una fuga rank-1 `U_sink`; la deflación post-hoc `I - U_sink U_sink^T` rescató 7/7 métricas, aunque sin validación prospectiva en una segunda arquitectura.

## Capacidades

- Análisis de geometría de representaciones por capa para 16.128 expertos enrutados.
- Ranking de energía por experto (`expert_cleave_atlas.json`) para selección determinista de expertos a eliminar.
- Cartuchos de puente `platos_key_v1` entre linajes (11 cartuchos, 22 ficheros).
- Repacking físico MXFP4 sin recuantización y sin GPU, con sliding mmap por shard.
- Verificación de integridad mediante `SHA256SUMS.txt` (35 ficheros, de los cuales 34 son artefactos, cartuchos, scripts y licencias).
- Auditoría estática de compatibilidad con vLLM/SGLang (inspección de fuente de PR sin fusionar).
- Suite de tests unitarios (`test_repack_ergo_cleaved.py`), no ejecutable de forma autónoma desde el repositorio.
- No ofrece capacidades de inferencia: no genera texto, código ni razonamiento por sí mismo.

## Casos de uso

- Investigación de interpretabilidad MoE: analizar la geometría de representaciones por capa con `sink_woodbury_basis.npz` y los rankings de energía para identificar subespacios redundantes.
- Compresión determinista de checkpoints: ejecutar `repack_ergo_cleaved.py` contra una copia de `Amazon-FMR/Ergo` para producir checkpoints del 50% (128 expertos, 314,88 GiB) o del 25% (192 expertos, 448,94 GiB) sin recuantizar.
- Reproducción de resultados pre-registrados: validar `H1` (cleaving ortogonal) y `H2` (grafting Woodbury) contra las predicciones congeladas y los veredictos auditados.
- Auditoría de fuga `U_sink`: estudiar la fuga rank-1 que invalida `H3` sin deflación y reproducir la deflación `I - U_sink U_sink^T`.
- Puente entre linajes: emplear los cartuchos `platos_key_v1` para transferir representaciones entre arquitecturas emparentadas.
- Integración en pipelines de CI de modelos: verificar checksums y ejecutar el dry-run de esquema antes de cualquier repacking en producción.
- Evaluación de compatibilidad de serving: revisar `COMPATIBILITY_AUDIT_vLLM_SGLang.md` antes de desplegar el checkpoint derivado en vLLM o SGLang.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| H1 (cleaving ortogonal) | 11/11 PASS | 50% cleave, KLD Code+Math 0,08776 |
| H2 (grafting Woodbury) | 10/11 PASS | Falla `raw95` CKA sign flip |
| H3 (raw `last_token` Zone-2) | 0/7 FALSIFIED | Sin deflación |
| H3 (deflación `I - U_sink U_sink^T`) | 7/7 rescatado | Post-hoc, sin validación prospectiva |
| Total pre-registrado | 21/29 PASS, 8/29 FALSIFIED | — |
| Prose held-out tras cleave 50% | KLD 1,30393; 43,6% vs 66,2% de precisión | Sin fine-tuning |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repacking: ~4,8 GiB de RAM pico por shard MoE de 9,7 GB; no requiere GPU.
- CPU/GPUs recomendadas: no disponible (el repacking es agnóstico de GPU).
- Almacenamiento: repositorio 2,10 GiB (2,25 GB); fuente `Amazon-FMR/Ergo` 583,00 GiB (625,99 GB); checkpoint de salida 314,88 GiB al 50% o 448,94 GiB al 25%.
- Cabida en GPU consumer: no aplica al repositorio; el checkpoint derivado de 314,88 GiB no cabe en GPUs consumer.
- Despliegue: no aplica al atlas; el checkpoint derivado apunta a vLLM/SGLang, aunque no se registró ninguna ejecución de serving en vivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `Atlas3D/ergo-1t-cleave-atlas` | `Amazon-FMR/Ergo` | `Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4` |
|---|---|---|---|
| Tipo | Atlas y toolkit (sin pesos) | MoE base 1.105,55B | Checkpoint derivado al 50% |
| Parámetros | No aplica | 1.105,55B | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | Amazon Ergo Open-Weights License | Amazon Ergo Open-Weights License |
| Dispertar | Artefactos de análisis y repacking | Motor base | 128 expertos por capa tras cleave |

No se identifican otros repositorios comparables en la información disponible.

## Limitaciones y advertencias

- `certifies_zero_unknowns: false`: el propio repositorio declara incertidumbre no certificada.
- 8/29 predicciones pre-registradas falsificadas; el `H3` post-hoc (7/7) no se ha validado prospectivamente en una segunda arquitectura.
- `test_repack_ergo_cleaved.py` falla al importarse de forma autónoma (`FileNotFoundError` por `ergo_streaming_model.py` no incluido; 0/5 tests ejecutables standalone).
- No hay forward pass completo de 65 shards repackados ni ejecución en vivo de vLLM/SGLang; `COMPATIBILITY_AUDIT_vLLM_SGLang.md` es inspección estática de PR no fusionados.
- Frontera de hash pre-scrub: el `pre_registered_predictions_ergo_1t.json` público (`28f9ed33bc8f...`) difiere en SHA-256 del digest congelado (`d40f54bd3dfc...`) en `results_ergo_1t.json`.
- El cleaving al 50% en Code+Math degrada Prose held-out (KLD 1,30393, 43,6% vs 66,2%) sin fine-tuning.
- No se evaluaron contexto largo, idiomas distintos del inglés, multi-turno, uso de herramientas ni seguridad.
- Restricción de licencia: el repositorio es Apache-2.0, pero los checkpoints derivados de `Amazon-FMR/Ergo` quedan sujetos a la Amazon Ergo Open-Weights License.
- `SHA256SUMS.txt` cubre 35 ficheros incluyendo un digest de README anterior; las actualizaciones de la ficha no modifican los 34 artefactos.

## Enlaces

- Repositorio: https://huggingface.co/Atlas3D/ergo-1t-cleave-atlas
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Checkpoint derivado: https://huggingface.co/Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4
