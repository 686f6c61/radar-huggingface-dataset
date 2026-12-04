# Atlas3D/ergo-1t-cleave-atlas

## Resumen

`Atlas3D/ergo-1t-cleave-atlas` no es un modelo de lenguaje en sentido estricto, sino un conjunto de artefactos de diagnóstico, rankings de expertos, bases de proyección y herramientas de repacking construidos sobre el modelo base `Amazon-FMR/Ergo`, un Mixture-of-Experts de 1.105,55B parámetros lógicos (1.082,5B enrutados, 56,91B activos incluyendo embeddings) con 64 capas y 63 capas MoE de 256 expertos enrutados cada una (16.128 expertos totales). El autor, Atlas3D, publica aquí material de interpretabilidad y geometría de representaciones, no pesos del modelo: el repositorio ocupa 2,2 GB y contiene únicamente rankings, cartuchos lineales y scripts.

El interés técnico del artefacto reside en su metodología de evaluación ciega y pre-registrada: 29 predicciones falsables congeladas antes de descargar ningún shard de pesos, evaluadas sobre un corpus de 1.200 prompts de diagnóstico (960 de entrenamiento, 240 de test retenido) más una micro-evaluación generativa disjunta de 24 prompts. El resultado estricto es de 21/29 PASS y 8/29 FALSIFICADAS, con un análisis post-hoc que identifica un único vector sink de rango 1 como causa común de las 8 falsificaciones.

La relevancia para investigadores es doble: por un lado, ofrece evidencia empírica sobre leyes de granularidad en el cleaving de expertos MoE (poda del 50% de expertos con KLD de 0,087 frente a 0,838 de una poda aleatoria); por otro, documenta un sesgo de medición reproducible en métricas de CKA entre linajes de modelos, atribuible a un vector sink que concentra hasta el 92,4% de la norma L2 al cuadrado en la posición 0 y se filtra a estados de último token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (modelo base Amazon-FMR/Ergo); el repo contiene artefactos de diagnóstico, no pesos |
| Parametros totales | 1.105,55B lógicos (modelo base referenciado) |
| Parametros activos | 56,91B incluyendo embeddings; 1.082,5B enrutados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (slicing físico determinista documentado); otras no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no redistribuye pesos; scripts de repacking y artefactos JSON/binarios de proyección |
| Capas | 64 (63 capas MoE) |
| Expertos enrutados | 256 por capa MoE, 16.128 totales |
| Revisión del modelo base | 5700ec7df58ec686f71aff5705e640c03aa530f9 |
| Tamaño del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

El modelo base `Amazon-FMR/Ergo` es un transformer con arquitectura Mixture-of-Experts de 64 capas, de las cuales 63 son MoE con 256 expertos enrutados cada una, sumando 16.128 expertos. Los artefactos de este repositorio se organizan en tres ejes: rankings de cleaving de expertos ortogonales a subespacios, una base de proyección Woodbury con deflación de sink y cartuchos lineales de puente entre linajes (`platos_key_v1`). El toolkit de slicing físico MXFP4 es determinista y permite reconstruir particiones del modelo sin redistribuir pesos.

El entrenamiento del modelo base no se detalla en la información disponible. La metodología del artefacto sí es explícita: 29 predicciones falsables pre-registradas el 2026-12-01T18:47:00Z con cero shards de pesos descargados en el momento del congelado, evaluadas sobre 1.200 prompts (960 train / 240 held-out test, 1.200/1.200 roundtrip de tokenizer, 4.862 tokens held-out Code+Math y 2.076 tokens held-out Prose) más 24 prompts generativos disjuntos (12 Code+Math / 12 Prose, greedy a 16 tokens). La innovación técnica destacable es el diagnóstico del vector sink `U_sink` de forma `(8192, 1)`, ajustado únicamente sobre 8.258 tokens de prosa de entrenamiento de Ergo sin entrada de modelos externos, que se filtra de la posición 0 a estados de último token en la capa 31 y explica las 8 falsificaciones mediante un mecanismo de rango 1.

## Capacidades

- Diagnóstico de representaciones: atlas de representación con métricas de CKA, KLD y errores de reconstrucción por capa y zona.
- Cleaving de expertos MoE: rankings `low_orth_cm`, `low_total_cm`, `low_freq_cm`, `random` y `most_overlapping` para poda selectiva de expertos enrutados.
- Proyección Woodbury con deflación de sink: base de proyección `I - U_sink U_sink^T` que recupera métricas de convergencia entre linajes.
- Cartuchos lineales de puente entre linajes (`platos_key_v1`): mapeos lineales entre espacios de representación de modelos externos y Ergo.
- Toolkit de slicing físico MXFP4 determinista para repacking de pesos.
- Evaluación pre-registrada y falsable con scorecard auditable.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible (el artefacto no es un modelo generativo desplegable).
- Capacidades multilingües: limitadas a `en` en los artefactos publicados.

