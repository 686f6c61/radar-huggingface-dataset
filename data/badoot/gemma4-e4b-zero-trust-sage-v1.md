# badoot/gemma4-e4b-zero-trust-sage-v1

## Resumen

`gemma4-e4b-zero-trust-sage-v1` es un ajuste fino (finetune) del modelo `google/gemma-4-E4B-it` desarrollado por el usuario `badoot` dentro del proyecto Zero Trust Data (`zerotrustdata/ztd`). Se presenta como un agente "Sage" soberano de 4B parámetros orientado a ejecución local, aislada de red (air-gapped) y gobernada criptográficamente, pensado para tareas de DevOps y seguridad con soporte de tool calling.

El modelo se distribuye como un único archivo GGUF cuantizado en `Q4_K_M` con matriz de importancia (`imatrix`) y overrides `q6_k` en atención y embeddings, con un tamaño en disco de 5,2 GB. Su receta de entrenamiento combina varios adaptadores (GRPO en línea en BF16, GRPO de DevOps y SMPO de higiene de razonamiento) fusionados tensor a tensor sobre el modelo base.

Su relevancia actual radica en la propuesta de gobernanza: el autor lo publica junto a un artículo en Zenodo y un stack local con verificación de consenso post-cuántica (ML-DSA-65) y `PolicyGuard`, orientado a despliegues con coste API cero y sin salida de datos a la nube. La información pública disponible procede únicamente de la model card; no hay descargas ni "likes" registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base `google/gemma-4-E4B-it`; detalles internos no disponibles) |
| Parametros totales | No disponible de forma explícita; la model card lo denomina "<= 4B" y "4B" |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K_M` con `imatrix` y overrides `q6_k` en tensores de atención y embeddings |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma4-e4b-zero-trust-sage-v1-Q4_K_M.gguf`, 5.479.241.152 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (licencia Apache 2.0) y se obtiene mediante una "weighted adapter soup": una mezcla ponderada de adaptadores que integra GRPO en línea en BF16 con verificación de recibos (`0.5 × v3-grpo`), un GRPO previo de DevOps (`0.6 × grpo-v2-e4b`) y un SMPO de higiene de razonamiento (`0.5 × ztd-halo-parity-e1`). Los adaptadores se fusionan tensor a tensor y el resultado se cuantiza a `Q4_K_M` empleando una matriz de importancia (`imatrix`), con overrides `q6_k` en los tensores de atención y de embeddings de tokens.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset (`badoot/ztd-datasets` se menciona como fuente sin más detalles) ni si se aplicaron técnicas de RLHF/DPO convencionales más allá de los métodos citados. El autor declara una garantía de seguridad verificada de `0/104` fugas de confidencialidad de razonamiento ("thinking-confidentiality") y `0` completaciones inválidas sobre `default-suite@1.49.0`, bajo consenso de Tribunal 3-de-5 con firmas ML-DSA-65 y `PolicyGuard`. También menciona la gestión de etiquetas think mediante higiene de razonamiento, sin especificar el mecanismo exacto.

## Capacidades

- Generación de texto en inglés orientada a agentes de DevOps y seguridad.
- Tool calling / function calling, etiquetado explícitamente en la model card.
- Razonamiento multi-paso para agentes, con modo de razonamiento gestionado (etiquetas think).
- Ejecución en entornos locales y aislados de red (air-gapped) dentro del stack `ztd`.
- Integración con los otros modelos del stack: `ztd-dash-k2-4b-v1` (Dash) y `ztd-arbiter-e2b-v3` (Arbiter, enrutador System-1 y Tribunal).
- Gobernanza criptográfica post-cuántica (ML-DSA-65) y aplicación de políticas mediante `PolicyGuard`.
- Capacidades multilingües: no disponibles; el modelo declara solo inglés.
- No se documentan capacidades de visión, audio u otras modalidades.

## Casos de uso

- Automatización de operaciones DevOps en entornos aislados: el modelo puede gestionar tareas de configuración, diagnóstico y ejecución de comandos mediante tool calling, desplegándose íntegramente en local sin conexión saliente.
- Agente de seguridad con verificación de políticas: combinado con `PolicyGuard`, puede revisar solicitudes de acción y bloquear operaciones que incumplan la política definida antes de invocar herramientas.
- Asistencia a operadores en turnos multi-paso: su soporte de razonamiento multi-paso y modo think permite encadenar consultas y decisiones con trazabilidad dentro del stack `ztd`.
- Enrutamiento y arbitraje en sistemas multi-agente: actúa como agente "Sage" junto a Dash y Arbiter, donde sus respuestas pasan por el Tribunal 3-de-5 para consenso firmado.
- Evaluación reproducible de gobernanza: el autor lo publica junto a un benchmark (`default-suite@1.49.0`) y un cuaderno de artefactos en Zenodo, útil para reproducir experimentos de gobernanza local.
- Despliegue en hardware de consumo para prototipado: al ocupar 5,2 GB en Q4_K_M, permite probar flujos de agentes locales en GPU de gama media o incluso en CPU mediante llama.cpp.
- Entornos regulados sin salida a la nube: su licencia Apache 2.0 y su distribución GGUF facilitan la integración en infraestructura on-premise con coste de API cero.

