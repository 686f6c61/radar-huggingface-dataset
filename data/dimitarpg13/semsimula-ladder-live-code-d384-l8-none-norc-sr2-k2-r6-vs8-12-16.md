# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16

## Resumen

semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto semsimula, una línea de trabajo sobre modelos de lenguaje conservativos (conservative language models) que sustituyen el mecanismo de atención por dinámicas de gradiente sobre un potencial escalar aprendido. El modelo es un transformer alternativo de 8 capas, 53,1 millones de parámetros y sin atención, entrenado sobre Python (CodeParrot clean) con el objetivo de estudiar la relación entre profundidad, número de pasos de integración y calidad de modelado.

La variante concreta que nos ocupa (VS, variable step) se entrena con el número de pasos N muestreado en cada iteración del optimizador del conjunto {8, 12, 16}, manteniendo el tiempo de integración fijo T = 8. Esto permite evaluar si las capas aprendidas se comportan como muestras de un flujo continuo y si el modelo "refina" su función al ejecutarse con más pasos pequeños en lugar de menos pasos grandes.

El modelo alcanza una perplejidad de validación de 5,65 en el bloque 512 sobre CodeParrot clean, un 13,9 % por detrás de un GPT-2 de tamaño equivalente entrenado con los mismos tokens (4,96). Es relevante como evidencia empírica en la investigación de arquitecturas no-transformer con memoria constante en inferencia, y no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model (no transformer, sin atención), basado en potencial escalar y mecánica lagrangiana con pozos anisotrópicos gaussianos, integración BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 53.115.092 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (librería pytorch; repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de modelos de lenguaje conservativos. En lugar de atención, cada fuerza aplicada a un token es el gradiente de un potencial aprendido a contexto fijo, con una única excepción medida (el término straight-through de la selección top-k de la fuente del potencial de pares, que puede eliminarse en evaluación con un coste de 0,0006 nats). La arquitectura incorpora dos pozos de rango 6, 8 capas y una integración con paso variable sobre un tiempo fijo T = 8. No hay ruta de registro ni campo de intercambio; la inferencia tiene memoria constante.

El entrenamiento se realizó sobre CodeParrot clean (Python) durante exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), con el mismo lote que el modelo padre K2-L8-R6-CODE. La diferencia es que el número de pasos N se muestrea en cada paso del optimizador de {8, 12, 16} (6.525, 6.416 y 6.309 pasos respectivamente). El entrenamiento se ejecutó en dos sesiones de Colab tras un relanzamiento desde el paso 500, con 5,5 s por paso, 63,6 GB de memoria pico en entrenamiento y 55,4 GB en evaluación. La norma del gradiente tuvo mediana 0,41 tras el paso 2.000, con un pico de 3,97 en el paso 12.000 (grupo V_φ, recortado), sin pasos omitidos ni normas no finitas en los 385 pasos registrados.

La innovación técnica principal es el estudio de refinamiento: al cortar las 8 capas en más pasos más pequeños sobre el mismo tiempo de integración, el modelo calcula la misma función dentro de 0,01 nats en todos los conteos de pasos de 8 a 16 (incluidos seis no vistos durante el entrenamiento) y dentro de 0,08 nats en 32. El mismo modelo entrenado solo a 8 pasos pierde 1,3 y 1,7 nats en 24 y 32, lo que respalda la hipótesis de que las capas se comportan como muestras de un flujo continuo.

## Capacidades

- Generación de texto y código Python: el modelo está entrenado exclusivamente sobre código Python de CodeParrot clean.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,65 en bloque 512.
- Refinamiento por número de pasos: la misma función se computa con 8, 12, 16 e incluso 32 pasos de integración con degradación acotada.
- Inferencia con memoria constante: al no usar atención, el coste de memoria no crece con la longitud de contexto de la misma forma que en un transformer.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Capacidades multilingües limitadas al inglés y a Python.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar si las capas de una red profunda pueden interpretarse como pasos de un integrador de flujo continuo, gracias a su diseño pre-registrado y a la ablación de mecanismos.
- Estudio de refinamiento por paso de integración: permite medir empíricamente cómo varía la perplejidad al ejecutar el modelo con N = 8, 12, 16, 24 o 32 pasos sobre el mismo tiempo T = 8, lo que es útil para validar teorías de profundidad efectiva.
- Comparación controlada con GPT-2: al compartir tokens y presupuesto de entrenamiento con un GPT-2 emparejado (4,96 de perplejidad), sirve para aislar el efecto de la arquitectura conservativa frente a la atención.
- Docencia y divulgación: la model card documenta con detalle el proceso de entrenamiento (relanzamientos, picos de gradiente, auditorías SCAF), lo que lo convierte en un caso de estudio sobre reproducibilidad en entrenamiento a pequeña escala.
- Experimentos de memoria constante en inferencia: útil para prototipar escenarios donde el coste de memoria de la atención es prohibitivo, aunque con la advertencia de que la calidad es inferior a GPT-2.
- Análisis de mecánica lagrangiana aplicada a NLP: el modelo incorpora potenciales anisotrópicos gaussianos y geometría riemanniana, lo que permite estudiar la dinámica de trayectorias de tokens en el espacio de estados.

