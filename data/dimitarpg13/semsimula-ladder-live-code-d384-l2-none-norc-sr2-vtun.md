# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun

## Resumen

SO-CODE-VTUN es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la atención transformer convencional. Este modelo concreto es un control experimental de un estudio de ablación de mecanismos (denominado "ladder study" o estudio en escalera) sobre la generación 3 de la colección "dead wells", y su propósito no es el uso productivo sino la validación científica de una hipótesis pre-registrada sobre el comportamiento de los pozos de potencial en la segunda capa del modelo.

El modelo parte de SO-CODE, un modelo de cinco canales de contexto de 76.572.109 parámetros, y aplica una única modificación: normalizar a norma unitaria cada canal de contexto antes de que el banco de pozos de V_θ lo lea. El resultado es un empeoramiento del 5,8% en perplejidad de validación (6,34 frente a 6,00 del baseline), lo que el autor interpreta como evidencia de que la normalización unitaria es un remedio para modelos con pozos muertos, no una configuración por defecto. La relevancia es puramente metodológica: documenta un resultado negativo con protocolo pre-registrado y presupuesto de tokens emparejado.

El modelo está entrenado sobre 315.392.000 tokens de CodeParrot clean (Python), con una arquitectura sin atención (attention-free) de memoria constante en inferencia, y se distribuye bajo licencia CC-BY-4.0. No está pensado para generación de código en producción, sino como artefacto reproducible de un experimento controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula conservativa, sin transformer ni atención (attention-free), basada en potencial escalar anisótropo gaussiano y mecánica lagrangiana, con integrador BAOAB y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.572.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo no transformer, sin mecanismo de atención, con memoria constante durante la inferencia. El modelo se apoya en un potencial escalar V_θ con un banco de pozos ("well bank") que actúa sobre canales de contexto; en esta variante concreta (VTUN, "unit-norm input to V_θ's bank"), cada canal de contexto se reescala a norma unitaria antes de que el banco de pozos lo procese. La dinámica se formula en el espacio de Fock y emplea integración BAOAB sobre geodésicas riemannianas con métrica de Jacobi. El modelo tiene dos capas (d384-l2) y cinco canales de contexto (sin el sexto canal que sí aparece en las variantes XI6).

El entrenamiento consume exactamente 315.392.000 tokens (19.250 pasos × 32 de batch × 512 de bloque) sobre CodeParrot clean de Python, con un schedule WSD (warmup-stable-decay) durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. Todos los modelos de la tabla comparativa parten del paso 0 con semilla 0 sobre los mismos batches, de modo que las evaluaciones están emparejadas paso a paso. La ejecución completa duró 6,1 horas en una sola sesión, sin activaciones del watchdog; la norma de gradiente tuvo mediana 0,39 tras el paso 2.000 y máximo 1,09 durante el warmup. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada experimentalmente a código Python.
- Modelo de lenguaje causal con perplejidad de validación medida sobre CodeParrot clean (Python).
- Inferencia con memoria constante gracias a la ausencia de atención.
- Capacidad de razonamiento multi-paso implícita en la formulación como sistema dinámico conservativo (no evaluada con benchmarks de razonamiento).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo "thinking" no disponible; sin visión ni audio. El modelo incorpora diagnóstico interno de pozos de potencial (ocupación y coste de eliminación) usado en el estudio.

## Casos de uso

- Reproducción de experimentos de ablación: sirve como control emparejado de SO-CODE para medir el efecto aislado de la normalización unitaria en el banco de pozos de V_θ, con evaluación paso a paso sobre los mismos batches.
- Investigación en modelos conservativos: permite estudiar la dinámica de pozos de potencial y su relación con la calidad del modelado de lenguaje sin la complejidad de la atención.
- Estudio de arquitecturas sin atención: útil para comparar el comportamiento de un modelo attention-free de 76,6 M de parámetros frente a un GPT-2 emparejado en tokens (que alcanza 4,96 de perplejidad en el mismo corpus).
- Validación de protocolos pre-registrados: el modelo forma parte de un conjunto de seis variantes con predicciones registradas antes de la ejecución, útil como caso de estudio metodológico en publicaciones sobre reproducibilidad.
- Análisis de memoria constante en inferencia: adecuado para experimentos que requieran decodificación con huella de memoria fija, aunque sin métricas de latencia publicadas.
- Docencia e investigación doctoral: ejemplo trabajado de diseño de controles, emparejamiento de presupuesto de tokens y análisis de resultados negativos en modelos de lenguaje.

