# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "semsimula" de modelos conservativos basados en mecánica lagrangiana y potenciales escalares, sin mecanismo de atención (non-transformer, attention-free). Se trata de un modelo de generación de texto entrenado sobre código Python del dataset CodeParrot clean, con 83.690.702 parámetros y una ventana de contexto de bloque de 512 tokens.

El modelo forma parte de un "ladder study" pre-registrado que investiga un fenómeno concreto: por qué un sexto canal de contexto provocaba un deterioro del 43% en perplejidad en el modelo base SO-CODE. La hipótesis es que los pozos de potencial de la segunda capa "morían" (se alejaban de los estados y dejaban de recibir gradiente). Este modelo (screen B) aplica una corrección consistente en reducir la tasa de aprendizaje de V_θ a ×0,25, logrando que los pozos sobrevivan y que la perplejidad vuelva a niveles del baseline (5,98 frente a 6,00 de SO-CODE).

Su relevancia es fundamentalmente científica: es un resultado negativo publicado como tal (el sexto canal no aporta mejora), con entrenamiento pre-registrado y comparaciones emparejadas paso a paso contra controles. No está pensado como modelo de producción, sino como evidencia experimental sobre arquitecturas conservativas sin atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free, modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana (family semsimula, generación 3) |
| Parametros totales | 83.690.702 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación); contexto largo mencionado en el nombre del modelo (xi6long) sin detalle adicional disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es no-transformer y sin atención, basada en un modelo de lenguaje conservativo con potencial escalar, geometría riemanniana (geodésicas riemannianas, métrica de Jacobi), potencial gaussiano anisotrópico, integrador BAOAB y espacio de Fock. El modelo incorpora bancos de potencial V_θ y canales de contexto enrutados por contenido; esta variante concreta añade un sexto canal de contexto respecto al baseline SO-CODE y entrena V_θ con una tasa de aprendizaje de ×0,25. No se dispone de detalles sobre el número de capas, dimensión de embeddings ni composición exacta del dataset más allá de que proviene de `codeparrot/codeparrot-clean-train` y se evalúa en `codeparrot/codeparrot-clean-valid`.

El entrenamiento consumió exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), con un schedule WSD durante 16.250 pasos seguido de 3.000 pasos a la tasa de aprendizaje mínima. Todos los modelos de la tabla comparativa parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso. El estudio está pre-registrado en el repositorio `semsimula-paper` (entrada `p-so-code-vtlr`), con cuatro predicciones (VT1–VT4) todas confirmadas (HIT) y probabilidades declaradas de antemano. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, entrenado específicamente sobre código Python (CodeParrot clean).
- Modelado de lenguaje autorregresivo con evaluación por perplejidad en bloques de 512 tokens.
- Inferencia con memoria constante (constant-memory-inference) por ausencia de mecanismo de atención.
- Capacidad de ablación de mecanismos: el modelo está diseñado para estudios controlados de canales de contexto y pozos de potencial.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Investigación sobre arquitecturas sin atención: el modelo sirve como evidencia experimental de que un modelo conservativo basado en potenciales escalares puede modelar código Python con perplejidad de 5,98 en bloques de 512 tokens, útil para quienes estudian alternativas a transformers.
- Estudio de dinámica de entrenamiento y "pozos muertos": este checkpoint permite reproducir el análisis de por qué los pozos de potencial de la segunda capa mueren cuando la tasa de aprendizaje de V_θ es demasiado alta, comparando directamente contra SO-CODE y SO-CODE-VTLR.
- Validación de resultados negativos: investigadores que diseñan canales de contexto adicionales pueden usar este modelo como referencia de que añadir un sexto canal no mejora la perplejidad (−0,3% frente al baseline), evitando repetir el experimento.
- Reproducibilidad de estudios pre-registrados: el modelo permite verificar las predicciones VT1–VT4 declaradas antes del entrenamiento, con evaluaciones emparejadas paso a paso y semilla fija.
- Benchmarking de modelos conservativos: sirve como punto de comparación para medir el coste de eliminar la atención (el GPT-2 emparejado en los mismos tokens de código alcanza 4,96 de perplejidad frente a 5,98 de este modelo).
- Docencia y divulgación técnica: ejemplo concreto de modelado físico-informado (energía, lagrangiano, integrador BAOAB) aplicado a lenguaje, con métricas y controles publicados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (baseline) | 5 | ×1 | vivos | 6,00 | — |
| XI6-CODE | 6 | ×1 | muertos | 8,55 | +42,6% |
| Este modelo (screen B) | 6 | ×0,25 | vivos | 5,98 | −0,3% |
| SO-CODE-VTLR (control) | 5 | ×0,25 | vivos | 6,09 | +1,6% |
| Screen A (norma unitaria) | 6 | ×1 | vivos | 5,95 | −0,7% |
| SO-CODE-VTUN (control) | 5 | ×1 | vivos | 6,34 | +5,8% |

- Perplejidad de validación en bloque 512: **5,9787** (media de las últimas tres evaluaciones de 500 pasos en bloque 512; evaluaciones en pasos 18.000, 18.500 y 19.000: 5,99, 5,91, 6,04). Mejor valor: 5,86 en el paso 16.000.
- Dataset de evaluación: primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero).
- Referencia externa: un GPT-2 emparejado en los mismos tokens de código alcanza 4,96 de perplejidad.
- Mitigación fallida previa (XI6-CODE-WR, con penalización de pozos): 8,87.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 83,7M de parámetros, en fp32 ocuparía aproximadamente 0,33 GB de pesos; en fp16 unos 0,17 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles. Por tamaño, el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: la model card indica librería `pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (screen B) | 83,7M | 512 | 5,98 | CC-BY-4.0 | Hugging Face |
| SO-CODE (baseline) | ~76,6M (estimado, −9,3%) | 512 | 6,00 | CC-BY-4.0 | Hugging Face |
| SO-CODE-VTLR (control) | ~76,6M (estimado) | 512 | 6,09 | CC-BY-4.0 | Hugging Face |
| Screen A (VTUN) | ~83,7M | 512 | 5,95 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible | no disponible | 4,96 | no disponible | no disponible |

No se dispone de comparativas con modelos de producción de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; sus métricas son de perplejidad en un único dataset de código Python.
- Resultado negativo: el sexto canal de contexto no aporta mejora (−0,3% frente al baseline), por lo que no hay razón de rendimiento para preferirlo sobre SO-CODE.
- Solo inglés y solo código Python; no hay evidencia de capacidades en otros idiomas o dominios.
- Perplejidad notablemente peor que un GPT-2 emparejado (5,98 frente a 4,96), lo que refleja la inmadurez de la arquitectura conservativa sin atención.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de lenguaje pequeño entrenado solo en código, la generación de texto libre será limitada.
- Sesgos: no documentados; el dataset CodeParrot clean puede heredar sesgos de código público.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y sin garantías de calidad.
- Restricciones de contexto: ventana de 512 tokens en evaluación; el nombre sugiere contexto largo (xi6long) pero no se aportan detalles.
- Caveats de producción: sin soporte documentado de cuantización, servidores de inferencia ni tool calling; los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
