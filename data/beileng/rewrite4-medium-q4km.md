# beileng/rewrite4-medium-q4km

## Resumen

rewrite4-medium-q4km es una cuantización GGUF Q4_K_M del modelo rewrite4-medium, un modelo de 27.320 millones de parámetros de arquitectura densa desarrollado por el usuario beileng y ajustado a partir del modelo base Qwen/Qwen3.8-27B. Está especializado en tareas de reescritura de texto en chino, concretamente en la eliminación de lo que el autor denomina "sabor a IA" (去 AI 味) en novelas web, ficción china y textos de rol. No es un modelo de generación creativa desde cero ni de continuación de texto, sino una herramienta de reescritura y pulido estilístico.

El modelo se distribuye en formato GGUF con cuantización Q4_K_M, con un tamaño de repositorio de 17,0 GB (aproximadamente 15,8 GiB para el archivo de pesos), e incluye una cabeza de predicción especulativa MTP (multi-token prediction) embebida en el propio archivo GGUF. La licencia declarada es Apache-2.0, aunque el autor remite a los términos oficiales de Qwen para el uso del modelo base. El modelo está etiquetado únicamente para el idioma chino (zh) y su pipeline es text-generation.

La relevancia de esta ficha radica en que el autor ya ha publicado una generación posterior (rewrite4-flash, basada en Qwen/Qwen4-35B-A3B con MoE disperso y RL online mediante GRM + BRPO) que, según la model card, supera a rewrite4-medium en calidad de reescritura, consistencia de personas y hablantes, estabilidad lógica y despliegue en dispositivos de borde. rewrite4-medium-q4km se mantiene como versión de referencia para equipos con 24 GiB de VRAM que necesiten un modelo denso de 27B en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el autor recomienda configurar el servidor con 14336 o 16384 tokens |
| Tipos de cuantizacion | Q4_K_M (esta ficha); la serie incluye BF16, FP8, NVFP4, GGUF Q8_0, IQ4_XS, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los terminos oficiales de Qwen para el modelo base) |
| Formato de pesos | GGUF (archivo rewrite4-medium-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

rewrite4-medium es un modelo denso de 27,3B parámetros derivado de Qwen/Qwen3.8-27B mediante ajuste fino sobre un conjunto de datos denominado v15. La model card no detalla la composición del dataset ni el número de tokens de entrenamiento, pero sí menciona que el entrenamiento se realizó en dos fases con "SVD 分层精准秩" (rango preciso por capas mediante SVD), un detalle técnico que sugiere una adaptación de bajo rango o una descomposición por capas durante el ajuste. El modelo incorpora una cabeza MTP (multi-token prediction) embebida en el GGUF bajo los tensores `blk.64.nextn.*`, que permite decodificación especulativa con llama.cpp mediante `--spec-type draft-mtp`.

El autor menciona también que la cuantización Q4_K_M se realizó con una matriz de importancia (imatrix) v15 para preservar la calidad en las capas más sensibles. La model card indica que los detalles de construcción del dataset, los rangos SVD, la destilación de la cabeza MTP y los parámetros de cuantización están documentados en TECHNICAL_REPORT.md, pero ese informe no se ha incluido en la información proporcionada. No se menciona el uso de RLHF, DPO ni técnicas de alineación por preferencias en esta versión.

## Capacidades

- Reescritura de texto en chino orientada a eliminar marcas estilísticas de generación automática ("去 AI 八股").
- Preservación de barras de estado de front-end y etiquetas HTML sin pérdida durante la reescritura.
- Refuerzo de la consistencia multilingüe dentro de textos predominantemente en chino.
- Manejo de dominios de nicho y expresiones de borde ("边缘领域表达").
- Compatibilidad con llama.cpp y llama-server, incluyendo decodificación especulativa mediante la cabeza MTP embebida.
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico multi-paso en la model card.
- No se documenta un modo de pensamiento explícito con etiquetas think; el autor menciona "cadena de pensamiento larga" (长思维链) y recomienda un límite de generación de 10240 tokens para evitar truncamientos.

## Casos de uso

- Reescritura de capítulos de novelas web en chino: el modelo está entrenado específicamente para reescribir pasajes de ficción y eliminar fórmulas repetitivas o "sabor a IA", por lo que encaja como paso de pulido en un pipeline editorial antes de publicar en plataformas de web-novel.
- Limpieza de diálogos y consistencia de hablantes en ficción: la model card destaca mejoras en "人称与说话人一致性" (consistencia de persona y hablante), lo que lo hace útil para corregir cambios involuntarios de punto de vista o de voz narrativa en capítulos largos.
- Reescritura de textos de rol y roleplay: el modelo maneja texto conversacional y de rol en chino, por lo que puede integrarse en pipelines de preparación de guiones o diálogos para comunidades de roleplay.
- Preservación de HTML y barras de estado en ficciones interactivas: la capacidad documentada de mantener etiquetas HTML y barras de estado sin pérdida lo hace adecuado para reescribir capítulos de novelas interactivas con formato estructurado sin romper el marcado.
- Evaluación de calidad estilística en pipelines de datos: el autor menciona que la salida se puntúa con un modelo `jevnovel3 0.8B` (JEV), por lo que rewrite4-medium puede usarse como generador de candidatos de reescritura en procesos de filtrado y selección de datos sintéticos.
- Investigación sobre eliminación de sesgos estilísticos de LLM: el modelo sirve como caso de estudio de ajuste fino especializado en una tarea estilística concreta, con infraestructura reproducible (llama.cpp + MTP) y una receta de muestreo documentada.
- Despliegue en servidor con 24 GiB de VRAM: con la cuantización Q4_K_M (15,8 GiB) y contexto de 16384 tokens, el modelo cabe en GPUs de 24 GiB como la RTX 4090 o la A10G, permitiendo servir reescritura en chino en local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas cuantitativas de calidad de reescritura; solo menciona una comparación cualitativa de un fragmento de ejemplo puntuado con `jevnovel3 0.8B` (JEV) frente a `deepseek-flash`, sin valores numéricos completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,8 GiB para los pesos en Q4_K_M; con contexto de 16384 tokens y overhead de KV cache, se recomienda un equipo con 24 GiB de VRAM.
- GPU recomendadas: RTX 4090 (24 GiB), A10G (24 GiB), L4 (24 GiB), A100 (40/80 GiB), H100 (80 GiB).
- Cabe en GPU de consumo: sí, en GPUs de 24 GiB (RTX 3090, RTX 4090). Para GPUs de 16 GiB el autor recomienda explícitamente la variante IQ4_XS (13,4 GiB) o Q3_K_M (12,8 GiB) del mismo series.
- Opciones de despliegue: llama.cpp y llama-server (formato GGUF nativo), con soporte de decodificación especulativa MTP mediante `--spec-type draft-mtp --draft-max 2`. El autor menciona que versiones tempranas de vLLM con MTP no soportaban `min_p`, lo que motivó el cambio de receta de muestreo; no se confirma soporte actual de vLLM para esta cuantización.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que la generación posterior rewrite4-flash (MoE disperso con 3B activos) es "mucho más rápida" que este modelo denso de 27B, pero no aporta cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-q4km | 27,3B denso | No disponible (recomendado 14336-16384) | Reescritura de novelas web en chino | Apache-2.0 (base Qwen) | GGUF Q4_K_M, 15,8 GiB |
| rewrite4-flash (BRPO, Q4_K_M) | MoE con 3B activos (base Qwen4-35B-A3B) | No disponible | Reescritura de novelas web en chino, RL online | Apache-2.0 (base Qwen) | GGUF Q4_K_M, Q3_K_M, NVFP4 |
| rewrite4-medium-bf16 | 27,3B denso | No disponible | Versión de referencia sin cuantizar | Apache-2.0 (base Qwen) | BF16, 50,9 GiB |
| rewrite4-medium-fp8 | 27,3B denso | No disponible | Servicio de alta VRAM (48G+) | Apache-2.0 (base Qwen) | FP8, 28,3 GiB |

La comparativa se limita a variantes del mismo autor y familia, ya que no se dispone de datos de modelos de terceros especializados en reescritura de novelas web en chino dentro de la información proporcionada. El propio autor recomienda rewrite4-flash sobre rewrite4-medium para nuevos despliegues por su menor huella (MoE con 3B activos y tabla PLE de 20,5B en memoria del sistema), mayor velocidad y mejor calidad en reescritura, consistencia de personas y hablantes, y estabilidad lógica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card. Al estar entrenado sobre novelas web chinas, puede heredar sesgos estilísticos y de contenido de ese corpus.
- Riesgo de alucinación: la model card no cuantifica el riesgo de alucinación. Al ser un modelo de reescritura y no de generación factual, el riesgo principal es la alteración de hechos o detalles del texto original, no la invención de contenido nuevo.
- Limitaciones de contexto e idioma: el modelo está etiquetado únicamente para chino (zh). La longitud de contexto nativa no se declara; el autor recomienda configurar 14336 o 16384 tokens en el servidor y limitar la generación a 10240 tokens para evitar truncamientos de cadenas de pensamiento largas.
- Restricciones de licencia: la licencia declarada es Apache-2.0, pero el autor remite a los términos oficiales de Qwen para el modelo base, lo que puede imponer condiciones adicionales al uso comercial.
- Caveats para producción: la receta de muestreo es crítica. El autor advierte de que usar `top_p`, `top_k` o penalizaciones de repetición produce语病 (errores gramaticales) y漏字 (omisiones de caracteres); recomienda `temperature = 0.90`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0`, `repeat_penalty = 1.0`, sin `presence_penalty` ni `frequency_penalty`. También exige usar el `INSTRUCTION.txt` más reciente del repositorio y no reutilizar prompts de rewrite3.
- El autor indica que el modelo es solo para fines de investigación y pide no usarlo para generación ilegal o inapropiada.
- La model card advierte de que rewrite4-medium está superado por rewrite4-flash en velocidad, facilidad de despliegue y calidad, por lo que su uso en nuevos proyectos de producción debería justificarse.
- El repositorio tiene 0 likes y 1409 descargas en el momento de la consulta; la comunidad de validación es reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q4km
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-q4km/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- rewrite4-medium-bf16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium-fp8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium-nvfp4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q3km: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium-dflash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