## Benchmarks y rendimiento

| Modelo | Canales de contexto | Modificación | Perplejidad de validación (bloque 512) | Frente a SO-CODE |
|---|---|---|---|---|
| SO-CODE (baseline) | 5 | — | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | — | 8,55 | +42,6% |
| Screen B (fix 1) | 6 | lr de V_θ × 0,25 | 5,98 | −0,3% |
| SO-CODE-VTLR (control de fix 1) | 5 | lr de V_θ × 0,25 | 6,09 | +1,6% |
| Screen A (fix 2) | 6 | entrada de norma unitaria | 5,95 | −0,7% |
| SO-CODE-VTUN (este modelo) | 5 | entrada de norma unitaria | 6,34 | +5,8% |
| GPT-2 emparejado en tokens | — | — | 4,96 | — |

El valor declarado en el model-index es 6,3418 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 6,23, 6,37 y 6,43), con mejor valor 6,23 en el paso 18.000. La evaluación se realiza sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot, con partición a nivel de fichero. El autor marca la métrica como no verificada (`verified: false`). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M de parámetros, en fp32 ocuparía aproximadamente 0,3 GB de pesos, y en fp16 unos 0,15 GB, más el estado del integrador y los canales de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) sería suficiente en teoría.
- Cabe en GPU consumer: sí, por el tamaño del modelo, aunque no hay validación publicada de despliegue.
- Opciones de despliegue: no disponible. Al ser un modelo PyTorch con arquitectura no transformer, no es compatible con vLLM, llama.cpp, Ollama ni TGI sin implementación específica.
- Latencia y throughput: no disponibles; la inferencia es de memoria constante por diseño, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-CODE-VTUN (este) | 76,6 M | bloque 512 | 6,34 | CC-BY-4.0 | Hugging Face |
| SO-CODE (baseline) | 76,6 M | bloque 512 | 6,00 | CC-BY-4.0 (según colección) | Hugging Face |
| Screen A (fix 2, 6 canales) | 76,6 M (aprox.) | bloque 512 | 5,95 | CC-BY-4.0 (según colección) | Hugging Face |
| GPT-2 emparejado en tokens | no disponible | 1.024 | 4,96 | MIT (GPT-2 original) | Hugging Face |

La comparación con GPT-2 es la única referencia externa a la familia; el resto son variantes del mismo estudio. No se dispone de comparación con otros modelos de código de tamaño similar (por ejemplo, CodeParrot o variantes pequeñas de StarCoder) en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo por diseño: el modelo empeora un 5,8% la perplejidad del baseline; no debe usarse como modelo de producción.
- Es un artefacto de investigación con predicciones pre-registradas que fallaron (VU1, VU2 y parcialmente VU3), lo que limita cualquier interpretación de sus capacidades.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño entrenado solo en Python, la generación de código fuera de distribución será poco fiable.
- Limitación de idioma: solo inglés; sin capacidades multilingües documentadas.
- Contexto limitado a bloques de 512 tokens durante el entrenamiento; no se documenta ventana de inferencia mayor.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado para ello y no hay garantías de calidad.
- Sin soporte de tool calling, agentes ni formato de chat; no es compatible con stacks de despliegue estándar (vLLM, TGI, llama.cpp) sin trabajo de integración.
- La métrica de perplejidad está marcada como no verificada por el propio autor.
- Posible sesgo del corpus CodeParrot clean (código Python de GitHub), no analizado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen A (fix 2 con seis canales): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Screen B (fix 1): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Control de fix 1 (SO-CODE-VTLR): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Colección "dead wells" (generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro del experimento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Celdas de diagnóstico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Experimentos de refinamiento y gates: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
