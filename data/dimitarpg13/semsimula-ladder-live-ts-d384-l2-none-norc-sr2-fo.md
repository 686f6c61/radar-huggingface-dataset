# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto Semantic Simulation (SemSimula). Se trata de un modelo de primera orden (first-order) derivado de la arquitectura SR2, entrenado sobre el corpus TinyStories con un presupuesto de 315 millones de tokens. El objetivo del experimento es determinar si el núcleo conservativo de Semantic Simulation necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado de la misma forma obtiene resultados equivalentes.

La arquitectura no es un transformer: se define como un modelo de lenguaje conservativo basado en mecánica lagrangiana y un potencial escalar, sin bloque de atención, con geometría riemanniana y métrica de Jacobi. En concreto, esta variante restablece la velocidad en cada frontera de capa (denominada FO-a), conservando la rotación de los modos rígidos dentro de cada capa. Con 384 dimensiones de modelo y 2 capas (d384-l2), alcanza una perplejidad de validación de 5,13 en TinyStories, prácticamente idéntica a su gemelo de segundo orden (5,16).

El modelo es relevante ahora por su valor metodológico: es parte de un estudio de escalera preregistrado y de ablación de mecanismos que compara sistemáticamente pares de modelos de primer y segundo orden con presupuestos de tokens igualados, aportando evidencia empírica sobre qué componentes dinámicos son realmente necesarios en modelos de lenguaje no-transformer. Su licencia CC-BY-4.0 y su tamaño reducido (0,6 GB en el repositorio) lo hacen reproducible y accesible para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin bloque de atención; basado en mecánica lagrangiana, potencial gaussiano anisotrópico y geodésicas riemannianas (métrica de Jacobi). Variante first-order (FO-a) con reinicio de velocidad en cada capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado a bloque 512 en TinyStories) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch; formato exacto de pesos no disponible) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservativos, que sustituyen el mecanismo de atención del transformer por un sistema físico de partículas con un potencial escalar. La arquitectura incorpora conceptos de mecánica lagrangiana, espacio de Fock (parflm), potencial gaussiano anisotrópico, integración con el esquema BAOAB (vía cfc) y geometría riemanniana mediante geodésicas con métrica de Jacobi. No dispone de bloque de atención y se describe como "fully-conservative".

Esta variante concreta es un modelo de primer orden de la generación 3, denominada FO-a, que restablece la velocidad en cada frontera de capa. Se entrenó sobre el conjunto de datos roneneldan/TinyStories con un presupuesto de 315 millones de tokens, igualado al de su gemelo de segundo orden (SO-TS) para permitir una comparación directa. No se reporta el uso de RLHF, DPO ni técnicas de ajuste por preferencias; el estudio se centra en la ablación de mecanismos dinámicos y en el ajuste por gradientes "live".

## Capacidades

- Generación de texto en inglés sobre dominios narrativos sencillos, dados los datos de entrenamiento (TinyStories).
- Modelo de investigación para estudios de ablación de mecanismos (first-order frente a second-order).
- Evaluado en una única tarea de modelado de lenguaje (perplejidad); no se reportan capacidades de razonamiento, código, matemáticas o visión.
- No consta soporte de tool calling ni de function calling.
- No consta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües no disponibles (solo inglés).
- No se mencionan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Reproducción de experimentos de ablación: sirve como pieza de par experimental junto a SO-TS para verificar si el reinicio de velocidad por capa (FO-a) mantiene el rendimiento respecto a la dinámica de segundo orden; su tamaño reducido y licencia abierta facilitan la reproducción.
- Investigación en modelos no-transformer: adecuado para estudiar arquitecturas conservativas y basadas en energía como alternativa a la atención, analizando el comportamiento de modos rígidos con reinicio de velocidad.
- Estudio de geometría riemanniana y métrica de Jacobi en modelos de lenguaje: el modelo permite examinar cómo las geodésicas sobre una variedad de parámetros afectan la perplejidad en un corpus controlado.
- Generación de texto de dominio narrativo simple: al estar entrenado en TinyStories, puede usarse para tareas de generación de cuentos o texto sencillo en inglés con vocabulario limitado, siempre con fines de evaluación.
- Docencia y divulgación: como ejemplo pedagógico de modelado del lenguaje desde principios físicos (lagrangianos, potenciales escalares) frente al paradigma transformer.
- Comparativa controlada de presupuestos de tokens: la familia mantiene experimentos con presupuestos igualados (0,53B, 2,13B tokens), por lo que este modelo sirve como punto de referencia de 315M tokens para escalar resultados.

## Benchmarks y rendimiento

| Modelo | Dataset (validación) | Perplejidad | Nota |
|---|---|---|---|
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo (este modelo) | TinyStories | 5,13 | Media de las tres últimas evaluaciones de 500 pasos a bloque 512, asentadas; no verificado |
| SO-TS (gemelo de segundo orden) | TinyStories | 5,16 | Referencia del par; este modelo queda un −0,6% |
| FO-b-TS (primer orden real, sin rotación de modos) | TinyStories | 5,28 | +2,3% frente a SO-TS |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, lo que sugiere un modelo compacto apto para GPU de consumo.
- GPU recomendadas: no disponibles en la model card; por tamaño de repositorio, cabe previsiblemente en GPU consumer (RTX 3090/4090) y en hardware de gama media, aunque no se confirma.
- Cabe en consumer GPU: probablemente sí, sin datos de VRAM oficiales.
- Opciones de despliegue: PyTorch (librería declarada); no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-a) | SemSimula primer orden, 315M tokens | no disponible (bloque 512) | 5,13 | CC-BY-4.0 | Hugging Face |
| SO-TS | SemSimula segundo orden, mismo presupuesto | no disponible | 5,16 | CC-BY-4.0 (mismo proyecto) | Hugging Face |
| FO-b-TS | SemSimula primer orden real (sin rotación de modos) | no disponible | 5,28 | CC-BY-4.0 (mismo proyecto) | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría ajenos al proyecto en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en TinyStories: su dominio es texto narrativo simple en inglés; el rendimiento fuera de ese dominio no está caracterizado.
- Perplejidad no verificada: las métricas declaradas proceden del autor y figuran como no verificadas en el model-index.
- Riesgo de alucinación no evaluado; al ser un modelo pequeño y de dominio reducido, la coherencia en dominios generales será limitada.
- Sin soporte multilingüe más allá del inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se reportan restricciones adicionales, pero debe verificarse la atribución al autor para uso en producción.
- Modelo de investigación: no destinado a producción; sin datos sobre seguridad, sesgos ni robustez.
- Sin longitudes de contexto documentadas oficialmente más allá de las evaluaciones a bloque 512.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo de segundo orden (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Gemelo FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección friend: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
