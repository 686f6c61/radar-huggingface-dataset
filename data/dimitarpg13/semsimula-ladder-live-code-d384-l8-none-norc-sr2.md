# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2

## Resumen

semsimula-ladder-live-code-d384-l8-none-norc-sr2 (L8-CODE) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, una línea de modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de bloques de atención. El modelo se entrena sobre código Python (CodeParrot clean) y resuelve una pregunta concreta de ablación: si la profundidad ayuda en un modelo conservativo de este tipo cuando el tiempo total de integración se mantiene fijo en T = L · Δt = 8 y se reparte en más pasos de menor tamaño.

Con 8 capas y Δt = 1, el modelo alcanza una perplejidad de validación de 5.35 en el bloque 512, mejorando un 2.4% respecto a la variante de 4 capas (5.48) y un 10.7% respecto a la de 2 capas (6.00), pero quedando un 8.0% por encima del GPT-2 emparejado (4.96). Es relevante como evidencia experimental pre-registrada sobre arquitecturas no-transformer en código, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no-transformer (sin bloque de atención), flujo de segundo orden amortiguado en un potencial aprendido; integrador BAOAB, potencial gaussiano anisotrópico, geometría riemanniana (métricas de Jacobi) |
| Parametros totales | 76.731.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0.3 GB) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por una dinámica conservativa: cada capa avanza los estados de los tokens un paso Δt de un flujo amortiguado de segundo orden en un potencial escalar aprendido, integrado con el esquema BAOAB y un potencial gaussiano anisotrópico sobre una geometría riemanniana con métricas de Jacobi. En esta variante de 8 capas, cada capa aplica Δt = 1, manteniendo el tiempo total de integración T = 8 idéntico al de las variantes de 2 capas (Δt = 4) y 4 capas (Δt = 2), de modo que la única variable que cambia es la profundidad. Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; los 159.756 parámetros adicionales respecto a SO-CODE corresponden al código de profundidad del banco (11.520), las escalas de V_φ (6) y las puertas de destrucción de registros (148.230), que no tienen camino hacia los tokens en este modelo solo conservativo.

El entrenamiento cubre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean train, con un schedule WSD durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. SO-CODE, L4-CODE y L8-CODE parten del paso 0 con semilla 0 sobre los mismos lotes, por lo que sus evaluaciones están emparejadas paso a paso. La ejecución duró 29,5 h en dos sesiones de Colab (5,5 s por paso con checkpointing de capas), con reanudación en el paso 15.500. Se registraron 34 de 45 pasos con norma de gradiente no finita entre los pasos 1.400 y 3.600, cuyas actualizaciones se omitieron; la causa no se diagnosticó y no hubo casos posteriores al paso 3.600.

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5.35 en bloques de 512 tokens.
- Capacidad de razonamiento multi-paso implícita en la integración de 8 pasos de flujo (no hay modo thinking explícito).
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de visión, audio ni multimodalidad.
- Monolingüe en inglés; no se documenta soporte multilingüe.
- Sin bloque de atención: el mecanismo de contexto se basa en canales de contexto y el banco de pozos compartido.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de datos en una ablación pre-registrada sobre el efecto de la profundidad en modelos conservativos, con evaluaciones emparejadas por paso frente a SO-CODE y L4-CODE.
- Estudio de modelos basados en energía y mecánica lagrangiana: permite reproducir el flujo de segundo orden amortiguado con BAOAB y comparar con variantes de primer orden (FO-b-CODE, perplejidad 6.55).
- Benchmarking de perplejidad en código Python: su perplejidad settled de 5.35 en CodeParrot clean validation sirve como referencia para calibrar modelos de la misma familia con presupuesto de tokens idéntico (315,4 M).
- Análisis de escalado en profundidad con tiempo de integración fijo: útil para estudiar rendimientos decrecientes (la segunda duplicación de capas aporta aproximadamente un cuarto de lo que aportó la primera).
- Reproducción de experimentos pre-registrados: la regla de decisión fijada antes de entrenar L4-CODE (ejecutar L8-CODE si L4-CODE baja más de un 2% respecto a SO-CODE) queda documentada y verificable.
- Docencia e investigación sobre modelos sin atención: ejemplo concreto de arquitectura no-transformer con geometría riemanniana y potenciales gaussianos anisotrópicos aplicada a lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Capas | Δt | Perplejidad settled | vs. SO-CODE |
|---|---:|---:|---:|---:|
| SO-CODE (baseline) | 2 | 4 | 6.00 | — |
| L4-CODE | 4 | 2 | 5.48 | −8.5% |
| **L8-CODE (este modelo)** | 8 | 1 | **5.35** | **−10.7%** |
| GPT-2 emparejado (no en el Hub) | 8 | — | 4.96 | −17.3% |
| FOCK-CODE (no en el Hub) | — | — | 5.66 | −5.6% |
| FO-b-CODE (flujo de primer orden) | 2 | — | 6.55 | +9.2% |

