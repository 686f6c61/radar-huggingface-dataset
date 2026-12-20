# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula, una línea de trabajo sobre modelos de lenguaje "conservativos" basados en mecánica lagrangiana y potenciales escalares aprendidos, en lugar de la arquitectura transformer con atención. Se trata de un modelo *non-transformer* y *attention-free* de 53,1 millones de parámetros entrenado sobre código Python (CodeParrot clean) con un presupuesto de tokens fijo de 315,4 millones.

El modelo pertenece a un estudio escalonado ("ladder study") pre-registrado que investiga si la profundidad ayuda en este tipo de arquitecturas: mantiene fijo el tiempo total de integración T = L · Δt = 8 y lo reparte en más pasos más cortos (8 capas). Esta variante concreta (K2-L8-R6-CODE) usa dos "pozos" en el banco de potenciales V_θ con actualización de precisión a rango 6 en lugar de rango 4, lo que añade 2,95 millones de parámetros respecto a la variante de rango 4.

Es relevante ahora porque documenta de forma transparente un resultado negativo/positivo acotado: el rango 6 mejora la perplejidad un 2,2 % frente al rango 4 (5,54 frente a 5,67) y recupera el 41 % de la ganancia que aportan ocho pozos, con un noveno de sus parámetros. El modelo sigue un 11,8 % por detrás de un GPT-2 emparejado en parámetros no-embedding (14,5M frente a 14,2M). Es un artefacto de investigación con llamadas pre-registradas y métricas de salud de entrenamiento detalladas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo conservativo con potencial escalar aprendido V_θ, flujo de segundo orden amortiguado (integrador BAOAB), espacio de Fock, potencial gaussiano anisotrópico, geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 53.115.091 (14,5M fuera de los embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un "conservative language model": cada capa avanza los estados de token un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido, con integración mediante el esquema BAOAB y un potencial gaussiano anisotrópico. La colección fija el tiempo total de integración T = L · Δt = 8 y lo divide en L = 8 capas de pasos más cortos. El banco de potenciales V_θ tiene dos pozos ("wells"), y la actualización de precisión de cada pozo se realiza a rango 6 en lugar de rango 4, lo que añade dos direcciones por pozo (2.950.656 parámetros más que K2-L8-CODE). El modelo es attention-free y de memoria constante en inferencia, con geometría riemanniana (geodésicas de Jacobi) en la formulación.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate suelo, desde el paso 0 con semilla 0 y los mismos lotes que las variantes SO-CODE, L4-CODE, L8-CODE y K2-L8-CODE, de modo que las evaluaciones son emparejadas paso a paso. La validación se hizo sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero, sin solapamiento). El entrenamiento duró 19,5 h en una sesión (3,65 s por paso), con pico de memoria de 37,1 GB en entrenamiento y 55,4 GB en evaluación; no hubo normas de gradiente no finitas en los 385 pasos registrados (norma mediana 0,38 tras el paso 2.000, máximo 1,40 en warmup) y el monitor de fugas SCAF quedó limpio en las 4 auditorías. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python (entrenado sobre CodeParrot clean).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,54 a bloque de 512 tokens.
- Inferencia con memoria constante (attention-free), lo que evita el coste cuadrático de atención.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no; solo inglés.
- No se documentan capacidades especiales como modo thinking, visión o audio.
- El modelo es un artefacto de investigación para estudiar el efecto de la profundidad y del rango de las actualizaciones de precisión en modelos conservativos.

## Casos de uso

- Estudio de ablación de arquitecturas no-transformer: el modelo sirve para comparar, con evaluaciones emparejadas, el efecto del rango de precisión (4 frente a 6) en el banco de potenciales, manteniendo fijo el presupuesto de tokens y el tiempo de integración.
- Investigación en modelos basados en energía y mecánica lagrangiana: permite reproducir el flujo BAOAB con potencial gaussiano anisotrópico y medir perplejidad en código Python como señal de calidad.
- Validación de hipótesis pre-registradas: el autor publica llamadas pre-registradas (R6-1 a R6-5) y sus resultados, por lo que el modelo es útil como caso de estudio de metodología científica reproducible en IA.
- Benchmark de eficiencia de memoria: al ser attention-free y de memoria constante en inferencia, puede usarse para medir el coste de memoria frente a transformers de tamaño comparable en secuencias largas.
- Docencia y divulgación: ilustra cómo se construye un modelo de lenguaje sin atención y cómo se interpreta su perplejidad frente a un GPT-2 emparejado.
- Análisis de salud de entrenamiento: los registros de norma de gradiente, picos de memoria y monitor SCAF permiten estudiar estabilidad de entrenamiento en arquitecturas de segundo orden.
- No se recomienda su uso en producción para generación de código real, dado que su perplejidad es un 11,8 % peor que la de un GPT-2 emparejado y no hay evidencia de calidad funcional del código generado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre CodeParrot clean (Python), split de validación, perplejidad a bloque 512 (media de las tres últimas evaluaciones de 500 pasos):

