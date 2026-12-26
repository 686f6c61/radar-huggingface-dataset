# jnjn/Qwen4-35B-NVFP4-Spark

## Resumen

Qwen4-35B-NVFP4-Spark es una derivacion cuantizada del checkpoint NVFP4 de NVIDIA (`nvidia/Qwen4-35B-NVFP4`), publicada por el usuario `jnjn`, orientada a servir de forma nativa con vLLM sobre hardware NVIDIA DGX Spark (GB10, arquitectura SM121a). El modelo conserva la arquitectura MoE (mezcla de expertos) de la familia Qwen4 y el pipeline `image-text-to-text`, con una ventana de contexto de 1 millon de tokens y soporte de vision, video, razonamiento, tool calling y decodificacion especulativa.

Su relevancia radica en que aplica un esquema de cuantizacion mixta (NVFP4 W4A4 en expertos enrutados, MXFP8 en modulos de atencion y expertos compartidos, y BF16 en el resto) disenado para minimizar la huella de memoria UMA del DGX Spark manteniendo la ventana completa de 1M tokens. El autor reporta aproximadamente 100 tokens por segundo en decodificacion de un solo flujo y un 85,86% en GPQA Diamond con el preset recomendado de penalizacion por frecuencia.

El repositorio ocupa 46,7 GB y esta etiquetado como modelo de 8 bits. Se trata de una re-cuantizacion de terceros: los creditos del modelo base y de la cuantizacion original de expertos pertenecen a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con torre de vision; modulos GDN y QSA de atencion; modulo MTP para decodificacion especulativa |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del Hub figura sin verificar; no se infiere tamano de pesos) |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, sin dato confirmado en la informacion suministrada) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE enrutados, grupo 16, escalas FP8-E4M3), NVFP4 W4A16 (lm_head, GDN out_proj, MLP de vision), MXFP8 E4M3 grupo 32 (in_proj_qkv, in_proj_z, atencion QSA q/k/v/o e indexer, expertos compartidos, atencion y merger de vision), FP8-E4M3 (tabla PLE/Engram), BF16 (embeddings, normas, conv1d, router, MTP no experto; 176 modulos ignorados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, MXFP8, FP8-E4M3 y BF16); libreria vLLM |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia Qwen4, con 40 capas de expertos enrutados (40 x 256), 30 capas con modulos GDN y 10 capas con atencion QSA e indexer. Incluye una torre de vision con atencion y merger en MXFP8 y MLP en NVFP4 W4A16, lo que habilita el procesamiento de imagen y video como entrada `image-text-to-text`. Ademas incorpora un modulo MTP (multi-token prediction) para decodificacion especulativa y la tabla PLE/Engram distribuida en 128 shards.