## Casos de uso

- Investigación en interpretabilidad de MoE: usar los rankings de cleaving para estudiar qué expertos son prescindibles sin degradar la distribución de salida, con métricas KLD reproducibles sobre el corpus de 1.200 prompts.
- Poda de producción en modelos Ergo: aplicar el ranking `low_orth_cm` para eliminar el 50% de expertos (8.064 de 16.128, 541,2B parámetros enrutados, ahorro de 268,12 GiB) manteniendo KLD de 0,08776 en Code+Math y 11/12 + 12/12 en la micro-evaluación.
- Auditoría de métricas de similitud entre modelos: replicar el diagnóstico del vector sink para verificar si las métricas de CKA entre linajes están contaminadas por direcciones de norma dominante antes de sacar conclusiones de convergencia representacional.
- Construcción de puentes entre modelos: emplear los cartuchos lineales `platos_key_v1` para mapear representaciones de Qwen3.5-4B, Llama-3.1-405B o Inkling-2-Mini al espacio de Ergo con top-1 de recuperación de 0,750–0,904 en dirección inversa.
- Repacking determinista en MXFP4: usar el toolkit de slicing físico para generar particiones reproducibles del modelo base sin redistribuir pesos, útil en pipelines de despliegue con requisitos de auditabilidad.
- Estudio de leyes de granularidad en MoE: comparar curvas de degradación a 25% y 50% de poda (KLD 0,02869 vs 0,08776 para `low_orth_cm`) para calibrar políticas de enrutamiento y regularización de expertos.
- Validación de pipelines de evaluación: adoptar el esquema de pre-registro con 29 predicciones falsables como plantilla para evaluaciones ciegas reproducibles en otros modelos.

## Benchmarks y rendimiento

Resultados del scorecard pre-registrado estricto (21/29 PASS, 8/29 FALSIFICADAS):

| Track | Score estricto | Medición auditada |
|---|---:|---|
| MoE Cleaving & Granularity Law (H1) | 11/11 PASS | `low_total_cm` 50%: KLD CM 0,08736; `low_orth_cm` 0,08776; `low_freq_cm` 0,12978 (1,49×); `random` 0,83765 (9,59×); `most_overlapping` 3,78640 (43,34×); 8/8 cambios de polaridad |
| Sink-Deflated Woodbury Grafting (H2) | 10/11 PASS | L31 `kappa1 = 0,9877`, `m_sink = 1`, `r_95_raw = 1 → r_deflated_95 = 2.667`, `erank_sem = 645,1`; pico `kappa1` en L46 = 0,995654; a alpha=1,0: Prose KLD raw95 0,18895 vs deflated95 0,00612 (30,88× reducción; 68,78× vs naive 0,42085); `CM_acc` live 0,6357 vs 0,6343 base; `CKA_gain = +0,0615`; OrthoMerge SO(k) `max|CKA| = 1,11e-16` |
| Raw Undeflated Cross-Lineage Convergence (H3) | 0/7 PASS (7/7 FALSIFICADAS) | CKA Z2 último token: 0,5060 vs Qwen3.5-4B; 0,4909 vs Llama-3.1-405B-Base; 0,4889 vs Llama-3.1-405B-Instruct; 0,5004 vs Inkling-2-Mini; 0,3657 vs Clipstral-1024; media 0,4930 vs 8 MoE externos |

Rescate post-hoc con `U_sink` (separado del score estricto, 7/7 recuperadas):

| Modelo externo (d) | CKA Z2 raw | Top-1 raw → Ergo | Top-1 raw Ergo → | CKA nosink post-hoc | Top-1 → Ergo(nosink) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B (2.560) | 0,5060 | 0,550 | 0,858 | 0,8342 | 0,775 |
| Llama-3.1-405B-Base (16.384) | 0,4909 | 0,546 | 0,758 | 0,8703 | 0,746 |
| Llama-3.1-405B-Instruct (16.384) | 0,4889 | 0,533 | 0,767 | 0,8714 | 0,754 |
| Inkling-2-Mini (2.304) | 0,5004 | 0,471 | 0,750 | 0,8573 | 0,696 |
| Clipstral-1024 (1.024) | 0,3657 | 0,113 | 0,242 | 0,6076 | 0,150 |
| Media 8 MoE | 0,4930 | 0,518 | 0,854 | 0,8203 | 0,728 |

