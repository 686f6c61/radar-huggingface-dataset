# ahrazzle/aletheia-steelman-lens

## Resumen

`aletheia-steelman-lens` es un micro-modelo clasificador de 599.560 parámetros desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle` en Hugging Face). No es un modelo generativo: es un clasificador dual-stream que recibe un par `(claim, evidence)` —una afirmación y la evidencia que la respalda— y emite dos etiquetas de tres clases más una estimación de confianza. La primera cabeza (`L2`) distingue entre evidencia verificada sólida, fricción de prototipo reparable y obstrucción estructural genuina; la segunda (`L5`) separa reporte honesto de alcance, inflación de alcance y contrabando de vocabulario.

La relevancia del modelo reside en su perfil de despliegue extremo: cabe en 0,63 MiB en INT8, se ejecuta íntegramente en CPU con latencia p50 de 0,23 ms y no requiere GPU ni `torch.load` (usa JSON base64 sin pickle). Está pensado para verificación científica y de afirmaciones en entornos locales, con vocabulario hasheado con SHA-256 que elimina cadenas específicas del corpus de entrenamiento.

La arquitectura es una MLP dual-stream con interacción cruzada explícita: tronco compartido `2048 -> 128`, módulo de interacción `4099 -> 64` y fusión de representaciones `[h_c, h_e, |h_c - h_e|, h_c * h_e, h_x]`. El modelo está entrenado sobre 2.943 pares agrupados en 1.422 grupos disjuntos, con partición 1.913/441/589 (train/val/test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP dual-stream con interacción cruzada explícita (`vocab=2048`, `hidden=128`, `inter=64`, `seed=2026`) |
| Parametros totales | 599.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador sobre pares de texto, no generativo) |
| Tipos de cuantizacion | INT8 simétrico por fila de salida (pesos); sesgos en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON base64 sin pickle (`m4_steelman_lens_int8.json`, 854.057 B); payload binario INT8 de 658.237 B (0,6277 MiB) |

## Arquitectura y entrenamiento

El modelo codifica vectores TF-IDF de `claim` y `evidence` a través de un tronco compartido `2048 -> 128`, calcula interacciones explícitas `|claim - evidence|` y `claim * evidence`, y añade tres escalares estandarizados (solapamiento léxico, numérico y caveat) procesados por un módulo `4099 -> 64`. La representación fusionada `[h_c, h_e, |h_c - h_e|, h_c * h_e, h_x]` alimenta cabezas conjuntas de fallo (`L2`), alcance (`L5`) y confianza.

El vocabulario de 2.048 tokens se ajustó estrictamente sobre el split de entrenamiento y se almacena como digests SHA-256 de 64 bits (`vocab_sha256_prefix16`), lo que elimina cadenas específicas del corpus preservando extracción de features y predicciones bit-idénticas (0,0 de deriva, 0 colisiones). La partición es group-disjoint y deduplicada: 1.913 pares de entrenamiento, 441 de validación y 589 de test (551 reales). No se documenta uso de RLHF ni DPO; es un clasificador supervisado con métricas F1 y ROC-AUC.

## Capacidades

- Clasificación de pares `(claim, evidence)` en dos ejes de tres clases: fallo/verificación (`L2_VERIFIED_SOUND`, `L2_PROTOTYPE_FRICTION`, `L2_REAL_OBSTRUCTION`) y alcance/transferencia (`L5_SCOPE_HONEST`, `L5_SCOPE_INFLATION`, `L5_VOCAB_SMUGGLING`).
- Estimación de confianza asesora por par evaluado.
- Inferencia en CPU sub-milisegundo (p50 0,2303 ms, p99 0,3150 ms en Intel Core i9-11900H).
- Paridad FP32↔INT8 con acuerdo de etiqueta 1,0000 y error absoluto máximo de probabilidad de 0,008324.
- Vocabulario hasheado con SHA-256 que preserva privacidad del corpus.
- Sin dependencia de GPU (`CUDA_VISIBLE_DEVICES=""`) y sin `torch.load` ni pickle.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un clasificador discriminativo.

## Casos de uso

- Verificación de afirmaciones científicas en pipelines de revisión: el modelo clasifica pares `(claim, evidence)` extraídos de abstracts o informes y separa fricción reparable de obstrucción estructural, permitiendo priorizar qué afirmaciones requieren revisión humana.
- Filtrado de reportes de alcance en documentación técnica: la cabeza `L5` detecta inflación de alcance y contrabando de vocabulario en secciones de limitaciones o conclusiones, útil para control de calidad editorial automatizado.
- Auditoría de reproducibilidad en preprints: dado un claim de resultado y la evidencia experimental citada, el modelo marca si la evidencia es sólida o si hay fricción de prototipo, integrándose en flujos de triaje previos a revisión por pares.
- Despliegue en entornos air-gapped o de borde: al ocupar 0,63 MiB en INT8 y correr solo en CPU con `torch` + `numpy`, puede embeberse en estaciones de trabajo sin GPU o en contenedores ligeros para clasificación local de pares textuales.
- Pre-filtro en sistemas de moderación de contenido científico: clasifica afirmaciones y evidencias antes de un modelo mayor, reduciendo coste computacional al resolver en 0,23 ms los casos claros.
- Investigación sobre calibración y paridad de cuantización: su paridad FP32↔INT8 documentada (acuerdo 1,0000, `max_abs_err` 0,008324) lo convierte en banco de pruebas reproducible para estudiar cuantización INT8 por fila en modelos pequeños.
- Control de calidad en generación aumentada por recuperación (RAG): verificar que la evidencia recuperada respalda la afirmación generada antes de mostrarla al usuario, con latencia despreciable en CPU.

## Benchmarks y rendimiento

Evaluado sobre pares `(claim, evidence)` group-disjoint y deduplicados (`n_real = 551`, `n_overall = 589`). Celdas en Macro-F1 (Macro-AUROC entre paréntesis).

| Modelo | Params | Real Fault (L2) | Real Scope (L5) | Overall Fault (L2) | Overall Scope (L5) |
|---|---:|---:|---:|---:|---:|
| Baseline keyword de referencia | 0 | 0,5838 | 0,7472 | 0,5787 | 0,7926 |
| Baseline keyword clean-slate | 0 | 0,3010 (0,6305) | 0,3347 (0,6719) | 0,2985 (0,6238) | 0,4422 (0,6995) |
| Baseline lineal TF-IDF | 24.582 | 0,7504 (0,9589) | 0,7863 (0,9331) | 0,7433 (0,9567) | 0,8096 (0,9540) |
| MLP concat single-stream (`seed=42`) | 196.950 | 0,7570 (0,9607) | 0,7949 (0,9400) | 0,7414 (0,9552) | 0,8177 (0,9583) |
| **`aletheia-steelman-lens` (`seed=2026`)** | **599.560** | **0,7658** (0,9493) | **0,8243** (0,9393) | **0,7569** (0,9437) | **0,8355** (0,9584) |
| Control nulo con etiquetas permutadas (`seed=2026`) | 599.560 | 0,3138 (0,4662) | 0,3448 (0,6565) | 0,3130 (0,4668) | 0,3516 (0,5626) |

El modelo promovido supera a los baselines en las cuatro columnas de Macro-F1. El control nulo confirma que las etiquetas aportan señal real. La latencia medida es p50 0,2303 ms y p99 0,3150 ms en CPU Intel Core i9-11900H.

## Requisitos de hardware

- VRAM: 0 GB; el modelo es CPU-only (`CUDA_VISIBLE_DEVICES=""`).
- Huella: 658.237 B (0,6277 MiB) en payload INT8 binario; 854.057 B (0,8145 MiB) en JSON base64 sin pickle.
- GPU: no requiere ninguna; funciona en cualquier CPU x86 con Python 3, `torch` (CPU) y `numpy`.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos de borde.
- Despliegue: script Python propio con `torch` CPU y `numpy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de este tamaño).
- Latencia: p50 0,2303 ms, p99 0,3150 ms (Intel Core i9-11900H). Throughput no documentado explícitamente.
- Entrenamiento multi-seed completo: 9,20 s en CPU (más 0,285 s de tensorización).

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (Macro-F1 overall) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `aletheia-steelman-lens` | 599.560 | No aplica | 0,7569 (L2) / 0,8355 (L5) | Apache 2.0 | Hugging Face |
| Baseline lineal TF-IDF | 24.582 | No aplica | 0,7433 (L2) / 0,8096 (L5) | No disponible | Incluido como referencia |
| MLP concat single-stream | 196.950 | No aplica | 0,7414 (L2) / 0,8177 (L5) | No disponible | Incluido como referencia |

No se dispone de comparación con clasificadores de verificación de afirmaciones de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no soporta otros idiomas.
- No es generativo: no produce texto, no soporta tool calling, agentes, visión ni audio.
- Entrenado sobre un corpus limitado (2.943 pares, 1.422 grupos); la generalización a dominios científicos fuera de la distribución de entrenamiento no está validada.
- Riesgo de falsos negativos y positivos en pares con solapamiento léxico engañoso; el control nulo muestra que sin señal de etiqueta el rendimiento cae a Macro-F1 ~0,31-0,35.
- Las métricas de energía y potencia son telemetría provisional no controlada (`UNCONTROLLED_LAPTOP_NOT_CLAIMED`); no deben citarse como afirmación de eficiencia.
- El vocabulario hasheado con SHA-256 puede colisionar en teoría (documentado 0 colisiones en el corpus de entrenamiento), pero no se garantiza fuera de él.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con solo 23 descargas y 0 likes, lo que implica escasa validación comunitaria.
- No se documenta pipeline de Hugging Face (`pipeline: no disponible`), por lo que la integración requiere código propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-steelman-lens
- Colección Aletheia specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-steelman-lens/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
