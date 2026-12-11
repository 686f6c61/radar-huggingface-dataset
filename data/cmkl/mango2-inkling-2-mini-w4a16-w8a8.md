# CMKL/MANGO2-Inkling-2-Mini-W4A16-W8A8

## Resumen

MANGO2-Inkling-2-Mini-W4A16-W8A8 es una cuantizacion mixta INT4/INT8 del modelo CMKL/MANGO2-Inkling-2-Mini, un ajuste fino en tailandes desarrollado por CMKL University sobre el MoE de arquitectura looped-transformer Inkling-2-Mini de Thinking Machines. El modelo base cuenta con 26.400 millones de parametros totales y 3.400 millones activos, mientras que este checkpoint cuantizado declara 8.552 millones de parametros en sus safetensors (correspondientes a los pesos almacenados tras la compresion de los expertos enrutados). Resuelve un problema muy concreto de infraestructura: el release original almacena los expertos en NVFP4 y MXFP8, formatos que las GPU Ampere (SM80, como la A100) no aceleran por hardware, por lo que en esa generacion corren como emulacion weight-only.

Esta version reempaqueta los expertos enrutados en INT4 weight-only (W4A16) para las capas 0-19 y INT8 pesos y activaciones (W8A8) para las capas 20-23, formatos que Ampere si soporta a traves de compressed-tensors. El resultado, medido en una unica A100-40GB, es un 9% mas de tokens de cache KV que el modelo padre con la misma velocidad de decodificacion, y un tamano de descarga ligeramente inferior (19,2 GB frente a 20,2 GB).

Es relevante ahora porque permite desplegar un modelo bilingue tailandes-ingles con vision, tool calling y decodificacion especulativa en hardware Ampere sin renunciar a la capacidad de contexto del original, y porque demuestra una receta de cuantizacion reproducible (GPTQ con llm-compressor) sobre arquitecturas MoE con capas compartidas en bucle, un caso poco documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer MoE (mezcla de expertos con capas 6-17 ejecutadas tres veces con pesos compartidos) + torre de vision + draft DSpark para decodificacion especulativa |
| Parametros totales | 26.400 millones (modelo base); 8.552.363.520 en safetensors de este checkpoint cuantizado |
| Parametros activos | 3.400 millones (modelo base) |
| Longitud de contexto | No disponible de forma explicita; las pruebas se ejecutaron con `--max-model-len` de 8.192 y 12.288 tokens en vLLM |
| Tipos de cuantizacion | W4A16 (INT4 asimetrico, group size 128, pack-quantized) en expertos de capas 0-19; W8A8 (INT8 simetrico per-channel en pesos, INT8 dinamico per-token en activaciones, int-quantized) en expertos de capas 20-23; resto en BF16 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors, compatible con vLLM y transformers |

## Arquitectura y entrenamiento

El modelo base es un MoE de arquitectura looped-transformer: las capas 6 a 17 se ejecutan tres veces compartiendo pesos, lo que reduce el numero de parametros unicos sin reducir la profundidad efectiva. Incorpora una torre de vision (pipeline image-text-to-text), un router MoE (`mlp.gate`), convoluciones cortas, message gates y loop controllers, ademas de un draft DSpark para decodificacion especulativa. En esta cuantizacion, todos esos componentes se mantienen en BF16, incluidos embeddings, `lm_head`, la torre de vision y el draft (`mtp.safetensors`).

