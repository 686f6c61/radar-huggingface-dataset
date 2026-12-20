# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16` es un modelo de lenguaje "conservativo" de investigación, desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: cada fuerza aplicada sobre un token es el gradiente de un potencial aprendido a contexto fijo, sin mecanismo de atención, sin ruta de registro y sin campo de intercambio. Se entrenó sobre Python del dataset CodeParrot clean con 53,1 millones de parámetros y 8 capas, y su interés reside en la ablación que documenta: el número de pasos de integración N se sortea en cada paso del optimizador entre {8, 12, 16}, de modo que la pila completa de capas "refina" sobre una banda de conteos de pasos.

El modelo es la variante de entrenamiento con pasos variables (VS) del modelo K2-L8-R6-CODE, con el que comparte arquitectura, parámetros y lotes de entrenamiento; solo cambia el muestreo de N. Evaluado a N = 8 sobre el split de validación de CodeParrot clean (bloque de 512 tokens), alcanza una perplejidad asentada de 5,65, un 13,9 % por detrás de un GPT-2 emparejado por presupuesto de tokens (4,96). Su relevancia es experimental: demuestra que una pila entrenada a varios pasos mantiene la misma función dentro de 0,01 nats en todos los conteos de 8 a 16, incluidos seis nunca vistos.

Es un artefacto de investigación pre-registrada, con licencia CC-BY-4.0, pesos en formato PyTorch y tamaño de repositorio de 0,2 GB. No está pensado para producción, sino para estudiar mecánica lagrangiana aplicada a modelos de lenguaje, geometría riemanniana y alternativas sin atención con memoria constante en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer, sin atención (energy-based, potencial escalar lagrangiano; integrador BAOAB con potencial gaussiano anisotrópico, métrica de Jacobi) |
| Parametros totales | 53.115.092 (14,5 M fuera de los embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de "conservative language models": en lugar de atención, la dinámica de cada token se define como el gradiente de un potencial escalar aprendido a contexto fijo, integrado mediante un esquema BAOAB sobre una métrica de Jacobi (geometría riemanniana). La pila tiene 8 capas, 2 pozos ("wells") de rango 6 y una dimensión d384; la única excepción no conservativa es el término straight-through de la selección top-k de la fuente del potencial de pares, que puede eliminarse en evaluación con un coste de 0,0006 nats. La inferencia tiene memoria constante al no requerir atención.

El entrenamiento consumió exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre los mismos lotes que K2-L8-R6-CODE, con N = 8, 12 y 16 sorteados en 6.525, 6.416 y 6.309 pasos respectivamente. El tiempo de integración se mantiene fijo en T = 8 y cada paso j usa la capa entrenada ⌊8j/N⌋. La ejecución se relanzó desde el paso 500 y continuó en dos sesiones de Colab; el pico de memoria fue de 63,6 GB en entrenamiento y 55,4 GB en evaluación, con 5,5 s por paso, norma de gradiente mediana de 0,41 tras el paso 2.000 y un único pico de 3,97 en el paso 12.000 (grupo V_φ, recortado). No se registraron pasos omitidos ni gradientes no finitos en los 385 pasos registrados.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje con perplejidad de validación de 5,65 en bloque de 512 tokens.
- Inferencia con memoria constante (sin caché KV ni atención).
- Refinamiento de la pila completa: al subdividir las 8 capas en N pasos de tamaño 8/N, la función computada se mantiene dentro de 0,01 nats para N entre 8 y 16 y dentro de 0,08 nats para N = 32.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: no disponible (solo inglés).

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de comparación controlado frente a transformers de presupuesto equivalente (GPT-2 emparejado) para medir la brecha de perplejidad en código Python.
- Estudio de refinamiento de profundidad: permite experimentar con la subdivisión de capas en N pasos sobre un tiempo de integración fijo, verificando la invariancia de la función computada entre N = 8 y N = 16.
- Ablaciones de mecanismos: al compartir arquitectura y lotes con K2-L8-R6-CODE, aísla el efecto del entrenamiento con pasos variables (VS) frente a un N fijo.
- Validación de modelos de energía conservativos: útil para comprobar empíricamente que un potencial escalar con integrador BAOAB puede entrenarse a escala de 53 M de parámetros sin gradientes inestables.
- Reproducción de estudios pre-registrados: los registros de ejecución (pasos, normas de gradiente, monitor SCAF) permiten replicar el protocolo y auditar la salud del entrenamiento.
- Evaluación de memoria constante en inferencia: escenario de interés para despliegues con restricciones de memoria donde una caché KV creciente no es viable, aunque el modelo no está optimizado para producción.
- Docencia y experimentación con mecánica lagrangiana aplicada a NLP: ilustra cómo formular la generación de tokens como dinámica conservativa sobre una variedad riemanniana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Capas | Pozos | Rango | Entrenado a N | Perplejidad asentada | Frente al GPT-2 emparejado |
|---|---:|---:|---:|---|---:|---:|
| L8-CODE | 8 | 8 | 4 | 8 | 5,35 | +8,0 % |
| K2-L8-CODE | 8 | 2 | 4 | 8 | 5,67 | +14,3 % |
| K2-L8-R6-CODE | 8 | 2 | 6 | 8 | 5,54 | +11,8 % |
| K2-L8-R6-VS-CODE (este modelo) | 8 | 2 | 6 | 8, 12, 16 | 5,65 | +13,9 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | — |

La perplejidad asentada de 5,65 es la media de las log-perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,56, 5,65 y 5,74); el mejor valor es 5,56 en el paso 18.000. Se mide en bloque de 512 tokens, a N = 8, sobre los primeros 2 M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero).

