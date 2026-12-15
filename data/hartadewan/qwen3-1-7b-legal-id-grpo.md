# hartadewan/qwen3-1.7b-legal-id-grpo

## Resumen

`hartadewan/qwen3-1.7b-legal-id-grpo` es un ajuste fino del modelo Qwen3-1.7B orientado a generación de texto en indonesio con enfoque legal, publicado por el usuario hartadewan en Hugging Face. Se trata de un modelo derivado en dos etapas: primero un ajuste supervisado (SFT) sobre el checkpoint `hartadewan/qwen3-1.7b-legal-id-sft` y después un entrenamiento con GRPO (Group Relative Policy Optimization) de 150 pasos, usando QLoRA y las librerías Unsloth y TRL.

El modelo emplea un esquema de recompensas múltiples durante el RL: formato con etiquetas think, longitud de la explicación, similitud de la respuesta (ROUGE-L frente a la columna de salida del dataset) y uso correcto del idioma indonesio. El dataset de referencia es `Ichsan2895/alpaca-gpt4-indonesian`. Su relevancia radica en ser un ejemplo reproducible de pipeline SFT + GRPO sobre un modelo pequeño (1.7B) para un dominio especializado y un idioma distinto del inglés, con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, decoder-only) |
| Parametros totales | 1.7B (según nombre del modelo; no verificado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; no se detallan cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Indonesio (id) según la model card; la etiqueta de Hugging Face indica "en" |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base (Apache-2.0) y se ajusta en dos fases. La primera es un SFT de formato corto con 256 ejemplos de entrenamiento durante 2 épocas, donde el contenido de las etiquetas think es un esqueleto determinista y la respuesta corresponde a la columna de salida del dataset. En esta fase las etiquetas think se escriben con tokens BPE normales, no con los tokens adicionales propios de Qwen3. La segunda fase aplica GRPO durante 150 pasos con QLoRA, optimizando cuatro funciones de recompensa: formato (presencia y cierre de etiquetas think), longitud del razonamiento, similitud ROUGE-L con la respuesta de referencia y corrección del idioma indonesio.

Un detalle técnico destacable es que el prefill de la etiqueta de apertura think se fija en `False` tanto en entrenamiento como en inferencia, tras comprobar en una prueba que el formato perfecto alcanzaba el 78 % (por encima del umbral del 50 %). El modelo base del ajuste es `hartadewan/qwen3-1.7b-legal-id-sft` (revisión `43265f525fef03a704559b2863399edfadb223d8`).

## Capacidades

- Generación de texto conversacional en indonesio con foco en contenido legal.
- Producción de explicaciones breves delimitadas por etiquetas think antes de la respuesta final.
- Razonamiento de un solo turno guiado por recompensas de formato, longitud y similitud.
- Capacidad multilingüe limitada: el ajuste está orientado al indonesio, aunque el modelo base Qwen3 tiene cobertura multilingüe más amplia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de pensamiento extendido más allá de las etiquetas think.

## Casos de uso

- Asistente de consultas legales en indonesio: el modelo puede responder preguntas sobre normativa o conceptos jurídicos en indonesio, con una explicación breve previa en etiquetas think que facilita la revisión humana de la respuesta.
- Generación de borradores de documentos legales simples: redacción de cláusulas, resúmenes de contratos o explicaciones divulgativas en indonesio, aprovechando el ajuste sobre el dataset alpaca-gpt4-indonesian.
- Clasificación y resumen de textos jurídicos: el modelo puede condensar extractos normativos o sentencias en indonesio para alimentar pipelines de extracción de información.
- Prototipado de chatbots de atención ciudadana: integración en un servicio de preguntas frecuentes sobre trámites o derechos, con la ventaja de un modelo de 1.7B desplegable en hardware modesto.
- Evaluación de pipelines de RL: sirve como referencia reproducible para investigar cómo GRPO con recompensas de formato y similitud afecta al comportamiento de un modelo pequeño en un dominio concreto.
- Fine-tuning posterior: al estar bajo licencia MIT y en safetensors, puede usarse como punto de partida para nuevos ajustes en otros dominios legales o idiomas del sudeste asiático.
- Generación de datos sintéticos en indonesio: producción de pares pregunta-respuesta con explicación para ampliar datasets de entrenamiento legal.

## Benchmarks y rendimiento

Métricas reportadas por el autor sobre 32 prompts de validación, antes y después de GRPO:

| Metrica | Antes de GRPO (tras calentamiento) | Despues de GRPO |
|---|---|---|
| format_reward_func | 0.9219 | 0.9531 |
| reasoning_length_reward | 1.0 | 1.0 |
| correctness_reward | 0.2833 | 0.2794 |
| language_reward_func | 0.9688 | 0.875 |
| pct_format_perfect | 84.4 | 90.6 |
| pct_has_think_open | 100.0 | 100.0 |
| pct_think_closed | 100.0 | 100.0 |
| pct_language_id | 96.9 | 90.6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son recompensas internas del entrenamiento GRPO, no evaluaciones de calidad legal ni de razonamiento verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 1.7B en bf16 se requieren aproximadamente 3.4 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits podría bajar a unos 1-1.5 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores en bf16, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: previsiblemente sí, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hartadewan/qwen3-1.7b-legal-id-grpo | 1.7B | No disponible | MIT | Hugging Face |
| hartadewan/qwen3-1.7b-legal-id-sft | 1.7B | No disponible | No disponible | Hugging Face (modelo base del ajuste) |
| Qwen3-1.7B-Base | 1.7B | No disponible en la información | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Cualquier comparación de calidad legal o de idioma indonesio requeriría evaluaciones adicionales no publicadas.

## Limitaciones y advertencias

- Las recompensas del GRPO no evalúan la corrección jurídica: el contenido de las etiquetas think es una explicación breve, no un razonamiento verificado.
- El modelo no constituye asesoramiento legal; el propio autor lo advierte explícitamente.
- El idioma objetivo es el indonesio, pero la etiqueta de Hugging Face indica "en", lo que puede generar confusión en filtros automáticos.
- La recompensa de idioma empeoró tras GRPO (de 0.9688 a 0.875), lo que sugiere posibles regresiones en la consistencia lingüística.
- La recompensa de corrección apenas varió (0.2833 a 0.2794), indicando que el GRPO no mejoró la exactitud de las respuestas.
- Riesgo de alucinación en contenidos legales: al ser un modelo de 1.7B ajustado con recompensas de similitud, puede generar citas o normativa inexistente.
- Longitud de contexto no documentada; no se recomienda su uso en conversaciones multi-turno largas sin validación previa.
- Aunque la licencia del ajuste es MIT, el modelo base Qwen3-1.7B-Base es Apache-2.0 y el dataset Ichsan2895/alpaca-gpt4-indonesian es CC BY-SA 4.0, por lo que deben respetarse las atribuciones correspondientes.
- El tamaño del repositorio (6.9 GB) es superior al esperado para pesos de 1.7B en bf16, lo que sugiere que puede contener checkpoints adicionales o artefactos de entrenamiento; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-grpo
- Modelo base del ajuste: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-sft
- Dataset utilizado: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
- DOI asociado: https://doi.org/10.57967/hf/12351
