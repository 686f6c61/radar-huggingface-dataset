# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25

## Resumen

Este modelo, identificado como `semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25`, es un modelo de lenguaje experimental desarrollado por el autor `dimitarpg13` dentro de su línea de investigación "SemSimula". No es un transformer ni un modelo de lenguaje convencional: se trata de un "conservative language model" basado en mecánica lagrangiana, con un potencial escalar aprendido (V_θ) y dinámica de Fock, sin atención. Resuelve, según el autor, el problema de los "pozos muertos" (dead wells) en la banca de potenciales V_θ mediante la reducción de la tasa de aprendizaje de V_θ a ×0.25.

El modelo es la "pantalla B" (screen B) de un estudio de ablación pre-registrado de tercer generación. Añade un sexto canal de contexto enrutado por contenido a un modelo base (SO-CODE) entrenado sobre código Python de CodeParrot. El resultado principal es un resultado negativo publicado como tal: el arreglo funciona (los pozos de la capa 1 se mantienen vivos), pero el sexto canal no aporta nada. El modelo alcanza una perplejidad de validación de 5.98, prácticamente idéntica a la del baseline de cinco canales (6.00).

Es relevante ahora porque documenta de forma rigurosa un fallo de entrenamiento (pozos muertos que se alejan de los estados y dejan de recibir gradiente) y dos mitigaciones comparadas, con hipótesis pre-registradas y presupuesto de tokens emparejado. Tiene 83.690.702 parámetros y se entrenó sobre exactamente 315.392.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model (no transformer, sin atención), basado en mecánica lagrangiana, potencial escalar aprendido V_θ, espacio de Fock, potencial gaussiano anisotrópico, integrador BAOAB, geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 83.690.702 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se evalúa a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repo PyTorch, 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (parflm) que sustituye la atención por una dinámica de partículas en un espacio de Fock, con un potencial escalar aprendido V_θ que gobierna las interacciones. La inferencia es de memoria constante (constant-memory inference) y el modelo es explícitamente no-transformer y attention-free. Incorpora un potencial gaussiano anisotrópico, integración BAOAB y una formulación geométrica riemanniana con geodésicas y métrica de Jacobi. La variante de este modelo concreto añade un sexto canal de contexto enrutado por contenido ("xi6long") a la banca de V_θ, y se entrena con la tasa de aprendizaje de V_θ multiplicada por 0.25 ("vtlr0p25").

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre el dataset `codeparrot/codeparrot-clean-train`, con el schedule WSD del "ladder" durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Todos los modelos de la comparativa parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso. No se menciona RLHF ni DPO. La innovación técnica destacable es el diagnóstico y la mitigación de los "pozos muertos": cuando un pozo del potencial se aleja de los estados, no ejerce fuerza ni recibe gradiente y no puede recuperarse; reducir la tasa de aprendizaje de V_θ a ×0.25 mantiene vivos los pozos de la capa 1.

## Capacidades

