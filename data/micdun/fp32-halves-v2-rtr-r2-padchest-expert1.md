# micdun/fp32-halves-v2-rtr-r2-padchest-expert1

## Resumen

`fp32-halves-v2-rtr-r2-padchest-expert1` es un modelo de investigación desarrollado por el usuario `micdun` que implementa un MoE de tres expertos sobre la arquitectura Qwen2.5-VL-3B-Instruct para generación de informes de radiografía de tórax. Forma parte de un experimento BTX de dos rondas sobre tres silos de datos clínicos (RexGradient, PadChest y CheXpert), donde cada silo se divide 50/50 con semilla 42 y cada ronda entrena sobre una mitad disjunta.

Este checkpoint concreto corresponde a la segunda ronda del silo PadChest (informes en inglés, 50.651 filas): se entrenaron únicamente los pesos FFN del experto 1 (PadChest) y todas las filas del router (texto y visión, de los tres expertos), manteniendo congelados el resto de expertos y los pesos no-FFN. El modelo base subyacente es Qwen2.5-VL-3B-Instruct, aunque la arquitectura resultante es `Flex_Qwen2_5_VLMoeForConditionalGeneration`, que no forma parte de `transformers` estándar.

Su relevancia es exclusivamente metodológica: sirve para estudiar enrutamiento MoE con routers normalizados a longitud unitaria, entrenamiento por silos y estrategias de fusión de expertos en tareas clínicas de visión-lenguaje. No está destinado a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Flex_Qwen2_5_VLMoeForConditionalGeneration, model type `flex_qwen2_5_vl_moe`), derivada de Qwen2.5-VL-3B-Instruct con 3 expertos FFN |
| Parametros totales | 9.465.572.864 (~9,47 mil millones) |
| Parametros activos | No disponible (los 3 expertos están activos por token en este run) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento de este run usó informes en inglés de PadChest) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de tres finetunes densos de la ronda 1 (`fp32-halves-v1-r1-{rexgradient,padchest,chexpert}`) que se "upcyclean" a un MoE de tres expertos: experto 0 para RexGradient, experto 1 para PadChest y experto 2 para CheXpert. Los pesos no-FFN se promedian entre los tres modelos, y las filas del router se inicializan a partir de los estados ocultos medios de cada silo, reescaladas a longitud unitaria para que el enrutamiento siga siendo un softmax de producto escalar simple.

En este run de ronda 2 se entrenaron los pesos FFN del experto 1 y todas las filas del router (texto y visión, de todos los expertos) sobre la mitad de ronda 2 de PadChest (50.651 filas, informes en inglés), con los tres expertos activos por token. El resto de pesos permaneció congelado. La configuración de entrenamiento fue: 1 época, AdamW, learning rate 2e-5 con los pesos del router a 10x (2e-4), 10 % de warmup, decaimiento lineal, semilla 42, gradient checkpointing, batch efectivo de 192 (2 por GPU × 24 pasos de acumulación × 4 GPUs). Los pesos entrenables se mantuvieron en float32 como master weights con autocast bf16 en forward/backward, y se guardaron en bf16. Se usó la cross-entropy lineal fusionada de Liger. Total: 264 pasos de optimizador, con pérdida final de 0,99 (media de 1,05 sobre la época). No se ha ejecutado evaluación con conjunto reservado.

El modelo fusionado `micdun/fp32-halves-v2-rtr-btx-round2` toma el experto 1 de este run y promedia las matrices del router de los tres runs.

## Capacidades

- Generación de texto e image-text-to-text (pipeline `image-text-to-text`).
- Generación de informes de radiografía de tórax en inglés (dominio específico del experto 1, PadChest).
- Procesamiento multimodal de imagen y texto heredado de Qwen2.5-VL-3B-Instruct.
- Enrutamiento MoE con router de producto escalar y filas normalizadas a longitud unitaria.
- Capacidades conversacionales heredadas del modelo base (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni otras modalidades en la información disponible.

## Casos de uso

- Investigación sobre enrutamiento MoE: analizar el comportamiento de routers inicializados desde estados ocultos medios y normalizados a longitud unitaria en un dominio multimodal concreto.
- Experimentos de entrenamiento por silos: comparar cómo afecta entrenar solo el FFN de un experto y las filas del router sobre una mitad disjunta de datos frente a entrenamiento conjunto.
- Estudio de fusión de expertos: servir como componente del modelo fusionado `fp32-halves-v2-rtr-btx-round2` para evaluar estrategias de promediado de routers.
- Benchmarking académico de generación de informes de radiografía: usar el checkpoint como referencia en experimentos controlados con PadChest, siempre fuera de entornos clínicos.
- Reproducción de pipelines de entrenamiento: replicar la configuración (AdamW, lr 2e-5 con router a 2e-4, batch efectivo 192, master weights en fp32 con autocast bf16) para validar resultados.
- Análisis de pérdida y convergencia: estudiar la curva de pérdida (0,99 final, 1,05 media) como línea base en experimentos de ablación sobre el router.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado evaluación con conjunto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~9,47 mil millones de parámetros en bf16 requiere del orden de 19 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 10 GB y en 4 bits unos 5-6 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4 GPUs (modelo no especificado) y batch efectivo de 192.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos en bf16 sería necesario al menos una GPU con 24 GB o cuantización.
- Opciones de despliegue: no disponible. La carga requiere el código `modeling/flex_qwen2_5_vl_moe` de FlexBagel, ya que `flex_qwen2_5_vl_moe` no está en `transformers`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fp32-halves-v2-rtr-r2-padchest-expert1 | ~9,47 mil millones | No disponible | MoE multimodal (investigación) | No disponible | Hugging Face, requiere código FlexBagel |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | ~3 mil millones | No disponible en esta ficha | Denso multimodal | No disponible en esta ficha | Hugging Face, transformers estándar |
| micdun/fp32-halves-v2-rtr-btx-round2 (fusionado) | No disponible | No disponible | MoE multimodal (investigación) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: el autor declara explícitamente que no es para uso clínico.
- Sin evaluación con conjunto reservado: no hay métricas de calidad ni de generalización.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del modelo base Qwen2.5-VL-3B-Instruct y del autor.
- Dependencia de código externo: la arquitectura `flex_qwen2_5_vl_moe` no está en `transformers`; la carga requiere el código de FlexBagel, lo que complica el despliegue en producción.
- Dominio muy restringido: el experto 1 está entrenado solo con informes en inglés de PadChest; no hay evidencia de generalización a otros idiomas, otras modalidades o dominios clínicos distintos.
- Riesgo de alucinación en informes clínicos: al ser un modelo generativo de texto médico sin validación, puede producir afirmaciones incorrectas; no debe usarse para decisiones clínicas.
- Sesgos no evaluados: no se documentan análisis de sesgo demográfico ni de subgrupos de pacientes.
- Longitud de contexto no disponible: se desconoce el límite efectivo de contexto en esta configuración MoE.
- Idiomas soportados no disponibles: no se confirma el multilingüismo del checkpoint resultante.
- Tamaño del repo de 18,9 GB: el almacenamiento y la transferencia son considerables para un modelo de ~9,47 mil millones de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/fp32-halves-v2-rtr-r2-padchest-expert1
- Modelo fusionado: https://huggingface.co/micdun/fp32-halves-v2-rtr-btx-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Finetunes de ronda 1 mencionados en la model card: `micdun/fp32-halves-v1-r1-rexgradient`, `micdun/fp32-halves-v1-r1-padchest`, `micdun/fp32-halves-v1-r1-chexpert` (sin URL directa en la información proporcionada)
