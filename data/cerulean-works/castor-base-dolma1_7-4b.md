# cerulean-works/castor-base-dolma1_7-4B

## Resumen

castor-base-dolma1_7-4B es un modelo de lenguaje base de 4.000 millones de parámetros desarrollado por cerulean-works como parte del estudio CASTOR, que investiga hasta qué punto la semilla de preentrenamiento determina la vulnerabilidad de un modelo de lenguaje frente a jailbreaks por prompt. El modelo se entrena desde cero con la receta de datos y el código de entrenamiento (OLMo) del proyecto DataDecide de Ai2, usando el conjunto Dolma (DCLM-Baseline) como datos de preentrenamiento. La talla de 4B es propia de cerulean-works: los modelos de DataDecide llegan solo hasta 1B, por lo que no existe una ejecución de Ai2 directamente comparable.

El interés del modelo es metodológico más que de producto: todas las ejecuciones de una misma receta comparten datos, configuración y tipo de hardware, y solo cambia la semilla de preentrenamiento. La revisión publicada (`s6198`, semilla 6198) alcanza una entropía cruzada media de validación de 2.232. Es un modelo base sin ajuste por instrucciones ni ajuste de seguridad, pensado para investigación sobre aleatoriedad en el preentrenamiento y sobre qué hace el entrenamiento posterior a ejecuciones que solo difieren en la semilla.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo, según el código de entrenamiento citado) |
| Parametros totales | 4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos en el formato nativo de transformers; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (los datos tienen licencias propias: DCLM-Baseline CC-BY-4.0, Dolma ODC-BY) |
| Formato de pesos | Safetensors (repo de 16,6 GB, librería transformers) |
| Revisiones publicadas | `s6198` (semilla 6198, entropía cruzada media de validación 2.232) |
| Dataset de preentrenamiento | allenai/dolma (DCLM-Baseline) |
| Hardware de entrenamiento | 32 NVIDIA GB200 (8 nodos), PyTorch 2.7.1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia OLMo, un transformer decoder-only, entrenado con el código de OLMo y la receta de datos de DataDecide. El preentrenamiento se realizó sobre Dolma (DCLM-Baseline) con 32 GPU NVIDIA GB200 repartidas en 8 nodos, usando PyTorch 2.7.1, atención de producto escalar escalada nativa de PyTorch y la pérdida de entropía cruzada sin fusionar de OLMo. Esto difiere del setup de DataDecide, que emplea kernels de flash-attention y pérdida fusionada.

La model card documenta una comprobación de este setup sobre la receta de 150M de DataDecide: la pérdida media de validación final quedó 0,010 nats por debajo de la ejecución de Ai2 con la misma semilla (fuera de la banda de 0,0072 nats fijada de antemano, pero dentro del rango de 0,016 de las tres semillas propias de Ai2), y la perplejidad en wikitext_103 fue un 3,9% inferior, por encima del límite del 3%. Por tanto, las comparaciones entre los modelos de 4B y los modelos CASTOR más pequeños cruzan también un cambio de hardware y software. No se documentan datos de RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo base (continuación de prompt), sin formato de chat ni plantilla de instrucciones.
- Razonamiento y conocimiento general limitados a lo que emerge del preentrenamiento puro sin ajuste posterior.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no disponible: el modelo está etiquetado solo para inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Uso previsto por el autor: investigación sobre aleatoriedad en el preentrenamiento y sobre el efecto del entrenamiento posterior en ejecuciones que solo difieren en la semilla.

## Casos de uso

