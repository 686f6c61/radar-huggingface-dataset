# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13 dentro de la serie SemSimula. No es un transformer: se trata de un modelo sin atención (attention-free) basado en mecánica lagrangiana, donde cada token se integra como una partícula amortiguada bajo un potencial escalar, con inferencia de memoria constante. El modelo tiene 2 capas y una dimensión oculta de 384, y se entrenó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512, semilla 0).

Esta variante concreta (denominada SR2 con ratio de amortiguamiento aprendido por token, ζ(h)) añade una cabeza de amortiguamiento de 24.705 parámetros que lee el estado de cada token y decide cuánto amortiguar sus modos rígidos. El resultado principal es que queda un 1,7 % por detrás de SR2 en perplejidad de validación (59,29 frente a 58,32), lo que sugiere que el amortiguamiento ligero de SR2 es el mejor punto medido en esta ablación. Es relevante como estudio de mecanismo pre-registrado sobre alternativas no-transformer a la arquitectura de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model sin atención, basado en mecánica lagrangiana (integración de partículas amortiguadas, segundo orden, potencial gaussiano anisótropo, geometría riemanniana); no es un transformer |
| Parametros totales | No disponible (el repo ocupa 0,3 GB; la cabeza de amortiguamiento añade 24.705 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería: pytorch) |

## Arquitectura y entrenamiento

El modelo pertenece a la serie SemSimula y sigue un enfoque de "conservative language model": en lugar de atención, integra cada token como una partícula amortiguada mediante flujo exacto sobre las 16 direcciones más rígidas del potencial de cada token. La arquitectura tiene 2 capas y dimensión 384, con inferencia de memoria constante (constant-memory-inference) y sin mecanismo de atención. Utiliza un potencial gaussiano anisótropo, métrica de Jacobi y geodesias riemannianas, con integrador BAOAB y formulación en espacio de Fock (parflm).

La innovación de esta variante es una cabeza de amortiguamiento aprendido: un mapa lineal de 384 a 64 unidades ocultas, activación GELU y un mapa lineal a un escalar s(h), con 24.705 parámetros en total. El ratio se define como ζ(h) = 0,005 × exp(s(h)), con tope en 10, y cada modo rígido i se amortigua a tasa γ₀ + 2 ζ(h) ωᵢ, donde γ₀ = 0,1 es la tasa base de SR2. La última capa de la cabeza se inicializa a cero, de modo que al inicio el modelo es bit-idéntico a SR2 en su forma de amortiguamiento fijo. La parametrización exponencial garantiza que el amortiguamiento solo puede aumentar respecto a SR2. Una única cabeza sirve a ambas capas, leyendo la entrada de cada una.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto y calendario que la escalera Gen 3, con semilla 0. El estudio fue pre-registrado con hipótesis GH2, GH6, GH7, GH8 y GH9; solo GH7 (quedar dentro del 2 % de SR2) se cumplió. El entrenamiento reportó 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en todas las auditorías y norma de gradiente máxima de 1,16.

## Capacidades

- Generación de texto en inglés (pipeline: text-generation).
- Modelado de lenguaje autoregresivo con perplejidad de validación de 59,29 en bloque de 512 tokens sobre OpenWebText.
- Inferencia de memoria constante, sin atención, lo que evita el coste cuadrático en longitud de secuencia.
- Amortiguamiento adaptativo por token mediante cabeza aprendida ζ(h).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo para inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado en estudios de ablación sobre mecanismos de amortiguamiento, dado que comparte arquitectura, corpus, calendario y semilla con las otras variantes de la escalera.
- Estudio de mecanismos de amortiguamiento en modelos de lenguaje: permite analizar cómo varía ζ(h) por token y por capa (mediana 0,56 en capa 0 y 0,36 en capa 1) y correlacionarlo con propiedades del potencial, como la fracción anarmónica.
- Validación de estudios pre-registrados: el modelo forma parte de un conjunto con hipótesis registradas de antemano (GH2, GH6, GH7, GH8, GH9), útil para metodología experimental reproducible en IA.
- Experimentos de inferencia de memoria constante: al ser attention-free, puede emplearse en escenarios donde la memoria no debe crecer con la longitud de secuencia, aunque la longitud de contexto soportada no está documentada.
- Docencia y divulgación sobre modelos físicamente informados: ilustra cómo se integra un potencial lagrangiano y un integrador BAOAB en un modelo de lenguaje.
- Reproducción de resultados: con semilla 0 y presupuesto de tokens documentado, es adecuado para replicar la comparativa de perplejidad frente a SR2, FO-b y SR3-crit.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index:

| Modelo | Amortiguamiento | Perplejidad de validación (bloque 512) | Frente a SR2 |
|---|---|---:|---:|
| SR2 | ligero: γ₀ = 0,1, ratio total ≈ 0,03 | 58,32 | — |
| Este modelo (ζ(h) aprendido) | moderado: ratios totales ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7 % |
| FO-b | límite sobreamortiguado: sin velocidad | 61,16 | +4,9 % |
| SR3-crit | crítico: ratio total ≈ 1,03 | 63,28 | +8,5 % |

Detalles adicionales del modelo: perplejidad asentada de 59,29 (media de las tres últimas evaluaciones: 59,16, 59,33, 59,38); mejor perplejidad de 57,31 en el paso 31.000. Todas las variantes comparten arquitectura, corpus, calendario y semilla. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo completo cabe holgadamente en GPU de consumo, pero no se documenta el desglose de pesos ni la VRAM exacta.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo (0,3 GB) y la dimensión oculta de 384 con 2 capas, aunque no se confirma en la documentación.
- Opciones de despliegue: no disponible. La librería es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La inferencia es de memoria constante por diseño, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SR2 + ζ(h)) | No disponible (cabeza: 24.705) | No disponible | 59,29 | CC-BY-4.0 | Hugging Face |
| SR2 | No disponible | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| FO-b | No disponible | No disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| SR3-crit | No disponible | No disponible | 63,28 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción; los resultados de perplejidad son declarados por el autor y marcados como no verificados.
- Solo inglés: no hay soporte multilingüe documentado.
- Capacidades limitadas: no se documentan tool calling, agentes, razonamiento multi-paso ni otras capacidades avanzadas.
- Contexto no especificado: se evalúa en bloques de 512 tokens, pero no se declara la longitud máxima de contexto.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño entrenado con 532 millones de tokens, es esperable una calidad de generación limitada.
- Sesgos: no documentados; el corpus es OpenWebText, con los sesgos propios de texto web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y sin garantías de calidad.
- Arquitectura no estándar: al ser attention-free y basada en mecánica lagrangiana, requiere código específico del autor para su ejecución; no es compatible con stacks estándar de inferencia.
- Resultado negativo del estudio: el amortiguamiento aprendido empeora la perplejidad frente a SR2 (+1,7 %), por lo que no debe asumirse como una mejora.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- SR2 (modelo base de comparación): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SR3-crit: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Colección position-dependent-damping: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
