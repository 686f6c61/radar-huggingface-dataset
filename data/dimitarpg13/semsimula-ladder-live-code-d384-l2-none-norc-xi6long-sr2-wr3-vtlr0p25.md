# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares (energy-based model con dinámica de Fock, integrador BAOAB y geometría riemanniana), entrenado sobre código Python de CodeParrot. Forma parte de un estudio de ablación de mecanismos («ladder study») pre-registrado, y su propósito principal es científico: aislar por qué un sexto canal de contexto degradaba el rendimiento en la generación anterior.

El modelo concreto es la «screen B» del estudio de dead wells: añade un sexto canal de contexto enrutado por contenido sobre la arquitectura SO-CODE y entrena con la tasa de aprendizaje del banco de potenciales V_θ multiplicada por 0,25. El resultado es un resultado negativo publicado como tal: el arreglo funciona (los pozos de la capa 1 permanecen vivos) y el modelo estabiliza en una perplejidad de validación de 5,98, prácticamente idéntica a la del baseline SO-CODE (6,00), lo que indica que el sexto canal no aporta nada.

Tiene 83.690.702 parámetros, se entrenó sobre exactamente 315.392.000 tokens de Python y se distribuye bajo licencia CC-BY-4.0 en formato PyTorch. Su relevancia es exclusivamente investigadora: sirve como evidencia empírica reproducible sobre fallos de entrenamiento en modelos conservativos no transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer (sin bloque de atención), con potencial escalar V_θ, espacio de Fock, dinámica lagrangiana, integrador BAOAB y métrica de Jacobi (geodésicas riemannianas) |
| Parametros totales | 83.690.702 (+9,3 % respecto a SO-CODE) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado con block 512; el nombre indica «xi6long», canales de contexto extendidos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de «conservative language models»: en lugar de un transformer con atención, emplea un potencial escalar V_θ con un banco de pozos anisótropos gaussianos, dinámica en espacio de Fock, integración mediante el esquema BAOAB y geometría riemanniana con geodésicas de Jacobi. La arquitectura es completamente conservativa y carece de bloque de atención. Esta variante concreta (XI6-CODE, screen B) añade un sexto canal de contexto enrutado por contenido al modelo SO-CODE de cinco canales.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) del dataset `codeparrot/codeparrot-clean-train`, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. La innovación clave de esta variante es entrenar el banco de potenciales V_θ con su tasa de aprendizaje multiplicada por 0,25, lo que evita que los pozos de la capa 1 «mueran» (se alejen de los estados y pierdan gradiente). Todos los modelos de la comparativa parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso. El estudio está pre-registrado (entrada `p-so-code-vtlr`), con cuatro predicciones VT1–VT4 registradas antes del entrenamiento y acertadas según el autor.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje sobre código: el único uso previsto es la generación y evaluación de perplejidad sobre Python.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Capacidades multilingües limitadas al inglés.
- Sin modo de razonamiento (thinking), visión ni audio.
- Capacidad especial: modelo de investigación con mecanismo de potencial conservativo y canales de contexto enrutados por contenido, diseñado para estudios de ablación reproducibles.

## Casos de uso

- Estudio de ablación de mecanismos: el modelo sirve para reproducir el experimento de dead wells y verificar que reducir la tasa de aprendizaje de V_θ a ×0,25 mantiene vivos los pozos de la capa 1 (ratio de pozo más cercano ≤ 1,03 en siete checkpoints, coste de eliminación +272 %).
- Investigación en modelos de lenguaje no transformer: permite comparar empíricamente una arquitectura lagrangiana conservativa frente a un GPT-2 emparejado en tokens (4,96 de perplejidad) sobre el mismo corpus de código.
- Validación de resultados negativos: sirve como referencia publicada de que un sexto canal de contexto no mejora la perplejidad (5,98 frente a 6,00 del baseline), útil para evitar repetir la misma línea de diseño.
- Reproducibilidad de entrenamiento: al estar pre-registrado y con evaluaciones emparejadas paso a paso, se puede usar para replicar schedules WSD y comparar curvas de perplejidad con los controles SO-CODE-VTLR (6,09) y SO-CODE-VTUN (6,34).
- Benchmark de perplejidad sobre código: evaluación sobre los primeros 2M tokens de los ficheros de validación de CodeParrot con block 512, como referencia para modelos conservativos.
- Docencia y divulgación técnica: ejemplo concreto de arquitectura basada en energía y mecánica lagrangiana aplicada a modelado de lenguaje, con pesos y notas de análisis disponibles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad estabilizada | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (baseline) | 5 | ×1 | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | muertos | 8,55 | +42,6 % |
| Este modelo (screen B) | 6 | ×0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR (control) | 5 | ×0,25 | vivos | 6,09 | +1,6 % |
| Screen A (norma unitaria) | 6 | ×1 | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (control) | 5 | ×1 | vivos | 6,34 | +5,8 % |
| GPT-2 emparejado en tokens | — | — | — | 4,96 | — |

- Perplejidad de validación de este modelo: 5,98 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,99, 5,91 y 6,04); mejor valor 5,86 en el paso 16.000.
- Dataset de evaluación: `codeparrot/codeparrot-clean-valid`, primeros 2M tokens, block 512, split a nivel de fichero.
- Resultados pre-registrados: VT1 acierto (+1,6 %), VT2 acierto (−12,7 % en el paso 3.000), VT3 acierto (pozos vivos), VT4 acierto (−1,8 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 83,7M de parámetros, en fp32 ocuparía aproximadamente 0,33 GB de pesos, pero no se documenta el coste de estado del integrador BAOAB ni de los canales de contexto.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no documentado; por tamaño de pesos cabría en cualquier GPU consumer moderna, pero la arquitectura no estándar requiere implementación propia.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo PyTorch no transformer es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponible. El único dato de entrenamiento es que los pasos 1–3.000 como screen tardaron 0,96 h.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (screen B) | 83,7M | no disponible | 5,98 | CC-BY-4.0 | Hugging Face, PyTorch |
| SO-CODE (baseline) | ~76,6M (implícito) | no disponible | 6,00 | CC-BY-4.0 | Hugging Face |
| SO-CODE-VTLR | no disponible | no disponible | 6,09 | CC-BY-4.0 | Hugging Face |
| Screen A (unit-norm) | no disponible | no disponible | 5,95 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado en tokens | no disponible | no disponible | 4,96 | no disponible | no disponible |

La comparativa natural es interna a la colección SemSimula; el GPT-2 emparejado en tokens se menciona en la model card como referencia y obtiene mejor perplejidad (4,96 frente a 5,98).

## Limitaciones y advertencias

- Resultado negativo: el sexto canal de contexto no aporta mejora medible; el modelo existe como evidencia de ablación, no como modelo de producción.
- Arquitectura experimental no transformer sin atención; no es compatible con los ecosistemas estándar de inferencia (vLLM, llama.cpp, TGI) sin trabajo de adaptación.
- Solo inglés y solo código Python de CodeParrot; no hay evidencia de capacidades fuera de ese dominio.
- Riesgo de alucinación no evaluado en la model card; la perplejidad de 5,98 es peor que la de un GPT-2 emparejado en tokens (4,96).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no se documentan garantías de calidad.
- Datos de benchmark no verificados (`verified: false` en el model-index); las cifras provienen del propio autor.
- No se documentan sesgos, límites de contexto explícitos ni comportamiento en producción.
- El estudio está pre-registrado por el autor, pero la confirmación de las predicciones es autoinformada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Screen A (unit-norm): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección dead wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota de análisis Dead Wells: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro Code Dead Wells and Screens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
