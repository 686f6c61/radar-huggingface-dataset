# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia semsimula, un programa experimental que sustituye la atención de los transformers por un potencial escalar conservativo inspirado en mecánica lagrangiana. Este checkpoint concreto es el "screen A" de un estudio preinscrito sobre pozos de potencial muertos ("dead wells") en la segunda capa del banco de pozos V_θ. El modelo parte de SO-CODE (5 canales de contexto) y añade un sexto canal de contexto enrutado por contenido, entrenado con todos los canales escalados a norma unitaria antes de que el banco de pozos los lea, con V_θ a su tasa de aprendizaje completa.

La pregunta que aborda es por qué un sexto canal de contexto degradaba el modelo base un 43% en código Python (perplejidad 8,55 frente a 6,00). La hipótesis es que los pozos de la capa 1 se alejan de los estados, dejan de ejercer fuerza y de recibir gradiente, y no pueden recuperarse. La corrección de norma unitaria mantiene vivos los pozos y el modelo aterriza en 5,95 de perplejidad de validación, prácticamente a la par que el baseline sin sexto canal. La conclusión del autor es que la corrección funciona pero el sexto canal no aporta nada por sí mismo.

El modelo tiene 83.690.702 parámetros, se entrenó sobre exactamente 315.392.000 tokens de CodeParrot y se distribuye con licencia CC BY 4.0. Es un artefacto de investigación con resultado negativo declarado, no un modelo pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar y mecánica lagrangiana (familia semsimula, generación 3) |
| Parametros totales | 83.690.702 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura pertenece a la línea semsimula de modelos conservativos: en lugar de atención, el modelo define un potencial escalar V_θ sobre un banco de pozos ("wells") y evoluciona los estados mediante dinámica lagrangiana. La inferencia es de memoria constante y el modelo es attention-free. Este checkpoint concreto tiene dimensión d384, 2 capas, sin normalización de capas residual ("norc") y un sexto canal de contexto de tipo "xi6long". Incorpora un potencial gaussiano anisotrópico, integración BAOAB y geometría riemanniana con geodésicas y métrica de Jacobi. El espacio de estados se describe como espacio de Fock.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) del dataset CodeParrot clean en Python, con un schedule WSD sobre 16.250 pasos seguido de 3.000 pasos a la tasa de aprendizaje mínima. Todos los modelos de la tabla comparativa parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso. La innovación técnica del checkpoint es la corrección de norma unitaria: cada canal de contexto se escala a norma unitaria antes de que el banco de pozos V_θ lo lea, lo que evita que los pozos de la capa 1 mueran. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a código Python.
- Modelado de lenguaje sobre código: el checkpoint está entrenado exclusivamente con CodeParrot clean.
- Razonamiento de siguiente token con contexto de 512 tokens durante el entrenamiento.
- Inferencia de memoria constante gracias a la formulación conservativa sin atención.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica conservativa puede modelar lenguaje, con una perplejidad de validación de 5,95 medida de forma reproducible.
- Estudio de colapso de representaciones: el fenómeno de pozos muertos en la capa 1 es un caso concreto de pérdida de gradiente en modelos sin atención, y este checkpoint permite reproducir la corrección de norma unitaria y medir su efecto.
- Ablación de mecanismos con presupuesto de tokens igualado: los 315.392.000 tokens fijos y la semilla compartida permiten comparaciones emparejadas paso a paso entre variantes, útil para metodología experimental.
- Validación de resultados negativos: el modelo documenta que un sexto canal de contexto no aporta mejora, lo que resulta útil para evitar repetir líneas de diseño infructuosas.
- Docencia sobre modelos generativos no transformer: la formulación lagrangiana con potencial escalar y geodésicas riemannianas sirve como ejemplo didáctico de modelado físico del lenguaje.
- Reproducción de experimentos preinscritos: el checkpoint forma parte de un estudio con predicciones registradas antes del entrenamiento, lo que permite auditar el cumplimiento de las hipótesis.

## Benchmarks y rendimiento

| Modelo | Canales de contexto | Corrección | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---|---:|---|---:|---:|
| SO-CODE (baseline) | 5 | — | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | muertos | 8,55 | +42,6% |
| screen B (fix 1) | 6 | tasa de V_θ × 0,25 | vivos | 5,98 | −0,3% |
| screen A (este modelo, fix 2) | 6 | norma unitaria en la entrada de V_θ | vivos | 5,95 | −0,7% |
| SO-CODE-VTLR (control fix 1) | 5 | tasa de V_θ × 0,25 | vivos | 6,09 | +1,6% |
| SO-CODE-VTUN (control fix 2) | 5 | norma unitaria en la entrada de V_θ | vivos | 6,34 | +5,8% |

Perplejidad de validación en bloque de 512 sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero). El valor asentado de este modelo es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,96; 5,88; 6,03), con mejor valor de 5,85 en el paso 16.000. Un GPT-2 emparejado sobre los mismos tokens de código aterriza en 4,96. La métrica está marcada como no verificada en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 83,7M de parámetros, en fp32 ocuparía aproximadamente 0,33 GB de pesos, y en fp16 unos 0,17 GB, pero no se confirma compatibilidad de cuantización.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna sería suficiente en términos de memoria, pero no hay datos de latencia ni de soporte de kernels.
- Cabe en GPU consumer: previsiblemente sí por tamaño de parámetros, aunque no se documenta.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (screen A) | 83,7M | 512 en entrenamiento | 5,95 | CC BY 4.0 | Hugging Face |
| SO-CODE (baseline semsimula) | 83,7M (misma familia) | 512 en entrenamiento | 6,00 | CC BY 4.0 | Hugging Face |
| Screen B (fix 1 semsimula) | 83,7M | 512 en entrenamiento | 5,98 | CC BY 4.0 | Hugging Face |
| GPT-2 emparejado | No disponible | No disponible | 4,96 | No disponible | No disponible |

Las alternativas comparables son los propios checkpoints de la familia semsimula; el autor cita un GPT-2 emparejado en tokens como referencia externa, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Resultado negativo declarado: el sexto canal de contexto no aporta mejora sobre el baseline de cinco canales; el autor lo califica explícitamente como tal.
- Perplejidad de validación de 5,95 frente a 4,96 de un GPT-2 emparejado: el modelo queda por detrás de un transformer estándar en la misma tarea.
- Entrenado solo en inglés y exclusivamente sobre código Python de CodeParrot; no se espera buen rendimiento en otros idiomas ni en texto general.
- Contexto de entrenamiento limitado a bloques de 512 tokens; no se documenta ventana efectiva mayor.
- Riesgo de alucinación no evaluado; no hay datos de sesgos ni de evaluación de seguridad.
- No se documentan capacidades de tool calling, agentes ni instrucciones, por lo que no es adecuado como asistente de producción.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías de calidad, su uso en producción no está respaldado por evaluaciones.
- La métrica de perplejidad figura como no verificada en el model-index.
- El fenómeno de pozos muertos muestra que la dinámica conservativa puede colapsar representaciones sin señal de gradiente; es un riesgo de diseño a tener en cuenta en arquitecturas derivadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen B (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Control fix 1 (SO-CODE-VTLR): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Control fix 2 (SO-CODE-VTUN): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección dead-wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro del experimento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnóstico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