- Generación de texto y modelado de lenguaje sobre código Python (entrenado y evaluado en CodeParrot clean).
- Modelado de código con perplejidad de validación de 5.98 a bloque de 512.
- Inferencia de memoria constante, independiente de la longitud de contexto, gracias a la formulación sin atención.
- Seis canales de contexto enrutados por contenido en la banca de V_θ.
- Capacidades multilingües: solo inglés (en).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de referencia reproducible para estudiar modelos conservativos sin atención sobre código, con presupuesto de tokens y semilla documentados.
- Estudio de estabilidad de entrenamiento: el modelo ejemplifica un fallo concreto (pozos muertos) y una mitigación (tasa de aprendizaje de V_θ reducida), útil para quien investigue patologías de optimización en modelos basados en energía.
- Reproducción de ablaciones pre-registradas: las hipótesis VT1–VT4 y sus resultados permiten replicar el protocolo y verificar las conclusiones del autor.
- Evaluación de inferencia de memoria constante: adecuado para experimentos donde el coste de memoria no debe crecer con la longitud de secuencia.
- Comparación de estrategias de normalización de canales de contexto: la pantalla A (entrada de norma unitaria) y la pantalla B (V_θ más lento) ofrecen dos alternativas medidas sobre el mismo baseline.
- Docencia y divulgación sobre modelos basados en energía: el caso de los pozos muertos es un ejemplo didáctico de cómo un componente puede dejar de recibir gradiente y de cómo diagnosticarlo.
- Benchmarking de perplejidad sobre código Python: útil como referencia secundaria frente a un GPT-2 emparejado en tokens (4.96), aunque con peor resultado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (baseline) | 5 | ×1 | vivos | 6.00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | muertos | 8.55 | +42,6% |
| Este modelo (pantalla B) | 6 | ×0.25 | vivos | 5.98 | −0,3% |
| SO-CODE-VTLR (control) | 5 | ×0.25 | vivos | 6.09 | +1,6% |
| Pantalla A (norma unitaria) | 6 | ×1 | vivos | 5.95 | −0,7% |
| SO-CODE-VTUN (control de A) | 5 | ×1 | vivos | 6.34 | +5,8% |
| GPT-2 emparejado en tokens | — | — | — | 4.96 | — |

Detalle de este modelo: perplejidad asentada 5.98 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5.99, 5.91, 6.04); mejor valor 5.86 en el paso 16.000. Métrica: perplejidad de validación a bloque 512 sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). Resultados pre-registrados: VT1 HIT (+1,6%), VT2 HIT (−12,7% en el paso 3.000), VT3 HIT (ratio de pozo más cercano ≤1,03 en siete checkpoints, coste de eliminación +272%), VT4 HIT (−1,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 83,7M de parámetros, en fp32 ocuparía aproximadamente 0,33 GB de pesos, más el estado de la dinámica de partículas, que no se detalla.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna debería bastar, pero la implementación no es estándar.
- Cabe en GPU consumer: probablemente sí por tamaño de pesos, aunque no hay confirmación ni requisitos de memoria de inferencia publicados.
- Opciones de despliegue: no disponible; el repo es PyTorch puro y no se mencionan vLLM, llama.cpp, Ollama ni TGI (el pipeline declarado es text-generation, pero la arquitectura no es transformer).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (pantalla B) | 83,7M | no disponible | 5.98 | cc-by-4.0 | Hugging Face |
| SO-CODE (baseline) | ~76,6M (estimado por el +9,3%) | no disponible | 6.00 | cc-by-4.0 | Hugging Face |
| SO-CODE-VTLR | no disponible | no disponible | 6.09 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado en tokens | ~124M (GPT-2 estándar) | 1.024 | 4.96 | MIT (GPT-2) | Hugging Face |

La comparativa con modelos de la misma categoría (transformers pequeños de código) no está disponible en la información proporcionada, salvo la referencia al GPT-2 emparejado en tokens que cita el autor.

## Limitaciones y advertencias

- Resultado negativo: el sexto canal de contexto no aporta mejora medible; el modelo queda a la par del baseline de cinco canales.
- Solo inglés y solo código Python; no hay evidencia de capacidades multilingües ni de propósito general.
- Perplejidad claramente peor que un GPT-2 emparejado en tokens (5.98 frente a 4.96), por lo que no es competitivo como modelo de producción.
- Riesgo de alucinación no evaluado; no se publican métricas de fidelidad, tool calling ni razonamiento.
- La arquitectura no es transformer ni compatible con los stacks de inferencia habituales (vLLM, llama.cpp, TGI), lo que limita su despliegue.
- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de entrenamiento (CodeParrot) antes de un uso en producción.
- Modelo de investigación con 347 descargas y 0 likes; sin garantías de mantenimiento ni soporte.
- No se documentan sesgos, tipos de cuantización ni requisitos de memoria de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Pantalla A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Protocolo pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md#n-removal-cost
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
