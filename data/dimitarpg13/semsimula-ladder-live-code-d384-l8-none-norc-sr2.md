# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2

## Resumen

SO-CODE L8-CODE es un modelo de lenguaje de investigación desarrollado por dimitarpg13 que explora una arquitectura no transformer, sin atención y basada en mecánica lagrangiana conservativa. El modelo representa cada capa como un paso de integración de un flujo de segundo orden amortiguado sobre un potencial escalar aprendido, de modo que la profundidad añade pasos de integración en lugar de capacidad paramétrica. Esta variante concreta (L8-CODE) fija un tiempo total de integración T = L · Δt = 8 y lo reparte en ocho capas con Δt = 1, igualando la profundidad de un GPT-2 de referencia.

El objetivo del estudio es determinar si la profundidad sigue aportando mejoras en la perplejidad sobre código Python cuando se mantiene constante el presupuesto de tokens de entrenamiento (315.392.000 tokens). El modelo se entrena sobre CodeParrot clean y se evalúa en el split de validación del mismo corpus, con un resultado de perplejidad asentada de 5,35 frente a 6,00 del modelo base de dos capas (SO-CODE) y 4,96 del GPT-2 emparejado.

Con 76.731.865 parámetros y licencia CC-BY-4.0, es relevante como pieza de un estudio de ablación de mecanismos pre-registrado, no como modelo listo para producción. Su interés reside en la comparación controlada de profundidad, el uso de inferencia con memoria constante y la eliminación total del mecanismo de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo, no transformer y sin atención; flujo de segundo orden amortiguado sobre potencial escalar aprendido (integración BAOAB, potencial gaussiano anisotrópico) |
| Parametros totales | 76.731.865 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento y evaluación a bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por un flujo dinámico: cada capa avanza los estados de token un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido, integrado con el esquema BAOAB. El modelo es completamente conservativo ("fully-conservative"), con geometría riemanniana (métrica de Jacobi y geodésicas riemannianas) y sin ruta de atención. Las capas comparten el banco de pozos del potencial V_θ, el potencial V_φ y los canales de contexto; la profundidad añade pasos de integración, no capacidad. Los 159.756 parámetros extra respecto a SO-CODE corresponden al código de profundidad de las seis capas nuevas (11.520), sus escalas V_φ (6) y las compuertas de destrucción de registros (148.230), que en este modelo conservativo no tienen ruta hacia los tokens.

El entrenamiento usa exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean, con un schedule WSD durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. SO-CODE, L4-CODE y este modelo parten del paso 0 con semilla 0 y los mismos lotes, lo que permite evaluaciones emparejadas paso a paso. La ejecución se completó en 29,5 horas repartidas en dos sesiones de Colab (5,5 s por paso con checkpointing de capas), con reanudación en el paso 15.500 y muestreador de lotes restaurado. Se registraron 0 activaciones del watchdog, una subida máxima de pérdida de 0,069 (paso 13.050), norma de gradiente mediana de 0,38 tras el paso 2.000 (máximo 1,06 en warmup) y monitor de fuga SCAF limpio en las 4 auditorías. Entre los pasos 1.400 y 3.600, 34 de los 45 pasos registrados tuvieron norma de gradiente no finita y el bucle de entrenamiento omitió esas actualizaciones (causa no diagnosticada; ninguna después del paso 3.600). No se reporta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva orientada a código Python, con inferencia de memoria constante por el diseño sin atención.
- Modelado de lenguaje y estimación de perplejidad sobre código (tarea principal del estudio).
- Razonamiento de siguiente token sin mecanismo de atención; no se documentan capacidades de razonamiento multi-paso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés (idioma declarado).
- Capacidades especiales: ninguna declarada (sin modo thinking, sin visión, sin audio).
- Sin atención: no implementa ventana de contexto en el sentido transformer; la memoria de inferencia es constante.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: servir como punto de comparación controlado para estudiar si la profundidad aporta mejoras cuando se mantiene fijo el tiempo total de integración, gracias a su diseño emparejado con SO-CODE y L4-CODE.
- Estudio de modelos sin atención: permite analizar el comportamiento de un flujo lagrangiano conservativo sobre datos de código y medir su brecha frente a un GPT-2 de igual profundidad.
- Ablación de mecanismos pre-registrada: útil para reproducir protocolos de investigación con criterios fijados de antemano y evaluaciones emparejadas paso a paso.
- Referencia de eficiencia de memoria: su inferencia de memoria constante lo hace adecuado para experimentos que comparan coste de memoria frente a modelos con atención, aunque no se documentan cifras de latencia.
- Docencia e investigación sobre modelos basados en energía: sirve como ejemplo ejecutable de modelo de lenguaje con potencial escalar y física informada.
- Reproducibilidad de entrenamiento: el registro detallado de salud de la ejecución (normas de gradiente, pérdidas, reanudaciones) permite estudiar estabilidad de entrenamiento en arquitecturas no convencionales.
- No se recomienda su uso en producción, atención al cliente, generación de código en pipelines ni tareas de agentes, al ser un artefacto de investigación con capacidades limitadas y sin soporte de tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor (perplejidad de validación en bloque de 512, sobre los primeros 2M de tokens de validación de CodeParrot, split a nivel de fichero):

