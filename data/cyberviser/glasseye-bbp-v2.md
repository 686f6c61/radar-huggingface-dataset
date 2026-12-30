# cyberviser/glasseye-bbp-v2

## Resumen

Glasseye BBP analyst v2 es un adaptador LoRA publicado por el usuario cyberviser sobre el modelo base Mistral-7B-Instruct-v0.3, orientado a la evaluación de alcance (scope) y la clasificación de veredictos en programas de bug bounty y divulgación coordinada de vulnerabilidades (VDP). El adaptador se entrenó de forma local sobre una RTX 5070 como continuación de glasseye-bbp-v1, con aproximadamente 600 ejemplos sintéticos de veredictos de alcance basados en programas ficticios.

El modelo resuelve un problema muy acotado: dado el texto de un programa y una descripción de hallazgo, emitir un veredicto estructurado (dentro o fuera de alcance), citar de forma exacta la política aplicable y, cuando corresponde, sugerir severidad. Según la model card, en una evaluación de retención de 30 ejemplos sintéticos el adaptador mejora sobre v1 en precisión de veredicto (26/30 frente a 14/30) y en la tasa de respuestas fuera de alcance sin severidad ni sugerencia de informe (13/13 frente a 0/13).

Es relevante ahora como ejemplo de especialización de bajo coste mediante PEFT/LoRA sobre un modelo abierto de 7B: el repositorio pesa aproximadamente 0,1 GB y se publica bajo licencia Apache 2.0, lo que facilita desplegarlo junto al modelo base sin redistribuir pesos completos. No obstante, se trata de un adaptador con 0 descargas y 0 likes en el momento de la consulta y con entrenamiento exclusivamente sintético, por lo que su rendimiento en entornos reales no está validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Mistral-7B-Instruct-v0.3, transformer decoder-only |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Mistral-7B-Instruct-v0.3 tiene ~7,25 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base; Mistral-7B-Instruct-v0.3 soporta 32K tokens) |
| Tipos de cuantización | No disponible para el adaptador; el modelo base admite cuantizaciones de la comunidad (GGUF, AWQ, GPTQ), no especificadas aquí |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only de la familia Mistral. No se modifican los pesos bases: el adaptador contiene las matrices de bajo rango entrenadas para la tarea específica. El repositorio emplea la librería `peft` y almacena los pesos en formato safetensors.

El entrenamiento se realizó localmente en una GPU RTX 5070, partiendo de glasseye-bbp-v1 y continuando con unos 600 ejemplos sintéticos de veredictos de alcance, generados sobre programas de bug bounty ficticios. No se indica el número de tokens de entrenamiento, la composición del dataset, el rango ni el alpha del LoRA, ni si se emplearon técnicas de alineación como RLHF o DPO. La model card tampoco describe innovaciones técnicas adicionales. La evaluación reportada se realizó sobre 30 ejemplos sintéticos de retención, sin datos de benchmarks estándar.

## Capacidades

- Evaluación de alcance en programas de bug bounty y VDP: emite un veredicto de dentro o fuera de alcance a partir de la política del programa y la descripción del hallazgo.
- Cita textual de la política: según la model card, se obtiene una cita exacta de la política en 26 de 30 ejemplos de retención.
- Respuestas estructuradas: reporta que todos los campos esperados están presentes en 30 de 30 ejemplos de retención.
- Control de salida en casos fuera de alcance: no sugiere severidad ni redacción de informe cuando el hallazgo queda fuera del alcance (13 de 13 en la evaluación).
- Sugerencia de severidad e informe para hallazgos dentro de alcance (implícito en la tarea de clasificación).
- Capacidades heredadas del modelo base (generación de texto general, razonamiento y código), no evaluadas específicamente para el adaptador.
- Soporte de tool calling, agentes y multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Triaje inicial de programas de bug bounty: el analista puede enviar el texto de la política de alcance y la descripción del hallazgo para obtener un veredicto previo a la revisión humana. Es adecuado porque la tarea está acotada y la salida es estructurada.
- Formación de analistas junior: usar el adaptador como sistema de referencia que cita la cláusula exacta de la política y señala por qué un hallazgo queda dentro o fuera de alcance.
- Filtro en plataformas de gestión de vulnerabilidades: descartar automáticamente informes fuera de alcance antes de que lleguen al equipo de seguridad, reduciendo el volumen de entrada; el adaptador reporta 13/13 en el control de no sugerir severidad ni informe en estos casos.
- Asistencia en divulgación coordinada (VDP): clasificar reportes externos según el alcance publicado del programa y priorizar los que requieren revisión inmediata.
- Prototipado de asistentes de seguridad fine-tuned: servir como ejemplo reproducible de entrenamiento LoRA de bajo coste (0,1 GB de adaptador, GPUs de consumo) para equipos que quieran crear sus propios clasificadores de políticas.
- Demostración en entornos aislados: el espacio de demostración en Hugging Face Spaces permite probar el flujo de veredicto sin desplegar infraestructura, útil para evaluar festivamente la idoneidad de la tarea antes de invertir en un entrenamiento con datos reales.

