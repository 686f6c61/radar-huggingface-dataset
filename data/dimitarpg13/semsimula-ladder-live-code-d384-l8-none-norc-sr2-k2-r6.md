# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6

## Resumen

semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6 es un modelo de lenguaje experimental para generación de texto en inglés, desarrollado por el autor independiente dimitarpg13 dentro de su línea de investigación "semsimula". No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar aprendido, donde cada capa avanza los estados de los tokens mediante un paso de integración de un flujo de segundo orden amortiguado en un potencial aprendido (mecánica lagrangiana). El modelo pertenece a un estudio de ablación de mecanismos ("ladder study") pre-registrado, con presupuesto de tokens emparejado entre variantes.

Esta variante concreta (K2-L8-R6-CODE) tiene 8 capas, dos "pozos" en el banco de potencial V_θ, y actualizaciones de precisión de cada pozo a rango 6 en lugar de rango 4. Cuenta con 53.115.091 parámetros totales (14,5M fuera de los embeddings, un 2,3% más que un GPT-2 emparejado) y se entrenó sobre exactamente 315.392.000 tokens de código Python del dataset CodeParrot clean. Su resultado principal es una perplejidad de validación asentada de 5,54 (bloque 512), una mejora del 2,2% frente a la variante de rango 4.

El interés del modelo es fundamentalmente de investigación: explora si la profundidad y el rango de las actualizaciones de precisión ayudan en arquitecturas conservativas sin atención, con memoria constante en inferencia. No está pensado como modelo de producción, sino como evidencia empírica dentro de un estudio comparativo con llamadas pre-registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin atención); flujo de segundo orden amortiguado en un potencial escalar aprendido, integrado con BAOAB; potencial gaussiano anisotrópico con pozos |
| Parametros totales | 53.115.091 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); safetensors no disponible |
| Capas | 8 |
| Pozos (wells) | 2 |
| Rango de actualización de precisión | 6 |
| Parametros fuera de embeddings | 14,5M |
| Dataset de entrenamiento | codeparrot/codeparrot-clean-train (Python) |
| Dataset de evaluación | codeparrot/codeparrot-clean-valid (Python) |
| Tokens de entrenamiento | 315.392.000 (19.250 pasos × 32 × 512) |

## Arquitectura y entrenamiento

El modelo sustituye la pila de atención por un esquema de simulación semántica: cada una de las 8 capas aplica un paso Δt de un flujo de segundo orden amortiguado sobre un potencial escalar aprendido V_θ, manteniendo fijo el tiempo total de integración T = L · Δt = 8 y repartiéndolo en más pasos más cortos al aumentar la profundidad. El potencial es gaussiano anisotrópico con dos pozos, y la integración se realiza con el esquema BAOAB (integrador de dinámica molecular). Las actualizaciones de precisión de cada pozo operan a rango 6, dos direcciones más que la variante de referencia de rango 4. La inferencia tiene memoria constante al no requerir atención sobre el contexto completo.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos de 32 secuencias × 512 tokens) sobre CodeParrot clean, con un schedule WSD (warmup-stable-decay) durante 16.250 pasos seguido de 3.000 pasos a la tasa de aprendizaje mínima, desde el paso 0 con semilla 0 y los mismos batches que las variantes SO-CODE, L4-CODE, L8-CODE y K2-L8-CODE, lo que permite evaluaciones emparejadas paso a paso. La ejecución duró 19,5 h en una sola sesión (3,65 s por paso), con pico de memoria de 37,1 GB en entrenamiento y 55,4 GB en evaluación; no se registraron normas de gradiente no finitas en los 385 pasos monitorizados y el monitor de fugas SCAF se mantuvo limpio en las 4 auditorías. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, orientada a código Python por el corpus de entrenamiento.
- Modelado de lenguaje autorregresivo con perplejidad de validación medida sobre CodeParrot clean.
- Inferencia con memoria constante (sin mecanismo de atención), lo que evita el crecimiento cuadrático del coste con la longitud.
- Participación de las seis direcciones de precisión verificada (ratio de participación mediano de 4,87 sobre 6).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la profundidad y el rango de las actualizaciones de precisión mejoran modelos conservativos sin atención, gracias a su diseño de ablación pre-registrado y presupuesto de tokens emparejado.
- Reproducción de estudios de ablación: al compartir batches y semilla con las variantes de la escalera (SO-CODE, L4-CODE, L8-CODE, K2-L8-CODE), permite reproducir evaluaciones emparejadas paso a paso y verificar las llamadas pre-registradas.
- Experimentación con modelos de energía y potenciales escalares: útil para quienes investigan energy-based models, mecánica lagrangiana aplicada a NLP o integradores de dinámica molecular (BAOAB) en aprendizaje profundo.
- Prototipado de modelado de código a pequeña escala: con 53M de parámetros y entrenamiento sobre Python, puede emplearse como banco de pruebas para técnicas de generación de código en entornos con recursos limitados.
- Estudio de eficiencia en inferencia: su memoria constante en inferencia lo hace adecuado para analizar el coste de contexto largo frente a arquitecturas con atención, en un marco de investigación.
- Docencia y divulgación: como ejemplo didáctico de arquitectura no transformer con formulación física explícita, útil en cursos sobre modelos generativos alternativos.
- Evaluación de calibración y perplejidad: sirve para comparar metodologías de evaluación (perplejidad asentada frente a mejor checkpoint) en modelos pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Modelo | Capas | Pozos | Rango | Parámetros | Perplejidad asentada | Frente a K2-L8-CODE |
|---|---:|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 4 | 76.572.109 | 6,00 | +5,8% |
| L4-CODE | 4 | 8 | 4 | 76.625.361 | 5,48 | −3,2% |
| L8-CODE | 8 | 8 | 4 | 76.731.865 | 5,35 | −5,5% |
| K2-L8-CODE | 8 | 2 | 4 | 50.164.435 | 5,67 | — |
| K2-L8-R6-CODE (este modelo) | 8 | 2 | 6 | 53.115.091 | 5,54 | −2,2% |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | no disponible | 4,96 | −12,5% |

