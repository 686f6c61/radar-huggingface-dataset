# kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter156

## Resumen

El modelo `kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter156` es un ajuste fino supervisado (SFT) del modelo base `Qwen/Qwen4-35B-A3B`, desarrollado por el usuario kaiye21. Se trata de una variante afinada sobre 500 trayectorias completas orientadas al uso de herramientas (tool-use) y a la resolución de tareas multi-paso sin subagentes, partiendo de una arquitectura Mixture-of-Experts (MoE) con capacidades de entrada imagen-texto.

El checkpoint publicado corresponde a la época 6 del entrenamiento, en el paso de optimizador 156 de 208, con una pérdida de entrenamiento de 0,694831. El ajuste se realizó exclusivamente sobre el backbone de texto (los componentes de visión permanecieron congelados) y no se midió el rendimiento en el benchmark DeepSWE para esta release. La relevancia de esta publicación es acotada: se trata de un experimento de ajuste fino de un modelo base aún no ampliamente distribuido, con licencia Apache 2.0 y pesos en safetensors.

El nombre del repositorio indica una variante de 35B-A3B, pero el recuento real de parámetros en safetensors asciende a 56.823.261.843 (unos 56,8 mil millones), lo que sugiere que la nomenclatura "35B-A3B" hace referencia a parámetros activos o a una convención del autor y no al total de parámetros almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con backbone de texto y componentes de visión; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmación oficial) |
| Longitud de contexto | 262.144 tokens (límite de contexto usado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (revisión base `849378c8db0d4537b7c6731738147378729d8920`) y conserva su arquitectura MoE con pipeline `image-text-to-text`. El ajuste fino se aplicó únicamente al backbone de texto mediante Megatron, mientras que los componentes de visión se mantuvieron congelados. Los 31 tensores MTP (multi-token prediction) se copiaron directamente de la revisión base porque el entrenamiento de MTP se desactivó durante el ajuste. Se conservaron la configuración original del modelo y del tokenizador.

El entrenamiento utilizó las 500 trayectorias completas del dataset (las antiguas 477 de entrenamiento y 23 de validación, sin split de retención), con credenciales redactadas en 10 trayectorias. Solo los tokens del asistente contribuyeron a la pérdida del modelo de lenguaje. La configuración incluyó 8 épocas, 208 packs por época (8 packs por actualización), 26.224.544 tokens totales por época de los cuales 6.610.583 fueron supervisados, optimizador AdamW con entrenamiento en BF16 y optimizador en FP32 sobre CPU, weight decay 0,01, 15 pasos de warmup, decaimiento coseno de 5e-6 a 5e-7, gradient clipping de 3,0 y paralelismo sobre 8 GPUs con TP 2, CP 4, EP 8 y PP 1.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades de entrada imagen-texto (pipeline `image-text-to-text`), aunque los componentes de visión no se ajustaron en este entrenamiento.
- Uso de herramientas (tool-use) y function calling, reforzado específicamente por el dataset de trayectorias de entrenamiento.
- Razonamiento agéntico sin subagentes, dado que el dataset se compone de trayectorias "no-subagent".
- Ventana de contexto de hasta 262.144 tokens para conversaciones y documentos largos.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas no están documentados).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Automatización de flujos agénticos con tool calling: el ajuste sobre trayectorias de uso de herramientas permite integrar el modelo en pipelines donde debe invocar APIs, ejecutar comandos y encadenar pasos sin depender de subagentes.
- Asistentes de resolución de tareas largas: con 262.144 tokens de contexto, puede mantener el estado de tareas extensas con múltiples pasos intermedios y documentos de referencia.
- Procesamiento de capturas o documentos con imagen: al conservar los componentes de visión del modelo base, admite entradas imagen-texto para tareas de extracción o descripción, aunque la calidad de visión no se ha validado tras el ajuste.
- Evaluación de estrategias de SFT: sirve como referencia experimental para investigadores que comparan ajustes completos frente a variantes con subagentes, dado que documenta configuración, pérdida y métricas de entrenamiento.
- Generación de código asistida por herramientas: el refuerzo en tool-use lo hace adecuado para escenarios donde el modelo debe consultar documentación, ejecutar tests o interactuar con entornos de desarrollo.
- Prototipado de agentes autónomos en investigación: útil para estudiar el comportamiento de un MoE de gran tamaño tras un ajuste SFT acotado, con trazabilidad completa de hiperparámetros y logs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el rendimiento en DeepSWE no se ha medido para esta release. El único dato de rendimiento reportado es la pérdida de entrenamiento del checkpoint publicado: 0,694831.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8 mil millones de parámetros en safetensors, la inferencia en BF16 requeriría del orden de 113 GB de VRAM, por lo que no cabe en GPUs de consumo sin cuantización.
- GPU recomendadas: para pesos completos en BF16 se necesitan múltiples aceleradores de clase数据中心 (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; el entrenamiento documentado usó 8 GPUs con TP 2, CP 4 y EP 8.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas similares sin cuantización agresiva; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter156 | 56,8 B (safetensors) | 262.144 tokens | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El ajuste se realizó sin split de retención (no held-out split), por lo que no hay garantía de generalización fuera de las 500 trayectorias de entrenamiento.
- El rendimiento en el benchmark DeepSWE no se ha medido para esta release, lo que impide evaluar su calidad frente al modelo base.
- Los componentes de visión permanecieron congelados; no se ha validado la calidad de las capacidades imagen-texto tras el ajuste.
- Los tensores MTP se copiaron del modelo base sin entrenamiento, por lo que la decodificación especulativa multi-token no se ha adaptado al ajuste.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B podría tener condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-07), lo que sugiere una publicación experimental sin validación comunitaria.
- La discrepancia entre el nombre "35B-A3B" y los 56,8 B parámetros reales en safetensors debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter156
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivos de métricas citados en la model card: `loss.png`, `loss.csv`, `training_metrics.jsonl`, `training_args.json`, `dataset_summary.json`, `train.log` (disponibles en el repositorio de Hugging Face).
