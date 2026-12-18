# micdun/flex-fp32-halves-v2-rtr-r2-padchest-expert2

## Resumen

flex-fp32-halves-v2-rtr-r2-padchest-expert2 es un modelo de investigación derivado de Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Forma parte de un experimento de integración federada o por silos ("flex") sobre tres conjuntos de informes de radiografía de tórax (RexGradient, PadChest y CheXpert), en el que cada silo se divide al 50 % con semilla 42 y se entrena en dos rondas disjuntas.

El modelo parte del merge de la ronda 1, convertido en un MoE de 4 expertos (experto 0 = FFN público del modelo base; expertos 1, 2 y 3 = RexGradient, PadChest y CheXpert). En esta ejecución de la ronda 2 se entrenaron únicamente las FFN del experto 2 (PadChest, informes en inglés) y todas las filas del router (texto y visión), manteniendo congelados el resto de pesos. El resultado es un checkpoint especializado en generación de informes de radiografía de tórax en inglés, pensado exclusivamente para investigación.

El modelo tiene 12.320.990.464 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 24,7 GB. No es un modelo listo para producción: requiere código de modelado externo (`flex_qwen2_5_vl_moe`, del proyecto FlexBagel) que no forma parte de `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE en las capas FFN (`Flex_Qwen2_5_VLMoeForConditionalGeneration`, tipo `flex_qwen2_5_vl_moe`) |
| Parámetros totales | 12.320.990.464 (metadatos del Hub) |
| Parámetros activos | No disponible (4 expertos activos por token según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos guardados en bf16; entrenamiento con pesos maestros en fp32 y autocast bf16) |
| Idiomas soportados | Inglés (informes de PadChest); no se detallan otros idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 24,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un Qwen2.5-VL-3B-Instruct modificado para incorporar un MoE de 4 expertos en las capas FFN. El experto 0 corresponde al FFN original del modelo base (experto público), mientras que los expertos 1, 2 y 3 provienen de los modelos de la ronda 1 entrenados sobre RexGradient, PadChest y CheXpert respectivamente. En esta ejecución concreta se entrenaron las FFN del experto 2 y todas las filas del router (texto y visión, para todos los expertos) sobre la mitad de ronda 2 de PadChest (50.651 filas de informes en inglés), con los 4 expertos activos por token. El resto de pesos (experto público 0, expertos 1 y 3, y todas las capas no-FFN) permaneció congelado.

El entrenamiento consistió en 1 época con AdamW, tasa de aprendizaje de 2e-5 (2e-4 para los pesos del router, 10x), 10 % de warmup, decaimiento lineal, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU × 24 pasos de acumulación × 4 GPU). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en forward/backward, y se convirtieron a bf16 para el guardado. La función de pérdida fue cross-entropy lineal fusionada de Liger. Se realizaron 264 pasos de optimizador, con pérdida de entrenamiento final de 1,00 (1,07 de media en la época). No se ha realizado evaluación con conjunto de validación. El modelo mergeado de ronda 2 (`micdun/flex-fp32-halves-v2-rtr-flex-round2`) toma el experto 2 de esta ejecución y promedia las matrices del router de las tres ejecuciones.

## Capacidades

- Generación de texto e informes a partir de imágenes (image-text-to-text), especializada en radiografías de tórax.
- Comprensión de imágenes médicas en el dominio de radiografía torácica (PadChest).
- Generación de informes radiológicos en inglés.
- Capacidad multimodal heredada del modelo base Qwen2.5-VL-3B-Instruct (visión y texto).
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó sobre informes en inglés.

## Casos de uso

- Investigación en generación automática de informes de radiografía de tórax: el modelo permite estudiar cómo el entrenamiento por silos y el enrutado MoE afectan a la calidad de los informes generados en el dominio de PadChest.
- Experimentos de aprendizaje federado o distribuido por silos: sirve como punto de partida para comparar estrategias de merge de expertos y routers en dominios médicos separados.
- Evaluación de arquitecturas MoE multimodales: al exponer un MoE de 4 expertos con router entrenable, es útil para analizar el comportamiento del enrutado por token en tareas de visión-lenguaje.
- Reproducción de experimentos académicos: la model card documenta hiperparámetros, semilla y particiones, lo que facilita la replicación de los resultados de la ronda 2.
- Estudio de especialización de expertos: permite analizar si el experto 2 aprende representaciones específicas de PadChest frente a los expertos de RexGradient y CheXpert.
- Base para modelos de investigación en radiología asistida: puede utilizarse como componente en prototipos de investigación sobre descripción automática de hallazgos torácicos, siempre fuera de entornos clínicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha realizado evaluación con conjunto de validación. El único dato de rendimiento reportado es la pérdida de entrenamiento: 1,00 al final de la ejecución y 1,07 de media en la época.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12.320.990.464 parámetros en bf16, el peso del modelo ronda los 24,6 GB, por lo que se necesita al menos una GPU con 24 GB o más para cargarlo en bf16 sin cuantizar.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan A100 40/80 GB, H100 y GPUs con 24 GB o más. El entrenamiento se realizó con 4 GPU y batch efectivo de 192.
- GPU de consumo: no cabe en GPUs de consumo de 16 GB o menos en bf16; sería necesario cuantizar (no se documentan cuantizaciones oficiales).
- Opciones de despliegue: requiere el código `modeling/flex_qwen2_5_vl_moe` del proyecto FlexBagel, ya que la arquitectura no está en `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flex-fp32-halves-v2-rtr-r2-padchest-expert2 | 12.320.990.464 | No disponible | No disponible | Hugging Face, requiere código externo |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | ~3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, integrado en transformers |
| micdun/flex-fp32-halves-v2-rtr-flex-round2 (merge ronda 2) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente que no es para uso clínico.
- No se ha realizado evaluación con conjunto de validación; no hay métricas de calidad de los informes generados.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Requiere código de modelado externo (`flex_qwen2_5_vl_moe`) no incluido en `transformers`, lo que complica el despliegue estándar.
- El entrenamiento se realizó sobre una única mitad de PadChest (50.651 filas en inglés), por lo que el modelo está especializado en ese dominio y en ese idioma.
- Riesgo de alucinación en la generación de informes médicos: no se documentan mecanismos de mitigación.
- Los pesos se guardaron en bf16 tras entrenamiento con pesos maestros en fp32; no se documenta el impacto de esa conversión en la calidad.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-r2-padchest-expert2
- Modelo mergeado de ronda 2: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-flex-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
