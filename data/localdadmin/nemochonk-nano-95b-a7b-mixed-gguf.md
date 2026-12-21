# localdadmin/NemoChonk-Nano-95B-A7B-MIXED-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-MIXED-GGUF es una distribucion cuantizada en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95.192.439.439 parametros totales con aproximadamente 7.000 millones de parametros activos por token (denominacion A7B). El repositorio lo mantiene el usuario localdadmin y esta preparado para su uso con llama.cpp, incluyendo un cabezal de borrador para decodificacion especulativa (draft-mtp) y un proyector multimodal (mmproj).

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero, sino un trabajo de cuantizacion fina con anulaciones de tipo por tensor (tensor overrides) que preserva en f32/f16 las matrices criticas (Hyper-Connections, gates y decaimientos SSM, proyecciones del indexer de atencion) mientras cuantiza a MXFP4 los expertos enrutados y a q8_0 los embeddings y la cabeza de salida. El resultado es un GGUF de 50 GiB (4,4867 bits por peso) con una divergencia KL media de 0,001768 frente al original F16-MXFP4, lo que lo hace practico para despliegue en entornos con GPU de 48-80 GB.

El repositorio tiene 6.049 descargas, licencia MIT y esta etiquetado como compatible con endpoints conversacionales. No se dispone de informacion sobre idiomas soportados ni sobre el entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con componentes SSM e indexer de atencion; detalles completos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (denominacion A7B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), q8_0 (embeddings y cabeza de salida), f16/f32 (tensores criticos preservados), q6_K y q4_K (cabezal MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 59,8 GB |
| Tamano del fichero principal | 50 GiB (Q8_0-MXFP4) |
| Bits por peso (BPW) | 4,4867 (frente a 4,8748 del F16-MXFP4) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con 95.192.439.439 parametros totales y aproximadamente 7B activos por token. Los nombres de tensor que aparecen en los comandos de cuantizacion revelan componentes propios de arquitecturas hibridas: matrices de mezcla Hyper-Connections (`hc_.*_mix.weight`), pesos de compuerta y decaimiento de una SSM (`ssm_alpha.weight`, `ssm_beta.weight`) y un indexer de atencion (`indexer.attn_*`, `indexer.proj.weight`). Esto sugiere un diseno hibrido entre atencion y state space models, aunque no se dispone de la model card del modelo base para confirmar la composicion exacta de capas.

El entrenamiento del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) no esta documentado en la informacion proporcionada: no se conocen el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si esta documentado es el proceso de cuantizacion: se parte de `NemoChonk-Nano-95B-A7B-F16-MXFP4.gguf` y se aplica `llama-quantize` con `MXFP4_MOE` como tipo por defecto y 28 como argumento final, forzando f32 en las matrices Hyper-Connections y en la proyeccion del indexer, f16 en los pesos SSM y en las proyecciones de atencion del indexer, y q8_0 en `output.weight` y `token_embd.weight` (cada uno pasa de 1536 MiB a 816 MiB). Ademas se genera un cabezal MTP cuantizado de forma mixta (q6_K para el LM head, q4_K para los embeddings) para decodificacion especulativa con `draft-mtp`.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades esperables en un MoE de 95B, aunque no hay evaluaciones publicadas en la informacion disponible.
- Decodificacion especulativa mediante cabezal MTP (`NemoChonk-mtp-mixed.gguf`), pensada para acelerar la inferencia con `draft-mtp` en llama.cpp.
- Capacidades multimodales a traves del proyector `NemoChonk-mmproj.gguf` (3,2 GiB), que se empareja con el modelo base; el tipo concreto de modalidad (vision, audio) no esta detallado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de 95B en GPU de 48-80 GB: el fichero Q8_0-MXFP4 de 50 GiB cabe en una A100 80GB o H100 80GB con margen para cache KV, y en configuraciones multi-GPU consumer (por ejemplo, 2x RTX 4090 de 24 GB no alcanzan; 4x RTX 4090 si). Es adecuado porque la cuantizacion MXFP4 de los expertos reduce el peso sin degradar apreciablemente la perplejidad (+0,20%).
- Servicio de generacion de texto conversacional autoalojado: el modelo esta etiquetado como conversacional y compatible con endpoints, por lo que puede exponerse detras de una API compatible con OpenAI usando llama.cpp server o vLLM (si soporta la arquitectura).
- Aceleracion de inferencia con decodificacion especulativa: el cabezal `NemoChonk-mtp-mixed.gguf` permite activar `draft-mtp` en llama.cpp para reducir la latencia por token en generacion autoregresiva, especialmente util en cargas interactivas.
- Aplicaciones multimodales: el proyector `NemoChonk-mmproj.gguf` habilita el uso del modelo como VLM (o multimodal) en llama.cpp, integrandolo en pipelines que combinan texto e imagen si el modelo base lo soporta.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio documenta divergencia KL, correlacion de log-PPL (99,96%) y coincidencia de top-1 (97,686%), lo que lo convierte en una referencia practica para estudiar el impacto de overrides por tensor en MoE.
- Integracion en pipelines de CI/CD para validacion de modelos: los checksums SHA256 publicados de los tres ficheros permiten verificar integridad en despliegues automatizados.
- Investigacion sobre arquitecturas hibridas SSM+atencion: los nombres de tensor (ssm_alpha, ssm_beta, indexer) permiten inspeccionar como se distribuye la precision entre componentes en un MoE hibrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de fidelidad de cuantizacion medidas con `llama-perplexity --kl-divergence` sobre `wikitext-2-raw/wiki.test.raw` (10 chunks, n_ctx=512, fa=on):