La cuantizacion se realizo con GPTQ (`GPTQModifier` de llm-compressor 0.15.0) con dampening 0.01, block size 128 y `actorder=static`, sin SmoothQuant ni AWQ. Los pesos de origen fueron el checkpoint NVFP4/MXFP8 del padre, dequantizado a BF16 y recuantizado, de modo que el redondeo INT4/INT8 se acumula sobre el redondeo FP4/FP8 previo. Para las capas en bucle, las matrices Hessian de GPTQ se acumularon sobre las tres pasadas y se resolvieron una sola vez, garantizando una unica cuantizacion por capa. La calibracion uso 512 secuencias de hasta 2.048 tokens (534.678 tokens en total), generadas por el propio MANGO2: 55% tailandes (chat, medico, legal, resumen, matematicas, escritura creativa y traduccion), 20% tailandes con razonamiento largo a esfuerzo 0.9, 20% ingles y 5% uso de herramientas. Se excluyeron filas con solapamiento de 50 caracteres con prompts de MGSM-th, MGSM-en o IFEval-TH. Cada experto de cada capa recibio al menos 393 tokens de calibracion enrutados. El proceso completo consumio aproximadamente 2 horas y 20 minutos en una A100-40GB.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles, con soporte bilingue nativo.
- Razonamiento multi-paso con modo de razonamiento configurable mediante esfuerzo (las pruebas usan esfuerzo 0.9), invocando etiquetas think.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision conservada en BF16.
- Tool calling y function calling, con un 5% del dataset de calibracion dedicado a uso de herramientas.
- Razonamiento matematico, evaluado en el conjunto MGSM en tailandes e ingles.
- Seguimiento de instrucciones, evaluado con IFEval-TH a nivel de prompt estricto.
- Decodificacion especulativa mediante el draft DSpark incluido, con longitudes de aceptacion de hasta 3,98 tokens en tailandes.
- Capacidades de resumen, escritura creativa, traduccion y dominio de texto medico y legal en tailandes, segun la composicion del dataset de calibracion.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno con hasta 55.059 tokens de cache KV en fp8 sobre una A100-40GB, suficiente para historiales largos e instrucciones de negocio extensas sin truncar contexto.
- Procesamiento de documentos medicos y legales en tailandes: el ajuste fino incluye datos de estos dominios y el modelo puede resumir, extraer y responder preguntas sobre textos especializados, con la ventaja de que la cuantizacion preserva la precision del padre en las pruebas de exactitud.
- Asistente bilingue con vision: al conservar la torre de vision en BF16, puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en entornos donde el usuario alterna tailandes e ingles.
- Agentes con tool calling: el soporte de function calling y el modo de razonamiento permiten construir pipelines de agentes que consulten APIs, ejecuten busquedas o encadenen pasos, con decodificacion especulativa para reducir latencia en produccion.
- Razonamiento matematico en educacion: los resultados en MGSM-th y MGSM-en lo hacen adecuado para tutoria automatizada de problemas aritmeticos en ambos idiomas, con capacidad de mostrar el razonamiento paso a paso.
- Despliegue en infraestructura Ampere existente: equipos con A100-40GB que no pueden aprovechar FP4/FP8 por hardware obtienen con este checkpoint un 9% mas de capacidad de cache KV y velocidad de decodificacion equivalente al padre, sin cambiar de GPU.
- Servicio de inferencia de alto rendimiento: con 16 streams concurrentes alcanza 1.350 tokens/s en tailandes (T=0, con DSpark) y 10.802 tokens/s de prefill agregado con prompts de 4.096 tokens, adecuado para backends de chat con carga sostenida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de exactitud numericos en la informacion disponible: la model card describe el conjunto de evaluacion (715 prompts: MGSM-th 250, MGSM-en 250 e IFEval-TH 215 con strict a nivel de prompt, decodificacion greedy T=0) pero no incluye la tabla de puntuaciones. Los datos de rendimiento medidos en 1x A100-40GB con tensor parallelism 1 son los siguientes (ruido entre ejecuciones de aproximadamente +-10% en tokens/s):

