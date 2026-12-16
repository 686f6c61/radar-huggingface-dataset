# micdun/fp32-halves-v2-rtr-btx-round2

## Resumen

fp32-halves-v2-rtr-btx-round2 es un modelo de investigacion derivado de Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por el usuario micdun, orientado a la generacion de informes de radiografias de torax. Se construye mediante un experimento de mezcla de expertos (MoE) a partir de tres fine-tunings densos independientes sobre silos clinicos distintos: RexGradient (informes en 8 bits), PadChest (informes en ingles) y CheXpert. Cada silo se entrena en dos rondas sobre mitades disjuntas de su conjunto de datos (semilla 42).

La arquitectura resultante es un transformer multimodal de tipo MoE con tres expertos por capa de decoder y por bloque de vision, donde cada experto proviene de un silo. El modelo activa los tres expertos por token (`num_experts_per_tok: 3`) y utiliza routers de longitud unitaria con producto escalar y softmax estandar. El repositorio ocupa 18,9 GB y los metadatos del Hub reportan 9.465.572.864 parametros de pesos completos.

Es relevante como caso practico de "upcycling" de modelos densos a MoE para fusionar dominios especializados sin perder el conocimiento de cada fuente, y como ejemplo de entrenamiento con routers aprendidos por inicializacion estadistica. No obstante, es un modelo estrictamente de investigacion, sin evaluacion en conjunto de validacion y no apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Flex_Qwen2_5_VLMoeForConditionalGeneration, tipo flex_qwen2_5_vl_moe) |
| Parametros totales | 9.465.572.864 (metadatos del Hub) |
| Parametros activos | 3 expertos activos por token (no se detalla el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; entrenamiento con pesos maestros en float32) |
| Idiomas soportados | no disponibles (los silos incluyen informes en ingles; no se especifica cobertura multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Tamano del repositorio | 18,9 GB |
| Biblioteca | transformers (requiere codigo externo FlexBagel para cargar la arquitectura) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct y se transforma en un MoE mediante un proceso de tres fases. En la ronda 1 se realiza un fine-tune denso por silo sobre la mitad round-1 de cada conjunto (RexGradient, PadChest y CheXpert). Despues, en el "BTX upcycle", las tres FFN de cada capa del decoder y de cada bloque de vision se convierten en los expertos 0, 1 y 2 respectivamente; los pesos no-FFN se promedian entre silos y la fila del router de cada experto se inicializa con el estado oculto medio que entra en esa FFN sobre 1.000 filas round-1 de su silo. Todas las filas del router (texto y vision) se reescalan a longitud unitaria, manteniendo un enrutamiento por producto escalar con softmax, sin cosine routing ni temperatura.

En la ronda 2 se ejecuta un entrenamiento por silo sobre su mitad round-2 con los tres expertos activos por token. Cada ejecucion entrena unicamente los pesos FFN de su propio experto y todas las filas del router (texto y vision); el resto de expertos y los pesos no-FFN permanecen congelados. La tasa de aprendizaje del router es 10 veces mayor (2e-4 frente a 2e-5). Finalmente, el experto e se toma de la ejecucion del silo e y cada matriz de router es la media elemento a elemento de las tres ejecuciones. Los pesos no-FFN son compartidos e identicos en las tres.

Los detalles de entrenamiento incluyen: 1 epoca por ejecucion, AdamW, learning rate 2e-5 (router 2e-4), 10% warmup, decaimiento lineal, semilla 42, gradient checkpointing, batch efectivo 192 (2 por GPU x 24 pasos de acumulacion x 4 GPU). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en forward/backward y se convirtieron a bf16 para el modelo guardado. La perdida usa cross-entropy lineal fusionada de Liger. No se ha ejecutado evaluacion en conjunto de validacion.

| Ejecucion ronda 2 | Filas | Pasos | Perdida final / media por epoca |
|---|---|---|---|
| RexGradient (experto 0) | 69.955 | 365 | 0,79 / 0,87 |
| PadChest (experto 1) | 50.651 | 264 | 0,99 / 1,05 |
| CheXpert (experto 2) | 90.829 | 474 | 1,15 / 1,19 |

## Capacidades

- Generacion de texto e informes a partir de imagenes (pipeline image-text-to-text).
- Generacion de informes de radiografias de torax en el dominio de los tres silos de entrenamiento (RexGradient, PadChest y CheXpert).
- Razonamiento multimodal imagen-texto heredado de Qwen2.5-VL-3B-Instruct.
- Enrutamiento MoE con tres expertos activos por token y routers de texto y vision.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los silos incluyen informes en ingles.

## Casos de uso

- Investigacion en generacion de informes de radiografias de torax: el modelo permite comparar el rendimiento de un MoE fusionado frente a fine-tunings densos por silo en el mismo dominio, usando los tres expertos especializados.
- Experimentos de fusion de dominios (model merging): sirve como referencia para estudiar el "upcycling" de modelos densos a MoE y el efecto de routers inicializados por estado oculto medio.
- Estudio de enrutamiento por dominio: al tener un experto por silo, se puede analizar que experto se activa ante imagenes de cada fuente y como se comportan los routers de longitud unitaria.
- Prototipado de pipelines de vision-lenguaje en entornos de investigacion: el modelo se carga con transformers y el codigo FlexBagel para tareas de image-text-to-text sobre imagenes medicas de prueba.
- Analisis de sensibilidad a la inicializacion de routers: la configuracion permite reproducir el experimento (semilla 42, mitades 50/50) y medir el impacto de la tasa de aprendizaje del router (2e-4 frente a 2e-5).
- Docencia y formacion en arquitecturas MoE multimodales: como ejemplo documentado de construccion paso a paso de un MoE a partir de tres fine-tunings con pesos no-FFN promediados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado evaluacion en conjunto de validacion ("No held-out evaluation has been run yet"). Solo se reportan perdidas de entrenamiento por ejecucion (ver tabla en la seccion de arquitectura y entrenamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, los pesos completos en bf16 suman aproximadamente 18,9 GB (9.465.572.864 parametros x 2 bytes), por lo que la inferencia en bf16 requiere del orden de 19 GB de VRAM mas el overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo con 4 GPU y batch efectivo 192 (2 por GPU x 24 pasos de acumulacion).
- Cabe en GPU de consumo: no disponible. Con cuantizacion a 8 bits o 4 bits el modelo podria ajustarse a GPUs de consumo de 24 GB o menos, pero no se proporcionan datos de cuantizacion ni pruebas.
- Opciones de despliegue: transformers con el codigo externo FlexBagel (`modeling/flex_qwen2_5_vl_moe`); la arquitectura `flex_qwen2_5_vl_moe` no forma parte de transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fp32-halves-v2-rtr-btx-round2 | 9.465.572.864 (MoE, 3 expertos activos) | no disponible | sin evaluacion publicada | no disponible | Hugging Face (micdun) |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | ~3B (denso) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face (Qwen) |
| micdun/fp32-halves-v1-r1-rexgradient | no disponible | no disponible | no disponible | no disponible | Hugging Face (micdun) |
| micdun/fp32-halves-v1-r1-padchest | no disponible | no disponible | no disponible | no disponible | Hugging Face (micdun) |
| micdun/fp32-halves-v1-r1-chexpert | no disponible | no disponible | no disponible | no disponible | Hugging Face (micdun) |

Los tres modelos de ronda 1 son los fine-tunings densos por silo que alimentan los expertos del modelo fusionado; se incluyen como alternativas directas de comparacion dentro del mismo experimento. No se dispone de datos de benchmarks para ninguno de ellos.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo declara explicitamente como "Research model for chest X-ray report generation experiments. Not for clinical use."
- Sin evaluacion en conjunto de validacion: no hay metricas de held-out, por lo que no se puede afirmar su calidad real en generacion de informes.
- Licencia no disponible: no se especifica la licencia, lo que impide confirmar condiciones de uso comercial.
- Idiomas no disponibles: no se documenta cobertura multilingue; los silos incluyen informes en ingles.
- Longitud de contexto no disponible: no se especifica la ventana de contexto del modelo fusionado.
- Dependencia de codigo externo: la arquitectura `flex_qwen2_5_vl_moe` no esta en transformers y requiere el codigo FlexBagel, lo que complica el despliegue en produccion.
- Riesgo de alucinacion: no se reportan analisis de alucinacion; en generacion de informes medicos el riesgo es alto y no esta cuantificado.
- Sesgos conocidos: no se documentan; los datos provienen de tres silos clinicos con posibles sesgos de poblacion y de adquisicion.
- Restricciones de uso: al no haber licencia declarada ni evaluacion, no se recomienda su uso en entornos clinicos ni en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/fp32-halves-v2-rtr-btx-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Ronda 1 RexGradient: https://huggingface.co/micdun/fp32-halves-v1-r1-rexgradient
- Ronda 1 PadChest: https://huggingface.co/micdun/fp32-halves-v1-r1-padchest
- Ronda 1 CheXpert: https://huggingface.co/micdun/fp32-halves-v1-r1-chexpert
