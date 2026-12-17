# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25

## Resumen

SO-CODE-VTLR (`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25`) es un modelo de lenguaje experimental de 76,5 millones de parámetros desarrollado por dimitarpg13 dentro de la línea de investigación *semsimula*. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecánica lagrangiana, sin atención, con inferencia de memoria constante. Está entrenado exclusivamente sobre código Python de CodeParrot y forma parte de un estudio de ablación pre-registrado (la "escalera" o *ladder study*) sobre canales de contexto y pozos de potencial.

El modelo concreto es un **control** dentro de ese estudio: reproduce el baseline SO-CODE (cinco canales de contexto) pero entrenando el banco de potenciales V_θ con una tasa de aprendizaje multiplicada por 0,25. El objetivo es aislar si esa ralentización explica la mejora observada al añadir un sexto canal de contexto. El veredicto del autor es que la ralentización de V_θ es un parche que evita la muerte de los pozos de potencial en la capa 2, pero no una ganancia general: el modelo queda en 6,09 de perplejidad frente a 6,00 del baseline SO-CODE (+1,6 %).

Su relevancia es metodológica más que práctica: documenta de forma reproducible un fallo de entrenamiento (*dead wells*) en modelos de energía con potenciales gaussianos anisotrópicos y compara dos mitigaciones. No está pensado para uso en producción, sino como evidencia experimental de una arquitectura no-transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar y mecánica lagrangiana (parflm, potencial gaussiano anisotrópico, integrador BAOAB, geometría riemanniana con métrica de Jacobi) |
| Parametros totales | 76.572.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia *semsimula* de modelos de lenguaje conservativos: en lugar de atención y capas transformer, el modelo define un potencial escalar V_θ con pozos gaussianos anisotrópicos sobre un espacio de Fock, y la dinámica se integra con el esquema BAOAB bajo mecánica lagrangiana. Esto implica inferencia sin atención y con memoria constante respecto a la longitud de secuencia. El modelo tiene dos capas y 76.572.109 parámetros, exactamente los mismos que el baseline SO-CODE: el cambio introducido en esta variante afecta solo al optimizador, no a la arquitectura.

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` (código Python) durante exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), con el schedule WSD de la escalera sobre 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Todos los modelos de la comparativa parten del paso 0 con semilla 0 y los mismos batches, de modo que las evaluaciones son emparejadas paso a paso. La única diferencia respecto a SO-CODE es que la tasa de aprendizaje de V_θ se multiplica por 0,25. El experimento está pre-registrado (entrada `p-so-code-vtlr`) con cuatro predicciones VT1–VT4, todas confirmadas según el autor: VT1 (perplejidad dentro de ±2 % de SO-CODE) con +1,6 %; VT2 (más de 5 % por delante en el paso 3.000) con −12,7 %; VT3 (pozos de la capa 1 vivos, ratio al pozo más cercano ≤ 1,03 en siete checkpoints, coste de eliminación +272 %); VT4 (screen B y SO-CODE-VTLR dentro de ±2 %) con −1,8 %.

## Capacidades

- Generación de texto y código Python: pipeline `text-generation`, entrenado solo con código.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 6,09 sobre CodeParrot clean.
- Inferencia sin atención y con memoria constante respecto a la longitud de secuencia (propiedad de la arquitectura).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés y, en la práctica, al dominio de código Python.
- No hay modo de razonamiento (*thinking*), visión ni audio.

## Casos de uso

- Estudio de ablación reproducible: replicar el experimento de pozos muertos (*dead wells*) en el banco V_θ comparando SO-CODE, SO-CODE-VTLR, screen A y screen B con las mismas semillas y batches; el modelo sirve como control para aislar el efecto de la tasa de aprendizaje de V_θ.
- Investigación en modelos de energía y física informada: validar si un potencial escalar con pozos gaussianos anisotrópicos puede sostener el modelado de lenguaje sin atención, midiendo perplejidad y salud de los pozos en checkpoints.
- Docencia y divulgación sobre arquitecturas no-transformer: ilustrar el compromiso entre memoria constante y calidad frente a un GPT-2 emparejado (4,96 de perplejidad en los mismos tokens).
- Análisis de dinámica de entrenamiento: usar los checkpoints y la curva de pérdida (mayor subida entre pérdidas registradas: 0,074) para estudiar estabilidad de optimizadores en modelos conservativos.
- Evaluación de mitigaciones de fallos de entrenamiento: comparar la ralentización de V_θ (×0,25) frente a la normalización unitaria de la entrada del banco (screen A, 5,95) como estrategias contra la muerte de pozos.
- Referencia de línea base en benchmarks internos de código: medir perplejidad en bloque 512 sobre los primeros 2 millones de tokens de validación de CodeParrot para calibrar nuevas variantes de la escalera.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, media de las tres últimas evaluaciones cada 500 pasos) | CodeParrot clean (Python), split validation | 6,0882 |

Comparativa dentro de la escalera del autor (perplejidad asentada):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (baseline) | 5 | ×1 | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | muertos | 8,55 | +42,6 % |
| screen B (fix) | 6 | ×0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR (este modelo, control) | 5 | ×0,25 | vivos | 6,09 | +1,6 % |
| screen A (segundo fix, entrada unit-norm) | 6 | ×1 | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (control del segundo fix) | 5 | ×1 | vivos | 6,34 | +5,8 % |
| GPT-2 emparejado (mismos tokens de código) | — | — | — | 4,96 | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 76,6 millones de parámetros en fp32 serían aproximadamente 0,3 GB de pesos, cifra coherente con el tamaño del repo (0,3 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: por tamaño de parámetros sí, pero el autor no documenta requisitos ni compatibilidad con backends concretos.
- Opciones de despliegue: no disponible; la librería declarada es `pytorch`, sin soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El entrenamiento completo (19.250 pasos) requirió 5,98 h en una sesión, sin disparos del watchdog.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-CODE-VTLR (este) | 76.572.109 | no disponible (bloque 512) | 6,09 | cc-by-4.0 | Hugging Face |
| SO-CODE | 76.572.109 | no disponible (bloque 512) | 6,00 | cc-by-4.0 | Hugging Face |
| screen B (`...xi6long-sr2-wr3-vtlr0p25`) | no disponible | no disponible | 5,98 | cc-by-4.0 | Hugging Face |
| screen A (`...xi6long-sr2-wr3-vtun`) | no disponible | no disponible | 5,95 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible | no disponible | 4,96 | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor concluye que la ralentización de V_θ es un parche, no una ganancia general: el modelo queda un 1,6 % por detrás del baseline SO-CODE.
- La comparativa muestra que el sexto canal de contexto no aporta nada en código (screen B, 5,98, está a la par), por lo que la hipótesis que motivó el experimento no se sostiene.
- El GPT-2 emparejado en los mismos tokens alcanza 4,96 de perplejidad, muy por debajo de 6,09: la arquitectura conservativa no es competitiva en calidad de modelado de lenguaje.
- Entrenado solo con código Python y en inglés; no hay evidencia de generalización a otros idiomas o dominios.
- Riesgo de alucinación no evaluado; no hay datos de benchmarks de generación, razonamiento ni matemáticas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan condiciones adicionales ni avisos de responsabilidad.
- Modelo de investigación sin soporte de despliegue estándar (no hay GGUF, vLLM ni cuantizaciones documentadas); no apto para producción.
- Los resultados del `model-index` están marcados como no verificados y las predicciones pre-registradas las puntúa el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- screen B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos en el banco V_θ: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pre-registro de la escalera de código: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
