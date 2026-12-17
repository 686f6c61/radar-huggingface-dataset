# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje experimental para generación de código Python desarrollado por dimitarpg13 dentro de la línea de investigación Semantic Simulation (SemSimula). No es un transformer ni usa atención: es un modelo de lenguaje conservativo (energy-based) de primer orden, entrenado como flujo de gradiente puro sobre un potencial escalar con dos pozos de modo Poisson, sin dinámica de segundo orden (sin velocidad ni inercia). Pertenece a la generación 3 del estudio "ladder" y forma parte de un experimento pre-registrado que compara pares de modelos de primer y segundo orden con presupuesto de tokens idéntico.

El modelo tiene dimensión oculta d=384 y 2 capas (l2), se entrenó exactamente con 315.392.000 tokens de CodeParrot (Python) en una sola sesión de 19.250 pasos y alcanza una perplejidad de validación asentada de 5,6209 (bloque 512). Su relevancia es metodológica: demuestra que, con los pozos de modo Poisson activados, un modelo conservativo de primer orden iguala y supera ligeramente (+1,6%) a su gemelo de segundo orden en código, mientras que sin pozos queda un 9,2% por detrás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no-transformer, sin atención, basado en potencial escalar (energy-based) con pozos de modo Poisson y métrica de Jacobi (geodésicas riemannianas); flujo de gradiente de primer orden |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo sustituye el bloque transformer por un sistema físico conservativo: un potencial escalar anisotrópico gaussiano con dos pozos de modo Poisson (PM2) y registros de modo (PMX16), integrado mediante BAOAB/CFC y relajación exacta de los modos rígidos. En esta variante `fob` (first-order), el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta y no existe variable de velocidad, de modo que la inferencia es un flujo de gradiente de primer orden con memoria constante. La geometría se describe con métrica de Jacobi sobre geodésicas riemannianas.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) de `codeparrot/codeparrot-clean-train`, con el schedule WSD del estudio durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. Los cuatro modelos de código del estudio parten del paso 0 con semilla 0 sobre los mismos lotes, por lo que las evaluaciones están emparejadas paso a paso (correlación de 0,987 en los cambios entre pasos para este par). No se menciona RLHF ni DPO.

## Capacidades
- Generación de texto autoregresiva orientada a código Python (modelo de lenguaje sobre CodeParrot).
- Modelado de lenguaje con perplejidad competitiva dentro de su familia experimental (5,62 en validación a bloque 512).
- Inferencia con memoria constante, al ser un modelo sin atención.
- Capacidad de "razonamiento" físico implícita mediante relajación de potencial, no mediante cadena de pensamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.
- Multilingüe: no; solo inglés.

## Casos de uso
- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar si la dinámica de segundo orden es necesaria en modelos conservativos, gracias a su diseño pre-registrado y a los pares emparejados por paso.
- Ablación de mecanismos en código: comparar directamente PM2-CODE (segundo orden) frente a esta variante de primer orden con los mismos datos y schedule permite aislar el efecto de la inercia.
- Prototipado de modelos energy-based para generación de código en entornos de investigación con presupuesto de cómputo reducido (315M tokens, repo de 0,3 GB).
- Estudio de eficiencia de memoria en inferencia: al no usar atención, es adecuado para experimentos sobre decodificación con memoria constante en secuencias largas.
- Reproducción de experimentos de física estadística aplicada a LLM: los pozos de modo Poisson y la métrica de Jacobi permiten validar hipótesis sobre paisajes de energía en el ajuste de lenguaje.
- Base para extensiones a otros corpus: el mismo pipeline (WSD, emparejamiento por paso, evaluación a bloque 512) se replica en OpenWebText y TinyStories, lo que facilita transferir la receta a nuevos dominios.
- Evaluación comparativa frente a GPT-2 pequeño: sirve como línea base no-transformer en estudios de escalado con presupuesto de tokens igualado.

## Benchmarks y rendimiento

| Modelo | Corpus (tokens) | Perplejidad validación (bloque 512) | Primer orden vs segundo orden |
|---|---:|---:|---:|
| PM2-CODE (segundo orden) | Python, 315M | 5,71 | — |
| **FO-b-PM2-CODE (este modelo)** | Python, 315M | **5,62** | **−1,6%** (mejor) |
| SO-CODE (sin pozos, segundo orden) | Python, 315M | 6,00 | — |
| FO-b-CODE (sin pozos, primer orden) | Python, 315M | 6,55 | +9,2% (peor) |
| GPT-2 emparejado (d=384, L=8) | Python, 315M | 4,96 | este modelo +13,3% por detrás |

Detalle del resultado de este modelo: perplejidad asentada 5,6209 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,52, 5,63 y 5,71); mejor valor 5,52 en el paso 18.000. Evaluado sobre los primeros 2M tokens de los ficheros de validación de CodeParrot con split a nivel de fichero. Los pozos de modo Poisson mejoran un 14,2% frente a FO-b-CODE (6,55). El modelo GPT-2 de referencia no está publicado en el Hub. Los resultados están declarados por el autor (`verified: false`).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que la inferencia cabe holgadamente en GPU consumer, aunque el dato exacto no se publica.
- GPU recomendadas: no disponible; por tamaño del repo, cualquier GPU con unos pocos GB de VRAM sería suficiente.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, pero sin confirmación del autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo PyTorch no-transformer, requiere código propio del proyecto SemSimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad (Python, 315M tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-PM2-CODE (este) | Conservativa primer orden, sin atención | no disponible (eval. 512) | 5,62 | CC-BY-4.0 | Hub |
| PM2-CODE | Conservativa segundo orden, pozos Poisson | no disponible (eval. 512) | 5,71 | CC-BY-4.0 | Hub |
| FO-b-CODE | Conservativa primer orden, sin pozos | no disponible (eval. 512) | 6,55 | CC-BY-4.0 | Hub |
| GPT-2 emparejado (d=384, L=8) | Transformer | no disponible | 4,96 | no disponible | No publicado en el Hub |

## Limitaciones y advertencias
- Modelo de investigación: no está pensado para producción ni para uso general; su propósito es la ablación de mecanismos.
- Solo inglés y solo código Python (CodeParrot); no cubre otros idiomas ni dominios.
- Perplejidad un 13,3% peor que un GPT-2 emparejado de d=384 y L=8, por lo que no compite con transformers estándar en calidad.
- Resultados declarados por el autor y marcados como no verificados (`verified: false`); el GPT-2 de comparación no está disponible públicamente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para aplicaciones reales.
- Sin soporte documentado de tool calling, agentes, visión ni cuantización; el despliegue requiere código específico del proyecto.
- Riesgo de alucinación no evaluado; al ser un modelo pequeño entrenado solo en código, su generación de texto libre será limitada.
- Longitud de contexto no especificada más allá del bloque de evaluación de 512 tokens.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de pre-registro (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
- Pares relacionados: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2 · https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob · https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob · https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
