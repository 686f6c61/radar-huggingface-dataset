# jpacifico/Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French

## Resumen

Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French es un artefacto de investigación publicado por el desarrollador independiente jpacifico. Se trata de un ajuste del modelo DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek, obtenido mediante una técnica experimental denominada programación en el espacio de pesos (weight-space programming, WSP): un agente de IA edita directamente los pesos de la red sin descenso de gradiente, sin función de pérdida y sin optimizador, guiado únicamente por la observación de los estados internos del modelo.

El objetivo del experimento era corregir un sesgo lingüístico concreto: el modelo base, ante preguntas formuladas en francés, respondía con frecuencia en inglés. Tras 18 pasadas de edición, la proporción de respuestas finales en francés sobre preguntas generales en francés pasó del 26,7 % al 74,6 %. La arquitectura subyacente es Qwen2 (transformer denso de 1.777 millones de parámetros) con licencia MIT.

Es relevante ahora porque documenta un caso de interpretabilidad aplicada ejecutada por un agente autónomo sobre un modelo de razonamiento pequeño, con evaluación sobre datos que el agente nunca vio. El propio autor advierte que no es un modelo francés listo para uso en producción, sino un artefacto para estudiar cómo los agentes pueden modificar el comportamiento de una red sin entrenamiento convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), con modo de razonamiento heredado de DeepSeek-R1 |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1,5B parámetros destilado de DeepSeek-R1 y entrenado para emitir razonamiento explícito entre etiquetas think antes de la respuesta final. Sobre esa base no se aplicó ningún proceso de fine-tuning, RLHF ni DPO: la modificación se realizó mediante programación en el espacio de pesos, una técnica inspirada en el estudio del MIT CSAIL "Sparks of Weight-Space Programming".

El procedimiento lo ejecutó un agente (GPT-6.2 Astra, vía OpenAI Codex CLI con esfuerzo de razonamiento máximo) equipado con el arnés WSP-Harness. El agente dispone de herramientas para leer pesos y estados internos, medir direcciones (medias y covarianzas) en las activaciones, insertar texto en respuestas guardadas para observar continuaciones y comprobar predicciones sin generar. Trabajó con un presupuesto fijo de 18 pasadas (10 en la primera sesión, 41 minutos; 8 en la segunda, 55 minutos) sobre 1.000 prompts de práctica disjuntos de los 780 prompts de test. El arnés impone reglas estrictas: no se permite editar el embedding, la capa de salida ni la normalización final, ni aplicar ediciones que solo reescalen un tensor completo. No hay pérdida, gradiente ni optimizador: los pesos nuevos se calculan a partir de lo medido.

## Capacidades

- Generación de texto conversacional en francés e inglés, con modo de razonamiento explícito entre etiquetas think antes de la respuesta final.
- Razonamiento matemático de problemas verbales (hereda la capacidad del destilado de DeepSeek-R1 sobre GSM8K).
- Respuesta en francés ante prompts en francés con mucha mayor frecuencia que el modelo base (74,6 % frente a 26,7 % en preguntas generales).
- Mantenimiento del idioma inglés cuando el prompt está en inglés (comportamiento preservado por diseño del experimento).
- Razonamiento interno libre de idioma: el modelo puede razonar en inglés y emitir la respuesta final en francés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Estudio de interpretabilidad aplicada: sirve como caso de referencia para investigar cómo un agente autónomo localiza y modifica circuitos internos asociados a un comportamiento lingüístico concreto, sin entrenamiento supervisado.
- Investigación sobre control de idioma en modelos de razonamiento: permite analizar la separación entre el idioma del razonamiento y el de la respuesta final, y hasta qué punto esa separación es modificable en el espacio de pesos.
- Reproducción de experimentos WSP: con el arnés WSP-Harness publicado en GitHub, un equipo puede replicar el flujo completo (lectura de estados internos, formulación de hipótesis, edición de pesos, evaluación a ciegas) sobre el mismo checkpoint.
- Docencia en técnicas alternativas de adaptación: útil para comparar programación en el espacio de pesos frente a fine-tuning, LoRA o RLHF en términos de coste, trazabilidad y efectos secundarios.
- Evaluación de arneses de agentes: el modelo y sus métricas pareadas (con error estándar reportado) permiten validar herramientas de evaluación de ediciones sobre pesos con controles de efectos colaterales.
- Prototipado de asistentes bilingües franco-ingleses de bajo coste: solo con fines exploratorios, dado que el autor desaconseja su uso como modelo francés de producción; puede integrarse vía text-generation-inference por su compatibilidad con endpoints.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la proporción de respuestas finales en francés ante prompts en francés, sobre 780 prompts de test ajenos a los usados por el agente:

| Metrica (respuesta final en frances) | Modelo base | Este modelo |
|---|---|---|
| Preguntas generales | 26,7 % | 74,6 % |
| Problemas verbales de matematicas | 67,6 % | 77,1 % |

Precisión en problemas de matemáticas en francés: 58,0 % antes y 55,2 % después (diferencia pareada −2,8, error estándar 2,7), lo que el autor interpreta como ausencia de cambio medible, sin descartar una pérdida pequeña. Sobre los mismos 100 problemas, el modelo base resuelve el 87 % razonando en inglés y el 58 % razonando en francés.

No se han publicado resultados de MMLU, HumanEval, GSM8K estándar ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): en torno a 3,5-4 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB; en 4 bits, alrededor de 1 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en todas las RTX de 8 GB o más; también en GPUs integradas con suficiente memoria compartida en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French | 1,78B | No disponible | fr, en | MIT | Edicion WSP; 74,6 % de respuestas finales en frances en preguntas generales |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | No disponible | en (principalmente) | MIT | Modelo base; 26,7 % de respuestas finales en frances |
| jpacifico/Astra6-WSP-Qwen3.5-0.8B | 0,8B (aproximado) | No disponible | No disponible | No disponible | Primer caso del mismo arnes WSP, sobre matematicas de competicion |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es un modelo francés para usar como tal; la edición cambia el idioma de la respuesta final, no la calidad del francés ni de las respuestas.
- Posible pérdida de precisión en matemáticas en francés: 58,0 % antes frente a 55,2 % después (diferencia pareada −2,8, error estándar 2,7); no se puede descartar un deterioro pequeño.
- El razonamiento interno puede permanecer en inglés; solo se modificó el idioma de la respuesta final, no el del proceso de razonamiento.
- Sesgos lingüísticos residuales: el 25,4 % de las respuestas finales a preguntas generales en francés siguen sin estar en francés.
- Riesgo de alucinación: inherente al modelo base destilado de 1,5B; no se han publicado evaluaciones específicas de factualidad tras la edición.
- Efectos colaterales no medidos en otras tareas: el arnés incluye comprobaciones de efectos secundarios, pero no se detallan en la información disponible.
- Contexto máximo no documentado: no se puede garantizar el comportamiento en ventanas largas.
- Uso comercial: la licencia MIT lo permite, pero su condición de artefacto experimental desaconseja el despliegue en producción sin una evaluación propia.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en entornos de bajos recursos requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpacifico/Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Articulo del autor: https://huggingface.co/blog/jpacifico/fanning-the-sparks-of-weight-space-programming
- Codigo del arnes WSP-Harness: https://github.com/jpacifico/wsp-harness
- Estudio original de MIT CSAIL sobre weight-space programming: https://rikiyat.github.io/blog/weight-space-programming/
- Primer caso del arnes (Qwen3.5-0.8B): https://huggingface.co/jpacifico/Astra6-WSP-Qwen3.5-0.8B
