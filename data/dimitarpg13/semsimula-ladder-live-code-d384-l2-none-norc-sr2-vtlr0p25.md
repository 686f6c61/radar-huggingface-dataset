# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25

## Resumen

SO-CODE-VTLR (identificador completo `semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25`) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la atención de los transformers. Este modelo concreto es un control experimental: replica la arquitectura SO-CODE (cinco canales de contexto, 76,6 millones de parámetros, 384 dimensiones ocultas y dos capas) pero entrena el banco de potenciales V_θ con una tasa de aprendizaje reducida a una cuarta parte (×0,25). Su propósito no es ofrecer un modelo de producción, sino aislar si la ralentización del potencial corrige el fallo de "pozos muertos" observado al añadir un sexto canal de contexto.

El contexto del experimento es una ablación escalonada (ladder study) pre-registrada sobre generación de código Python con el dataset CodeParrot. El modelo base SO-CODE alcanza una perplejidad de validación de 6,00; al añadir un sexto canal (XI6-CODE) la perplejidad se degrada un 42,6% hasta 8,55 porque los pozos de potencial de la segunda capa mueren. SO-CODE-VTLR demuestra que reducir la tasa de aprendizaje del potencial a ×0,25 mantiene los pozos vivos y recupera el rendimiento, con una perplejidad asentada de 6,09 (+1,6% frente a SO-CODE).

La relevancia es metodológica: es un modelo de ablación con hipótesis pre-registradas y resultados verificables paso a paso, útil para investigadores que estudien arquitecturas alternativas a la atención, modelos basados en energía o dinámicas de optimización en bancos de potenciales. No es un modelo pensado para uso comercial ni para tareas generativas de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (parFLM) no-transformer, sin atención, con potencial gaussiano anisotrópico y dinámica BAOAB; 2 capas, dimensión 384 |
| Parametros totales | 76.572.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`pytorch`); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia parFLM (particle field language model) de SemSimula: una arquitectura sin atención que modela la generación de tokens mediante un sistema de partículas con potencial escalar conservativo, integrado con el esquema BAOAB (integración estocástica tipo Langevin). Incorpora geometría riemanniana con geodésicas y métrica de Jacobi, un potencial gaussiano anisotrópico y un banco de potenciales V_θ compartido entre canales de contexto. La inferencia tiene memoria constante por diseño, una propiedad poco común en transformers. En esta variante concreta (VTLR, "V_θ learning rate") el único cambio respecto a SO-CODE es la tasa de aprendizaje del optimizador del banco de potenciales, reducida a ×0,25; la arquitectura y el número de parámetros son idénticos.

El entrenamiento utilizó exactamente 315.392.000 tokens (19.250 pasos × 32 de batch × 512 de secuencia) sobre `codeparrot/codeparrot-clean-train`, con el schedule WSD del ladder durante 16.250 pasos y 3.000 pasos adicionales a la tasa mínima. Todos los modelos de la tabla parten del paso 0 con semilla 0 y los mismos batches, lo que permite comparaciones emparejadas paso a paso. La ejecución completa duró 5,98 horas en una sola sesión, sin disparos del watchdog y con una subida máxima de pérdida entre pasos registrados de 0,074. No se menciona RLHF ni DPO; el objetivo es modelado de lenguaje autorregresivo puro.

## Capacidades

- Generación de texto autorregresiva en inglés, orientada experimentalmente a código Python.
- Modelado de lenguaje con perplejidad competitiva dentro de su familia (6,09 asentada en validación de CodeParrot a bloque 512).
- Inferencia con memoria constante gracias a su formulación sin atención.
- Capacidades de razonamiento, matemáticas, visión, audio y tool calling: no disponibles; el modelo no declara soporte para ninguna de ellas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: limitado a inglés según la model card.
- Capacidad especial: potenciales conservativos con pozos vivos verificables (el "removal cost" del canal contextual es de +272% en el checkpoint medido), útil como objeto de estudio más que como funcionalidad de producto.

## Casos de uso

- Investigación en arquitecturas sin atención: sirve como punto de comparación controlado para estudiar si la ralentización del potencial corrige patologías de optimización en modelos conservativos, con resultados emparejados paso a paso frente a SO-CODE.
- Reproducción de ablaciones pre-registradas: el modelo permite verificar las hipótesis VT1–VT4 declaradas antes del entrenamiento (asentamiento dentro de ±2%, ventaja temprana superior al 5% en el paso 3.000, supervivencia de los pozos y equivalencia con el screen B).
- Estudio de dinámicas de pozos de potencial: útil para analizar por qué un sexto canal de contexto mata los pozos de la segunda capa y cómo distintas mitigaciones (tasa de aprendizaje reducida, normalización unitaria) afectan a la salud del banco V_θ.
- Generación de código Python a pequeña escala en entornos de investigación: con 76,6 millones de parámetros y perplejidad de 6,09 en CodeParrot, puede emplearse para completar fragmentos en experimentos controlados, no en producción.
- Docencia y divulgación sobre modelos basados en energía: su tamaño reducido (0,3 GB de pesos) y su formulación física lo hacen adecuado para explicar mecánica lagrangiana aplicada al lenguaje sin requerir infraestructura grande.
- Benchmarking de eficiencia de memoria: su inferencia de memoria constante permite medir latencias y consumo en secuencias largas frente a transformers de tamaño comparable, aunque no se publican cifras de throughput.
- Base para estudios de escalado del ladder: al compartir exactamente los parámetros de SO-CODE, cualquier diferencia observada es atribuible al optimizador, lo que simplifica el diseño de experimentos posteriores.

