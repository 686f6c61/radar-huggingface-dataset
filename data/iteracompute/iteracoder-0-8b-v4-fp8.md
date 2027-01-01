# IteraCompute/IteraCoder-0.8B-v4-FP8

## Resumen

IteraCoder-0.8B-v4-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-0.8B-v4, un modelo de lenguaje de 0,8 B de parametros orientado a generacion de codigo y uso de herramientas (tool calling). Lo publica IteraCompute y deriva del Qwen/Qwen3.5-0.8B (probablemente Qwen3.5-0.8B, segun los tags y la model card), sobre el que se aplica un proceso de ajuste denominado por el autor como pipeline de tres fases SFT + ORPO + KL-RLVR.

La relevancia de esta publicacion radica en que su peso cuantizado ocupa 1,16 GiB (un 28,4 % menos que el checkpoint BF16) con una SQNR media de pesos de 31,55 dB, lo que permite desplegarlo en GPUs de gama baja (el autor documenta evaluaciones en Tesla T4). Ademas, el modelo incorpora soporte de vision y MTP (multi-token prediction) en BF16, y esta pensado para servir con vLLM o SGLang.

Segun la model card, mejora de forma notable la tasa de resolucion de HumanEval+ respecto al modelo base (26,8 % frente a 11,6 %, +15,2 puntos porcentuales) y mantiene un rendimiento similar en BFCL v3 (70,0 % frente a 70,4 %), reduciendo el numero medio de tokens de razonamiento (etiquetas think) en un 47,2 % en HumanEval+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3.5 (tag `qwen3_5`), con vision y MTP; no se especifica el detalle interno |
| Parametros totales | 873.438.784 (segun metadatos del Hub); ~0,8 B |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 con bloques 128x128 (esta version); el modelo padre se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; repositorio de 1,3 GB (peso FP8 de 1,16 GiB) |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la familia Qwen3.5 (tag `qwen3_5`) y que el pipeline de IteraCoder emplea tres fases: SFT (fine-tuning supervisado), ORPO (optimizacion por preferencias sin recompensa) y KL-RLVR (refuerzo con verificador y regularizacion KL). No se detalla el numero de tokens de entrenamiento ni la composicion del dataset. El checkpoint incluye soporte de vision y MTP (multi-token prediction), que se conservan en BF16 tras la cuantizacion FP8.

La innovacion tecnica mas destacable de esta version es la cuantizacion blockwise FP8 [128x128], que reduce el tamano del checkpoint de BF16 a 1,16 GiB (-28,4 %) manteniendo una SQNR media de pesos de 31,55 dB, con vision y MTP en BF16. El autor tambien reporta una reduccion del razonamiento explicito (etiquetas think) en tareas de codigo, pasando de una media de 3393,7 a 1792,4 tokens en HumanEval+ y elevando la tasa de cierre de la etiqueta think del 20,7 % al 64,0 %.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion (el benchmark HumanEval+ pasa de 11,6 % en el modelo base a 26,8 %).
- Uso de herramientas y function calling, con buen rendimiento en BFCL v3 (70,0 % de acierto en AST).
- Razonamiento explicito mediante etiquetas think, configurable con `enable_thinking` (activado por defecto en las evaluaciones del autor).
- Capacidades de vision por disponer de pipeline `image-text-to-text` y soporte de vision en BF16.
- Capacidad multimodal texto-imagen (entrada de imagen y texto), segun el tag de pipeline.
- Capacidades multilingues: no disponibles en la informacion.
- Conversacion multi-turno y uso como asistente en modo conversacional.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar pruebas, corregir errores o completar fragmentos de codigo, con un tamano de 1,16 GiB que permite desplegarlo en GPUs pequenas.
- Asistente de programacion en el IDE: su ventana de contexto y el soporte de etiquetas think permiten razonar sobre fragmentos de codigo y depurar errores paso a paso en una estacion de trabajo con GPU de gama baja.
- Automatizacion de agentes con function calling: el 70,0 % en BFCL v3 lo hace apto para agentes que llaman a APIs y herramientas en flujos multi-paso.
- Atencion al cliente con soporte de imagenes: el pipeline image-text-to-text permite atender consultas que incluyan capturas de pantalla o documentos escaneados.
- Generacion de codigo en entornos con recursos limitados: su cuantizacion FP8 y el uso de vLLM lo hacen adecuado para servidores con una sola T4 o GPU consumer de 8-16 GB.
- Investigacion sobre reduccion de razonamiento en modelos pequenos: la reduccion del 47,2 % de tokens think en HumanEval+ lo convierte en un caso de estudio para tecnicas de razonamiento eficiente.
- Despliegue en pipelines de extraccion de informacion de imagenes: la combinacion de vision y texto permite tareas de OCR y extraccion estructurada a bajo coste.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al checkpoint BF16 padre (IteraCompute/IteraCoder-0.8B-v4), con decodificacion greedy, `max_new_tokens=4096`, `vllm_half` en Tesla T4 y `enable_thinking=True`.

