# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2

## Resumen

SO-CODE L8-CODE es un modelo de lenguaje de investigación, de 76,7 millones de parámetros, desarrollado por dimitarpg13 dentro de la familia SemSimula. No es un transformer: es un modelo de lenguaje conservativo (energy-based) en el que cada capa avanza el estado de los tokens mediante un paso Δt de un flujo de segundo orden amortiguado en un potencial escalar aprendido. La colección mantiene fijo el tiempo total de integración T = L · Δt = 8 y reparte ese tiempo en más pasos más cortos, de modo que lo único que cambia entre variantes es la profundidad.

Esta variante concreta tiene 8 capas con Δt = 1, la misma profundidad que el GPT-2 emparejado, y está entrenada sobre código Python de CodeParrot con un presupuesto exacto de 315.392.000 tokens. El resultado principal es que la profundidad sigue ayudando pero con rendimiento decreciente: la perplejidad de validación se asienta en 5,35, un 2,4 % mejor que la versión de 4 capas (5,48) y un 10,7 % mejor que la de 2 capas (6,00), cerrando el 60 % de la brecha frente al GPT-2 emparejado (4,96). Es relevante ahora como evidencia experimental reproducible sobre arquitecturas sin atención y de memoria constante en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based) sin atención, con flujo lagrangiano de segundo orden amortiguado (integrador BAOAB) en un potencial gaussiano anisotrópico; geometría riemanniana con métrica de Jacobi |
| Parametros totales | 76.731.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sustituye la atención por un mecanismo físico: cada capa aplica un paso Δt de un flujo de segundo orden amortiguado sobre un potencial escalar aprendido, con integración mediante BAOAB (dinámica de Langevin). Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; los parámetros adicionales respecto a la variante de 2 capas son el código de profundidad del banco (11.520), las escalas de V_φ (6) y las compuertas de destrucción de registro (148.230), que en este modelo conservativo puro no tienen camino hacia los tokens. Es decir, la profundidad añade pasos de integración, no capacidad. El modelo es totalmente conservativo, sin camino de registro de Fock (etiqueta "norc"), y se apoya en geometría riemanniana con geodésicas y métrica de Jacobi.

El entrenamiento cubre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. Las variantes de 2, 4 y 8 capas parten del paso 0 con semilla 0 y los mismos lotes, por lo que sus evaluaciones están emparejadas paso a paso. El entrenamiento se ejecutó en 29,5 horas repartidas en dos sesiones de Colab (5,5 s por paso con checkpointing de capas), con reanudación en el paso 15.500 y 0 activaciones del watchdog.

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,35 en bloques de 512 tokens.
- Inferencia de memoria constante gracias a la ausencia de atención (etiqueta "constant-memory-inference").
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No es un modelo de chat ni de instrucciones: es un modelo base de investigación.
- No tiene visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de referencia reproducible para estudiar si la profundidad en flujos conservativos compensa la ausencia de atención, con evaluaciones emparejadas paso a paso frente a las variantes de 2 y 4 capas.
- Estudio de escalado en profundidad con presupuesto de tokens fijo: al mantener T = L · Δt = 8 constante, permite aislar el efecto del número de capas sin confundirlo con el tiempo de integración.
- Experimentos de ablación de mecanismos: la colección incluye variantes como FO-b-CODE (flujo de gradiente de primer orden, perplejidad 6,55) y FOCK-CODE (con camino de registro de Fock, 5,66), lo que permite comparar mecanismos sobre los mismos datos.
- Prototipado de modelos de código de bajo coste: con 76,7 M de parámetros y 0,3 GB de pesos, puede entrenarse y evaluarse en entornos con recursos limitados como Colab.
- Benchmarking de perplejidad en código Python: el modelo está evaluado sobre los primeros 2 M de tokens de la validación de CodeParrot con partición a nivel de fichero, lo que lo hace útil como referencia de comparación en tareas de modelado de lenguaje sobre código.
- Docencia y divulgación sobre modelos basados en energía: su formulación física (potencial escalar, dinámica lagrangiana, integrador BAOAB) lo convierte en un caso de estudio concreto para explicar alternativas a la atención.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `codeparrot/codeparrot-clean-valid`, split de validación, perplejidad en bloque de 512 tokens:

