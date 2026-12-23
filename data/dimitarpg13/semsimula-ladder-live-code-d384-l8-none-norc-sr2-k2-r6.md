# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6

## Resumen

K2-L8-R6-CODE es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por dimitarpg13 dentro de la colección semsimula. No es un transformer: sustituye los bloques de atención por una integración de segundo orden amortiguada de los estados de token en un potencial escalar aprendido, con geometría riemanniana (métrica de Jacobi) y un banco de pozos gaussianos anisotrópicos V_θ. El modelo tiene 8 capas, 2 pozos con actualización de precisión a rango 6, y 53.115.091 parámetros totales (14,5M fuera de los embeddings).

El objetivo de esta variante concreta es un estudio de ablación pre-registrado sobre código Python: medir si aumentar el rango de la actualización de precisión de cada pozo (de 4 a 6) mejora la perplejidad manteniendo fijo el presupuesto de tokens (315.392.000) y el tiempo total de integración (T = L · Δt = 8). El resultado declarado es una perplejidad de validación de 5,5432 (mejora del 2,2% frente al mismo modelo a rango 4), aunque sigue un 12,5% por detrás de un GPT-2 emparejado en parámetros fuera de los embeddings.

Es relevante ahora porque documenta, con llamadas pre-registradas y evaluaciones emparejadas paso a paso, si las arquitecturas conservativas de inspiración física pueden cerrar la brecha con transformers estándar a igualdad de presupuesto de entrenamiento. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer (flujo amortiguado de segundo orden en potencial escalar aprendido, métrica de Jacobi, integrador BAOAB); sin bloques de atención |
| Parámetros totales | 53.115.091 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; tamaño del repo 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es una red conservativa de inspiración lagrangiana: cada capa avanza los estados de token mediante un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar V_θ, con integrador BAOAB y métrica riemanniana de Jacobi. El banco V_θ contiene dos pozos gaussianos anisotrópicos; en esta variante cada pozo actualiza su precisión a rango 6 (en lugar de rango 4), lo que añade 2.950.656 parámetros respecto a K2-L8-CODE. El tiempo total de integración se mantiene fijo en T = L · Δt = 8 repartido en 8 capas. El modelo cuenta con 14,5M parámetros fuera de los embeddings, frente a 14,2M del GPT-2 emparejado.

El entrenamiento usó exactamente 315.392.000 tokens de CodeParrot clean (Python): 19.250 pasos × 32 × 512, con un schedule WSD sobre 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo, desde el paso 0 con semilla 0 y los mismos lotes que SO-CODE, L4-CODE, L8-CODE y K2-L8-CODE para permitir evaluaciones emparejadas paso a paso. La ejecución duró 19,5 h en una sesión (3,65 s por paso), con pico de memoria de 37,1 GB en entrenamiento y 55,4 GB en evaluación, sin normas de gradiente no finitas en los 385 pasos registrados. La validación se hace sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), orientada a código Python.
- Modelado de lenguaje autorregresivo con perplejidad medida en CodeParrot clean.
- Capacidades de razonamiento, matemáticas, visión, tool calling, function calling, uso de agentes y modo thinking: no disponibles (no se documentan en la información proporcionada).
- Multilingüe: no; solo inglés.
- Capacidad especial: el modelo es un artefacto de ablación mecanística con llamadas pre-registradas y diagnósticos de participación de direcciones (participation ratio mediana 4,87 de 6 en la celda 6b-4).

## Casos de uso