La perplejidad asentada de este modelo es 5,54 (media de las log-perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,44, 5,55 y 5,64), con mejor valor de 5,44 en el paso 18.000. La evaluación se realizó sobre los primeros 2M de tokens de los ficheros de validación de CodeParrot, con partición a nivel de fichero.

Llamadas pre-registradas (propuestas el 2026-11-04, emparejadas frente a K2-L8-CODE sobre los pasos 16.000–19.000):

| Llamada | Predicción | Probabilidad asignada | Resultado | Desenlace |
|---|---|---:|---|---|
| R6-1 | El rango 6 ayuda (diferencia emparejada ≤ −0,010 nats) | 40% | −0,023 (DE 0,0016) | acertada |
| R6-2 | Sin efecto (dentro de ±0,010 nats) | 45% | −0,023 | fallada |
| R6-3 | Perplejidad asentada ≤ 5,45 | 10% | 5,54 | fallada |
| R6-4 | Las seis direcciones en uso (ratio de participación ≥ 4,5 de 6) | 50% | 4,87 | acertada |
| R6-5 | Estable (sin normas de gradiente no finitas) | 85% | ninguna en 385 pasos | acertada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 53M de parámetros en FP32 el peso ocupa aproximadamente 0,21 GB, y en FP16 unos 0,11 GB, más overhead de activaciones.
- Memoria en entrenamiento: 37,1 GB de pico (según el autor); 55,4 GB en evaluación.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con al menos 4-8 GB de VRAM debería poder alojar los pesos en inferencia.
- ¿Cabe en GPU consumer? Sí, por el reducido número de parámetros (53M), aunque no hay confirmación oficial de despliegue.
- Opciones de despliegue: no disponible (el modelo usa PyTorch y una arquitectura no estándar, por lo que vLLM, llama.cpp, Ollama o TGI no lo soportan de forma nativa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| K2-L8-R6-CODE (este modelo) | 53,1M | bloque 512 | 5,54 | CC-BY-4.0 | Hugging Face |
| K2-L8-CODE | 50,2M | bloque 512 | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76,7M | bloque 512 | 5,35 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | ~14,2M fuera de embeddings | no disponible | 4,96 | no disponible | no en el Hub |

La comparación relevante es interna a la colección de ablación del autor. Frente a un GPT-2 emparejado en parámetros fuera de los embeddings, este modelo queda un 11,8% por detrás en perplejidad. No se dispone de comparación con modelos de código de propósito general de tamaño similar (por ejemplo, variantes pequeñas de CodeParrot o CodeGen) en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está diseñado ni validado para uso en producción.
- Entrenado solo en inglés y sobre código Python; el rendimiento fuera de ese dominio es incierto.
- Perplejidad de validación (5,54) superior a la de un GPT-2 emparejado (4,96), por lo que no es competitivo en calidad frente a transformers convencionales de tamaño similar.
- Riesgo de alucinación y de generación de código incorrecto no cuantificado; no hay evaluaciones de tareas downstream (HumanEval, GSM8K, MMLU) en la información disponible.
- Sesgos conocidos: no documentados por el autor.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un modelo de investigación sin garantías, su uso en producción queda bajo responsabilidad del usuario.
- Arquitectura no estándar (sin atención, basada en potencial escalar), lo que limita el soporte en frameworks y herramientas de despliegue habituales.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- El contexto efectivo está fijado en bloques de 512 tokens durante entrenamiento y evaluación; no se documenta soporte para secuencias más largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Variante de referencia K2-L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección del estudio de profundidad sobre código: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de diagnóstico del estudio (celda 6b-4): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-4
- Dataset CodeParrot clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
