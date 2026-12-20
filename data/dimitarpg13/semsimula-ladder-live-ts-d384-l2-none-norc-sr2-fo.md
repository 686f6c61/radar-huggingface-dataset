# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo` es un modelo de lenguaje experimental de generación de texto desarrollado por el autor `dimitarpg13` dentro de la familia SemSimula, un proyecto de investigación sobre modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares. Forma parte de un estudio de ablación ("ladder study") pre-registrado que compara dinámicas de primer orden frente a segundo orden en arquitecturas no transformer y sin atención. El modelo concreto corresponde a la variante SR2 entrenada sobre TinyStories con reinicio de velocidad en cada frontera de capa (denominada FO-a en el estudio).

La arquitectura es de 384 dimensiones de modelo y 2 capas (`d384-l2`), con inferencia de memoria constante y sin mecanismo de atención, lo que lo sitúa en la categoría de modelos energy-based physics-informed. Se entrenó con exactamente 315.392.000 tokens de TinyStories, lo que permite comparaciones controladas de presupuesto de tokens frente a su gemelo de segundo orden (SO-TS).

Su relevancia es principalmente metodológica: el resultado principal es que la variante de primer orden con reinicio de velocidad por capa iguala a su gemelo de segundo orden (perplejidad 5,13 frente a 5,16, una diferencia de −0,6 %), lo que cuestiona si la inercia de segundo orden es necesaria en el núcleo conservativo de esta familia de modelos. No está pensado como modelo de producción, sino como evidencia experimental reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula SR2, no transformer, sin atención, modelo de lenguaje conservativo con potencial escalar (energy-based, physics-informed) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) de la familia SemSimula, que sustituye la atención por un núcleo conservativo derivado de mecánica lagrangiana con un potencial gaussiano anisotrópico, integrado mediante un esquema BAOAB (dinámica de Langevin) y con gradientes "live". La variante `fo` aplica un reinicio de velocidad en cada frontera de capa: conserva la rotación de los modos rígidos dentro de cada capa, pero elimina la propagación de la velocidad entre capas, aproximando una dinámica de primer orden entre capas. El identificador incluye las etiquetas `parflm`, `fock-space`, `riemannian-geometry` y `jacobi-metric`, que describen el marco geométrico del proyecto.

El entrenamiento se realizó sobre TinyStories con un presupuesto exacto de 315.392.000 tokens (19.250 pasos × 32 × 512). Los primeros 16.250 pasos siguieron el calendario WSD del estudio y los últimos 3.000 se ejecutaron a la tasa de aprendizaje mínima, porque la comprobación de convergencia falló en el paso 16.250 y ambos brazos del par se extendieron por igual. El estudio está pre-registrado en el repositorio `dimitarpg13/semsimula-paper` (nota `First_vs_Second_Order_Series.md`, §4), con una predicción de Delta_TS dentro de ±3 % que se cumplió (−0,6 %).

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a textos cortos y simples del dominio TinyStories.
- Modelado de lenguaje con perplejidad de validación de 5,13 en bloques de 512 tokens.
- Inferencia con memoria constante gracias a la ausencia de atención (`attention-free`, `constant-memory-inference`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de visión o audio.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para medir el efecto de la dinámica de primer orden frente a la de segundo orden con el mismo presupuesto de tokens (315,392 M).
- Reproducción de estudios de ablación pre-registrados: al estar publicados los hiperparámetros y el calendario de entrenamiento, permite replicar el par FO-a/SO-TS y verificar la conclusión de −0,6 % de diferencia en perplejidad.
- Experimentos de modelos energy-based y physics-informed: su núcleo conservativo con potencial gaussiano anisotrópico y esquema BAOAB lo hace adecuado para probar integradores y potenciales en modelos de lenguaje a pequeña escala.
- Evaluación de inferencia de memoria constante: útil para estudiar el coste de memoria de arquitecturas sin atención en secuencias de 512 tokens o más.
- Generación de texto sintético simple en inglés para pruebas de pipelines de evaluación de perplejidad sobre TinyStories.
- Docencia y formación en mecánica lagrangiana aplicada a machine learning: el modelo y sus notas acompañantes ilustran cómo se traduce un formalismo físico a un modelo entrenable.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, asentada) | TinyStories, split validation | 5,13 |

Detalle adicional de la model card: la media de las tres últimas evaluaciones de 500 pasos es 5,13 (valores 5,10, 5,13 y 5,17), con un mejor valor de 5,10 en el paso 18.000. Comparación con el gemelo de segundo orden SO-TS: 5,16, es decir, −0,6 % para este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB, lo que sugiere que la inferencia en precisión completa cabe holgadamente en una GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: por el tamaño del repositorio (0,6 GB), es probable que quepa en cualquier GPU consumer moderna, aunque el autor no lo confirma.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es `pytorch`, por lo que el despliegue sería mediante código PyTorch propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad TinyStories | Licencia |
|---|---|---|---|---|---|
| Este modelo (FO-TS) | SemSimula SR2, primer orden entre capas | no disponible | no disponible (eval. a 512) | 5,13 | CC-BY-4.0 |
| SO-TS (`...-sr2`) | SemSimula SR2, segundo orden | no disponible | no disponible (eval. a 512) | 5,16 | CC-BY-4.0 |
| FO-b-TS (`...-sr2-fob`) | SemSimula SR2, primer orden estricto | no disponible | no disponible (eval. a 512) | 5,28 | CC-BY-4.0 |
| PM2-TS (`...-pm2-pmx16-sr2`) | SemSimula SR2 con 2 pozos de modo Poisson | no disponible | no disponible (eval. a 512) | 4,99 | CC-BY-4.0 |

No se dispone de comparación con modelos transformer de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: entrenado solo con TinyStories (315,392 M tokens), por lo que su dominio es texto infantil simple en inglés y no generaliza a otros registros.
- Idioma único: únicamente inglés; no hay soporte multilingüe.
- Riesgo de alucinación y coherencia limitada fuera del dominio de TinyStories, dado el tamaño reducido (d384, 2 capas) y el corpus de entrenamiento.
- Longitud de contexto no documentada; las evaluaciones se realizan con bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para producción.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- La comprobación de convergencia falló en el paso 16.250 y el entrenamiento se extendió 3.000 pasos adicionales a tasa mínima; conviene tenerlo en cuenta al comparar con otros modelos del estudio.
- No hay soporte documentado de cuantización, tool calling ni integración con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo de segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Gemelo de primer orden estricto FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección First vs Second Order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper y notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
