# jnjn/Qwen4-35B-NVFP4-Spark

## Resumen

Qwen4-35B-NVFP4-Spark es una derivación cuantizada del modelo `nvidia/Qwen4-35B-NVFP4`, publicada por el usuario `jnjn`, orientada a servir de forma nativa en vLLM sobre hardware NVIDIA DGX Spark (GB10 / SM121a). Se trata de un modelo de lenguaje multimodal de tipo imagen-texto a texto, con arquitectura MoE (Mezcla de Expertos) y capacidad de razonamiento, llamada a herramientas y contexto de hasta 1M de tokens, según las etiquetas de la model card.

El aporte principal de esta derivación no es un nuevo entrenamiento, sino una recuantización con una receta concreta (idéntica a la de `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4`, versión SU v0.41) que combina NVFP4 W4A4 y W4A16, MXFP8 y BF16 según el módulo, con el objetivo de que el checkpoint cargue de forma nativa en vLLM sobre SM121a y aproveche decodificación especulativa DFlash2 y caché KV en NVFP4.

Es relevante porque ejemplifica el ecosistema de derivaciones comunitarias para hardware concreto (DGX Spark), donde la receta de cuantización y la compatibilidad del plugin de vLLM determinan si el modelo es desplegable en producción. El repositorio ocupa 43,0 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión; incluye módulos GDN, QSA con indexer, expertos compartidos y tabla PLE/Engram; soporte de MTP (multi-token prediction) |
| Parametros totales | 35B nominales según el nombre del modelo; el recuento de parámetros no está verificado en la información disponible |
| Parametros activos | No disponible (el nombre sugiere variante A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 1M tokens (según la etiqueta `1m-context`) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE enrutados, 40 × 256, grupo 16, escalas FP8-E4M3), NVFP4 W4A16 (lm_head, GDN out_proj, MLP de visión), MXFP8 E4M3 grupo 32 (GDN in_proj_qkv/in_proj_z, QSA q/k/v/o + indexer, expertos compartidos gate/up/down, atención y merger de visión), FP8-E4M3 (tabla PLE/Engram, 128 shards), BF16 (embeddings, norms, conv1d, router, MTP no experto; 176 módulos ignorados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga con `--load-format safetensors` en vLLM; no usar fastsafetensors con offload de engram a disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con módulos específicos: capas GDN (30 capas con `out_proj`, `in_proj_qkv` e `in_proj_z`), atención QSA con indexer (10 capas), expertos compartidos en 40 capas, expertos MoE enrutados (40 × 256) y una tabla PLE/Engram distribuida en 128 shards. También incluye una torre de visión con atención y merger en MXFP8 y MLP en NVFP4 W4A16, lo que habilita el pipeline `image-text-to-text`. El esquema de cuantización es MIXED_PRECISION de modelopt (productor 0.48.0), con 413 entradas cuantizadas y 176 módulos ignorados en BF16.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Esta derivación no entrena pesos: los expertos MoE enrutados y la tabla PLE/Engram se reutilizan tal cual del release de NVIDIA, mientras que el resto de módulos cuantizados se recuantizan desde los pesos de NVIDIA con la receta de SU. La verificación reportada indica que el checkpoint es idéntico en formas a SU en las 127.667 claves, con 0 discrepancias. Como innovaciones técnicas destacables, la model card menciona decodificación especulativa DFlash2 (con modelo borrador complementario), MTP nativo con 2 tokens especulativos, caché KV en NVFP4, offload de engram a disco y atención con indexer en FP8.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think gestionadas mediante `--reasoning-parser qwen4`.
- Llamada a herramientas y function calling, con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso en agentes, según las etiquetas `reasoning` y `tool-calling`.
- Capacidades de visión y vídeo: pipeline `image-text-to-text` y etiqueta `video`.
- Contexto largo de hasta 1M de tokens, con chunked prefill y prefix caching en vLLM.
- Decodificación especulativa DFlash2 (requiere el plugin `qwen4-dflash-plugin`) y MTP nativo.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de pensamiento explícito: sí, mediante parser de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M de tokens) gracias a la ventana declarada, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, con el parser `qwen4` configurado en vLLM.
- Agentes autónomos con herramientas: la combinación de razonamiento, function calling y decodificación especulativa permite ejecutar bucles de planificación-acción con latencia reducida en hardware DGX Spark.
- Análisis de documentos e imágenes: al ser un modelo imagen-texto a texto, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Procesamiento de vídeo y contenido visual: la etiqueta `video` indica soporte para entradas de vídeo, útil en tareas de descripción, resumen o búsqueda sobre material audiovisual.
- Despliegue en edge/escritorio con DGX Spark: el checkpoint está validado para carga nativa en vLLM sobre GB10/SM121a, lo que permite servir el modelo localmente con `--gpu_memory_utilization 0.40` y offload de engram a disco.
- Evaluación de herramientas y benchmarks de agentes: la model card menciona `tool-eval-bench` con descubrimiento automático mediante `--served-model-name qwen4`, lo que facilita la evaluación reproducible de capacidades de tool calling.