| Benchmark | Tareas | Qwen/Qwen3.5-0.8B (base) | IteraCoder-0.8B-v4 | Delta |
|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 11,60 % | 26,80 % | +15,20 pp |
| BFCL v3 (AST) | 1240 | 70,40 % | 70,00 % | -0,40 pp |
| EvalPlus HumanEval (base 164) | 164 | 12,80 % | 29,30 % | +16,50 pp |

Desglose de BFCL v3: simple 78,0 % (-1,0 pp), multiple 80,5 % (+1,0 pp), parallel 72,0 % (+4,5 pp), parallel_multiple 66,0 % (+2,0 pp), irrelevance 49,6 % (-6,7 pp).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 1,16 GiB de pesos; con la sobrecarga de KV cache y vision/MTP en BF16, se estima un consumo total de entorno a 2-4 GB en funcion de la longitud de contexto.
- GPU recomendadas: Tesla T4 (usada por el autor para las evaluaciones), GPUs consumer de 8-16 GB (RTX 3060, RTX 4060/4070), y GPUs de centro de datos como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en GPUs de 8 GB o superiores; el modelo padre en BF16 requiere aproximadamente el doble de memoria.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-0.8B-v4-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`) y SGLang, segun los tags del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia |
|---|---|---|---|---|---|
| IteraCoder-0.8B-v4-FP8 | ~0,8 B | No disponible | 26,8 % (reportado en BF16) | 70,0 % | Apache 2.0 |
| Qwen/Qwen3.5-0.8B | ~0,8 B | No disponible | 11,6 % | 70,4 % | No disponible en la informacion |
| IteraCoder-2B-v3 | 2 B | No disponible | No disponible | No disponible | No disponible |
| IteraCoder-4B-v4 | 4 B | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con el modelo base Qwen/Qwen3.5-0.8B: IteraCoder-0.8B-v4 mejora en 15,2 puntos HumanEval+ con un pequeno retroceso de 0,4 puntos en BFCL v3. Los modelos IteraCoder de mayor tamano (2B, 4B, 9B, 27B) se mencionan en la model card, pero sin cifras de benchmark disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados se midieron sobre el checkpoint BF16 padre; el comportamiento exacto del checkpoint FP8 puede diferir ligeramente (aunque el autor reporta 31,55 dB de SQNR de pesos).
- El rendimiento en HumanEval+ (26,8 %) es bajo en terminos absolutos, aunque sea una mejora sustancial frente al modelo base; no es un modelo apto para tareas de codigo de alta complejidad sin supervisacion humana.
- El subconjunto de hasta 1240 tareas de BFCL v3 muestra una caida de 6,7 pp en irrelevancia (49,6 %), lo que indica riesgo de ejecutar herramientas cuando la consulta no requiere ninguna.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; plausible en un modelo de ~0,8 B de parametros.
- Idiomas soportados: no disponibles; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Longitud de contexto: no disponible, hecho que dificulta planificar su uso en tareas con ventanas largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin obligacion de compartir modificaciones, segun los terminos estandar de la licencia.
- En produccion, conviene evaluar la tasa de cierre de la etiqueta think: en el modelo padre se documenta un 64,0 % en HumanEval+, lo que implica que un 36 % de las respuestas no cierran la etiqueta think antes del limite de tokens.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/IteraCompute/IteraCoder-0.8B-v4-FP8)
- [Modelo base BF16](https://huggingface.co/IteraCompute/IteraCoder-0.8B-v4)
- [Modelo original Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Plataforma IteraCompute](https://iteracompute.com/)
- [Catalogo de modelos de IteraCompute](https://iteracompute.com/models/)
- [Documentacion de la API](https://iteracompute.com/docs.html)
- [Repositorio iteracoder-4b-adaptive](https://github.com/IteraCompute/iteracoder-4b-adaptive)
- [Repositorio qwen4-35b-a3b-quant](https://github.com/IteraCompute/qwen4-35b-a3b-quant)
- [Repositorio agent-skills-mcp](https://github.com/IteraCompute/agent-skills-mcp)
- [IteraCoder-27B-v4](https://huggingface.co/IteraCompute/IteraCoder-27B-v4)
- [IteraCoder-9B-v3](https://huggingface.co/IteraCompute/IteraCoder-9B-v3)
- [IteraCoder-4B-v4](https://huggingface.co/IteraCompute/IteraCoder-4B-v4)
