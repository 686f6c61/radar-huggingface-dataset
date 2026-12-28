# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234` (SR4a-CODE) es un modelo de lenguaje experimental desarrollado por dimitarpg13 dentro de la familia semsimula, una línea de investigación de modelos de lenguaje "conservativos" basados en mecánica lagrangiana y potenciales escalares, sin bloques de atención propios del transformer. El modelo es de dos capas, con 76.572.110 parámetros, y está entrenado específicamente sobre código Python del conjunto CodeParrot clean (315.392.000 tokens). Resuelve una pregunta de investigación concreta: si entrenar con un número variable de pasos de integración (de 2 a 4 pasos para un tiempo total T = 8) permite refinar la pila completa de capas (whole-stack refinement) sin degradar el modelo base.

La relevancia radica en que el modelo demuestra que el refinamiento de pila completa funciona dentro de la banda de pasos entrenada (N = 3 y N = 4 mejoran ligeramente respecto a N = 2), pero colapsa fuera de ella (N = 6 y N = 8 pierden más de un nat). Es una pieza experimental de un estudio de escalera (ladder study) pre-registrado, con seguimiento de gradientes en vivo y comparación emparejada con el modelo base SO-CODE. Su perplexidad validada en bloques de 512 tokens es de 6,1423 (media de las tres evaluaciones finales), lo que supone un +2,5% respecto al modelo de referencia.

Es un modelo de investigación, no un modelo de producción: no tiene chat template, no soporta tool calling ni capacidades multilingües, y su único idioma declarado es inglés. Su interés es académico y metodológico para investigadores de arquitecturas no-transformer y modelos basados en energía.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, sin bloques de atención; modelo de lenguaje conservativo con potencial gaussiano anisotrópico, integración tipo BAOAB/CFC sobre espacio de Fock y métrica de Jacobi (geodésicas riemannianas) |
| Parámetros totales | 76.572.110 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | No disponible (pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento
La arquitectura pertenece a la familia semsimula (también etiquetada como parflm): un modelo de lenguaje conservativo donde cada capa avanza los estados de token mediante un paso Δt de un flujo amortiguado de segundo orden. No hay bloques de atención; el mecanismo se apoya en un potencial escalar gaussiano anisotrópico, integración BAOAB, formulación en espacio de Fock y geometría riemanniana con métrica de Jacobi. El modelo tiene dos capas (L = 2) y una dimensión oculta o de embedding de 384 (indicada en el identificador del modelo).

El entrenamiento se realizó sobre codeparrot/codeparrot-clean-train (validación en codeparrot/codeparrot-clean-valid), exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) con un esquema de learning rate WSD: 16.250 pasos de calentamiento y decaimiento, seguidos de 3.000 pasos al nivel mínimo. La innovación clave de esta variante es que el número de pasos de integración N se sortea en cada paso del optimizador de forma uniforme entre {2, 3, 4}, y cada paso j del recorrido usa la capa entrenada ⌊jL/N⌋. No se añade ningún parámetro. El entrenamiento completo requirió 8,3 horas en una sola sesión (1,55 s por paso), con pico de memoria de 60,5 GB en entrenamiento (un paso N = 4 retiene las activaciones de cuatro pasos de capa) y 46,2 GB en evaluación. No se observaron normas de gradiente no finitas; la mediana de la norma tras el paso 2.000 fue de 0,45 y el máximo de 1,94 (paso 750, calentamiento).

## Capacidades
- Generación de texto autoregresiva limitada a código y texto en inglés (pipeline text-generation).
- Perplejidad competitiva dentro de su banda de pasos entrenada sobre Python (6,1423 en bloques de 512 tokens).
- Refinamiento de pila completa: al evaluar con N = 3 y N = 4 pasos por recorrido obtiene ligeras mejoras de perplexidad respecto a N = 2.
- Capacidad de variación de paso (variable-step): el modelo funciona razonablemente en un rango de Δt entre 2,00 y 4,00 para T = 8 fijo.
- Sin soporte de tool calling ni function calling.
- Sin modo de razonamiento explícito ni etiquetas think.
- Sin capacidades multilingües (solo inglés).
- Sin visión, audio ni modalidades adicionales.

## Casos de uso
- Investigación en arquitecturas no-transformer: el modelo sirve como objeto de estudio reproducible para comparar flujos conservativos frente a transformers de presupuesto de tokens equivalente (315M tokens de entrenamiento en 76,5M parámetros).
- Experimentos de integración numérica en redes neuronales: permite comprobar cómo el número de pasos de discretización N afecta a la perplejidad dentro y fuera de la banda entrenada (N = 2, 3, 4 frente a N = 6, 8).
- Contralor de estudios de escalera (ladder studies): forma parte de la colección depth-on-code junto con variantes de 2, 4 y 8 capas y el modelo base SO-CODE, y permite aislar el efecto del entrenamiento multi-paso sin cambiar los pesos.
- Análisis de estabilidad y salud del entrenamiento: documenta métricas de norma de gradiente (mediana 0,45, máximo 1,94) y monitor de fuga SCAF, útiles como referencia para validar entrenamientos análogos.
- Prototipado de modelos de lenguaje basados en energía (EBM) con dinámica lagrangiana: útil para entender la formulación BAOAB con métrica de Jacobi antes de aplicar esa dinámica en dominios fuera del código.
- Reproducción de resultados pre-registrados: el modelo y su protocolo de evaluación emparejada con SO-CODE permiten verificar las afirmaciones del paper (coste +2,5% en N = 2 y ganancia -0,039 nats en N = 3).

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados externamente):