Resumen de cleaving `mask_router` a 25% y 50% de poda:

| Brazo | KLD CM 25% | Micro 25% (CM/Pr) | KLD CM 50% | KLD Prose 50% | Micro 50% (CM/Pr) |
|---|---:|---|---:|---:|---|
| baseline_0pct | 0,00000 | 12/12 / 12/12 | 0,00000 | 0,00000 | 12/12 / 12/12 |
| low_orth_cm | 0,02869 | 12/12 / 12/12 | 0,08776 | 1,30393 | 11/12 / 12/12 |
| low_total_cm | 0,02860 | 12/12 / 12/12 | 0,08736 | 1,29946 | 10/12 / 11/12 |
| low_freq_cm | 0,03933 | 10/12 / 12/12 | 0,12978 | no disponible | no disponible |

## Requisitos de hardware

- El repositorio no redistribuye pesos: los 2,2 GB corresponden a artefactos de diagnóstico, rankings, bases de proyección y scripts, no al modelo.
- Para ejecutar el modelo base `Amazon-FMR/Ergo` (1.105,55B lógicos, 56,91B activos) se requiere hardware multi-GPU de clase servidor; VRAM estimada no disponible en la información proporcionada.
- GPU recomendadas para el modelo base: no disponible en la información proporcionada; por tamaño, el despliegue en FP4/MXFP4 requiere agregados de memoria muy superiores a una sola GPU consumer.
- Cabe en GPU consumer: no para el modelo base completo; los artefactos de diagnóstico (2,2 GB) sí son manejables en cualquier equipo.
- Opciones de despliegue: el toolkit MXFP4 de slicing físico es específico del autor; vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparación relevante es con los modelos usados como donantes en el análisis cross-lineage, no con alternativas de la misma categoría de artefacto (no se conocen repositorios equivalentes de atlas de representación sobre Ergo):

| Modelo | Parámetros | Contexto | CKA Z2 raw vs Ergo | CKA nosink vs Ergo | Licencia |
|---|---|---:|---:|---:|---|
| Amazon-FMR/Ergo (base) | 1.105,55B (56,91B activos) | no disponible | — | — | no disponible |
| Qwen3.5-4B | 4B | no disponible | 0,5060 | 0,8342 | no disponible |
| Llama-3.1-405B-Base | 405B | no disponible | 0,4909 | 0,8703 | no disponible |
| Llama-3.1-405B-Instruct | 405B | no disponible | 0,4889 | 0,8714 | no disponible |
| Inkling-2-Mini | no disponible (d=2.304) | no disponible | 0,5004 | 0,8573 | no disponible |
| Clipstral-1024 | no disponible (d=1.024) | no disponible | 0,3657 | 0,6076 | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es desplegable como modelo generativo; solo sirve para diagnóstico, poda y repacking sobre `Amazon-FMR/Ergo`.
- El scorecard estricto es 21/29 PASS con 8 falsificaciones; las recuperaciones post-hoc (7/7) están explícitamente separadas del scoring pre-registrado y no deben presentarse como validación estricta.
- El vector sink `U_sink` concentra el 76,8% medio (92,4% máximo) de la norma L2 al cuadrado en estados de último token en L31, lo que deprime las métricas de CKA raw en 0,33–0,38; cualquier comparación cross-lineage sin deflación está sesgada.
- El idioma declarado es únicamente `en`; no hay evidencia de capacidades multilingües en los artefactos.
- La poda al 50% de expertos degrada severamente la prosa (KLD Prose 1,30 en `low_orth_cm`), aunque mantiene Code+Math; no es una poda segura para cargas generalistas.
- La licencia apache-2.0 aplica a los artefactos del repositorio; la licencia del modelo base `Amazon-FMR/Ergo` no se detalla en la información disponible y debe verificarse antes de uso comercial.
- Riesgo de alucinación: no aplica directamente al artefacto, pero cualquier conclusión sobre convergencia representacional debe controlar el efecto sink documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/ergo-1t-cleave-atlas
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Artefactos citados en la model card: `pre_registered_predictions_ergo_1t.json`, `ergo_1t_z2_cka_mechanism_diagnostic.json`
- Papers, blogs, repos o demos adicionales: no disponibles en la información proporcionada.