## Benchmarks y rendimiento

| Modelo | Capas | Pozos | Rango | Entrenado en N | Perplejidad (bloque 512) | Frente a GPT-2 emparejado |
|---|---:|---:|---:|---|---:|---:|
| L8-CODE | 8 | 8 | 4 | 8 | 5,35 | +8,0 % |
| K2-L8-CODE | 8 | 2 | 4 | 8 | 5,67 | +14,3 % |
| K2-L8-R6-CODE | 8 | 2 | 6 | 8 | 5,54 | +11,8 % |
| **K2-L8-R6-VS-CODE (este modelo)** | 8 | 2 | 6 | 8, 12, 16 | **5,65** | **+13,9 %** |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | — |

Perplejidad de validación en bloque 512 sobre los primeros 2M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El valor "settled" es la media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,56, 5,65 y 5,74); el mejor valor es 5,56 en el paso 18.000. Resultados declarados por el autor, no verificados de forma independiente.

Penalización de refinamiento (ln(PPL_N / PPL_8) en nats, paso 18.000):

| N | 4 | 6 | 12 | 24 | 32 |
|---|---:|---:|---:|---:|---:|
| Entrenado solo a N = 8 (K2-L8-R6-CODE) | +3,683 | +0,690 | +0,251 | +1,3 | +1,7 |
| Este modelo (VS, entrenado a 8, 12, 16) | — | — | — | — | — |

Para el modelo VS, la model card indica que la función se mantiene dentro de 0,01 nats en todos los conteos de pasos de 8 a 16 y dentro de 0,08 nats en 32; los valores numéricos completos de la tabla de refinamiento no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,2 GB, lo que sugiere que el modelo en precisión completa (53,1 M de parámetros) ocupa aproximadamente 0,2 GB en fp32 y menos en fp16.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería poder alojarlo.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el reducido número de parámetros.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es pytorch, por lo que el despliegue requeriría código propio del proyecto semsimula.
- Latencia y throughput: no disponibles; el entrenamiento se ejecutó a 5,5 s por paso en Colab con 63,6 GB de memoria pico, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula K2-L8-R6-VS-CODE (este) | 53,1 M | no disponible (entrenado a 512) | 5,65 | cc-by-4.0 | Hugging Face |
| semsimula K2-L8-R6-CODE | 53,1 M | no disponible (entrenado a 512) | 5,54 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado (referencia del autor) | ~14,2 M fuera de embeddings | 1.024 | 4,96 | no disponible | no en el Hub |
| GPT-2 estándar (117 M) | 117 M | 1.024 | no disponible en esta información | MIT | Hugging Face |

La comparación directa más relevante es con el GPT-2 emparejado por presupuesto de tokens, que supera al modelo en 13,9 % de perplejidad. El modelo padre K2-L8-R6-CODE es ligeramente mejor (5,54 frente a 5,65), lo que sugiere que el entrenamiento con paso variable introduce una penalización de calidad a cambio de la propiedad de refinamiento.

## Limitaciones y advertencias

- Calidad inferior a GPT-2: 13,9 % peor perplejidad que un GPT-2 emparejado en el mismo corpus y presupuesto de tokens.
- Entrenado exclusivamente sobre código Python; no se espera un buen rendimiento en lenguaje natural general ni en otros lenguajes de programación.
- Idioma limitado al inglés (y a Python como dominio).
- Modelo de investigación: no está pensado para uso en producción, y no se documentan procesos de alineación, RLHF ni DPO.
- Riesgo de alucinación y de generación de código incorrecto no cuantificado; no hay evaluaciones de seguridad.
- Longitud de contexto no especificada más allá de los bloques de 512 tokens usados en entrenamiento y evaluación.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para tales fines.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El entrenamiento se realizó en dos sesiones de Colab con relanzamiento desde el paso 500, lo que introduce cierta variabilidad no controlada respecto a un entrenamiento continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6-vs8-12-16
- Modelo padre K2-L8-R6-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Modelo L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Modelo K2-L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas sobre experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del ladder de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