## Benchmarks y rendimiento

La model card reporta una evaluación de retención con 30 ejemplos sintéticos, sin comparación con benchmarks estándar (MMLU, HumanEval, GSM8K) ni con modelos externos:

| Métrica | v2 | v1 |
|---|---|---|
| Exactitud de veredicto | 26/30 | 14/30 |
| Todos los campos presentes | 30/30 | 26/30 |
| Respuestas fuera de alcance sin severidad ni sugerencia de informe | 13/13 | 0/13 |
| Cita exacta de la política | 26/30 | 10/30 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; la inferencia requiere cargar además el modelo base Mistral-7B-Instruct-v0.3.
- VRAM estimada para el modelo base en FP16: alrededor de 14-15 GB; en cuantización de 4 bits, aproximadamente 4-5 GB (estimación habitual para un modelo de 7B, no reportada en la model card).
- GPU recomendadas para FP16: A100, H100, L40S o RTX 4090 (24 GB). En GPUs de consumo de 8-12 GB el modelo base cabe con cuantización.
- Según la model card, el entrenamiento se realizó en una RTX 5070, lo que indica que el flujo de entrenamiento LoRA es viable en hardware de consumo.
- Opciones de despliegue: PEFT + Transformers, vLLM con soporte LoRA, TGI, llama.cpp (con versión GGUF del base y adaptador convertido). No hay configuraciones publicadas específicas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glasseye-bbp-v2 | Mistral-7B-Instruct-v0.3 | Veredicto de alcance en bug bounty | LoRA sobre PEFT | Apache 2.0 | Hugging Face, 0 descargas |
| glasseye-bbp-v1 | Mistral-7B-Instruct-v0.3 | Veredicto de alcance en bug bounty | LoRA sobre PEFT | No disponible | No disponible |
| Mistral-7B-Instruct-v0.3 (sin adaptador) | — | Generación general, razonamiento, código | — | Apache 2.0 | Hugging Face |

Alternativas específicas de clasificación de alcance en seguridad: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético con programas ficticios y unos 600 ejemplos: el rendimiento en políticas reales de bug bounty no está validado.
- La evaluación se limita a 30 ejemplos de retención, lo que proporciona una señal débil y con alto riesgo de sesgo de muestra.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las restricciones del modelo base y de los datos sintéticos empleados.
- Riesgo de alucinación de citas de política: aunque la evaluación reporta 26/30 citas exactas, 4 de 30 ejemplos no las produjeron correctamente, lo que exige verificación humana en flujos de producción.
- No está designado para uso ofensivo; la model card indica explícitamente que es para trabajo autorizado y dentro de alcance (bug bounty y VDP).
- No se especifican idiomas soportados ni rendimiento multilingüe; se asume el comportamiento del modelo base, no verificado para el adaptador.
- Repositorio sin descargas ni likes en el momento de la consulta: ausencia de validación por la comunidad.
- Riesgo de dependencia del formato de entrada: la salida estructurada puede degradarse si el texto de la política o el hallazgo no siguen el formato esperado durante el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyberviser/glasseye-bbp-v2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/cyberviser/glasseye-analyst-demo
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
