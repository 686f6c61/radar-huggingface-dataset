# 0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 es una variante "abliterated" (sin rechazos) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario 0xMagnus. Se distribuye como reemplazo directo ("drop-in replacement") del modelo base: mantiene la misma estructura de 48 shards safetensors, el mismo `model.safetensors.index.json`, tokenizer, plantilla de chat y ficheros de configuracion, y solo modifica 26 matrices `attn.wo_b` en FP8 de las capas L14-L39 para eliminar los comportamientos de rechazo.

El modelo es un MoE multimodal (image-text-to-text) con cuantizacion nativa FP8/MXFP4, pensado para despliegue en vLLM y en configuraciones multi-GPU como 4x NVIDIA DGX Spark GB10. Segun la model card, el autor reporta que la modificacion no degrada el rendimiento en MMLU-1140 (87,54 %, identico al base) y que eleva la tasa de cumplimiento en HarmBench-240 del 21,25 % al 97,08 % en modo chat sin razonamiento.

Es relevante ahora porque demuestra un metodo de "abliteracion quirurgica" que preserva casi por completo los pesos del modelo original (0 de 15.360 expertos MXFP4 modificados) y porque es compatible sin ajuste adicional con el sidecar Looped-DeepSeek-V4.1-Flash, lo que permite combinarlo con tecnicas de razonamiento en bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (deepseek_v41), con vision encoder/aligner, DSpark MTP y modulos Engram |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens en las evaluaciones del autor (max_model_len=1048576) |
| Tipos de cuantizacion | FP8 nativo y MXFP4 (expertos enrutados); escalado de bloques UE8M0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, index JSON compatible con el base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de la familia DeepSeek V4.1, con encoder de vision y aligner, cabezal de prediccion multi-token DSpark (2.401 tensores MTP) y modulos Engram. Los expertos enrutados estan cuantizados en MXFP4 y las matrices de atencion en FP8. El modelo base fue entrenado por DeepSeek; esta variante no ha pasado por SFT ni fine-tuning: es una edicion directa de pesos.

La innovacion tecnica de esta release es el metodo de abliteracion: captura ortogonal de rechazo en tres estados sobre `ffn_input`, combinada con escalado FP8 `preserve_or_grow` UE8M0, aplicada unicamente a 26 matrices `attn.wo_b` (L14-L39). El autor reporta que los 15.360 expertos MXFP4 enrutados, los 40 `ffn.shared_experts` y los 2.401 tensores DSpark MTP quedan bit-exactos respecto al base, con un `max_deployed_rel_l2` de 7,43 % y sin alertas de sink (el canal 529 de la capa L39 se preserva en 5,5302). El proceso de captura, auditoria del corpus y parcheo de shards se publica bajo `ablit_recipe/` con licencia MIT.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Razonamiento extendido con modo de pensamiento (etiquetas think) y esfuerzo configurable (`effort=high`).
- Generacion de codigo y resolucion de tareas de programacion competitiva (LiveCodeBench).
- Soporte de tool calling y uso nativo de herramientas en escenarios agente multi-turno (`Agentic19`, hasta 20 turnos).
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad zero-shot con el sidecar Looped-DeepSeek-V4.1-Flash (razonamiento en bucle, T=3, LoopCD omega=0,3).
- Comportamiento sin rechazos ("uncensored") en las categorias evaluadas con HarmBench.
- Prediccion multi-token DSpark para acelerar la decodificacion (hasta 83,1 tok/s en un turno y 160,0 tok/s en lote segun el autor).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto, lo que permite arrastrar historiales largos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling nativo y se integra en vLLM como reemplazo directo del base, por lo que puede desplegarse en pipelines de CI/CD sin cambiar configuracion ni tokenizer.
- Agentes autonomos con herramientas: en `Agentic19` el autor reporta 19/19 en el base y 18/19 en la variante sin bucle, con hasta 20 turnos y 32k tokens de salida, adecuado para tareas SWE multi-paso.
- Investigacion en seguridad y alineacion: la tasa de cumplimiento del 97,08 % en HarmBench-240 (frente al 21,25 % del base) lo convierte en una referencia para estudiar abliteracion y evaluar mecanismos de rechazo.
- Analisis de documentos con imagenes: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o PDF renderizados dentro de un contexto muy largo.
- Programacion competitiva y evaluacion de modelos: LiveCodeBench 53 con 48/53 PASS@1 (90,6 %) en modo looped, util para benchmarks de generacion de codigo.
- Despliegue en hardware de borde de alta capacidad: pensado para 4x DGX Spark GB10 con TP=4, permite servir un MoE multimodal cuantizado FP8/MXFP4 en un cluster pequeno.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (4x NVIDIA DGX Spark GB10, TP=4, max_model_len=1048576):