| Modelo | Capas | Δt | Perplejidad asentada | Frente al anterior | Frente a SO-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE (base) | 2 | 4 | 6,00 | — | — |
| L4-CODE | 4 | 2 | 5,48 | −8,5% | −8,5% |
| L8-CODE (este modelo) | 8 | 1 | 5,35 | −2,4% | −10,7% |

Comparación con otras variantes sobre los mismos tokens y schedule:

| Modelo | Qué cambia respecto a SO-CODE | Perplejidad asentada | Frente a SO-CODE |
|---|---|---:|---:|
| GPT-2 emparejado (no en el Hub) | transformer, 8 capas, d = 384 | 4,96 | −17,3% |
| FOCK-CODE (no en el Hub) | ruta de registro Fock activada | 5,66 | −5,6% |
| FO-b-CODE | entrenado como flujo de gradiente de primer orden | 6,55 | +9,2% |

Detalle de este modelo: perplejidad asentada 5,35 (media de las log-perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,26, 5,36 y 5,45); mejor valor 5,26 en el paso 18.000. El modelo cierra el 60% de la brecha de SO-CODE frente al GPT-2 emparejado y deja una brecha del 8,0% a igual profundidad. Análisis emparejado por paso (diferencia media en log-perplejidad, nats):

| Pasos | L8 − L4 | L8 − SO-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | +0,362 (SD 0,073), +43,6% | +0,069 (SD 0,054), +7,1% |
| 8.000–13.000 (11 evals) | +0,001 (SD 0,011), +0,1% | −0,098 (SD 0,006), −9,3% |
| 16.000–19.000 (7 evals) | −0,024 (SD 0,002), −2,4% | −0,112 (SD 0,003), −10,6% |

El modelo va por detrás al principio, se iguala hacia el paso 8.000 y supera a partir del paso 10.500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 76,7M de parámetros en fp32 los pesos ocupan aproximadamente 0,3 GB, pero no se documentan requisitos de memoria de activaciones ni de integración.
- GPU recomendadas: no disponible. El entrenamiento se realizó en sesiones de Colab (GPU no especificada) a 5,5 s por paso con checkpointing de capas.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos (≈0,3 GB en fp32), pero no se confirma ni se indican modelos concretos.
- Opciones de despliegue: solo se declara PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es de memoria constante por el diseño sin atención, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| L8-CODE (este) | 76,7M | bloques de 512 (entrenamiento) | 5,35 | CC-BY-4.0 | Hugging Face |
| L4-CODE | no disponible (menos capas) | bloques de 512 | 5,48 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76,57M | bloques de 512 | 6,00 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible (8 capas, d=384) | no disponible | 4,96 | no disponible | no en el Hub |

La comparación es interna al estudio de ablación; no se dispone de comparación con modelos de propósito general de tamaño similar fuera de esta colección.

## Limitaciones y advertencias

- Es un artefacto de investigación: no está pensado para uso en producción ni para tareas de generación fiables.
- Solo se declara inglés y el entrenamiento se limita a código Python de CodeParrot; el rendimiento fuera de ese dominio es incierto.
- Perplejidad de 5,35 frente a 4,96 del GPT-2 emparejado: mantiene una brecha del 8,0% a igual profundidad.
- El modelo es conservativo y no tiene ruta de atención; las compuertas de destrucción de registros añadidas no tienen efecto sobre los tokens en esta variante.
- Se observaron normas de gradiente no finitas en 34 de 45 pasos entre 1.400 y 3.600, con actualizaciones omitidas y causa no diagnosticada; aunque no reaparecieron tras el paso 3.600, es un caveat de estabilidad.
- Riesgo de alucinación: no evaluado ni documentado; esperable en un modelo de 76,7M de parámetros entrenado solo con 315M de tokens.
- Sesgos conocidos: no documentados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor no garantiza idoneidad para producción.
- No hay soporte documentado de tool calling, agentes, cuantización ni formatos GGUF, lo que limita su integración en stacks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SO-CODE (base de dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE (cuatro capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- FO-b-CODE (flujo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección "Depth on code" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset CodeParrot clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
