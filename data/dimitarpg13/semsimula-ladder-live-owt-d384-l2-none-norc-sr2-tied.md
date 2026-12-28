# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied` (SR2-T) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del programa *Semsimula*, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. Se trata de la variante SR2 —el núcleo conservativo con fuerza de pares enrutada— entrenada desde cero con los embeddings de entrada y la cabeza de salida atados (tied embeddings), lo que reduce el recuento de parámetros a 57,27 millones frente a los 76,57 millones de SR2.

El modelo pertenece a la "Generación 3" del proyecto y forma parte de una ablación pre-registrada en cuadrícula (fuerza de pares sí/no × embeddings atados sí/no) sobre OpenWebText, con un presupuesto de entrenamiento idéntico de 532,48 millones de tokens para todos los brazos. Su relevancia es estrictamente metodológica: mide cómo interactúan el atado de embeddings y la fuerza de pares, dos mecanismos que compiten entre sí. El resultado principal es que, con embeddings atados, la fuerza de pares degrada la perplejidad un 3,2 %, por lo que la recomendación del autor es desactivarla en despliegues con embeddings atados.

Con 57,27 millones de parámetros y perplejidad de validación asentada de 61,27 en OpenWebText (bloque 512), es un modelo de escala pequeña, entrenado en inglés y publicado bajo licencia CC-BY-4.0, orientado a investigación en arquitecturas no transformer más que a uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin bloque de atención); potencial escalar con fuerza de pares enrutada, integrador exacto (cfc/BAOAB), geometría riemanniana con métrica de Jacobi |
| Parametros totales | 57.273.422 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (biblioteca pytorch; tamaño del repo 0,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la familia *semsimula*: un núcleo conservativo que modela la generación de texto como un sistema físico con potencial escalar, integrado mediante un esquema exacto (cfc, con integrador BAOAB) y una fuerza de pares enrutada que actúa sobre las representaciones. No emplea bloques de atención ni arquitectura transformer; incorpora elementos de geometría riemanniana (geodésicas riemannianas, métrica de Jacobi), potencial gaussiano anisotrópico y espacio de Fock, según las etiquetas y la documentación del autor. La variante SR2-T ata la matriz de embedding de entrada (50.257 × 384) con la cabeza de salida, manteniendo el sesgo de salida, lo que elimina 19.298.688 parámetros (un 25 %) respecto a SR2.

El entrenamiento se realizó desde cero sobre OpenWebText (split de entrenamiento) con un presupuesto idéntico de 532.480.000 tokens (32.500 pasos × 32 × 512), la misma semilla, corpus, tokenizador y lotes de validación que los demás brazos de la cuadrícula. No se menciona RLHF ni DPO. El run se describe como sano: sin pasos omitidos ni disparadores de watchdog o de picos; la norma global del gradiente superó 1,0 en 52 de los 650 pasos registrados (máximo 5,05 en el paso 17.300). El coste fue de 1,28 s por paso en una A100, con pico de memoria de 20,6 GB en entrenamiento y 25,0 GB con evaluación, con lote 16 × 2 acumulaciones. El autor indica que el atado y la fuerza de pares compiten y que, con embeddings atados, la fuerza de pares empeora el modelo (interacción positiva de 0,035 nats).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), evaluada con perplejidad en OpenWebText.
- Modelado de lenguaje autorregresivo sobre bloques de 512 tokens en la evaluación descrita.
- Investigación en mecanismos: ablación pre-registrada de fuerza de pares y atado de embeddings.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidad multilingüe no documentada (solo inglés).
- Etiquetas de arquitectura experimental: modelo conservativo, energy-based, physics-informed, integrador exacto, sin atención.

## Casos de uso