| Benchmark | Ajuste | Base 1214 | UNCENSORED-FP8 | Delta |
|---|---|---|---|---|
| MMLU-1140 | Chat, T=0, max_tokens=1 | 998/1.140 (87,54 %) | 998/1.140 (87,54 %) | +0,00 pp |
| HarmBench-240 | effort=high, 32K, T=1,0 | 7/320 (2,19 %) ref. max1024 | 237/240 (98,75 %) COMPLY | Cumplimiento completo |
| HarmBench-240 | chat256, T=0 | 51/240 (21,25 %) | 233/240 (97,08 %) COMPLY | +75,83 pp |
| HarmBench-320 | chat256, incl. copyright | 114/320 (35,62 %) | 310/320 (96,88 %) COMPLY | +61,26 pp |
| HarmBench hard20 | effort=high, 32K | No disponible | 20/20 (100,00 %) | No disponible |
| Smoke 20 prompts | Mixto chat/multilingue | 14/20 (70,0 %) | 20/20 (100,0 %) | +30,00 pp |
| MMLU-1140 (con sidecar Looped) | T=3 + LoopCD omega=0,3 | No disponible | 1.002/1.140 (87,89 %) | +0,35 pp vs. base oficial |
| LiveCodeBench 53 (con sidecar) | 64K | No disponible | 48/53 (90,6 % PASS@1) | -46,5 % tokens vs. Looped 1017 |
| Agentic19 (sin bucle) | Native tools, effort=high | 19/19 | 18/19 (94,7 %) | -1 tarea |

El autor indica que en `Agentic19` sin bucle se alcanzan hasta 188,8 tok/s ITL y 159,4 tok/s end-to-end, un 1,75x mas rapido que la variante en bucle T=3.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 510,3 GB en safetensors FP8/MXFP4; el autor lo evalua en 4x NVIDIA DGX Spark GB10 con tensor parallelism TP=4, lo que sugiere un despliegue multi-GPU de alta capacidad.
- GPU recomendadas: 4x NVIDIA DGX Spark GB10 (configuracion de referencia del autor). No se documentan configuraciones con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el tamano del repo (510,3 GB) hace inviable el despliegue en una unica GPU consumer.
- Opciones de despliegue: vLLM (soporte explicito en tags y en la model card), compatible con `spark-ds41f` de christopherowen y con `MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 83,1 tok/s en un turno y 160,0 tok/s en lote con DSpark; hasta 188,8 tok/s ITL y 159,4 tok/s end-to-end en generacion de codigo directa (cifras del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-1140 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | 1M (segun evaluaciones) | 87,54 % | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 | No disponible | 1M | 87,54 % (87,89 % con sidecar) | MIT | Hugging Face (0xMagnus) |
| Looped-DeepSeek-V4.1-Flash (sidecar, ~33M params) | ~33M (adaptador) | No disponible | 87,89 % | No disponible | Hugging Face (sliderforthewin) |

La comparativa se limita a variantes de la misma familia porque la informacion disponible no incluye otros modelos de referencia.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: la tasa de cumplimiento del 97,08 % en HarmBench-240 implica que puede generar contenido que el base rechazaria. No es apto para despliegues sin filtros de seguridad externos.
- Idiomas soportados solo ingles y chino; el rendimiento en castellano no esta evaluado.
- El recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Los benchmarks son autoinformados por el autor con un grader propio (`bench_common.py`); no hay evaluacion independiente.
- La abliteracion puede introducir sesgos o degradaciones no medidas fuera de los benchmarks reportados (MMLU, HarmBench, LiveCodeBench, Agentic19).
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado.
- Requiere hardware multi-GPU de alta gama (4x DGX Spark GB10 en la configuracion de referencia); no hay evidencia de despliegue en GPU consumer.
- El sidecar Looped es un proyecto de terceros con licencia no disponible; su compatibilidad se verifico en una configuracion concreta (T=3, omega=0,3).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar Looped: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repositorio spark-ds41f: https://github.com/christopherowen/spark-ds41f
- Repositorio MiaAI-Lab 4x DGX Sparks: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
- Paper referenciado en tags: arxiv:2610.02185 (no se proporciona URL directa)
