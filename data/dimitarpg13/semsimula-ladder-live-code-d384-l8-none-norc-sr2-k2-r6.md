# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6` (K2-L8-R6-CODE) es un modelo de lenguaje experimental de 53,1 millones de parámetros desarrollado por dimitarpg13 dentro de la familia SemSimula, un programa de investigación sobre modelos de lenguaje conservativos no transformer. En lugar de autoatención, el modelo avanza los estados de los tokens mediante un flujo de segundo orden amortiguado (integración BAOAB) en un potencial escalar aprendido V_θ, con un total de tiempo de integración fijo T = L · Δt = 8 repartido en ocho capas de Δt = 1. La inferencia es libre de atención y de memoria constante.

Este checkpoint concreto es una ablación pre-registrada de la escalera de profundidad sobre código Python (dataset CodeParrot clean): mantiene ocho capas y dos pozos en el banco de potenciales, pero eleva el rango de la actualización de precisión de cada pozo de 4 a 6. El resultado declarado es una perplejidad de validación de 5,5432 (bloque 512), una mejora del 2,2 % frente a la variante de rango 4 (5,67) con solo 2,95 millones de parámetros adicionales, aunque sigue un 11,8 % por detrás de un GPT-2 de tamaño emparejado (4,96).

Su relevancia es fundamentalmente metodológica: documenta de forma trazable (predicciones pre-registradas, presupuesto de tokens idéntico, evaluaciones emparejadas paso a paso) si aumentar el rango de las precisiones anisotrópicas de los pozos mejora el modelado de código en una arquitectura sin atención. No es un modelo pensado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo basado en potencial escalar (ParFLM) con integración de flujo lagrangiano amortiguado (BAOAB), 8 capas, 2 pozos, rango 6 |
| Parámetros totales | 53.115.091 (14,5 M fuera de los embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repositorio 0,2 GB |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por una dinámica física: cada capa aplica un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido, con un banco de pozos gaussianos anisotrópicos cuya precisión se actualiza en rango 6 (dos direcciones más que la variante de rango 4). El tiempo total de integración se mantiene fijo en T = 8, de modo que la escalera de profundidad reparte el mismo presupuesto en más pasos más cortos. El integrador es BAOAB, con fuerza calculada desde V_φ y sin checkpointing de capas; el modelo es totalmente conservativo y se describe con geometría riemanniana (geodésicas, métrica de Jacobi). La inferencia no requiere attention y opera con memoria constante.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de `codeparrot/codeparrot-clean-train`, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo, desde el paso 0 con semilla 0 y los mismos lotes que SO-CODE, L4-CODE, L8-CODE y K2-L8-CODE, lo que permite evaluaciones emparejadas paso a paso. La ejecución duró 19,5 horas en una sola sesión (3,65 s por paso), con pico de memoria de 37,1 GB en entrenamiento y 55,4 GB en evaluación, ninguna norma de gradiente no finita en los 385 pasos registrados (mediana 0,38 tras el paso 2.000, máximo 1,40 en warmup), cero disparos de watchdog y monitor de fuga SCAF limpio en las 4 auditorías. No se reporta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada específicamente a código Python.
- Modelado de lenguaje con perplejidad medida sobre CodeParrot clean (validación, bloque 512).
- Inferencia sin atención y con memoria constante, independiente de la longitud de la secuencia.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente.
- Multilingüismo: solo inglés; no hay evidencia de transferencia a otros idiomas.
- El modelo está diseñado como artefacto de investigación para ablaciones de mecanismo, no como asistente conversacional.

## Casos de uso

- Estudio de ablaciones de mecanismo: comparar el efecto del rango de las precisiones de los pozos (rango 4 frente a rango 6) con presupuesto de tokens y lotes idénticos, usando las evaluaciones emparejadas paso a paso que el autor publica.
- Investigación en modelos de lenguaje no transformer: servir como punto de referencia reproducible para medir si una dinámica conservativa de segundo orden puede competir con GPT-2 emparejado en parámetros fuera de embeddings.
- Reproducción de experimentos pre-registrados: el checkpoint permite verificar las predicciones R6-1 a R6-5 declaradas antes del lanzamiento, incluida la participación de las seis direcciones (mediana 4,87 sobre 6).
- Evaluación de eficiencia de memoria: al ser libre de atención y de memoria constante, es útil para probar pipelines de inferencia en escenarios con restricciones de memoria donde la longitud de contexto crece.
- Docencia e ilustración de modelos basados en energía: el modelo sirve para explicar en un curso o taller cómo se entrena un potencial escalar con integración BAOAB sobre datos de código.
- Línea base para extensiones de arquitectura: cualquier propuesta que añada atención lineal, decodificación especulativa o nuevos bancos de pozos puede medirse contra esta perplejidad de referencia (5,54 en validación).
- Análisis de salud de entrenamiento: los registros de norma de gradiente, pérdidas y auditorías SCAF permiten estudiar estabilidad de dinámicas de segundo orden en modelos pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Capas | Pozos | Rango | Parámetros | Perplejidad asentada | Frente a K2-L8-CODE |
|---|---:|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 4 | 76.572.109 | 6,00 | +5,8 % |
| L4-CODE | 4 | 8 | 4 | 76.625.361 | 5,48 | −3,2 % |
| L8-CODE | 8 | 8 | 4 | 76.731.865 | 5,35 | −5,5 % |
| K2-L8-CODE | 8 | 2 | 4 | 50.164.435 | 5,67 | — |
| **K2-L8-R6-CODE (este modelo)** | 8 | 2 | 6 | 53.115.091 | **5,54** | **−2,2 %** |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | −12,5 % |

Métrica: perplejidad de validación en bloque 512 sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El valor asentado 5,5432 es la media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,44, 5,55 y 5,64); el mejor valor es 5,44 en el paso 18.000.