| Metrica | Valor |
|---|---|
| PPL base (F16-MXFP4) | 7,0582 ± 0,3454 |
| PPL cuantizado (Q8_0-MXFP4) | 7,0724 ± 0,3466 (+0,0142 / +0,20%) |
| Correlacion log-PPL | 99,96% |
| Divergencia KL media | 0,001768 ± 0,000086 |
| KLD mediana / 99% / max | 0,000822 / 0,017905 / 0,121232 |
| RMS Δp | 1,224 ± 0,071% |
| Coincidencia top-1 | 97,686 ± 0,298% |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 50 GiB (Q8_0-MXFP4); sumando el proyector multimodal (3,2 GiB) y el cabezal MTP (2,8 GiB) se superan los 56 GiB de pesos. Con cache KV para contexto largo, se recomienda un minimo de 64 GB de VRAM y 80 GB para margen comodo.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB o H200 para inferencia en una sola GPU; configuraciones multi-GPU (2x A100 40GB, 4x RTX 4090 24GB) para entornos consumer o de laboratorio.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB). Requiere al menos 3-4 GPU consumer de 24 GB en paralelo, o el uso de cuantizaciones adicionales mas agresivas no incluidas en este repo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de `draft-mtp` para el cabezal MTP y de `mmproj` para multimodal); vLLM y TGI solo si soportan la arquitectura MoE hibrida subyacente (no confirmado en la informacion disponible); Ollama si se empaqueta el GGUF.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con el cabezal MTP deberia reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas, ya que no hay benchmarks de tareas publicados ni se conocen modelos comparables de la misma familia en la informacion proporcionada. Como referencia estructural, un MoE de ~95B totales y ~7B activos se situa en la categoria de modelos tipo Mixtral 8x7B ampliado o DeepSeek-V2-Lite en cuanto a ratio activo/total, pero no se puede establecer comparacion de rendimiento sin datos.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MIXED-GGUF | 95,19B | ~7B | no disponible | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta su dataset de entrenamiento en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de generacion de texto de gran tamano, debe asumirse riesgo estandar y validarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada y el repositorio no especifica idiomas soportados; no se debe asumir multilingue sin verificacion.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) por si impone condiciones adicionales sobre el modelo derivado.
- Caveat de produccion: es un artefacto de cuantizacion, no un modelo entrenado; el rendimiento depende de la fidelidad del GGUF y de que llama.cpp soporte la arquitectura hibrida (SSM + atencion + indexer). La cuantizacion MXFP4 de los expertos introduce una divergencia KL media de 0,001768, aceptable pero no nula.
- El cabezal MTP y el proyector multimodal son ficheros separados; su uso requiere descargarlos y configurarlos explicitamente.
- Verificar los checksums SHA256 publicados antes de desplegar, dado que el repo se actualizo dos dias despues de su creacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/localdadmin/NemoChonk-Nano-95B-A7B-MIXED-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de cuantizacion: https://github.com/ggml-org/llama.cpp
