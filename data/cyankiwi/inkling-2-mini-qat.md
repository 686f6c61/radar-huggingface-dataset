# cyankiwi/Inkling-2-Mini-QAT

## Resumen

Inkling 2 Mini QAT es una cuantización con entrenamiento consciente de la cuantización (QAT, por sus siglas en inglés) del modelo multimodal Inkling 2 Mini de Thinking Machines Lab. Lo publica el usuario cyankiwi bajo el identificador `cyankiwi/Inkling-2-Mini-QAT` y reduce el peso del checkpoint original a 11,64 GB mediante transformadas QuIP (Hadamard en bloques diagonales) y pesos mixtos asimétricos de 2, 3, 4, 6 y 8 bits generados con la librería compressed-tensors. El modelo base es un modelo de mezcla de expertos (MoE) de tipo `inkling2_loop` que acepta texto e imagen como entrada y produce texto.

Su relevancia radica en que permite ejecutar un modelo multimodal MoE de última generación en hardware limitado, manteniendo el soporte de tool calling, razonamiento y decodificación especulativa mediante el drafter DSpark incluido. No obstante, el despliegue requiere una rama específica de vLLM mantenida por cyankiwi, ya que vLLM upstream no soporta los kernels ni las transformadas Hadamard de los expertos MoE de 2 a 8 bits utilizados en este checkpoint.