Esta derivacion no entrena un modelo nuevo: re-cuantiza el checkpoint NVFP4 de NVIDIA con la misma receta y el mismo `config.json` de cuantizacion (modelopt MIXED_PRECISION, 413 entradas cuantizadas y 176 ignores) que `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4` v0.5. Los expertos enrutados y la tabla PLE/Engram se reutilizan literalmente de la version de NVIDIA; el resto de modulos cuantizados se re-cuantizaron con la receta SU y se verifico que las formas coincidian (127.667 claves, 0 discrepancias). El modulo MTP es la excepcion en v0.2: es byte-identico al MTP de SU v0.5, cuantizado desde los pesos BF16 oficiales de `Qwen/Qwen4-35B-A3B` con la receta canonica de ModelOpt; la fidelidad de des-cuantizacion frente al BF16 oficial presenta un error absoluto medio de aproximadamente 0,0024. No hay informacion sobre datos de entrenamiento, numero de tokens ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y dialogos multimodales con entrada de imagen y video (pipeline `image-text-to-text`).
- Razonamiento explicito y tool calling / function calling segun las etiquetas del modelo.
- Razonamiento en varios pasos compatible con flujos de agentes.
- Ventana de contexto de 1 millon de tokens, adecuada para documentos extensos y conversaciones largas.
- Decodificacion especulativa mediante el modulo MTP y el modelo borrador complementario DFlash2.
- Soporte de cache KV en formato NVFP4 en vLLM nativo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy largo gracias a su ventana de 1M tokens, manteniendo coherencia en hilos extensos sin truncar contexto.
- Analisis de documentos y normativa: procesar articulados legales o informes tecnicos completos y responder preguntas citando fragmentos, aprovechando la ventana de 1M tokens.
- Revision de codigo en pipelines de CI/CD: integrarlo como servidor vLLM con tool calling para inspeccionar cambios, ejecutar llamadas a herramientas y proponer correcciones sobre repositorios de gran tamano.
- Analisis de video para vigilancia o auditoria: el pipeline image-text-to-text permite resumir eventos en grabaciones y generar descripciones con marcas temporales.
- Asistentes de investigacion con razonamiento: usar el modo de razonamiento y la decodificacion especulativa DFlash2 para tareas de tipo GPQA o analisis tecnico en flujos interactivos.
- Despliegue en DGX Spark con memoria UMA limitada: con `--gpu-memory-utilization 0.35` y cache KV NVFP4, el modelo cabe en el GB10 y ofrece aproximadamente 100 tokens por segundo en un solo flujo.
- Generacion con tool calling en produccion: integrarlo en vLLM con `--max-num-batched-tokens 8192` para aprovechar el batching y las llamadas a funciones en orquestadores de agentes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion | Referencia |
|---|---|---|---|
| GPQA Diamond | 85,86% | `frequency_penalty=0.01`, barrido completo de penalizaciones | Mejor resultado del barrido |
| GPQA Diamond | 85,35% | `repetition_penalty=1.12` | Segundo mejor de la familia de repeticion |
| GPQA Diamond | 82,6% (media) | `repetition_penalty=1.1`, rondas previas | Comparable a NVIDIA NVFP4 con `repetition_penalty=1.0`: 82,32% |
| Velocidad de decodificacion | ~100 tok/s | Un solo flujo, DGX Spark, configuracion recomendada | Dato del autor |
| Aceptacion de borrador (MTP, spec=2) | 58,6% acumulada en ventanas de generacion larga; 74,4% en ventanas de salida corta | Prueba en vivo 2026-12-21 | Longitud media de aceptacion 2,1-2,6 sobre un maximo de 3 |
- No se proporcionan resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio pesa 46,7 GB y el autor recomienda `--gpu-memory-utilization 0.35` sobre DGX Spark (GB10, memoria UMA).
- GPU objetivo: NVIDIA DGX Spark (GB10, SM121a), con soporte nativo vLLM y cache KV en NVFP4.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el esquema NVFP4/MXFP8 esta orientado a arquitecturas Blackwell, por lo que en GPUs sin soporte FP4 el modelo puede no cargar.
- Opciones de despliegue: vLLM nightly (obligatorio para NVFP4 y DFlash2), con los parametros recomendados `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35` y, para DFlash2, el plugin `qwen4-sm75-dflashvocatrimj-plugin` del repositorio GitHub del autor; en versiones nuevas de vLLM (dev617+) se requiere `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` para el draft DFlash2.
- Latencia y throughput: aproximadamente 100 tok/s en decodificacion de un solo flujo en DGX Spark; no se reportan datos de latencia ni de batching extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-NVFP4-Spark | No disponible verificado; 46,7 GB en repo | 1M tokens | GPQA Diamond 85,86%; ~100 tok/s en DGX Spark | Apache 2.0 | Hugging Face (213 descargas, 3 likes) |
| nvidia/Qwen4-35B-NVFP4 (base) | No disponible | No disponible | GPQA Diamond 82,32% con `repetition_penalty=1.0` | No disponible | Hugging Face (NVIDIA) |
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 (SU v0.5) | No disponible | No disponible | Sin resultado GPQA detallado; aceptacion MTP 56-60% en generacion larga y ~86% en salida corta | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (oficial BF16) | No disponible | No disponible | No disponible | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Derivacion de terceros: no es un lanzamiento oficial de NVIDIA ni de Qwen; el mantenimiento depende del autor del repositorio.
- Solo se ha probado de forma nativa en DGX Spark (GB10/SM121a) con vLLM nightly; en hardware sin soporte NVFP4/MXFP8 el funcionamiento no esta garantizado.
- La decodificacion especulativa DFlash2 exige instalar un plugin externo (`qwen4-sm75-dflashvocatrimj-plugin`); sin el, vLLM falla con "arch not found".
- En versiones recientes de vLLM (dev617+) es obligatorio pasar `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` para el draft DFlash2; sin ello, el arranque falla.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion suministrada; como modelo de lenguaje generativo, son riesgos inherentes que deben evaluarse en produccion.
- Idiomas soportados no disponibles: no hay garantia documentada de cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien las condiciones de los modelos base (`nvidia/Qwen4-35B-NVFP4` y `Qwen/Qwen4-35B-A3B`).
- Los benchmarks solo cubren GPQA Diamond y velocidad; no hay datos verificados de MMLU, HumanEval, GSM8K ni evaluaciones de vision.
- El recuento de parametros del Hub figura sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Derivacion SU v0.5: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Modelo oficial BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (scripts, documentos y recetas): https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
