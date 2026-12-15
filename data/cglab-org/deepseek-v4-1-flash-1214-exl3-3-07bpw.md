# cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw es una cuantización de precisión mixta en formato EXL3 (3,07 bits por peso) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por cglab-org. El checkpoint reduce el peso del modelo base a unos 207,68 GiB repartidos en 41 shards `.safetensors`, manteniendo incluidas dos componentes clave: una cabeza de borrador MTP/DSpark de 3 capas en 4 bits para decodificación especulativa y el codificador de visión en 6 bits.

La cuantización está pensada para ejecutarse con ExLlamaV3, WarpGrid (con soporte nativo de tensor parallelism) y TensorFold. El modelo base emplea las tablas Engram de n-gramas del release 1214, que deben descargarse por separado desde el repositorio original y no son intercambiables con las del release 1017. La relevancia de esta ficha radica en que permite servir un modelo de 111.443.364.690 parámetros con capacidades de imagen-texto en hardware de memoria unificada de gama alta (por ejemplo, 2× NVIDIA DGX Spark con 256 GiB), con una fidelidad de logits verificada frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (deepseek_v41) con tablas Engram de n-gramas y cabeza MTP/DSpark de 3 capas |
| Parametros totales | 111.443.364.690 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de enteros estándar a 3,07 bpw (0 tensores de 2 bits, 0 tensores de medio bit); cabeza MTP/DSpark en 4 bits; codificador de visión en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (41 shards, 222.991.940.974 bytes; 207,68 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, identificado en los metadatos como arquitectura `deepseek_v41`. La cuantización emplea el formato EXL3 de ExLlamaV3 con un presupuesto uniforme de 3,07 bits por peso, sin tensores de 2 bits ni de medio bit, lo que simplifica el kernel de inferencia. Se conservan en mayor precisión las dos componentes sensibles: la cabeza de borrador MTP/DSpark de 3 capas (4 bits), usada para decodificación especulativa, y el codificador de visión (6 bits), necesario para la tarea `image-text-to-text`.

El modelo base incorpora tablas Engram de n-gramas, actualizadas en el release 1214 respecto a 1017 (shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación de fidelidad se realizó con Engram activado frente a la referencia BF16 sobre 98.304 tokens retenidos, con una KL global p95 de 0,14855.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), con codificador de visión incluido en 6 bits.
- Decodificación especulativa mediante la cabeza MTP/DSpark de 3 capas integrada en el checkpoint.
- Razonamiento y matemáticas: la evaluación de fidelidad incluye splits específicos de código y matemáticas.
- Generación de código: split de código evaluado con KL de 0,01935 y 97,81 % de acuerdo top-1 frente a BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo acepta imagen y texto, por lo que puede gestionar consultas con capturas de pantalla, facturas o fotos de producto en conversaciones multi-turno. La cuantización a 3,07 bpw permite desplegarlo en un nodo de memoria unificada en lugar de un clúster de GPUs de 80 GB.
- Generación de código asistida en IDE: el split de código muestra un acuerdo top-1 del 97,81 % frente a BF16 y una degradación de perplejidad de solo +0,006, lo que lo hace adecuado para autocompletado y revisión de código donde el coste de memoria es crítico.
- Resolución de problemas matemáticos en pipelines educativos: el split de matemáticas mantiene un acuerdo top-1 del 97,10 % y un ΔPPL de +0,021, suficiente para tutores automáticos con verificación posterior.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP/DSpark incluida en 4 bits permite acelerar la generación sin cargar un modelo borrador externo, útil en despliegues con WarpGrid y tensor parallelism (`--tp 2`).
- Procesamiento documental con visión: extracción de información de documentos escaneados combinando el codificador de visión en 6 bits con el modelo de lenguaje, en entornos con presupuesto de VRAM limitado.
- Evaluación y benchmarking de cuantizaciones: el checkpoint sirve como referencia reproducible de EXL3 a 3,07 bpw para comparar fidelidad de logits (KL, acuerdo top-1) frente a otras precisiones y formatos.
- Despliegue en hardware de memoria unificada: el ejemplo oficial con 2× NVIDIA DGX Spark (256 GiB) demuestra la viabilidad de servir un modelo de 111 mil millones de parámetros fuera de clústeres tradicionales.

## Benchmarks y rendimiento

Métricas de fidelidad de logits frente a la referencia BF16 con Engram activado (98.304 tokens retenidos, KL top-128 + cola agrupada, KL p95 global = 0,14855):

| Split | BF16 PPL | Quant PPL | ΔPPL | KL(BF16 ‖ Q) | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| Overall | 1,898 | 1,927 | +0,029 | 0,03093 | 95,86 % |
| Code | 1,336 | 1,342 | +0,006 | 0,01935 | 97,81 % |
| Math | 1,598 | 1,620 | +0,021 | 0,02100 | 97,10 % |
| WikiText-2 | 3,202 | 3,292 | +0,090 | 0,05244 | 92,68 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 207,68 GiB de pesos en disco (41 shards `.safetensors`); en memoria se necesita espacio adicional para el KV cache y las tablas Engram descargadas aparte.
- Configuración de referencia del autor: 2× NVIDIA DGX Spark con 256 GiB de memoria unificada y `--tp 2` en WarpGrid.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el checkpoint no cabe en una GPU consumer ni en una A100/H100 de 80 GB individual.
- Cabe en consumer GPU: no.
- Opciones de despliegue: WarpGrid (servidor propio con soporte `--engram` y tensor parallelism), ExLlamaV3 (API de Python `Config`/`Model`/`Tokenizer`) y TensorFold.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw | 111.443.364.690 | EXL3 3,07 bpw | no disponible | MIT | Hugging Face (cglab-org) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (BF16) | 111.443.364.690 | BF16 | no disponible | MIT | Hugging Face (deepseek-ai) |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | no disponible | MIT (heredada) | no disponible |

El único comparable directo documentado es el modelo base en BF16, del que esta cuantización hereda arquitectura, licencia y capacidades, con una degradación medida de +0,029 de perplejidad global y 95,86 % de acuerdo top-1. No se dispone de datos de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad medible: ΔPPL de +0,090 y acuerdo top-1 del 92,68 % en WikiText-2, el split con mayor degradación.
- Las tablas Engram del release 1214 son obligatorias y distintas de las de 1017; reutilizar los shards de 1017 con pesos 1214 produce resultados incorrectos.
- El checkpoint no incluye las tablas Engram: deben descargarse por separado desde el repositorio del modelo base.
- La licencia MIT se hereda del modelo base; no se documentan restricciones adicionales de uso comercial en la información disponible.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del checkpoint.
- El soporte depende de runtimes específicos (ExLlamaV3, WarpGrid, TensorFold); no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Riesgo de alucinación: no evaluado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- WarpGrid: https://github.com/cglab-public/warpgrid