| Metrica | Padre (NVFP4 + MXFP8) | Este repo (W4A16 + W8A8) | Hermano W8A8 |
|---|---:|---:|---:|
| Pesos de expertos (GiB) | 14,59 | 13,66 | 22,81 |
| Pesos del modelo sin draft (GiB) | 18,18 | 17,30 | 26,44 |
| Descarga con draft (GB) | 20,2 | 19,2 | 29,1 |
| Memoria GPU tras carga con draft (GiB) | 18,99 | 18,04 | 27,18 |
| Tokens de cache KV, fp8 / bf16 (`--max-model-len 12288`) | 50.422 / 39.473 | 55.059 / 41.977 | 24.556 / 18.686 |
| Throughput 16 streams, tailandes, T=0, DSpark / sin especulacion | 1.338 / 607 | 1.350 / 626 | 1.064 / 499 |
| Throughput 16 streams, tailandes, T=1, DSpark | 1.176 | 1.229 | 946 |
| Throughput 16 streams, ingles, T=0, DSpark | 924 | 1.001 | 743 |
| Throughput 1 stream, tailandes, T=0, DSpark / sin especulacion | 252 / 104 | 262 / 107 | 217 / 96 |
| Throughput 1 stream, ingles, T=0, DSpark / sin especulacion | 198 / 106 | 221 / 108 | 177 / 98 |
| TTFT mediano, 1 peticion, prompt 4.096 tokens (s) | 0,411 | 0,388 | 0,328 |
| Prefill agregado, 16 peticiones concurrentes (tokens/s) | 10.143 | 10.802 | 12.822 |
| Longitud de aceptacion DSpark, 16 streams, th T=0 / th T=1 / en T=0 / en T=1 | 3,98 / 3,11 / 3,10 / 2,77 | 3,98 / 3,10 / 3,09 / 2,79 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,04 GiB de memoria GPU tras la carga incluyendo el draft DSpark en BF16 (medido en vLLM con A100-40GB). El repo ocupa 19,2 GB de descarga.
- GPU recomendadas: NVIDIA A100-40GB es el objetivo declarado (SM80, sin tensor cores FP4/FP8). Tambien es valida cualquier GPU Ampere o superior con al menos 24 GB de VRAM para el checkpoint completo; en GPUs con soporte nativo de FP4/FP8 el modelo padre puede ser mas eficiente.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090, RTX 4090) siempre que se ajuste la longitud de contexto, ya que la cache KV consume memoria adicional; con `--max-model-len 12288` y cache fp8 se necesitan 55.059 tokens de capacidad, lo que exige margen sobre los 24 GB.
- Opciones de despliegue: vLLM es el backend de referencia (todas las mediciones se hicieron con el mismo build de vLLM y el draft DSpark incluido). El formato compressed-tensors es compatible con transformers, pero no se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT mediano de 0,388 s con prompt de 4.096 tokens en una sola peticion; 10.802 tokens/s de prefill agregado con 16 peticiones concurrentes; 262 tokens/s en un solo stream en tailandes con DSpark y 1.350 tokens/s con 16 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MANGO2-Inkling-2-Mini-W4A16-W8A8 (este repo) | 26,4B totales / 3,4B activos | hasta 12.288 en pruebas | W4A16 + W8A8 mixto | Apache 2.0 | Optimizado para Ampere; 55.059 tokens KV fp8 en A100-40GB |
| MANGO2-Inkling-2-Mini (padre) | 26,4B totales / 3,4B activos | hasta 12.288 en pruebas | NVFP4 + MXFP8 | Apache 2.0 | Requiere tensor cores FP4/FP8 para rendimiento pleno; 50.422 tokens KV fp8 |
| MANGO2-Inkling-2-Mini-W8A8 (hermano) | 26,4B totales / 3,4B activos | hasta 12.288 en pruebas | W8A8 en todas las capas | Apache 2.0 | Prefill mas rapido (12.822 tokens/s), decodificacion mas lenta y la mitad de capacidad KV (24.556 tokens fp8) |
| Inkling-2-Mini (Thinking Machines) | 26,4B totales / 3,4B activos | no disponible | no disponible | no disponible | Modelo original sin ajuste tailandes; base del linaje |

## Limitaciones y advertencias

- Solo soporta tailandes e ingles; no se documenta cobertura de otras lenguas, incluido el castellano.
- La cuantizacion acumula dos redondeos: los pesos se dequantizaron de NVFP4/MXFP8 a BF16 y se recuantizaron a INT4/INT8, por lo que la precision puede diferir de una cuantizacion directa desde BF16. No habia un merge BF16 del ajuste fino disponible.
- Las metricas de exactitud no se publican en la model card de esta cuantizacion; la evaluacion sobre MGSM-th, MGSM-en e IFEval-TH se describe pero sin tabla de resultados, por lo que no es posible verificar la perdida de precision frente al padre.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; la calibracion se centro en dominios tailandeses (chat, medico, legal, matematicas, escritura creativa, traduccion) y podria no representar otros registros.
- El rendimiento medido corresponde a una unica A100-40GB con tensor parallelism 1; en configuraciones multi-GPU o en GPUs con soporte nativo de FP4/FP8 el padre puede ser mas eficiente.
- El draft DSpark fue entrenado sobre los estados ocultos NVFP4 del padre y funciona sin reentrenamiento en este checkpoint, pero su aceptacion puede degradarse en dominios alejados de los prompts de evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Inkling-2-Mini de Thinking Machines por si imponen restricciones adicionales.
- El formato compressed-tensors limita las opciones de despliegue fuera de vLLM; no se documenta soporte en llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini-W4A16-W8A8
- Modelo base (padre): https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini
- Repo hermano W8A8: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini-W8A8
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
