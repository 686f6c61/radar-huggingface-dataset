# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25 es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. Se trata de un modelo de lenguaje "conservador" no transformer, sin bloques de atención, que modela la generación de texto como un sistema físico con potencial escalar y mecánica lagrangiana. El modelo se entrena sobre Python del dataset CodeParrot y forma parte de un estudio de ablación de mecanismos pre-registrado denominado "dead wells" (pozos muertos).

La variante concreta documentada aquí es "screen B" de la tercera generación del estudio: añade un sexto canal de contexto enrutado por contenido a la línea base SO-CODE y reduce la tasa de aprendizaje del banco de potenciales V_θ a un cuarto (×0.25) para evitar que los pozos de la primera capa mueran. Con 83.690.702 parámetros y un presupuesto de entrenamiento de 315.392.000 tokens, el modelo alcanza una perplejidad de validación de 5,9787 en bloques de 512 tokens sobre Python.

Su relevancia es principalmente científica: el resultado es negativo para el sexto canal (no aporta mejora frente a SO-CODE), pero valida el arreglo del fallo de pozos muertos, que sin él degradaba la perplejidad un 42,6%. El autor publica el resultado como tal, con predicciones pre-registradas y comparaciones emparejadas paso a paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservador con potencial escalar anisotrópico gaussiano, mecánica lagrangiana, espacio de Fock y geodésicas riemannianas con métrica de Jacobi |
| Parámetros totales | 83.690.702 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens y seis canales de contexto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería: pytorch); tamaños del repo: 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de modelos de lenguaje conservadores: no utiliza bloques de atención ni arquitectura transformer. En su lugar emplea un potencial escalar anisotrópico gaussiano y formulación lagrangiana, con integración mediante BAOAB (variante de dinámica molecular de Langevin) y lectura de un banco de pozos de potencial V_θ en espacio de Fock. La variante XI6 incorpora seis canales de contexto enrutados por contenido; esta versión ("screen B") reduce la tasa de aprendizaje de V_θ a ×0.25 para mantener vivos los pozos de la primera capa.

El entrenamiento emplea exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot (Python), con el esquema de tasa de aprendizaje WSD de la escalera del proyecto: 16.250 pasos de programa y 3.000 pasos al mínimo. Todos los modelos de la comparativa parten del paso 0 con semilla 0 y los mismos lotes, de modo que las evaluaciones son emparejadas paso a paso. No se menciona RLHF ni DPO. El estudio es pre-registrado y las cuatro predicciones (VT1–VT4) se confirmaron según el autor.

## Capacidades

- Generación de texto en inglés, especializado en código Python.
- Modelado de lenguaje autoregresivo evaluado por perplejidad en tokens de código.
- Capacidad de investigación: ablación de mecanismos con condiciones emparejadas (canales de contexto, tasa de aprendizaje, normalización de entrada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (solo inglés).
- No se documentan modos especiales (thinking, visión o audio).

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como punto de comparación controlado frente a transformers de presupuesto de tokens equivalente (GPT-2 emparejado en los mismos tokens de código), para estudiar si mecanismos físicos conservadores pueden modelar lenguaje.
- Estudio de estabilidad de entrenamiento en modelos basados en energía: permite reproducir el fallo de "pozos muertos" en el banco V_θ y validar la mitigación de reducir su tasa de aprendizaje, con métricas de ratio del pozo más cercano y coste de eliminación del acoplamiento.
- Evaluación de ablaciones de canales de contexto: con seis canales frente a cinco (SO-CODE) y comparaciones paso a paso, es útil como material didáctico sobre diseño experimental pre-registrado en aprendizaje profundo.
- Análisis de perplejidad en código Python: puede usarse para medir la calidad del modelado lingüístico sobre CodeParrot clean (validación) con bloques de 512 tokens.
- Reproducción de resultados negativos: como artefacto de referencia para estudios que documentan hipótesis no confirmadas (el sexto canal no aporta mejora).
- Línea base para futuras variantes del proyecto semsimula: los modelos de la escalera con presupuesto de tokens idéntico permiten aislar el efecto de cambios arquitectónicos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Canales de contexto | LR de V_θ | Pozos capa 1 | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---|---:|---:|
| SO-CODE (línea base) | 5 | ×1 | vivos | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | muertos | 8,55 | +42,6% |
| Este modelo (screen B) | 6 | ×0,25 | vivos | 5,98 | −0,3% |
| SO-CODE-VTLR (control) | 5 | ×0,25 | vivos | 6,09 | +1,6% |
| screen A (entrada norma 1) | 6 | ×1 | vivos | 5,95 | −0,7% |
| SO-CODE-VTUN (control) | 5 | ×1 | vivos | 6,34 | +5,8% |

- Perplejidad de validación de este modelo: 5,9787 en bloque 512, media de las últimas tres evaluaciones cada 500 pasos (pasos 18.000, 18.500 y 19.000: 5,99, 5,91 y 6,04); mejor valor 5,86 en el paso 16.000.
- Dataset de evaluación: primeros 2M tokens de los ficheros de validación de codeparrot/codeparrot-clean-valid (split a nivel de fichero).
- Referencia: un GPT-2 emparejado en los mismos tokens de código se asienta en 4,96.
- No se publican MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 83,7M de parámetros, los pesos en fp16 ocuparían aproximadamente 0,17 GB y en fp32 unos 0,33 GB (estimación a partir del número de parámetros, no declarada por el autor).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; por tamaño de parámetros es presumible que quepa en cualquier GPU consumer, pero el autor no lo documenta.
- Opciones de despliegue: no disponible; el repo declara librería pytorch y pipeline text-generation, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Canales/contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (screen B) | 83,69M | 6 | 5,98 | CC-BY-4.0 | Hub |
| SO-CODE | No disponible (+9,3% menos que este) | 5 | 6,00 | No disponible en la ficha | Hub |
| SO-CODE-VTLR | No disponible | 5 | 6,09 | No disponible en la ficha | Hub |
| screen A | No disponible | 6 | 5,95 | No disponible en la ficha | Hub |
| GPT-2 emparejado en los mismos tokens | No disponible | Transformer con atención | 4,96 | No disponible en la ficha | No disponible |

## Limitaciones y advertencias

- Resultado negativo declarado: el sexto canal de contexto no aporta mejora medible frente a SO-CODE; la mejora de 5,98; frente a 6,00 es del −0,3%.
- La perplejidad de 5,98 queda por detrás del GPT-2 emparejado (4,96) en el mismo presupuesto de tokens: es un modelo de investigación, no un modelo competitivo para producción.
- Los resultados de benchmarks no están verificados (`verified: false`) y provienen exclusivamente del autor.
- Solo soporta inglés y está entrenado exclusivamente con código Python; el uso en otros dominios o idiomas no está validado.
- La model card no documenta sesgos, tasas de alucinación, ni comportamiento generativo cualitativo; no se recomienda su uso en aplicaciones de usuario final sin evaluación adicional.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no incluye garantías.
- No se documentan conversión a GGUF ni cuantización, por lo que la integración en herramientas estándar de despliegue requeriría trabajo adicional.
- El texto de la model card está parcialmente truncado en la información disponible; los detalles de salud de ejecución y de la fase de reanudación no están completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Línea base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Control SO-CODE-VTLR: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- Control SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Colección dead wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota de análisis dead wells: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminación del acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset de entrenamiento: codeparrot/codeparrot-clean-train
- Dataset de validación: codeparrot/codeparrot-clean-valid