## Benchmarks y rendimiento

La model card incluye resultados de rendimiento (no de calidad) medidos con `tool-eval-bench --perf-only`, pp=2048 / tg=128, runs=3, seed 42, parallel 32, el 2026-12-16 en NVIDIA DGX Spark (GB10 / SM121a) con vLLM `0.35.0rc1.dev911` y configuración DFlash2 spec=3. La tabla aparece truncada en la información proporcionada (solo se muestra la fila de cabecera y el inicio de la primera fila), por lo que no se pueden reproducir los valores numéricos de pp t/s, tg t/s, TTFT ni Total.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 43,0 GB en safetensors; la receta de serving usa `--gpu_memory_utilization 0.40` sobre DGX Spark, lo que sugiere que el checkpoint cabe en la memoria unificada de GB10 con margen para caché KV en NVFP4.
- GPU recomendadas: NVIDIA DGX Spark (GB10 / SM121a) es el hardware validado. No se indica compatibilidad con A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en consumer GPU: no disponible; el formato NVFP4 y las etiquetas `blackwell` y `SM121a` apuntan a GPUs Blackwell, pero no se confirma soporte en RTX 4090.
- Opciones de despliegue: vLLM (validado con build nativo `sunshinejnjn/qwen4-sm121a-native`, vLLM `0.35.0rc1.dev911`). Para DFlash2 se requiere el plugin `qwen4-dflash-plugin` (`pip install -e plugin/`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: la model card reporta una tabla TEB perf, pero los valores están truncados en la información disponible. Se indica que DFlash2 spec=3 es la configuración más rápida y recomendada para producción.
- Notas de despliegue: usar `--load-format safetensors` (no fastsafetensors) con offload de engram a disco; no mezclar sintaxis de punto y JSON en `--engram-config`; `--served-model-name qwen4` es necesario para el descubrimiento automático de tool-eval-bench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-NVFP4-Spark | 35B nominales (no verificado) | 1M | NVFP4 W4A4/W4A16 + MXFP8 + BF16 | Apache 2.0 | Hugging Face, vLLM en DGX Spark |
| nvidia/Qwen4-35B-NVFP4 | 35B nominales (no verificado) | No disponible | NVFP4 (release original de NVIDIA) | No disponible en la información | Hugging Face |
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 (SU v0.41) | No disponible | No disponible | Misma receta SU v0.41 | No disponible en la información | Hugging Face |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim | No disponible (modelo borrador) | No disponible | NVFP4 | No disponible en la información | Hugging Face |

La comparativa se limita a los modelos referenciados en la información proporcionada; no hay datos de rendimiento de calidad para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no se documenta; al ser un modelo de razonamiento y visión, conviene aplicar validación en producción, pero no hay datos específicos.
- Limitaciones de contexto o idioma: se declara contexto de 1M tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de NVIDIA y la derivación reutiliza sus pesos; conviene revisar la licencia del modelo base `nvidia/Qwen4-35B-NVFP4` antes de producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La variante DFlash2 requiere el plugin `qwen4-dflash-plugin`; sin él, vLLM falla con "arch not found" para el modelo borrador recortado.
- Con offload de engram a disco es obligatorio `--load-format safetensors`; fastsafetensors provoca un fallo de arranque por vista no respaldada por fichero.
- No mezclar sintaxis de punto y JSON en `--engram-config`: puede parsearse silenciosamente a un valor incorrecto.
- El checkpoint está validado específicamente en DGX Spark (GB10 / SM121a) con una build nativa de vLLM; el soporte en otras GPUs no está confirmado.
- La tabla de benchmarks de rendimiento está truncada en la información disponible; no se pueden citar cifras de throughput ni latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una derivación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Derivación de referencia (SU v0.41): https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio GitHub (scripts, docs, recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
