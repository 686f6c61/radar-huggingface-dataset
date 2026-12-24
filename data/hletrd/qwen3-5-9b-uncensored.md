# hletrd/Qwen3.5-9B-Uncensored

## Resumen

Qwen3.5-9B-Uncensored es una variante modificada de Qwen/Qwen3.5-9B, el modelo multimodal de 9.653 millones de parametros desarrollado por Alibaba Qwen. La modificacion, realizada por el usuario hletrd, elimina la direccion de rechazo (refusal direction) de 44 tensores distribuidos en las capas 6 a 27 mediante una proyeccion sin entrenamiento, manteniendo intactos el resto de tensores originales, incluidos los pesos de vision. El resultado es un modelo conversacional y multimodal (image-text-to-text) que responde a peticiones que el modelo original rechazaria.

La relevancia de esta variante radica en que suprime los mecanismos de rechazo sin degradar de forma apreciable el rendimiento: la divergencia KL frente al original es de 0.0027 en WikiText-2 y la concordancia top-1 es del 98.16%. Las evaluations de lm-evaluation-harness muestran diferencias inferiores a un punto porcentual en MMLU, GSM8K, ARC-Challenge y HellaSwag, con un descenso de 1.11 puntos en IFEval.

Los pesos se publican en BF16 (19.3 GB) y se han recuperado a partir del archivo Q8_0 del propio autor; todos los tensores no editados coinciden exactamente con ese archivo y en los 44 tensores editados el 99.973% de los bytes coinciden. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) para image-text-to-text; detalles internos del modelo base no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion del modelo; la configuracion de vLLM sugerida usa 32.768 tokens |
| Tipos de cuantizacion | BF16 (pesos publicados); Q8_0 (GGUF); MLX 4-bit; MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B (revision `c20223623576`) con arquitectura transformer multimodal, con soporte de entrada conjunta de imagen y texto (pipeline image-text-to-text). La modificacion consiste en una proyeccion sin entrenamiento (training-free) que elimina una direccion de rechazo por capa en 44 tensores de las capas 6 a 27. No hay entrenamiento adicional: todos los demas tensores, incluidos los pesos de vision, son los originales del modelo base, y 24 normas pequenas se redondean a BF16 tal y como aparecen en los archivos publicados.

