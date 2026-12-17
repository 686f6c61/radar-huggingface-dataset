# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (generación 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y dinámica de segundo orden, entrenado sobre código Python del corpus CodeParrot. Su propósito no es la producción, sino la ablación controlada de mecanismos: comparar si la dinámica de segundo orden (con velocidad e inercia) aporta ventajas frente a una variante de primer orden entrenada de forma idéntica.

El modelo tiene una dimensión de 384 (etiqueta `d384`), 2 capas (`l2`), sin normalización de capas (`none`), sin mecanismo de atención (`norc`, attention-free), con 2 pozos de modo Poisson (`pm2`) y una configuración `pmx16`. Se entrenó con exactamente 315.392.000 tokens en una única sesión (19.250 pasos × 32 × 512), con un presupuesto de tokens emparejado con los demás modelos de la escalera de ablación.

Su relevancia es metodológica: el autor publica resultados pre-registrados y pares de modelos (segundo orden frente a primer orden) con el mismo presupuesto de cómputo y los mismos lotes, lo que permite aislar el efecto de cada mecanismo. El resultado principal es que los dos pozos de modo Poisson mejoran la perplejidad de validación un 4,7 % respecto a la variante sin pozos (5,71 frente a 6,00) en código Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, con potencial escalar y dinámica de segundo orden (mecánica lagrangiana); integrador BAOAB y potencial gaussiano anisotrópico; 2 pozos de modo Poisson |
| Parametros totales | no disponible (dimensión 384, 2 capas según la nomenclatura del ID) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería `pytorch`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("conservative language model") que sustituye el bloque transformer habitual por una dinámica física: el estado evoluciona bajo un potencial escalar con integración de segundo orden mediante el esquema BAOAB (un integrador de dinámica molecular), con un potencial gaussiano anisotrópico y geometría riemanniana (geodésicas riemannianas, métrica de Jacobi). El modelo es explícitamente attention-free y "non-transformer", y la model card lo etiqueta como `constant-memory-inference`, lo que sugiere coste de memoria constante en inferencia frente al crecimiento cuadrático de la atención.

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` (código Python) con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión: un calendario WSD (warmup-stable-decay) durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. Los cuatro modelos de código de la escalera parten del paso 0 con semilla 0 y los mismos lotes, de modo que sus evaluaciones están emparejadas paso a paso (correlación de 0,987 entre este par). El mecanismo ablacionado son los 2 pozos de modo Poisson (`pm2`), comparados contra la variante sin pozos (`SO-CODE`). Los resultados están pre-registrados en el repositorio `semsimula-paper`.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje sobre código: la métrica principal es perplejidad en validación sobre CodeParrot.
- Inferencia con memoria constante (según la etiqueta `constant-memory-inference`), sin mecanismo de atención.
- Sin soporte documentado de tool calling, function calling ni uso de agentes.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Multilingüe: no; solo inglés según la model card.
- Capacidad especial: es un modelo de investigación para ablación de mecanismos (segundo orden frente a primer orden, pozos de modo Poisson), no un asistente de propósito general.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventajas frente a modelos de primer orden con el mismo presupuesto de tokens y los mismos lotes.
- Ablación de mecanismos físicos: permite aislar el efecto de los pozos de modo Poisson (5,71 frente a 6,00 sin pozos, −4,7 %) manteniendo constante todo lo demás.
- Estudio de modelos de lenguaje con memoria constante en inferencia: útil para evaluar si un modelo attention-free puede escalar en longitud de secuencia sin el coste cuadrático de la atención.
- Reproducción de resultados pre-registrados: el modelo forma parte de una escalera de ablación con hipótesis registradas antes del entrenamiento (CODE3, CODE4), por lo que es adecuado para experimentos de reproducibilidad.
- Benchmark de perplejidad sobre código Python: puede usarse como referencia de perplejidad (5,71 a bloque 512) para modelos de tamaño comparable entrenados con 315M tokens.
- Docencia y divulgación: ilustra cómo se aplica mecánica lagrangiana y geometría riemanniana al modelado de lenguaje, con un caso concreto y medido.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Modelo | Corpus | Tokens | Perplejidad (bloque 512) | Notas |
|---|---|---|---|---|
| PM2-CODE (este modelo) | Python, CodeParrot | 315M | 5,71 (mejor 5,60 en paso 18.000) | Segundo orden, con 2 pozos |
| SO-CODE | Python, CodeParrot | 315M | 6,00 | Segundo orden, sin pozos |
| FO-b-PM2-CODE | Python, CodeParrot | 315M | 5,62 | Primer orden, con 2 pozos |
| FO-b-CODE | Python, CodeParrot | 315M | 6,55 | Primer orden, sin pozos |
| GPT-2 emparejado (d=384, L=8) | Python, CodeParrot | 315M | 4,96 | Transformer de referencia (no en el Hub) |

La perplejidad de validación se mide a bloque de 512 sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El valor "settled" de 5,71 es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,60, 5,73 y 5,80). Frente al GPT-2 emparejado, este modelo está un 15,1 % por detrás (SO-CODE, un 20,9 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (0,3 GB), es plausible ejecutarlo en GPU de consumo (por ejemplo, RTX 3060 o superiores), pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio; sin confirmación del autor.
- Opciones de despliegue: la librería declarada es `pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (bloque 512) | Licencia |
|---|---|---|---|---|---|
| PM2-CODE (este) | Conservativo, 2.º orden, 2 pozos | d=384, L=2 | no disponible | 5,71 | CC-BY-4.0 |
| SO-CODE | Conservativo, 2.º orden, sin pozos | d=384, L=2 | no disponible | 6,00 | CC-BY-4.0 |
| FO-b-PM2-CODE | Conservativo, 1.er orden, 2 pozos | d=384, L=2 | no disponible | 5,62 | CC-BY-4.0 |
| FO-b-CODE | Conservativo, 1.er orden, sin pozos | d=384, L=2 | no disponible | 6,55 | CC-BY-4.0 |
| GPT-2 emparejado (d=384, L=8) | Transformer | no disponible | no disponible | 4,96 | no disponible |

Los cuatro modelos conservativos comparten corpus, presupuesto de tokens (315M), semilla y lotes, por lo que la comparación es directa. El GPT-2 emparejado es la referencia transformer del autor y no está publicado en el Hub.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general.
- Solo inglés y solo código Python; no se documenta soporte multilingüe ni de otros dominios.
- La perplejidad (5,71) es un 15,1 % peor que la de un GPT-2 emparejado (4,96), según el propio autor.
- Las métricas declaradas tienen `verified: false`; no han sido verificadas de forma independiente.
- No se documentan sesgos, pero al entrenarse solo con código Python de CodeParrot hereda la distribución y los sesgos de ese corpus.
- Riesgo de alucinación: no evaluado; el modelo no está alineado con RLHF/DPO según la información disponible.
- Longitud de contexto no documentada; las evaluaciones se limitan a bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y no se ofrece garantía de idoneidad.
- No se documentan formatos de cuantización ni soporte en frameworks de despliegue habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante sin pozos (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante de primer orden con pozos (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante de primer orden sin pozos (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección "first-vs-second-order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro (Code_Set_First_vs_Second_Order.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