Llamadas pre-registradas (propuestas el 2026-11-04, emparejadas contra K2-L8-CODE en los pasos 16.000–19.000):

| Llamada | Predicción | Probabilidad asignada | Resultado | Veredicto |
|---|---|---:|---|---|
| R6-1 | El rango 6 ayuda: diferencia emparejada ≤ −0,010 nats | 40 % | −0,023 (DE 0,0016) | acierto |
| R6-2 | Sin efecto: dentro de ±0,010 nats | 45 % | −0,023 | fallo |
| R6-3 | Perplejidad asentada ≤ 5,45 | 10 % | 5,54 (5,44 en el paso 18.000) | fallo |
| R6-4 | Las seis direcciones en uso: mediana de la ratio de participación ≥ 4,5 de 6 | 50 % | 4,87 | acierto |
| R6-5 | Estable: ninguna norma de gradiente no finita | 85 % | ninguna en 385 pasos | acierto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 53,1 M de parámetros, en fp16 los pesos ocupan aproximadamente 0,11 GB y en fp32 unos 0,21 GB, más el estado de integración; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no disponible. Durante el entrenamiento se reportó un pico de memoria de 37,1 GB (entrenamiento) y 55,4 GB (evaluación), lo que implica GPU de clase A100/H100 para reproducir el entrenamiento.
- Cabe en GPU de consumo: previsiblemente sí para inferencia dado el tamaño de los pesos, pero el autor no publica mediciones de VRAM de inferencia ni GPUs concretas probadas.
- Opciones de despliegue: no disponible. El modelo se distribuye como pesos PyTorch (`library_name: pytorch`) y no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no ser transformer, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponible. Solo se conoce el coste de entrenamiento: 3,65 s por paso con lote de 32 y secuencia de 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-L8-R6-CODE (este) | 53,1 M | No disponible (bloque 512) | 5,54 | CC-BY-4.0 | Hugging Face |
| K2-L8-CODE | 50,2 M | No disponible (bloque 512) | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76,7 M | No disponible (bloque 512) | 5,35 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | ~14,2 M fuera de embeddings | No disponible (bloque 512) | 4,96 | No disponible | No en el Hub |

La comparación relevante es interna a la escalera SemSimula: frente a K2-L8-CODE, el rango 6 reduce la perplejidad un 2,2 % con 2,95 M de parámetros más; frente a L8-CODE (ocho pozos), recupera el 41 % de la mejora con una novena parte de los parámetros. Frente al GPT-2 emparejado en parámetros fuera de embeddings, sigue un 11,8 % por detrás.

## Limitaciones y advertencias

- Es un modelo de investigación con 53 M de parámetros y 315 M de tokens de entrenamiento: su calidad de generación de código es muy limitada y no debe usarse en producción.
- Riesgo de alucinación alto y no cuantificado: no hay evaluaciones de fidelidad, HumanEval ni benchmarks de código funcional, solo perplejidad.
- Entrenado exclusivamente en Python de CodeParrot clean; no hay evidencia de generalización a otros lenguajes de programación ni a lenguaje natural fuera del dominio.
- Solo inglés; no se ha evaluado el comportamiento en castellano ni en otros idiomas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está validado para aplicaciones reales; el autor no ofrece garantías.
- Las métricas son declaradas por el autor y marcadas como no verificadas (`verified: false`); las llamadas pre-registradas no fueron confirmadas por el autor antes del lanzamiento.
- La arquitectura no es transformer y carece de soporte en los motores de inferencia habituales; integrarla en pipelines estándar requiere trabajo adicional.
- No se dispone de información sobre cuantización, longitud de contexto máxima ni latencia de inferencia.
- Los resultados de la ablación muestran que el rango 4 ya estaba limitado por la cota de Frobenius en la precisión de cada pozo, por lo que la mejora del rango 6 procede de repartir el mismo presupuesto entre más direcciones; no debe extrapolarse a otros regímenes de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- Variante de rango 4 (K2-L8-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- Variante de ocho pozos (L8-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante de cuatro capas (L4-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante de dos capas (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección de profundidad sobre código: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de diagnóstico de la escalera (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