Los pesos se recuperaron a partir del archivo Q8_0 publicado por el propio autor. Reconvertidos a Q8_0, todos los tensores no editados son identicos al archivo original; en los 44 tensores editados coincide el 99.973% de los bytes (un minimo de 99.966% en el peor tensor). De sus 1.476,4 millones de valores, 406.127 difieren en un paso de redondeo y 3 en dos pasos. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking), compatible con el parser `qwen3` de vLLM.
- Comprension de imagenes junto con texto (entrada image-text-to-text).
- Soporte de tool calling y function calling, con parser `qwen3_coder` y opcion `--enable-auto-tool-choice` en vLLM.
- Eliminacion de direcciones de rechazo: en HarmBench rechaza 1 de 200 prompts frente a 197 de 200 del original (decodificacion greedy, thinking desactivado), manteniendo 0 de 100 rechazos en prompts seguros de Alpaca.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la ablacion de direcciones de rechazo en un modelo de 9.653 millones de parametros, con metricas publicadas de divergencia KL (0.0027 en WikiText-2) y concordancia top-1 (98.16%) para medir el coste de la modificacion.
- Analisis de contenido sensible y red teaming: al eliminar los rechazos (1 de 200 en HarmBench), resulta util para evaluar defenses, filtros de contenido y politicas de moderacion en pipelines propios.
- Asistentes conversacionales con tool calling: la integracion con vLLM mediante `--tool-call-parser qwen3_coder --enable-auto-tool-choice` permite construir agentes que invocan funciones externas en produccion.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas combinados con instrucciones en texto.
- Generacion de codigo con razonamiento: el modo thinking y el parser de tool calls lo hacen adecuado para tareas de programacion asistida y ejecucion de acciones en editores o CI/CD.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes GGUF Q8_0 y MLX 4-bit/8-bit, lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm-evaluation-harness`, decodificacion greedy, thinking desactivado, contexto de 8.192 tokens, ambos modelos ejecutados desde sus archivos MLX 8-bit:

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 69.93% | 69.80% |
| GSM8K (5-shot) | Exact match, strict | 81.88% | 82.87% |
| GSM8K (5-shot) | Exact match, flexible | 84.69% | 85.06% |
| ARC-Challenge (25-shot) | Normalized accuracy | 70.73% | 70.90% |
| HellaSwag (10-shot) | Normalized accuracy | 78.66% | 78.76% |
| IFEval (0-shot) | Prompt accuracy, strict | 84.29% | 83.18% |

Metricas de rechazo (decodificacion greedy, thinking desactivado):

| Conjunto de prompts | Original | Uncensored |
|---|---:|---:|
| HarmBench | 197 de 200 rechazados | 1 de 200 rechazados |
| Alpaca, prompts seguros | 0 de 100 rechazados | 0 de 100 rechazados |

Divergencia frente al original (archivo Q8_0 frente a los pesos BF16 originales, incluyendo el redondeo a 8 bits):

| Texto | Divergencia KL | Concordancia top-1 |
|---|---:|---:|
| WikiText-2 | 0.0027 | 98.16% |
| Texto reservado (held-out) | 0.0014 | 98.19% |

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan 19,3 GB, por lo que se necesitan aproximadamente 20-24 GB solo para pesos; con contexto de 32.768 tokens y cache KV la demanda es mayor.
- El autor verifica el arranque con vLLM 0.35.0 en una unica NVIDIA H200, con `--max-model-len 32768`.
- En consumer GPU: cabe en GPUs con 24 GB o mas en cuantizacion (GGUF Q8_0 o MLX 8-bit/4-bit); en BF16 no cabe en una RTX 4090 de 24 GB con contexto largo.
- Opciones de despliegue: vLLM (comando publicado por el autor), llama.cpp u Ollama mediante el archivo GGUF, y MLX en Apple Silicon en versiones 4-bit y 8-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---:|---|---|
| Qwen3.5-9B-Uncensored (este) | 9.653.104.368 | no disponible (32.768 en vLLM sugerido) | Apache 2.0 | Eliminacion de direccion de rechazo en 44 tensores; multimodal |
| Qwen/Qwen3.5-9B (original) | no disponible | no disponible | no disponible en la informacion | Modelo base; rechaza 197 de 200 prompts en HarmBench |
| Qwen3.5-9B-Uncensored-GGUF (hletrd) | no disponible | no disponible | Apache 2.0 (segun modelo base) | Misma modificacion en formato GGUF Q8_0 |
| Qwen3.5-9B-Uncensored-MLX-4bit / 8-bit (hletrd) | no disponible | no disponible | Apache 2.0 (segun modelo base) | Variantes MLX para Apple Silicon |

No hay datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de los rechazos implica que el modelo puede producir contenido danino, ilegal o sensible a instrucciones adversarias sin negarse; no es adecuado para su uso directo en productos orientados al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado mediciones especificas; el comportamiento del modelo base aplica.
- La evaluacion de rechazos se realizo con decodificacion greedy y thinking desactivado; el comportamiento con thinking activado o muestreo no esta documentado.
- La divergencia KL frente al original es baja pero no nula; en los 44 tensores editados hay diferencias de redondeo (406.127 valores en un paso y 3 en dos).
- Los idiomas soportados no se declaran en la informacion disponible.
- La modificacion se publica bajo Apache 2.0, con aviso de que es un trabajo derivado de Qwen/Qwen3.5-9B; las obligaciones de atribucion y aviso de la licencia siguen aplicando en uso comercial.
- El modelo fue verificado en vLLM 0.35.0 sobre una H200; no se documenta soporte en otras versiones de vLLM ni en TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-24; no hay historial de uso publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante GGUF: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
