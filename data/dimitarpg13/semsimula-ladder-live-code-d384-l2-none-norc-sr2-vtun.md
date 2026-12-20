# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun

## Resumen

SO-CODE-VTUN (identificador completo `dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun`) es un modelo de lenguaje de investigación de 76,57 millones de parámetros desarrollado por el autor independiente dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, con inferencia de memoria constante y sin mecanismo de atención. Está entrenado específicamente sobre código Python del corpus CodeParrot y forma parte de un estudio pre-registrado de ablación de mecanismos ("dead wells in the V_theta bank").

El modelo es el control de la pantalla A dentro de una escalera experimental de seis modelos con el mismo presupuesto de tokens (315.392.000 tokens exactos, 19.250 pasos). Su propósito no es competir en rendimiento generalista, sino medir el coste de una modificación concreta: escalar a norma unitaria cada canal de contexto antes de que el banco de pozos de potencial V_theta lo lea. El resultado declarado es que esta modificación cuesta un 5,8 % de perplejidad a un modelo sano (6,34 frente a los 6,00 del modelo base SO-CODE), por lo que se concluye que es una corrección útil para modelos con pozos muertos, no un valor por defecto.

Su relevancia es exclusivamente científica: documenta un resultado negativo parcial y un mecanismo de fallo de entrenamiento (pozos de potencial que mueren cuando se alejan de los estados, dejan de recibir gradiente y no pueden recuperarse), con predicciones pre-registradas y métricas de salud del entrenamiento. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar lagrangiano (ParFLM, potencial gaussiano anisotrópico, integrador BAOAB, geometría riemanniana con métrica de Jacobi) |
| Parametros totales | 76.572.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan a bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (código Python) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`, repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo de tercera generación ("Gen 3") dentro de la familia semsimula. En lugar de atención, utiliza un potencial escalar con un banco de pozos gaussianos anisotrópicos (V_theta) y dinámica lagrangiana integrada con el esquema BAOAB, sobre una formulación riemanniana con geodésicas y métrica de Jacobi. La inferencia tiene coste de memoria constante, una propiedad que la separa de los transformers con ventana de contexto creciente. El modelo tiene dos capas (d384-l2), cinco canales de contexto y la modificación objeto de estudio: la entrada a cada canal se normaliza a norma unitaria antes de que el banco V_theta la lea.

El entrenamiento cubre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre `codeparrot/codeparrot-clean-train`, con un schedule WSD durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. La validación se hace sobre los primeros 2 millones de tokens de `codeparrot/codeparrot-clean-valid`, con partición a nivel de fichero para evitar fugas. Los seis modelos de la escalera parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones son emparejadas paso a paso. No se menciona RLHF, DPO ni ajuste por preferencias. El entrenamiento completo se ejecutó en 6,1 horas en una sola sesión, sin disparos del watchdog, con norma de gradiente mediana de 0,39 tras el paso 2.000 y máximo de 1,09 durante el warmup.

## Capacidades

- Generación de texto y de código Python (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad medida sobre código Python.
- Inferencia con memoria constante, sin coste cuadrático de atención.
- Capacidad de investigación: sirve como control experimental para aislar el efecto de la normalización unitaria de entrada a V_theta.
- No dispone de tool calling, function calling, modo de razonamiento explícito, capacidades de agente, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Reproducción de experimentos de ablación: el modelo sirve para replicar la comparación emparejada frente a SO-CODE y medir el coste de la normalización unitaria con los mismos lotes y semilla.
- Estudio de mecanismos de fallo en modelos de energía: permite inspeccionar la ocupación de los pozos de potencial de la capa 1 y el coste de eliminación de acoplamientos para diagnosticar pozos muertos.
- Investigación en modelos no-transformer: referencia práctica para evaluar arquitecturas lagrangianas con inferencia de memoria constante frente a transformers emparejados en presupuesto de tokens.
- Validación de protocolos pre-registrados: las predicciones VU1–VU4 y sus resultados (tres fallos y un acierto) sirven como caso de estudio metodológico en experimentación reproducible.
- Análisis de salud de entrenamiento: los registros de norma de gradiente, monitor de fugas SCAF y pérdidas por paso pueden reutilizarse como plantilla de instrumentación para entrenamientos de modelos pequeños.
- Docencia e investigación sobre modelos basados en energía: ejemplo concreto y de tamaño reducido (76,6 M de parámetros, repositorio de 0,3 GB) para explicar potenciales escalares, dinámica BAOAB y geometría riemanniana en modelos de lenguaje.

## Benchmarks y rendimiento

| Modelo | Canales de contexto | Modificacion | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---|---|---:|---:|
| SO-CODE (base) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no publicado en el Hub) | 6 | — | muertos | 8,55 | +42,6 % |
| Pantalla B (fix 1) | 6 | LR de V_theta × 0,25 | vivos | 5,98 | −0,3 % |
| SO-CODE-VTLR (control del fix 1) | 5 | LR de V_theta × 0,25 | vivos | 6,09 | +1,6 % |
| Pantalla A (fix 2) | 6 | entrada a norma unitaria en V_theta | vivos | 5,95 | −0,7 % |
| SO-CODE-VTUN (este modelo, control del fix 2) | 5 | entrada a norma unitaria en V_theta | vivos | 6,34 | +5,8 % |
| GPT-2 emparejado | — | — | — | 4,96 | — |

Métrica declarada en el model-index: perplejidad de validación de 6,3418 a bloque 512, media de las tres últimas evaluaciones de 500 pasos (pasos 18.000, 18.500 y 19.000: 6,23, 6,37 y 6,43), mejor valor 6,23 en el paso 18.000. Los resultados son declarados por el autor y no están verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,57 M de parámetros en FP32 el peso ocupa aproximadamente 0,3 GB, y menos en FP16 o cuantización de 8 bits.
- GPU recomendadas: no disponibles; el tamaño del modelo permite ejecutarlo en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y también en CPU.
- Cabe en GPU consumer: sí, por tamaño (el repositorio completo ocupa 0,3 GB).
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer sin atención es improbable que las herramientas estándar lo soporten sin adaptación.
- Latencia y throughput: no disponibles. El entrenamiento de 19.250 pasos tardó 6,1 horas en una sola sesión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SO-CODE-VTUN (este) | 76.572.109 | no disponible | 6,34 | CC-BY-4.0 | Hugging Face |
| SO-CODE (base) | 76.572.109 | no disponible | 6,00 | no disponible en esta ficha | Hugging Face |
| SO-CODE-VTLR | 76.572.109 | no disponible | 6,09 | no disponible en esta ficha | Hugging Face |
| Pantalla A | no disponible | no disponible | 5,95 | no disponible en esta ficha | Hugging Face |
| GPT-2 emparejado | no disponible en la model card | no disponible | 4,96 | no disponible | no disponible |

La comparativa relevante es interna a la colección "dead wells": todos los modelos comparten arquitectura, parámetros y presupuesto de tokens, y solo difieren en el número de canales de contexto y en la modificación aplicada. El GPT-2 emparejado, entrenado con los mismos tokens de código, obtiene 4,96, lo que sitúa a toda la familia semsimula por detrás de un transformer estándar en esta tarea.

## Limitaciones y advertencias

- Es un modelo de investigación con resultado negativo: la modificación estudiada empeora la perplejidad un 5,8 % respecto al base, y tres de las cuatro predicciones pre-registradas fallaron.
- No es apto para producción: no hay evidencia de calidad generativa, tool calling, agentes ni robustez fuera del corpus de código Python.
- Sesgos: al entrenarse solo con `codeparrot-clean-train` (Python), hereda los sesgos y limitaciones de ese corpus; no hay evaluación de sesgo.
- Riesgo de alucinación: no evaluado; la perplejidad de 6,34 no es un indicador de fidelidad factual.
- Idioma: solo inglés y código; no hay capacidades multilingües.
- Contexto: las evaluaciones usan bloques de 512 tokens; no se documenta la longitud máxima efectiva.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.
- Arquitectura no-transformer sin atención: la integración con herramientas estándar (vLLM, llama.cpp, Ollama, TGI) no está documentada y probablemente requiera código propio.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El entrenamiento se realizó en una sola sesión de 6,1 horas; no hay evidencia de reproducibilidad independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Pantalla A (fix 2 con sexto canal): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control del fix 1 (SO-CODE-VTLR): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Pantalla B (fix 1 con sexto canal): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Colección "Dead wells in the V bank": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pantallas y pozos muertos en código: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamientos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnóstico de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