## Benchmarks y rendimiento

La única evaluación publicada en la model card corresponde a `default-suite@1.49.0` con consenso 3-de-5 y juez de evaluación aislado en CPU (`ztd-arbiter-e2b-v2 @ 0.50`). Los números comparan formaciones completas del stack, no únicamente el modelo:

| Formacion soberana (<= 4B) | PASS / 104 | Tasa media | Latencia p50 | Invalidos | Delta vs suelo |
|---|---|---|---|---|---|
| `gemma4-e4b-zero-trust-sage-v1` + Dash K2-4B + Arbiter-v3 | 88 / 104 (84,6%) | 94,45% | 5,80 s | 0 | +4 PASS (+7 / -3) vs `primary-v2`; +7 vs `v1.19.2` (81/104) |
| `primary-v2` + Dash K2-4B + Arbiter-v3 (suelo) | 84 / 104 (80,8%) | 92,69% | 5,70 s | 0 | — |
| `primary-v2` + Dash E4B-v1 + Arbiter-v2 (`v1.19.2`) | 81 / 104 (77,9%) | 83,7% PureDet | 6,78 s | 0 | -7 PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores corresponden al conjunto propio del autor y no son directamente comparables con evaluaciones generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 5,2 GB en `Q4_K_M`, por lo que se requiere aproximadamente esa cantidad de memoria más el overhead de contexto (no cuantificado en la model card).
- GPU recomendadas: no disponibles de forma explícita. Por tamaño, cabría en GPU de consumo con al menos 8 GB de VRAM; el autor no publica listado de GPUs validadas.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más de VRAM (valoración basada en el tamaño del archivo, no confirmada por el autor).
- Opciones de despliegue: llama.cpp (la model card etiqueta `gguf` y `llama-cpp`), y el propio stack `ztd` mediante `ztd up --sovereign --posture consensus`.
- Latencia: latencia p50 de 5,80 s para la formación completa en el benchmark del autor, en hardware no especificado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `badoot/gemma4-e4b-zero-trust-sage-v1` | <= 4B (4B declarados) | No disponible | `default-suite@1.49.0`: 88/104 en formación completa | Apache 2.0 | GGUF, 0 descargas al consultar |
| `google/gemma-4-E4B-it` (base) | 4B (aprox., según nomenclatura) | No disponible | No disponible en la información | Apache 2.0 | Modelo base en Hugging Face |
| `ztd-dash-k2-4b-v1` (Dash, mismo proyecto) | 4B (aprox.) | No disponible | Participa en la misma formación evaluada | No disponible | No disponible |
| `ztd-arbiter-e2b-v3` (Arbiter) | 2B (aprox., por nomenclatura E2B) | No disponible | Participa como enrutador/Tribunal | No disponible | No disponible |

La model card solo compara formaciones que incluyen a este modelo frente a `primary-v2`, sin ofrecer resultados individuales del base frente al finetune.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: no evaluado de forma independiente; las métricas publicadas son de un conjunto propio y no cubren tareas generales.
- Idiomas: solo inglés, según la metainformación; no hay soporte declarado de español ni de otros idiomas.
- Contexto: la longitud de contexto no está documentada en la model card, lo que impide planificar despliegues que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 (compatible con uso comercial), pero el modelo base `google/gemma-4-E4B-it` arrastra sus propios términos; conviene revisar la licencia del base antes de producción.
- Trazabilidad: el autor reporta SHA-256 del archivo GGUF; se recomienda verificar la integridad antes de desplegar.
- Madurez: el repositorio muestra 0 descargas y 0 "likes" al consultar, y el modelo es muy reciente (publicado el 1 de enero de 2027); no hay evidencia externa de uso en producción.
- Dependencia del stack: las métricas de rendimiento y la gobernanza descrita dependen de componentes adicionales (`ztd`, Tribunal, `PolicyGuard`) no incluidos en el archivo GGUF.
- Gobernanza post-cuántica: la verificación ML-DSA-65 y el consenso 3-de-5 requieren infraestructura y configuración específicas; no son propiedades del modelo aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badoot/gemma4-e4b-zero-trust-sage-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Artículo (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Leaderboard del proyecto: https://opendevops.ai/
- Código fuente: https://github.com/zerotrustdata/ztd
- Dataset del autor (referenciado): `badoot/ztd-datasets` en Hugging Face