| Modelo | Capas | Pozos | Rango | Parámetros | Perplejidad settled | Frente a K2-L8-CODE |
|---|---:|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 4 | 76.572.109 | 6,00 | +5,8 % |
| L4-CODE | 4 | 8 | 4 | 76.625.361 | 5,48 | −3,2 % |
| L8-CODE | 8 | 8 | 4 | 76.731.865 | 5,35 | −5,5 % |
| K2-L8-CODE | 8 | 2 | 4 | 50.164.435 | 5,67 | — |
| K2-L8-R6-CODE (este modelo) | 8 | 2 | 6 | 53.115.091 | 5,54 | −2,2 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | −12,5 % |

Resultados de las llamadas pre-registradas (emparejadas frente a K2-L8-CODE en los pasos 16.000–19.000):

| Llamada | Predicción | Probabilidad | Resultado | Desenlace |
|---|---|---:|---|---|
| R6-1 | El rango 6 ayuda: diferencia emparejada ≤ −0,010 nats | 40 % | −0,023 (SD 0,0016) | acierto |
| R6-2 | Sin efecto: dentro de ±0,010 nats | 45 % | −0,023 | fallo |
| R6-3 | Perplejidad settled ≤ 5,45 | 10 % | 5,54 (única eval en paso 18.000: 5,44) | fallo |
| R6-4 | Las seis direcciones en uso: ratio de participación mediana ≥ 4,5 de 6 | 50 % | 4,87 | acierto |
| R6-5 | Estable: ninguna norma de gradiente no finita | 85 % | ninguna en 385 pasos | acierto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 53,1M de parámetros, en fp32 serían ~212 MB de pesos y en fp16 ~106 MB, más overhead de activaciones; el autor reporta 55,4 GB de pico en evaluación (incluyendo el estado de entrenamiento/evaluación y el integrador, no solo inferencia).
- GPU recomendadas: no se especifican; el entrenamiento consumió 37,1 GB de pico, lo que encaja en A100 40/80 GB o H100, pero no en GPUs de consumo para ese régimen.
- Cabe en GPU de consumo: no hay dato confirmado; por tamaño de pesos (0,2 GB de repo) sería viable en GPUs consumer para inferencia, pero el coste del integrador de segundo orden y del potencial no está cuantificado.
- Opciones de despliegue: librería PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un transformer estándar, por lo que estas herramientas probablemente no lo soporten sin adaptación).
- Latencia y throughput: no disponibles; solo se reporta 3,65 s por paso de entrenamiento en el hardware del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot valid, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| K2-L8-R6-CODE (este) | 53,1M | no disponible | 5,54 | CC-BY-4.0 | Hugging Face |
| K2-L8-CODE | 50,2M | no disponible | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76,7M | no disponible | 5,35 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76,6M | no disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (14,2M fuera de embeddings) | no disponible | no disponible | 4,96 | no disponible | no en el Hub |

La comparativa relevante es interna a la escalera SemSimula: frente a K2-L8-CODE, el rango 6 mejora un 2,2 % con 2,95M más de parámetros; frente a L8-CODE (ocho pozos) queda un 3,6 % peor con 23,6M menos de parámetros; y frente al GPT-2 emparejado queda un 11,8 % peor. No se dispone de comparación con otros modelos de código de tamaño similar fuera de esta colección.

## Limitaciones y advertencias

- Es un modelo de investigación, no un modelo de producción: no hay evaluación funcional de código generado (solo perplejidad).
- Sesgos conocidos: no disponibles; el entrenamiento se limita a CodeParrot clean en Python, por lo que el dominio está muy acotado y no cubre otros lenguajes ni texto general.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 53M entrenado con 315M tokens, la calidad de generación es limitada y la perplejidad es un 11,8 % peor que un GPT-2 emparejado.
- Limitaciones de contexto e idioma: solo inglés y código Python; longitud de contexto no documentada, evaluado a bloque de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías.
- Caveats para producción: no es compatible de forma documentada con servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama); la arquitectura attention-free y el integrador BAOAB requieren código propio; los benchmarks están marcados como no verificados (`verified: false`); el resultado de rango 6 se interpreta como que el espectro de rango 4 mostraba el límite de Frobenius en la precisión de cada pozo, por lo que la mejora es acotada.
- El modelo no ha sido confirmado por el autor en las llamadas pre-registradas (propuestas antes del lanzamiento y puntuadas tal como se propusieron).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Colección "depth-on-code" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Variante K2-L8-CODE (rango 4): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Variante L8-CODE (ocho pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Notas de diagnóstico de la escalera (celda 6b-4): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-4
- Repositorio del paper SemSimula: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
