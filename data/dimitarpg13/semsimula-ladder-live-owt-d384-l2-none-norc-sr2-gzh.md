# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh` es un modelo de lenguaje de investigación desarrollado por `dimitarpg13` dentro de la serie SemSimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. Se trata de un modelo de 2 capas con dimensión oculta de 384, entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos de 32 secuencias de 512 tokens), semilla 0.

El modelo es una variante de SR2 en la que se sustituye la amortiguación constante por un cociente de amortiguación aprendido por token ζ(h): una pequeña cabeza (24.705 parámetros) lee el estado de cada token y ajusta cuánto se amortiguan sus modos más rígidos. El resultado principal declarado por el autor es una perplejidad de validación asentada de 59,29 frente a 58,32 de SR2, es decir, un 1,7 % por detrás. Es relevante como ablación de mecanismo pre-registrada dentro de un estudio en escalera sobre la influencia de la amortiguación en el rendimiento de modelos conservativos, no como un modelo listo para producción.

El contexto de entrenamiento es de 512 tokens (bloque de evaluación) y el modelo solo está etiquetado para inglés. La licencia es CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo con potencial escalar, formulación lagrangiana de segundo orden (SR2) e integración en espacio de Fock |
| Parámetros totales | No disponible de forma explícita (dimensión oculta 384, 2 capas; la cabeza de amortiguación añade 24.705 parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación declarado) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se indica GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de modelos de lenguaje conservativos: cada token se integra como una partícula amortiguada en un potencial escalar, con dinámica lagrangiana de segundo orden y geometría riemanniana (geodésicas de Riemann, métrica de Jacobi). SR2 integra exactamente las 16 direcciones más rígidas del potencial de cada token como osciladores amortiguados a una tasa base γ₀ = 0,1. Esta variante añade una cabeza de amortiguación: un mapa lineal de 384 a 64 unidades ocultas, activación GELU y un mapa lineal a un escalar s(h). El cociente es ζ(h) = 0,005 × exp(s(h)), con tope de 10, y cada modo rígido i se amortigua a la tasa γ₀ + 2 ζ(h) ωᵢ; el resto de direcciones mantiene γ₀. La última capa de la cabeza se inicializa a cero, de modo que al arranque el modelo es idéntico bit a bit a la forma de SR3 en ese cociente fijo.

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el presupuesto y la planificación de la escalera Gen 3 y semilla 0. El autor reporta 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en todas las auditorías y una norma de gradiente máxima de 1,16. El estudio es pre-registrado: de las hipótesis declaradas, GH7 (dentro del 2 % de SR2) acertó con +1,7 %; GH6, GH8, GH9 y GH2 fallaron. Libres de elegir, las medianas del cociente aprendido fueron 0,56 en la capa 0 y 0,36 en la capa 1.

## Capacidades

- Generación de texto autorregresiva en inglés sobre contextos de hasta 512 tokens.
- Modelo de investigación para ablación de mecanismos: permite estudiar el efecto de la amortiguación dependiente de posición en modelos conservativos.
- Inferencia con pesos PyTorch y pipeline `text-generation`.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se declara capacidad multilingüe más allá del inglés.
- No se declara decodificación especulativa ni aceleraciones de inferencia.

## Casos de uso

- Estudio de ablación de mecanismos: comparar esta variante con SR2, FO-b y SR3-crit bajo el mismo corpus, planificación y semilla para aislar el efecto de la amortiguación aprendida por token sobre la perplejidad.
- Investigación en modelos de lenguaje no transformer: servir de referencia reproducible para evaluar dinámicas lagrangianas de segundo orden frente a arquitecturas con atención.
- Reproducción de experimentos pre-registrados: el modelo permite verificar las hipótesis GH2, GH6, GH7, GH8 y GH9 declaradas en las notas del autor.
- Evaluación de perplejidad en OpenWebText: usar el bloque de 512 tokens y la métrica de perplejidad asentada como punto de comparación dentro de la escalera Gen 3.
- Docencia e investigación sobre modelos basados en energía: ilustrar cómo un potencial escalar y una métrica riemanniana pueden sustituir al bloque de atención en un modelo de lenguaje pequeño.
- Análisis de la cabeza de amortiguación: inspeccionar los valores de ζ(h) por token y capa para estudiar qué estados del modelo reciben mayor amortiguación.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad en bloque de 512:

| Modelo | Amortiguación del modo más rígido | Perplejidad asentada | Diferencia frente a SR2 |
|---|---|---|---|
| SR2 | Ligera (γ₀ = 0,1, cociente total ≈ 0,03) | 58,32 | — |
| Este modelo (ζ(h) aprendido) | Moderada (cocientes ≈ 0,59 capa 0 y 0,39 capa 1) | 59,29 | +1,7 % |
| FO-b | Sobreamortiguada (sin velocidad) | 61,16 | +4,9 % |
| SR3-crit | Crítica (cociente total ≈ 1,03) | 63,28 | +8,5 % |

Para este modelo en concreto: perplejidad asentada 59,29 (media de las tres últimas evaluaciones: 59,16, 59,33, 59,38); mejor valor 57,31 en el paso 31.000. Los cuatro modelos comparten arquitectura, corpus, planificación y semilla. No hay otros benchmarks (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que cabe con holgura en cualquier GPU de consumo actual.
- GPU recomendadas: no disponible; por tamaño de repositorio, una GPU de consumo con unos pocos GB de VRAM sería suficiente.
- Cabe en GPU de consumo: sí, según el tamaño del repositorio (0,3 GB), aunque no se detallan requisitos exactos.
- Opciones de despliegue: PyTorch con pipeline `text-generation`; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Perplejidad asentada (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|
| SR2 | Conservativa lagrangiana de segundo orden | 58,32 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| Este modelo (ζ(h) aprendido) | Conservativa lagrangiana de segundo orden con amortiguación aprendida | 59,29 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| FO-b | Conservativa de primer orden (límite sobreamortiguado) | 61,16 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR3-crit | Conservativa con amortiguación crítica | 63,28 | CC-BY-4.0 | Hugging Face (dimitarpg13) |

No se dispone de comparativas con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 2 capas y dimensión 384: su calidad de generación en texto libre no está evaluada más allá de la perplejidad.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Solo inglés; no hay soporte multilingüe declarado.
- Perplejidad asentada un 1,7 % peor que SR2; el autor concluye que la amortiguación ligera de SR2 es el mejor punto medido.
- Las métricas están marcadas como no verificadas (`verified: false`) en el model-index.
- Varias hipótesis pre-registradas fallaron (GH6, GH8, GH9, GH2), lo que indica que el comportamiento de la cabeza de amortiguación no se ajusta a lo esperado.
- Riesgo de alucinación no cuantificado; no hay evaluación de sesgos ni de seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para producción.
- No se declaran formatos cuantizados ni herramientas de despliegue estándar (GGUF, vLLM), lo que complica su integración en infraestructura de producción.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Modelo SR2 de referencia: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección position-dependent-damping: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3 (CFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas pre-registradas (SR_Series_Settling_and_Refinement.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