Penalización de refinamiento en nats (ln(PPL_N / PPL_8)) en el paso 18.000, para el modelo entrenado solo a N = 8: se reportan valores para N = 4, 6, 9, 10, 11, 12, 13, 14, 15, 16, 24 y 32; el modelo entrenado solo a 8 pasos pierde 1,3 y 1,7 nats en N = 24 y N = 32 respectivamente. Los valores concretos de la tabla de refinamiento del modelo VS no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; con 53,1 M de parámetros y pesos en punto flotante de 32 bits, el modelo ocupa del orden de 0,2 GB, coherente con el tamaño del repositorio.
- GPU recomendadas: no se especifican; el entrenamiento se ejecutó en sesiones de Colab con pico de 63,6 GB, lo que implica GPUs de gama alta (A100/H100 de 80 GB o equivalentes) para reproducir el entrenamiento.
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque no hay datos publicados de inferencia en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye como pesos PyTorch y no es un transformer estándar, por lo que esas herramientas no son aplicables sin adaptación.
- Latencia y throughput: no disponibles; el único dato es 5,5 s por paso de entrenamiento con checkpoint V_φ y sin checkpointing de capas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| K2-L8-R6-VS-CODE (este) | 53,1 M | No disponible | 5,65 | CC-BY-4.0 | Hugging Face |
| K2-L8-R6-CODE | 53,1 M | No disponible | 5,54 | CC-BY-4.0 | Hugging Face |
| K2-L8-CODE | 53,1 M | No disponible | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 53,1 M | No disponible | 5,35 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | ~14,2 M fuera de embeddings | No disponible | 4,96 | No disponible | No en el Hub |

Las alternativas comparables son las variantes de la misma escalera de profundidad del proyecto semsimula; no se han identificado modelos externos equivalentes con los que comparar directamente.

## Limitaciones y advertencias

- Brecha de calidad: la perplejidad es un 13,9 % peor que la de un GPT-2 emparejado por presupuesto de tokens, y el entrenamiento con pasos variables empeora ligeramente respecto a su padre de paso fijo (5,65 frente a 5,54).
- No es un transformer: no es compatible con ecosistemas estándar de inferencia (vLLM, llama.cpp, TGI) sin trabajo de adaptación.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Contexto: no se documenta longitud de contexto; las evaluaciones usan bloques de 512 tokens.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de robustez.
- Riesgo de alucinación: no evaluado; no hay benchmarks de generación, razonamiento ni código funcional más allá de la perplejidad.
- Sesgos: no documentados; el entrenamiento con CodeParrot clean hereda los sesgos del corpus de código Python.
- Caveat técnico: existe un término no conservativo (straight-through de la selección top-k del potencial de pares) que puede eliminarse en evaluación con un coste de 0,0006 nats.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y proceden del propio autor.
- Reproducibilidad: el entrenamiento se repartió entre relanzamientos y sesiones de Colab con autosave por tiempo de reloj, lo que introduce variabilidad en la réplica exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16
- Modelo padre K2-L8-R6-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante K2-L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de refinamiento y entrenamiento con pasos variables: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico de la escalera de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset CodeParrot clean (train): https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean (valid): https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
