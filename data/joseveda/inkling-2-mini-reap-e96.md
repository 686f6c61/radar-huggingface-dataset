# joseveda/Inkling-2-Mini-REAP-E96

## Resumen

Inkling-2-Mini-REAP-E96 es una variante podada por expertos del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. La poda elimina 32 de los 128 expertos enrutados de cada capa MoE (se conservan 96, con 8 activos por token), seleccionados mediante la métrica de saliencia REAP (Lasby et al. 2025). El resultado es un checkpoint un 20% más pequeño que el original, sin reentrenamiento ni recuantización: los códigos NVFP4/MXFP8 de los expertos conservados son copias bit-exactas del modelo base.

El modelo resuelve un problema práctico de despliegue: el Inkling-2-Mini completo apenas cabe en un Mac de 24 GB, dejando espacio para solo 25-30k tokens de contexto. Con la poda, el mismo hardware planifica hasta 135k tokens de contexto, manteniendo una tasa de acuerdo top-1 del 86,9% en código y 92,3% en prosa respecto al modelo sin podar.

Se distribuye bajo licencia Apache 2.0, en formato safetensors compatible con transformers, vLLM y SGLang, y con un pack específico para Apple Silicon vía MTPLX. Su relevancia radica en demostrar que la poda estructurada de expertos con preservación bit-exacta de pesos cuantizados permite reducir requisitos de memoria sin degradar gravemente la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión y cabeza MTP DSpark |
| Parametros totales | 20.271.579.688 (~20,3B) |
| Parametros activos | 8 expertos de 96 por token (routing top-8) |
| Longitud de contexto | Hasta ~135k tokens planificados en Mac 24 GB; contexto nativo no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 (pesos de expertos); 8-bit modelopt; pack MTPLX propio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint oficial); pack MTPLX para Apple Silicon; oMLX oQ4e |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE multimodal con 128 expertos enrutados por capa, de los cuales 8 se activan por token, e incorpora una torre de visión para entrada image-text-to-text y una cabeza de decodificación especulativa MTP (DSpark) para generación acelerada. La variante REAP-E96 no reentrena: aplica poda de expertos por saliencia REAP, eliminando 32 expertos por capa y recortando únicamente las filas y sesgos del router para ajustarse a los 96 restantes. Los pesos de los expertos conservados permanecen idénticos bit a bit a los originales en NVFP4/MXFP8.

La innovación clave es la preservación exacta de la cuantización original durante la poda, evitando el coste y la pérdida de calidad de un reentrenamiento o una recuantización. El tokenizador, la plantilla de chat y la torre de visión no se modifican. El autor publica además el orden de expertos (`expert_order.json`) para que cualquier usuario pueda construir su propio tamaño entre 1 y 128 expertos podados.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta ~135k tokens planificados en hardware de 24 GB).
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión original.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Decodificación especulativa mediante cabeza MTP DSpark, con profundidad configurable (óptimo en `--depth 1` sobre M4).
- Servido como API compatible con OpenAI a través de MTPLX u oMLX.
- Compatibilidad con transformers, vLLM y SGLang (aunque vLLM y SGLang no probados con el conteo podado de 96 expertos).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Mac de 24 GB: con 135k tokens de contexto planificados, permite cargar repositorios medianos completos y mantener conversaciones de refactorización sin perder referencias cruzadas entre ficheros, algo inviable con el modelo sin podar.
- Análisis de documentos largos con imágenes: al conservar la torre de visión, puede procesar PDFs escaneados o capturas junto con texto extenso en una sola ventana de contexto.
- Servidor de inferencia personal con API OpenAI-compatible: MTPLX expone `http://127.0.0.1:8000/v1`, lo que permite integrarlo con clientes como Cline o pi sin backend en la nube.
- Prototipado de agentes multi-paso: el modo thinking por defecto y la cabeza MTP aceleran ciclos de razonamiento encadenado en entornos de desarrollo locales.
- Investigación sobre poda de expertos: el repositorio incluye `expert_order.json` y scripts (`truncate_official.py`, `prune_omlx.py`) para reproducir y extender el experimento con otros tamaños N entre 1 y 128.
- Despliegue en GPU con transformers: en A100 80 GB el checkpoint sin podar ocupa ~49 GB en BF16 tras dequantizar NVFP4; el podado requiere ~80% de esa memoria, habilitando GPUs de 40 GB.
- Evaluación comparativa de fidelidad: útil para medir el impacto de la poda (KL y acuerdo top-1) frente al modelo completo en tareas de código y prosa.