| Conjunto | Métrica | Valor |
|---|---|---|
| CodeParrot clean (Python), split validation | Perplexidad de validación en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos en bloque 512) | 6,1423 |

Comparativa interna del modelo con SO-CODE (modelo base) en refinar la pila completa (T = 8, pérdida medida en 12 lotes fijos de 4 × 512 tokens; penalización ln(PPL_N / PPL_2) en nats):

| N | Δt | Entrenado con N | PPL SR4a-CODE | Penalización SR4a-CODE | PPL SO-CODE | Penalización SO-CODE |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 4,00 | Sí | 5,21 | 0 | 5,06 | 0 |
| 3 | 2,67 | Sí | 5,01 | −0,039 | 9,59 | +0,639 |
| 4 | 2,00 | Sí | 5,07 | −0,027 | 20,91 | +1,418 |
| 6 | 1,33 | No | 8,17 | +0,450 | 50,95 | No disponible (truncado en la model card) |

Evolución de la pérdida de entrenamiento (pasos 16.000–19.250) según el número de pasos N: N = 2 obtiene 1,712; N = 3 obtiene 1,677; N = 4 obtiene 1,688. El modelo se ajusta mejor a N = 3 que al N = 2 de evaluación. Diferencia emparejada SR4a-CODE − SO-CODE en log-perplejidad: +0,052 nats (SD 0,019) en pasos 2.000–4.000; +0,049 (SD 0,011) en 8.000–10.500; +0,034 (SD 0,007) en 11.000–16.000; +0,025 (SD 0,002) en 16.000–19.000.

## Requisitos de hardware
- Pico de memoria en entrenamiento: 60,5 GB para un paso N = 4 (cuatro pasos de capa retienen activaciones).
- Pico de memoria en evaluación: 46,2 GB.
- No se han publicado requisitos de VRAM para inferencia cuantizada ni formatos GGUF disponibles; el repositorio (0,3 GB) contiene pesos PyTorch en precisión de entrenamiento.
- GPU recomendadas: no disponible; por el tamaño del modelo (76,5M parámetros) cabría en una RTX 4090 si se realizara cuantización, pero no hay datos verificados.
- Opciones de despliegue: no disponible; no constan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la naturaleza no-transformer del modelo complica el uso de herramientas estándar de transformers.
- Latencia y throughput estimados: no disponible; sin embargo, el entrenamiento conlleva 1,55 s por paso, indicativo de un coste computacional por paso notable para el tamaño del modelo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Perplejidad en CodeParrot (valid, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR4a-CODE (este modelo) | 76.572.110 | No disponible (entrenamiento en 512 tokens) | 6,1423 | CC-BY-4.0 | Hugging Face |
| SO-CODE (base, mismo autor) | 76.572.110 | No disponible (entrenamiento en 512 tokens) | 6,00 (N = 2) | No disponible en la información proporcionada | Hugging Face |

No se dispone de modelos comparables de terceros en la información proporcionada; el único comparador directo dentro de la misma familia es SO-CODE, con el que comparte exactamente el presupuesto de tokens y el conjunto de lotes.

## Limitaciones y advertencias
- El refinamiento de pila completa funciona solo dentro de la banda de pasos entrenada (N ∈ {2, 3, 4}); con N = 6 la penalización es de +0,450 nats y con N = 8 pierde 1,39 nats, un coste que creció con el entrenamiento.
- El modelo rinde peor que su base SO-CODE al ser evaluado en N = 2 (+2,5%, 6,14 frente a 6,00); el precio de entrenar con step counts variables se paga en la condición que se usa para evaluar.
- El modelo está entrenado exclusivamente en inglés y sobre código Python, con un vocabulario y dominio acotados; el rendimiento en otros lenguajes o dominios no está caracterizado.
- No existe evidencia de robustez conversacional, seguimiento de instrucciones ni razonamiento general; no es un modelo para producción ni para tareas de agentes.
- Riesgo de alucinación inherente a un modelo de 76,5M de parámetros y 315M tokens de entrenamiento; la métrica declarada es perplexidad, que no mide corrección funcional del código generado.
- La perplexidad declarada está marcada como no verificada en el model-index y procede de un único conjunto de validación (primeros 2M tokens, split a nivel de fichero), sin intervalos de confianza.
- La auditoría del paso 19.250 imprimió perplexidades NaN, según la model card; las salvaguardas de salud del entrenamiento (SCAF, watchdogs) no detectaron las anomalías en el paso final.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se han declarado condiciones adicionales sobre el dataset de entrenamiento ni sobre el uso de un modelo experimental de investigación.
- No hay soporte de transformers, chat templates ni tool calling; su integración en ecosistemas estándar requerirá trabajo adicional no documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas complementarias sobre experimentos de refinamiento y entrenamiento variable-step: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Celda diagnóstica 6b-7 del ladder notebook: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
