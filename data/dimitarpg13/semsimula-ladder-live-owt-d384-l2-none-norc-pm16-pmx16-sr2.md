# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2`, abreviado PMX-K16, es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de su línea de trabajo "Semantic Simulation". No es un transformer: se trata de un modelo de lenguaje conservativo (conservative language model) de tipo energy-based, derivado de mecánica lagrangiana, con atención eliminada y con inferencia de memoria constante. Emplea un potencial escalar aprendido y dinámica de segundo orden con integración tipo BAOAB sobre un espacio de estados con pozos de modo Poisson.

El modelo forma parte de un estudio escalonado (ladder study) pre-registrado de tercera generación sobre OpenWebText, cuyo objetivo es medir si el núcleo conservativo de la simulación semántica necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado igual rinde lo mismo. En esta variante concreta se sustituyen los 64 pozos de modo Poisson del diseño PMX original por 16 pozos, manteniendo la dinámica de segundo orden y un presupuesto de entrenamiento de 532,5 millones de tokens.

La relevancia del modelo es fundamentalmente metodológica: sirve como pieza de ablación controlada frente a su gemelo de primer orden (FO-b-PMX-K16, con perplejidad 53,73 frente a 54,24 de este modelo, una diferencia del −0,9 % medida de forma emparejada). El resultado principal del par es que 16 pozos rinden igual que 64 en perplejidad, y que el gemelo de primer orden va ligeramente por delante. La dimensión oculta es 384 y la profundidad es 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar y mecánica lagrangiana de segundo orden (integrador BAOAB, pozos de modo Poisson) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |
| Dimensión oculta | 384 |
| Profundidad | 2 capas |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos × 32 × 512) |
| Dataset | Skylion007/openwebtext |
| Pozos de modo Poisson | 16 |
| Orden de dinámica | segundo orden |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura abandona el mecanismo de atención y el esquema transformer convencional. El modelo se construye como un sistema dinámico conservativo: existe un potencial escalar V_θ aprendido, y la inferencia y el entrenamiento se realizan integrando ecuaciones de movimiento con un integrador simpléctico BAOAB (variante de dinámica molecular de Langevin). Los pozos de modo Poisson (16 en esta variante) y los modos rígidos de V_θ se integran exactamente como un muelle amortiguado, y la velocidad se propaga de capa a capa, lo que constituye la dinámica de segundo orden. La geometría subyacente se describe como riemanniana, con geodésicas y métrica de Jacobi, y el modelo se etiqueta como totalmente conservativo (fully-conservative).

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos con batch de 32 y bloque de 512), el mismo presupuesto y calendario que el resto de la escalera de tercera generación, partiendo del paso 0 con semilla 0 igual que su gemelo de primer orden. Ambos runs ven los mismos lotes de entrenamiento y evaluación, de modo que su diferencia se mide de forma emparejada (las variaciones de evaluación paso a paso correlacionan a 0,999). El estudio está pre-registrado en el repositorio del autor. No se documentan en la información disponible fases de RLHF ni DPO, ni la composición detallada del dataset más allá de OpenWebText.

## Capacidades

- Generación de texto en inglés: pipeline declarado `text-generation`.
- Modelado de lenguaje autorregresivo medido por perplejidad sobre OpenWebText.
- Inferencia de memoria constante: la etiqueta `constant-memory-inference` indica que el coste de memoria no crece con la longitud de la secuencia.
- Razonamiento de múltiples pasos implícito en la dinámica de segundo orden con propagación de velocidad entre capas.
- Sin atención: no hay mecanismo de atención clásico ni ventana de contexto basada en atención.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar dinámicas de segundo orden, potenciales escalares y modelos basados en energía, comparándolo directamente con su gemelo de primer orden bajo idéntico presupuesto de tokens.
- Ablación controlada de mecanismos: al compartir lotes de entrenamiento y evaluación con FO-b-PMX-K16, permite medir el efecto de la dinámica de segundo orden de forma emparejada, con una diferencia de perplejidad de −0,9 % atribuible al orden de la dinámica.
- Estudio del número de pozos de modo Poisson: comparando esta variante de 16 pozos con la de 64 y la de 2, se puede analizar cómo escala la capacidad del potencial con el número de modos, dado que 16 pozos igualan la perplejidad de 64.
- Inferencia con memoria constante en entornos con recursos limitados: la propiedad de memoria constante permite procesar secuencias largas sin que el consumo de memoria crezca con la longitud, útil en prototipos de investigación sobre hardware modesto.
- Reproducción de experimentos pre-registrados: el repositorio de 0,3 GB y la semilla fija (paso 0, semilla 0) facilitan la replicación de resultados por parte de otros grupos.
- Docencia y divulgación sobre modelos físicamente informados: el modelo ilustra de forma concreta cómo se construye un modelo de lenguaje a partir de mecánica lagrangiana, integradores BAOAB y geometría riemanniana, sin depender de atención.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 54,24 |

Datos adicionales del par de ablación aportados por el autor:

| Modelo | Orden | Perplejidad (OpenWebText, bloque 512) |
|---|---|---|
| PMX-K16 (este modelo) | Segundo orden, 16 pozos | 54,24 (mejor 52,28 en el paso 31.000) |
| FO-b-PMX-K16 | Primer orden, 16 pozos | 53,73 |
| PMX (64 pozos) | Segundo orden, 64 pozos | 54,63 |
| FO-b-PMX (64 pozos) | Primer orden, 64 pozos | 54,02 |
| PM2-PMX16 (2 pozos) | Segundo orden, 2 pozos | 54,71 |
| FO-b-PM2-PMX16 (2 pozos) | Primer orden, 2 pozos | 53,81 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo es pequeño y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible. Por tamaño de repositorio, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio de 0,3 GB y la dimensión oculta de 384, aunque no se confirma en la documentación.
- Opciones de despliegue: la librería es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al ser un modelo no-transformer es improbable que esos motores lo soporten sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Orden | Pozos | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMX-K16 (este) | Segundo | 16 | 54,24 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | Primero | 16 | 53,73 | CC-BY-4.0 | Hugging Face |
| PMX (64 pozos) | Segundo | 64 | 54,63 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX (64 pozos) | Primero | 64 | 54,02 | CC-BY-4.0 | Hugging Face |
| PM2-PMX16 (2 pozos) | Segundo | 2 | 54,71 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de referencia del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés: no soporta castellano ni otros idiomas según la model card.
- Perplejidad relativamente alta (54,24 en OpenWebText) en comparación con modelos transformer modernos del mismo orden de tamaño; su valor es metodológico, no competitivo.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo de lenguaje generativo, el riesgo existe y no está cuantificado.
- Sesgos conocidos: no documentados, pero OpenWebText hereda los sesgos de los textos de Reddit de los que se extrae.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no se recomienda su despliegue en producción.
- Arquitectura no estándar: la ausencia de atención y el uso de integradores BAOAB implican que las herramientas habituales (vLLM, llama.cpp, Hugging Face Transformers estándar) probablemente no funcionen sin código específico del autor.
- Longitud de contexto no documentada: la evaluación se realiza con bloques de 512 tokens, pero no se especifica la ventana máxima soportada.
- Resultados no verificados: las métricas del model-index tienen `verified: false` y proceden del propio autor.
- Diferencia frente al gemelo de primer orden: el modelo de segundo orden es ligeramente peor (−0,9 %), lo que cuestiona la necesidad de la dinámica de segundo orden en este régimen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Gemelo de primer orden (FO-b-PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante PMX con 64 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (repositorio del autor): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_v