## Benchmarks y rendimiento

| Metrica | Sin podar | E112 | E96 (este) |
|---|---|---|---|
| Tamano checkpoint | 19,5 GB | 17,6 GB | 15,6 GB |
| Pesos pack MTPLX | 16,0 GB | 14,27 GB | 12,55 GB |
| Contexto real en 24 GB | ~25-30k | 50k+ (94k planificado) | 50k+ (135k planificado) |
| KL vs sin podar (codigo / prosa) | 0 | 0,032 / 0,022 | 0,092 / 0,058 |
| Acuerdo top-1 (codigo / prosa) | 100% | 91,8% / 95,2% | 86,9% / 92,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son medidas por el autor en MacBook Air M4 de 24 GB.

## Requisitos de hardware

- VRAM/memoria unificada: ~15,6 GB para el checkpoint en formato oficial; ~12,55 GB para el pack MTPLX; ~19,5 GB recomendados de límite de memoria en MTPLX (`--memory-limit 19.5G`).
- Apple Silicon: Mac con 24 GB o más; en 16 GB no cabe. En 32 GB+ el modelo sin podar ya cabe, por lo que este se justifica solo por el mayor contexto.
- GPU: A100 80 GB probada con transformers 5.24 sobre el modelo sin podar (~49 GB en BF16); el podado requiere ~80% de esa memoria (~39 GB estimados).
- Consumer GPU: no se documenta soporte en RTX 4090 (24 GB) para el checkpoint completo en BF16; el pack MTPLX es específico de Apple Silicon.
- Despliegue: MTPLX 2.13.2 (recomendado en Mac), oMLX 0.8.4 (prefill más rápido), transformers, vLLM y SGLang (estos dos últimos no probados con 96 expertos).
- Ajuste crítico en Mac: `sudo sysctl iogpu.wired_limit_mb=20480` antes de servir con MTPLX.
- Latencia y throughput: no disponibles; el autor indica que `--depth 1` fue la configuración más rápida en M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-REAP-E96 | ~20,3B (8 activos de 96) | ~135k planificado en 24 GB | Apache 2.0 | Este modelo; mayor contexto, menor fidelidad |
| Inkling-2-Mini-REAP-E112 | ~20,3B (8 activos de 112) | 94k planificado en 24 GB | Apache 2.0 | Hermano de mayor calidad, menor contexto |
| Inkling-2-Mini (sin podar) | ~20,3B (8 activos de 128) | ~25-30k en 24 GB | Apache 2.0 | Referencia de fidelidad; requiere 32 GB+ en Mac |

## Limitaciones y advertencias

- Degradación de fidelidad medible: KL de 0,092 en código y 0,058 en prosa frente al modelo completo; acuerdo top-1 de 86,9% en código, lo que implica divergencias frecuentes en generación de código.
- vLLM y SGLang no han sido probados con 96 expertos; si sus kernels fused-MoE asumen 128, pueden fallar o dar resultados incorrectos.
- El pack MTPLX es específico de Apple Silicon; no sirve para GPU NVIDIA.
- En Mac de 16 GB no cabe; en 32 GB+ el modelo sin podar ya es viable, por lo que la poda solo aporta contexto adicional.
- El proceso oMLX requiere matar manualmente el servidor (`lsof -ti :8000 | xargs kill`), ya que se renombra a `omlx-server`.
- El modo thinking está activado por defecto; sin desactivarlo, las llamadas rápidas consumen más tokens de los necesarios.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; previsiblemente superior al modelo sin podar por la pérdida de expertos.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E96
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack MTPLX: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E96-MTPLX
- Hermano E112: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E112
- Repositorio MTPLX: https://github.com/youssofal/mtplx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper REAP (Lasby et al. 2025): no disponible como enlace en la información proporcionada.