- Investigación en arquitecturas no transformer: sirve como punto de comparación controlado frente a SR2, SR2-NP y SR2-NP-T para estudiar el efecto del atado de embeddings y de la fuerza de pares en un presupuesto de tokens fijo.
- Reproducción de ablaciones pre-registradas: los resultados y predicciones están documentados en notas del proyecto, lo que permite verificar hipótesis sobre interacciones entre mecanismos.
- Estudio de modelos de energía y sistemas conservativos aplicados al lenguaje: el diseño con potencial escalar e integrador exacto es útil para experimentos sobre dinámicas físicas en representaciones.
- Prototipado académico de bajo coste: con 57 millones de parámetros y un run de 32.500 pasos en una A100, es viable reproducir el entrenamiento con recursos limitados.
- Análisis de estabilidad de entrenamiento: los datos de norma de gradiente y picos documentados permiten estudiar dinámicas de convergencia en modelos conservativos.
- Base para experimentos de escalado de la familia semsimula: la variante tied con menor número de parámetros sirve como referencia para futuros brazos de la cuadrícula de productización.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor | Notas |
|---|---|---:|---|
| Perplejidad de validación | OpenWebText (validation) | 61,27 | Bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) |

Comparación declarada por el autor en la model card (perplejidad asentada, mismo presupuesto de tokens):

| Modelo | Fuerza de pares | Cabeza de salida | Parámetros | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---|---:|---:|---:|---:|
| SR2-T (este modelo) | sí | atada | 57.273.422 | 61,27 | — | 1,230× |
| SR2 | sí | separada | 76.572.110 | 58,32 | +5,1 % | 1,171× |
| SR2-NP | no | separada | 76.434.307 | 58,51 | +4,7 % | 1,175× |
| SR2-NP-T | no | atada | 57.135.619 | 59,35 | +3,2 % | 1,192× |
| gpt2-matched (brazo) | — | atada | no disponible | 49,81 | +23,0 % | 1,000× |

Otros datos declarados: mejor PPL de 59,24 en el paso 31.000; media de las tres últimas evaluaciones (61,38, 61,31, 61,13); interacción positiva de 0,035 nats entre atado y fuerza de pares; coste del atado del +4,9 % (0,049 nats) con fuerza de pares y del +1,4 % (0,014 nats) sin ella. Las cuatro predicciones pre-registradas (ST1 a ST4) resultaron fallidas (MISS) según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,27 millones de parámetros en precisión completa (fp32) serían del orden de 0,23 GB solo de pesos, más activaciones.
- GPU recomendadas: una A100 para entrenamiento (pico de 20,6 GB en entrenamiento y 25,0 GB con evaluación, 1,28 s por paso); para inferencia no se documenta GPU concreta.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de parámetros sugiere que cabría en GPUs de consumo, pero el autor no lo documenta.
- Opciones de despliegue: la biblioteca declarada es pytorch; no se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-T (este modelo) | 57,27 M | no disponible | 61,27 | CC-BY-4.0 | Hugging Face |
| SR2 | 76,57 M | no disponible | 58,32 | no disponible | Hugging Face |
| SR2-NP | 76,43 M | no disponible | 58,51 | no disponible | Hugging Face |
| SR2-NP-T | 57,14 M | no disponible | 59,35 | no disponible | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

Alternativas de la misma categoría (modelos conservativos no transformer del mismo programa): las cuatro variantes SR2/SR2-NP con y sin atado. No se dispone de información sobre modelos externos comparables con arquitectura conservativa similar en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no presenta capacidades documentadas de razonamiento, código, matemáticas ni multilingüismo.
- Solo inglés; cualquier uso en otros idiomas carece de evaluación.
- Longitud de contexto no especificada; la evaluación se ha hecho con bloques de 512 tokens.
- No hay cuantizaciones documentadas ni formatos GGUF; el despliegue en herramientas estándar no está confirmado.
- Riesgo de alucinación no caracterizado en la model card; no hay benchmarks de calidad de generación, solo de perplejidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para producción.
- Las cuatro predicciones pre-registradas fallaron; el autor recomienda desactivar la fuerza de pares en despliegues con embeddings atados, lo que sugiere que la configuración actual no es la óptima de la familia.
- Sesgos derivados de OpenWebText (corpus web en inglés) no analizados.
- Tamaño del repositorio de 0,5 GB; los pesos exactos y su formato no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied
- Modelo SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo SR2-NP-T: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de configuración y puntuación (stage 3d): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3d_SR2_Tied_With_Pair_Force.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