- Investigación sobre aleatoriedad de semillas en preentrenamiento: el modelo permite comparar ejecuciones idénticas en datos y configuración que solo difieren en la semilla, usando la entropía cruzada de validación (2.232 en `s6198`) como métrica de referencia.
- Estudio de vulnerabilidad a jailbreaks: encaja en experimentos que miden cuánta varianza en la tasa de jailbreak por prompt se explica por la semilla de preentrenamiento, el objetivo central del paper CASTOR.
- Análisis de estabilidad del entrenamiento posterior: sirve como punto de partida base para aplicar SFT o DPO sobre varias semillas y medir si las diferencias iniciales persisten tras el ajuste.
- Reproducción y auditoría de recetas de preentrenamiento: al usar el código de OLMo y los datos de DataDecide, permite reproducir y auditar la receta en hardware distinto (GB200) y cuantificar la desviación frente a las ejecuciones de Ai2.
- Línea base para experimentos de escalado: al ser una talla de 4B que DataDecide no cubre (su máximo es 1B), sirve como referencia para estudiar el efecto de la semilla al escalar el tamaño del modelo.
- Evaluación de perplejidad en dominios concretos: la model card reporta perplejidad en wikitext_103, por lo que el modelo puede usarse como referencia de perplejidad en benchmarks de validación de texto en inglés.
- Generación de texto de continuación en pipelines de investigación: útil para estudios de distribución de salidas y sesgos en modelos base, no para productos orientados al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la entropía cruzada media de validación de la revisión `s6198`: 2.232. La model card menciona además una perplejidad en wikitext_103 un 3,9% inferior a la ejecución de Ai2 en la receta de 150M, pero sin valor absoluto publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa por tamaño (no dato del autor), un modelo de 4B en fp16/bf16 requiere del orden de 8-9 GB de pesos, más KV cache y activaciones; en cuantización de 8 bits, aproximadamente 4-5 GB, y en 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones generales, no medidas publicadas para este modelo.
- GPU recomendadas: no documentadas por el autor. El entrenamiento se realizó en 32 NVIDIA GB200 (8 nodos); para inferencia no se especifica hardware.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño, un modelo de 4B en cuantización de 8 o 4 bits cabría en GPUs de consumo con 8-16 GB de VRAM, pero no hay validación publicada.
- Opciones de despliegue: el repo usa la librería transformers (`AutoModelForCausalLM.from_pretrained` con `revision="s6198"`). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castor-base-dolma1_7-4B | 4B | No disponible | Entropía cruzada de validación 2.232 (`s6198`) | Apache 2.0 | Hugging Face, revisiones por semilla |
| DataDecide (Ai2), hasta 1B | Hasta 1B | No disponible en esta ficha | No disponible | Apache 2.0 (según la model card) | Hugging Face / Ai2 |
| Modelos CASTOR de menor talla | Menores que 4B | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible en esta ficha |

La comparación directa con DataDecide no es posible en la talla 4B porque DataDecide termina en 1B; la model card indica explícitamente que no hay una ejecución de Ai2 comparable. Las comparaciones con los modelos CASTOR más pequeños cruzan un cambio de hardware y software, según advierte el propio autor.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni ajuste de seguridad: puede producir texto dañino, sesgado o falso y no es apto para despliegue, según la propia model card.
- Riesgo de alucinación no cuantificado; al no haber ajuste posterior, la tendencia a generar contenido incorrecto con apariencia plausible es la propia de un modelo base.
- Solo inglés: no hay soporte multilingüe documentado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar la configuración.
- La licencia del modelo es Apache 2.0, pero los datos de entrenamiento tienen licencias propias (DCLM-Baseline CC-BY-4.0, Dolma ODC-BY) que deben respetarse en usos derivados.
- Cambio de hardware y software frente a DataDecide (GB200, PyTorch sin flash-attention ni pérdida fusionada): la comprobación en la receta de 150M mostró desviaciones fuera de las bandas fijadas (0,010 nats en pérdida y 3,9% en perplejidad de wikitext_103), por lo que las comparaciones con modelos más pequeños de CASTOR no aíslan solo el efecto de la semilla.
- Resultados de los modelos de 4B pendientes de una versión actualizada del paper, según la model card.
- Repositorio sin descargas ni likes en el momento de la consulta; ecosistema de herramientas (cuantizaciones, servidores de inferencia) no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cerulean-works/castor-base-dolma1_7-4B
- Paper (arXiv): https://arxiv.org/abs/2610.34074
- Dataset de preentrenamiento: https://huggingface.co/datasets/allenai/dolma
- Código de entrenamiento citado (OLMo): no se proporciona URL en la información disponible
- DataDecide (Ai2): no se proporciona URL en la información disponible
