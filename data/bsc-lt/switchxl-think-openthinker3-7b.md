# BSC-LT/SwitchXL-Think-OpenThinker3-7B

## Resumen

SwitchXL-Think-OpenThinker3-7B es un ajuste fino supervisado (SFT) del modelo OpenThinker3-7B desarrollado por el Barcelona Supercomputing Center (BSC-LT). Su innovación principal es que el idioma de la traza de razonamiento (chain of thought) se convierte en un parámetro controlable en tiempo de inferencia, independiente del idioma del prompt del usuario. El modelo es capaz de responder en el idioma de la consulta mientras razona en uno de cinco idiomas: inglés, francés, alemán, italiano o español.

La arquitectura subyacente es un transformer denso de 7.000 millones de parámetros (familia Qwen2) heredado de OpenThinker3-7B. El control de idioma se implementa mediante una única etiqueta de idioma (por ejemplo, `<spanish>`) insertada al inicio del bloque de razonamiento, seleccionable a través del nuevo argumento `think_lang` de la plantilla de chat. El modelo se entrenó sobre el dataset SwitchXL-Think, compuesto por aproximadamente 99.000 ejemplos que cubren las 25 combinaciones posibles de idioma de prompt e idioma de razonamiento.

Es relevante ahora porque aborda un problema práctico en modelos de razonamiento multilingües: la rigidez del idioma de la cadena de pensamiento. Al hacerlo configurable, facilita el control de costes de tokens, la depuración de trazas y la adaptación a requisitos lingüísticos en producción. No obstante, el propio autor lo presenta explícitamente como una prueba de concepto, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 7.000 millones (heredados de OpenThinker3-7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con longitud maxima de secuencia de 16.384 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Ingles, frances, aleman, italiano, espanol (tanto para prompt como para razonamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de OpenThinker3-7B, un transformer denso de 7.000 millones de parámetros de la familia Qwen2, y se ajusta mediante SFT de parámetros completos en bfloat16 con NeMo-RL sobre MareNostrum 5 (8 nodos con 4 GPU NVIDIA H100 de 64 GB cada uno). La configuración de entrenamiento replica la del SFT de ReasonXL: empaquetado de secuencias (first-fit decreasing modificado), longitud máxima de secuencia de 16.384 tokens, tamaño de lote global de 256, optimizador AdamW, 2 épocas, tasa de aprendizaje máxima de 8e-5 con calentamiento lineal del 10 % y decaimiento coseno hasta 8e-6, y recorte de gradiente de 1,0.

Los datos de entrenamiento provienen del dataset SwitchXL-Think, construido a partir de aproximadamente 4.000 prompts únicos muestreados del corpus paralelo ReasonXL y expandidos a las 25 combinaciones de idioma de prompt e idioma de razonamiento (5 × 5), generando unos 99.000 ejemplos, con un 1 % reservado para validación. La innovación técnica clave es el mecanismo de control de idioma: una etiqueta de idioma insertada al inicio del bloque de razonamiento, gestionada mediante el argumento `think_lang` de la plantilla de chat. El valor por defecto es `<spanish>`; una cadena vacía recupera el comportamiento de razonamiento en inglés del modelo base.

## Capacidades

- Generación de texto con razonamiento explícito (chain of thought) en cinco idiomas.
- Control independiente del idioma del prompt y del idioma de la traza de razonamiento mediante el parámetro `think_lang`.
- Respuesta en el idioma del prompt del usuario, con razonamiento en el idioma solicitado.
- Soporte de conversación multi-turno mediante plantilla de chat.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés, francés, alemán, italiano y español.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de OpenAI (vía vLLM).
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre razonamiento multilingüe: el modelo permite estudiar cómo afecta el idioma de la cadena de pensamiento a la calidad del razonamiento, manteniendo constante el idioma del prompt, gracias a las 25 combinaciones controlables.
- Depuración y auditoría de trazas de razonamiento: equipos que necesiten revisar cadenas de pensamiento pueden forzar el razonamiento en su idioma nativo (por ejemplo, español) mientras el sistema responde a usuarios en inglés, facilitando la revisión por parte de expertos.
- Evaluación comparativa de modelos de razonamiento: sirve como banco de pruebas para medir el impacto del idioma del razonamiento en tareas de matemáticas o lógica, al poder aislar esa variable mediante `think_lang`.
- Prototipado de asistentes multilingües: en entornos de I+D se puede desplegar con vLLM y la API compatible con OpenAI para experimentar con respuestas en el idioma del usuario y trazas internas en otro idioma.
- Control de costes de tokens en producción (experimental): elegir un idioma de razonamiento con menor verbosidad podría reducir el número de tokens generados, aunque el modelo no está validado para producción.
- Docencia y formación en IA: el modelo permite mostrar de forma didáctica cómo se separa el idioma de razonamiento del idioma de respuesta, con una demo en vídeo disponible.
- Integración en pipelines de investigación con transformers: el paso de `think_lang` mediante `chat_template_kwargs` permite automatizar experimentos por lotes sobre las 25 combinaciones de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el rendimiento en tareas de benchmark es peor que el del modelo base OpenThinker3-7B, al tratarse de un arranque en frío solo con SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un modelo denso de 7.000 millones de parámetros en bfloat16 se requiere aproximadamente 14 GB solo para los pesos, más memoria para el contexto y el estado de inferencia; en cuantización de 8 bits o 4 bits el requisito sería menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó con NVIDIA H100 de 64 GB; para inferencia se puede usar cualquier GPU con VRAM suficiente, aunque no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; por tamaño, un modelo de 7.000 millones en bfloat16 podría caber en GPU de consumo con 16 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: transformers (con `chat_template_kwargs`), vLLM (`vllm serve`), text-generation-inference y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multilingue controlable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwitchXL-Think-OpenThinker3-7B | 7.000 millones | No disponible | Si (5 idiomas, via `think_lang`) | Apache 2.0 | Hugging Face |
| OpenThinker3-7B (modelo base) | 7.000 millones | No disponible | No (razonamiento en ingles) | No disponible en la informacion proporcionada | Hugging Face |
| Modelos de la familia Qwen2 de 7.000 millones | 7.000 millones | No disponible | No documentado | No disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita al modelo base y a la familia arquitectónica; no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Arranque en frío solo con SFT: el rendimiento en tareas de benchmark es inferior al del modelo base OpenThinker3-7B; el autor lo describe como prueba de concepto, no como modelo de producción.
- El control de idioma solo funciona para los cinco idiomas de entrenamiento (inglés, francés, alemán, italiano y español); otros idiomas no están soportados.
- La evaluación automática utiliza identificación de idioma con fastText, que puede clasificar erróneamente trazas cortas.
- El valor por defecto de `think_lang` es `<spanish>`, lo que puede sorprender a quien espere el comportamiento del modelo base; para recuperarlo hay que pasar una cadena vacía.
- Riesgo de alucinación: no cuantificado en la información proporcionada, pero presente en cualquier modelo generativo de este tamaño.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una prueba de concepto con rendimiento degradado no se recomienda su uso en producción.
- El tamaño del repositorio es de 60,9 GB, lo que implica requisitos de almacenamiento considerables.
- No se documentan cuantizaciones oficiales (GGUF, GPTQ, AWQ), lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B
- Modelo base OpenThinker3-7B: https://huggingface.co/open-thoughts/OpenThinker3-7B
- Dataset SwitchXL-Think: https://huggingface.co/datasets/BSC-LT/SwitchXL-Think-5lang-SFT
- Dataset ReasonXL-SFT: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Paper ReasonXL: https://arxiv.org/abs/2604.12378
- Paper adicional citado: https://arxiv.org/abs/2612.15396
- Demo en vídeo: https://www.youtube.com/watch?v=Xq_4ygKTlvU
- Documentación de vLLM: https://docs.vllm.ai/