| Modelo | Capas | Δt | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---:|---:|
| SO-CODE (base) | 2 | 4 | 6,00 | — |
| L4-CODE | 4 | 2 | 5,48 | −8,5 % |
| **L8-CODE (este modelo)** | 8 | 1 | **5,35** | **−10,7 %** |
| GPT-2 emparejado (no en el Hub) | 8 | — | 4,96 | −17,3 % |
| FOCK-CODE (no en el Hub) | — | — | 5,66 | −5,6 % |
| FO-b-CODE (flujo de primer orden) | 2 | — | 6,55 | +9,2 % |

La perplejidad asentada de 5,35 es la media de las log-perplejidades de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,26, 5,36 y 5,45); el mejor valor es 5,26 en el paso 18.000. Comparaciones emparejadas por paso:

| Pasos | L8-CODE − L4-CODE | L8-CODE − SO-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | +0,362 nats (SD 0,073), +43,6 % | +0,069 nats (SD 0,054), +7,1 % |
| 8.000–13.000 (11 evals) | +0,001 nats (SD 0,011), +0,1 % | −0,098 nats (SD 0,006), −9,3 % |
| 16.000–19.000 (7 evals) | −0,024 nats (SD 0,002), −2,4 % | −0,112 nats (SD 0,003), −10,6 % |

El modelo va por detrás al principio, iguala a 4 capas hacia el paso 8.000 y se adelanta a partir del paso 10.500. La segunda duplicación de profundidad aporta aproximadamente una cuarta parte de lo que aportó la primera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,7 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,3 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no hay recomendaciones publicadas; el propio entrenamiento se realizó en dos sesiones de Google Colab, lo que indica que el modelo es viable en GPUs de gama media.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, dado el tamaño de los pesos.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch con código propio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el pipeline declarado es text-generation.
- Latencia y throughput: no disponibles. Como referencia del coste de entrenamiento, 5,5 s por paso con checkpointing de capas en Colab.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L8-CODE (este modelo) | 76,7 M | no disponible | 5,35 | CC-BY-4.0 | Hub de Hugging Face |
| SO-CODE (2 capas) | 76,6 M | no disponible | 6,00 | CC-BY-4.0 | Hub de Hugging Face |
| L4-CODE (4 capas) | no disponible | no disponible | 5,48 | CC-BY-4.0 | Hub de Hugging Face |
| GPT-2 emparejado (8 capas, d=384) | no disponible | no disponible | 4,96 | no disponible | No en el Hub |
| FOCK-CODE | no disponible | no disponible | 5,66 | no disponible | No en el Hub |

## Limitaciones y advertencias

- Es un modelo de investigación sin ajuste por instrucciones ni por preferencias humanas; no debe usarse como asistente conversacional.
- Solo soporta inglés y está entrenado exclusivamente sobre código Python de CodeParrot, por lo que su dominio es muy estrecho.
- La perplejidad declarada (5,35) no está verificada (`verified: false`) y procede únicamente del autor.
- Sigue habiendo una brecha del 8,0 % en perplejidad frente al GPT-2 emparejado a igual profundidad.
- Durante el entrenamiento, 34 de los 45 pasos registrados entre 1.400 y 3.600 tuvieron norma de gradiente no finita y el bucle de entrenamiento omitió esas actualizaciones; la causa no se diagnosticó, aunque no se repitió después del paso 3.600.
- Riesgo de alucinación y sesgos: no hay evaluaciones publicadas al respecto; al ser un modelo base entrenado solo con código, cualquier uso generativo fuera de ese dominio es poco fiable.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está pensado para producción.
- El repositorio es pequeño (0,3 GB) y no se documentan formatos de cuantización ni herramientas de despliegue estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SO-CODE (2 capas, base de la escalera): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE (4 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- FO-b-CODE (flujo de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección "depth on code": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