- Estudio de ablación arquitectónica: comparar rango 4 frente a rango 6 en el banco de pozos V_θ con presupuesto de tokens y tiempo de integración fijos, usando las evaluaciones emparejadas paso a paso que el autor publica.
- Investigación en modelos conservativos de lenguaje: servir como punto de referencia en la escalera de profundidad (2, 4 y 8 capas) de la colección semsimula para medir el efecto de la profundidad en código Python.
- Reproducción de resultados pre-registrados: el modelo permite verificar las cinco llamadas R6-1 a R6-5 (mejora de rango, ausencia de efecto, perplejidad objetivo, uso de direcciones y estabilidad de gradientes) sobre los mismos lotes y semilla.
- Diagnóstico de mecanismos internos: analizar la participación de las seis direcciones de precisión en los dos pozos mediante las celdas de diagnóstico del notebook del autor.
- Docencia e ilustración de alternativas a la atención: ejemplo ejecutable de un LM no-transformer con integrador BAOAB y métrica de Jacobi, útil para explicar modelos basados en energía y mecánica lagrangiana.
- Experimentos de modelado de código a pequeña escala: con 53M de parámetros y 0,2 GB de repo, es viable en una GPU de consumo para probar variantes de schedule o de integrador sobre CodeParrot.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Capas | Pozos | Rango | Parámetros | Perplejidad asentada | Frente a K2-L8-CODE |
|---|---:|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 4 | 76.572.109 | 6,00 | +5,8% |
| L4-CODE | 4 | 8 | 4 | 76.625.361 | 5,48 | −3,2% |
| L8-CODE | 8 | 8 | 4 | 76.731.865 | 5,35 | −5,5% |
| K2-L8-CODE | 8 | 2 | 4 | 50.164.435 | 5,67 | — |
| K2-L8-R6-CODE (este modelo) | 8 | 2 | 6 | 53.115.091 | 5,54 | −2,2% |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | — | 4,96 | −12,5% |

- Perplejidad de validación de este modelo: 5,5432, media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,44; 5,55; 5,64); mejor valor 5,44 en el paso 18.000. Bloque de 512 tokens, primeros 2M tokens de validación de CodeParrot clean.
- Llamadas pre-registradas (propuestas el 2026-11-04, emparejadas frente a K2-L8-CODE en los pasos 16.000–19.000): R6-1 acertada (diferencia emparejada −0,023 nats, DE 0,0016); R6-2 fallada (sin efecto); R6-3 fallada (perplejidad asentada 5,54 frente al objetivo ≤ 5,45); R6-4 acertada (participation ratio mediana 4,87 de 6); R6-5 acertada (ninguna norma de gradiente no finita en 385 pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 53M de parámetros en fp32 serían unos 0,2 GB de pesos, más activaciones y estado del integrador.
- GPU recomendadas: no especificadas. El entrenamiento usó 37,1 GB de pico y la evaluación 55,4 GB, lo que sugiere GPUs de gama alta (A100/H100) para esas fases.
- GPU de consumo: no confirmado; por tamaño de pesos es plausible en RTX 4090 o inferiores, pero el autor no lo documenta.
- Opciones de despliegue: no disponibles (librería pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; solo se reporta 3,65 s por paso de entrenamiento con el checkpoint de fuerza V_φ y sin checkpointing por capa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot clean) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| K2-L8-R6-CODE | 53.115.091 | No disponible | 5,54 | CC-BY-4.0 | Hugging Face |
| K2-L8-CODE | 50.164.435 | No disponible | 5,67 | CC-BY-4.0 | Hugging Face |
| L8-CODE | 76.731.865 | No disponible | 5,35 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | ~14,2M fuera de embeddings | No disponible | 4,96 | No disponible | No en el Hub |

## Limitaciones y advertencias

- Es un artefacto de investigación pre-registrado, no un modelo de producción; el propio autor lo etiqueta como `research`.
- Solo inglés y entrenado exclusivamente en código Python (CodeParrot clean).
- Trailing del 12,5% en perplejidad frente al GPT-2 emparejado en parámetros fuera de los embeddings.
- La única métrica publicada es perplejidad; no hay benchmarks de generación, razonamiento ni código funcional.
- No se documentan cuantizaciones, formatos GGUF ni soporte en motores de inferencia estándar.
- La perplejidad declarada está marcada como no verificada (`verified: false`) en el model-index.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6
- K2-L8-CODE (variante base): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2
- L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notebook de diagnóstico: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