## Benchmarks y rendimiento

| Modelo | Canales de contexto | Tasa de aprendizaje de V_θ | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (base) | 5 | ×1 | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | muertos | 8,55 | +42,6% |
| Screen B (fix) | 6 | ×0,25 | vivos | 5,98 | −0,3% |
| SO-CODE-VTLR (este modelo) | 5 | ×0,25 | vivos | 6,09 | +1,6% |
| Screen A (fix unit-norm) | 6 | ×1 | vivos | 5,95 | −0,7% |
| SO-CODE-VTUN (control unit-norm) | 5 | ×1 | vivos | 6,34 | +5,8% |
| GPT-2 emparejado en tokens | — | — | — | 4,96 | — |

Métrica oficial declarada en el model-index: perplejidad de validación de 6,0882 a bloque 512, media de las tres últimas evaluaciones de 500 pasos (pasos 18.000, 18.500 y 19.000: 5,96, 6,11 y 6,20), sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot con split a nivel de fichero. El mejor valor fue 5,96 en el paso 18.000. Las hipótesis pre-registradas se cumplieron las cuatro: VT1 (asentamiento dentro de ±2%), VT2 (ventaja superior al 5% en el paso 3.000, con −12,7%), VT3 (pozos vivos con ratio de pozo más cercano máximo de 1,03 en siete checkpoints y coste de eliminación de +272%) y VT4 (equivalencia con screen B dentro de ±2%, con −1,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 76,6 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,3 GB, por lo que en la práctica cabría en cualquier GPU consumer, pero el autor no publica cifras de memoria en ejecución.
- GPU recomendadas: no disponible; el modelo se entrenó en una sola sesión de 5,98 horas sin especificar el hardware.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, aunque no se confirma ni se indican modelos concretos.
- Opciones de despliegue: no disponible; la librería es PyTorch y no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser una arquitectura no-transformer, es probable que no sea compatible con los runners estándar, pero no se confirma.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SO-CODE-VTLR (este) | 76,6 M | no disponible (eval. a 512) | 6,09 | CC BY 4.0 | Hugging Face |
| SO-CODE (base) | 76,6 M | no disponible (eval. a 512) | 6,00 | CC BY 4.0 | Hugging Face |
| Screen B (XI6 + VTLR) | no disponible | no disponible (eval. a 512) | 5,98 | no disponible | Hugging Face |
| GPT-2 emparejado en tokens | no disponible | no disponible (eval. a 512) | 4,96 | no disponible | no disponible |

La comparación relevante es interna a la familia SemSimula, ya que no existen alternativas públicas directas de modelos conservativos sin atención con estas características. El GPT-2 emparejado en tokens sirve como referencia externa y supera a todos los modelos de la familia en perplejidad sobre el mismo corpus.

## Limitaciones y advertencias

- Es un modelo de investigación, no un producto: no declara soporte de tool calling, agentes, visión ni matemáticas, y su uso esperado es experimental.
- Solo inglés; no se ha evaluado en otros idiomas.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de fidelidad ni de seguridad.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgo sobre CodeParrot, un corpus con sesgos propios del código de GitHub.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo no está validado para producción y su rendimiento está por debajo de un GPT-2 emparejado en tokens (6,09 frente a 4,96).
- Longitud de contexto no especificada más allá de la evaluación a bloques de 512 tokens; no se garantiza comportamiento en secuencias más largas.
- Compatibilidad limitada: al ser una arquitectura no-transformer con dinámica BAOAB y potenciales conservativos, es probable que requiera código propio para la inferencia y no funcione con herramientas estándar como vLLM o llama.cpp, aunque esto no se confirma en la información disponible.
- El resultado principal es negativo para el sexto canal: el modelo demuestra que la tasa de aprendizaje reducida es un parche, no una ganancia general (+1,6% frente a SO-CODE), por lo que no debe interpretarse como una mejora del modelo base.
- Las hipótesis están pre-registradas y puntuadas "a la letra", pero el autor no las confirma de forma independiente; los resultados son de un único run con semilla 0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen B (fix con seis canales): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Screen A (fix unit-norm): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota de análisis "Dead Wells in the Joint V_theta Bank": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro "Code Dead Wells and Screens": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Nota sobre costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md#n-removal-cost
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