Detalle de la métrica: perplejidad de validación en bloque 512 sobre los primeros 2 M de tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El valor settled es la media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5.26, 5.36, 5.45); el mejor valor es 5.26 en el paso 18.000. El modelo queda un 8.0% por encima del GPT-2 emparejado a igual profundidad.

Diferencias emparejadas por paso (media de la diferencia en log-perplejidad, nats):

| Pasos | L8-CODE − L4-CODE | L8-CODE − SO-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | +0.362 (SD 0.073), +43.6% | +0.069 (SD 0.054), +7.1% |
| 8.000–13.000 (11 evals) | +0.001 (SD 0.011), +0.1% | −0.098 (SD 0.006), −9.3% |
| 16.000–19.000 (7 evals) | −0.024 (SD 0.002), −2.4% | −0.112 (SD 0.003), −10.6% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,7 M de parámetros, en fp32 ocuparía aproximadamente 307 MB de pesos, y en fp16 unos 153 MB, más el estado del integrador y los buffers de contexto.
- GPU recomendadas: el autor entrenó en Colab (5,5 s por paso con checkpointing de capas), lo que sugiere GPU de gama media; no se especifica el modelo exacto.
- Cabe en cualquier GPU consumer actual: con menos de 0,5 GB de pesos en fp32, es viable en GPUs de 4 GB o incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como pesos PyTorch (librería pytorch) y requiere código propio de la familia SemSimula para la integración BAOAB.
- Latencia y throughput: no disponibles; el único dato de coste computacional es el tiempo de entrenamiento (5,5 s por paso con checkpointing).

## Comparativa con modelos similares

| Modelo | Parámetros | Capas / Δt | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| L8-CODE (este modelo) | 76,73 M | 8 / 1 | 5.35 | cc-by-4.0 | Hugging Face |
| L4-CODE | no disponible | 4 / 2 | 5.48 | cc-by-4.0 | Hugging Face |
| SO-CODE | 76,57 M | 2 / 4 | 6.00 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible | 8 (transformer) | 4.96 | no disponible | no está en el Hub |
| FOCK-CODE | no disponible | no disponible | 5.66 | no disponible | no está en el Hub |
| FO-b-CODE | no disponible | 2 (primer orden) | 6.55 | no disponible | Hugging Face |

La comparativa relevante es interna a la familia: el GPT-2 emparejado (8 capas, d = 384) sigue siendo mejor en perplejidad, mientras que L8-CODE cierra el 60% de la brecha de SO-CODE frente a él.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de generación de código fiables.
- Perplejidad un 8.0% peor que el GPT-2 emparejado a igual profundidad; la brecha no se cierra con más capas en esta configuración.
- Monolingüe en inglés y entrenado exclusivamente sobre CodeParrot clean (Python); el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación no evaluado; no hay benchmarks de generación, corrección de código ni tareas downstream.
- Inestabilidad numérica durante el entrenamiento: 34 de 45 pasos con norma de gradiente no finita entre los pasos 1.400 y 3.600 (actualizaciones omitidas, causa no diagnosticada).
- Las puertas de destrucción de registros (148.230 parámetros) no tienen camino hacia los tokens en este modelo solo conservativo.
- No hay soporte documentado de tool calling, agentes, visión ni modo thinking.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni documentación de despliegue.
- No se documentan formatos cuantizados ni integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SO-CODE (baseline, 2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE (4 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- FO-b-CODE (flujo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección depth-on-code (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