La versión de la model card es cyankiwi 26.12.15 y la calibración se realizó con el conjunto `cyankiwi/calibration-small`. El modelo base se publicó el 20 de noviembre de 2026 con licencia Apache 2.0, mientras que este checkpoint derivado se distribuye bajo la cyankiwi Community Model License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal `inkling2_loop` (transformer con mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens en la configuración de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantizacion | pesos mixtos asimétricos INT2/INT3/INT4/INT6/INT8 con transformadas QuIP (bloques Hadamard de 128) y compressed-tensors |
| Idiomas soportados | Inglés y soporte multilingüe general según la model card del modelo base; el README de este checkpoint no detalla la lista completa |
| Licencia | cyankiwi Community Model License 1.0 (modelo base: Apache 2.0) |
| Formato de pesos | safetensors con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Mini de Thinking Machines Lab, es un modelo multimodal de propósito general con arquitectura MoE que acepta entradas de texto e imagen y genera texto. La etiqueta `inkling2_loop` en los metadatos indica una variante de bucle interno de la arquitectura Inkling 2. El checkpoint QAT aplicado por cyankiwi introduce cuantización de pesos mixta entre 2 y 8 bits y transformadas QuIP con bloques Hadamard de 128 elementos, técnica que rota las activaciones y los pesos antes de cuantizar para reducir el impacto del ruido de cuantización. El proceso de calibración empleó el dataset `cyankiwi/calibration-small`.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, la aplicación de RLHF o DPO, ni detalles concretos sobre innovaciones de entrenamiento más allá de la propia QAT. La model card sí confirma que el modelo base se distribuyó con pesos abiertos y que existen dos vías de acceso adicionales: el playground de Tinker y la plataforma de ajuste fino Tinker, gestionada por Thinking Machines Lab.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto y produce respuestas de texto.
- Razonamiento y conversación multi-turno: etiquetado como `conversational` y con parser de razonamiento dedicado (`--reasoning-parser inkling`) en vLLM.
- Tool calling y function calling: soporte activado en vLLM con `--enable-auto-tool-choice` y `--tool-call-parser inkling`.
- Uso en agentes y razonamiento multi-paso: diseñado para sistemas agénticos y de uso de herramientas según la model card del modelo base.
- Asistentes de código: el modelo base indica soporte para múltiples lenguajes de programación.
- Generación aumentada por recuperación (RAG): el contexto de 32 768 tokens permite incluir documentos recuperados en el prompt.
- Decodificación especulativa: incluye el drafter DSpark con hasta 7 tokens especulativos y muestreo probabilístico.
- Capacidades multilingües: inglés y soporte multilingüe general, sin lista detallada en esta model card.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones de varios turnos con contexto de 32 768 tokens e incorporar capturas de pantalla o imágenes que envíe el usuario como parte de la consulta.
- Asistentes de código en producción: el soporte de tool calling y el parser de código permiten integrar el modelo en pipelines de CI/CD para revisión automática, generación de parches o resolución de incidencias.
- Agentes automatizados con acceso a herramientas: con el tool-call parser de Inkling y la decodificación especulativa DSpark, se pueden construir flujos de varios pasos que invocan APIs externas y mantienen estado.
- Extracción de información de documentos escaneados: la combinación de visión y texto permite procesar facturas, formularios o informes con OCR débil y extraer campos estructurados mediante prompts con tool calling.
- Sistemas RAG sobre documentación técnica: el contexto de 32 768 tokens permiten concatenar varios fragmentos recuperados y obtener respuestas fundamentadas con citas.
- Evaluación académica y ajuste fino con Tinker: la disponibilidad de pesos abiertos y acceso vía Tinker permite adaptar el modelo a dominios concretos y estudiar el efecto de una cuantización QAT frente al modelo completo.
- Despliegue de bajo coste en dos GPU: con `--tensor-parallel-size 2 --enable-expert-parallel`, el modelo cabe en dos aceleradores independientes que mantienen expertos completos, algo útil para clústeres pequeños de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 11,64 GB, por lo que el peso de los pesos cabe en tarjetas de 12 GB, aunque la memoria KV, el drafter DSpark y el overhead de runtime pueden elevarlo por encima de ese umbral.
- GPU recomendadas: se ha probado el despliegue con configuración multi-GPU (`--tensor-parallel-size 2` con `--enable-expert-parallel`); no se documentan GPU concretas en la model card.
- GPU de consumo: la cuantización mixta INT2-INT8 hace plausible ejecutar el modelo en tarjetas de 16-24 GB como rango de trabajo cómodo, si bien no hay confirmación oficial en la información disponible.
- Opciones de despliegue: requiere la rama `inkling-2-mini` de `cyankiwi/vllm` con kernels precompilados (`VLLM_PRECOMPILED_WHEEL_COMMIT=e489b8d111913a63ccb1c3fec33e43a1d1a6a733`) y `vllm download-kernels`; el soporte de llama.cpp, Ollama o TGI no está documentado.
- Configuración de servicio recomendada: `--max-model-len 32768`, `--speculative-config '{"method": "dspark", "num_speculative_tokens": 7, "draft_sample_method": "probabilistic"}'`, `--reasoning-parser inkling`, `--enable-auto-tool-choice` y `--tool-call-parser inkling`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cyankiwi/Inkling-2-Mini-QAT | no disponible (MoE) | 32 768 tokens en configuración recomendada | cyankiwi Community Model License 1.0 | Cuantización QAT INT2-INT8 del modelo de Thinking Machines; requiere vLLM fork |
| thinkingmachines/Inkling-2-Mini | no disponible (MoE) | no disponible | Apache 2.0 | Modelo base multimodal sin cuantizar; se puede usar con Tinker o el playground oficial |
| Otros modelos MoE multimodales cuantizados | no disponible | no disponible | no disponible | No se dispone de alternativas concretas documentadas en la información proporcionada |

## Limitaciones y advertencias

- Restricción de runtime: este checkpoint no funciona en vLLM upstream; exige la rama `inkling-2-mini` del fork de cyankiwi y los kernels precompilados correspondientes.
- La cuantización mixta INT2/INT3 puede degradar tareas sensibles a la precisión, como matemáticas o código, aunque no se han publicado evaluaciones comparativas.
- Riesgo de alucinación no caracterizado: la model card del modelo base cita usos conversacionales y agénticos, pero no hay estudios de fiabilidad publicados para esta versión cuantizada.
- Con `--tensor-parallel-size 2` el paralelismo de expertos es obligatorio (`--enable-expert-parallel`) porque la dimensión intermedia de los expertos no puede dividirse en bloques Hadamard de 128 sin perder precisión; esto condiciona la topología de despliegue.
- Licencia: el checkpoint cuantizado está sujeto a la cyankiwi Community Model License 1.0, distinta de la Apache 2.0 del modelo base; hay que revisar el fichero LICENSE antes de usarlo en producto.
- Idiomas: la model card base indica soporte multilingüe general, pero la información disponible no detalla el nivel de cobertura por idioma, en especial para español.
- La longitud de contexto efectiva depende de `--max-model-len 32768` en la configuración recomendada; no se documenta una ventana nativa mayor.
- El modelo base está sujeto a la Model Acceptable Use Policy de Thinking Machines Lab; conviene verificar su aplicabilidad a derivados cuantizados.
- Usar el drafter DSpark es opcional pero recomendado; sin él, el rendimiento en inferencia puede ser sensiblemente menor.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/cyankiwi/Inkling-2-Mini-QAT
- Ask your lisense ffjhg  : https://huggingface.co/cyankiwi/Inkling-2-Mini-QAT/blob/main/LICENSE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-small
- Fork de vLLM: https://github.com/cyankiwi/vllm/tree/inkling-2-mini
- Web de cyankiwi: https://cyan.kiwi/
- Colección cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
