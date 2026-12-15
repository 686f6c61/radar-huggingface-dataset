# alvaroir/ark-qwen4-35b-a3b

## Resumen

Ark-qwen4-35b-a3b es un complemento de enrutamiento de tokens desarrollado por el usuario alvaroir que se monta sobre el modelo congelado Qwen4-35B-A3B-FP8. No modifica los pesos de Qwen: anade diez routers lineales (20.490 parametros en total, un archivo de 83 KB) que puntuan cada bloque de 4 tokens al entrar en la cache KV y conservan solo el 30% de los bloques con mayor puntuacion, ademas del primer bloque, los ultimos 64 tokens y los extremos del prompt. Un kernel Triton atiende directamente sobre la cache compactada.

El problema que resuelve es el coste de memoria de la cache de atencion en contextos largos. Segun las mediciones del autor, la cache de atencion de una secuencia de 128K tokens pasa de 2.640 MB a 793 MB (412 MB con almacenamiento FP8), y en una GPU de 96 GB caben al menos 16 secuencias de 128K en lugar de 4. La calidad se mantiene cercana al original en lectura de contexto largo, recuperacion y matematicas, aunque no acelera la decodificacion de una peticion individual.

La idea del router proviene del articulo Ark (arXiv 2612.06276) y esta version implementa unicamente la seleccion de tokens. Existe un lanzamiento hermano para un modelo menor, alvaroir/ark-qwen3.5-0.8b. El repositorio se publico el 15 de diciembre de 2026 con licencia Apache 2.0 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router lineal de seleccion de tokens sobre transformer hibrido con atencion indexada y capas Gated DeltaNet (10 capas indexadas y 30 capas Gated DeltaNet en el modelo base) |
| Parametros totales | 35B en el modelo base; 20.490 parametros en los routers (83 KB) |
| Parametros activos | No disponible (el modelo base es MoE segun su nomenclatura A3B, pero la cifra exacta no se detalla en la informacion proporcionada) |
| Longitud de contexto | Hasta 256K tokens medidos en las pruebas del autor; 128K en los escenarios de memoria |
| Tipos de cuantizacion | FP8 para los pesos del modelo base y para la cache KV (opcion `kv_fp8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (router.safetensors de 83 KB) mas codigo Python del repositorio; el modelo base en FP8 |

## Arquitectura y entrenamiento

El componente Ark es un router lineal que se instala en cada una de las 10 capas de atencion indexada del Qwen4-35B-A3B-FP8 congelado. Al entrar en la cache KV, cada bloque de 4 tokens recibe una puntuacion; la cache conserva el 30% de bloques con mayor puntuacion, el primer bloque, los ultimos 64 tokens y los extremos del prompt, y elimina el resto de la memoria. Un kernel Triton realiza la atencion sobre la cache compactada. Las 30 capas Gated DeltaNet mantienen un estado fijo de 62 MB por secuencia y no se modifican.

Los pesos de Qwen no se alteran: el repositorio contiene unicamente los routers y el codigo de integracion. Los datasets listados en la model card son THUDM/LongAlign-10k, open-thoughts/OpenThoughts3-1.2M, hotpotqa/hotpot_qa, allenai/tulu-3-sft-mixture y HuggingFaceFW/fineweb-edu; la informacion proporcionada no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable es la compresion de cache KV por enrutamiento de tokens, con opciones de presupuesto minimo (`min_budget=4096`) y fijado de tokens del prompt (`pin_tokens`) para preservar el system prompt y la pregunta.

## Capacidades

- Generacion de texto con el modelo base Qwen4-35B-A3B-FP8, incluido razonamiento con modo thinking (desactivado en las pruebas salvo en matematicas).
- Lectura de contexto largo: evaluado con LongBench-v2 hasta 64K tokens, HotpotQA con preguntas rellenadas a ~32K y recuperacion tipo needle a 8K, 32K y 128K.
- Recuperacion de informacion en documentos largos: needle retrieval con valores UUID y recuperacion dificil con claves parecidas y seguimiento de variables.
- Razonamiento matematico: MATH-500 niveles 1-3 con thinking y expulsion durante la generacion.
- Compresion de cache KV con seleccion de tokens por router lineal y kernel Triton.
- Almacenamiento de cache en FP8 para reducir a la mitad la memoria de la cache.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en memoria limitada: con 128K tokens por secuencia, la cache de atencion baja de 2.640 MB a 793 MB (412 MB en FP8), lo que permite alojar al menos 16 secuencias en una GPU de 96 GB frente a 4 del modelo original.
- Recuperacion de agujas en documentos extensos: el modelo mantiene 100% de acierto en needle retrieval a 8K, 32K y 128K con 72 prompts, adecuado para busqueda de datos concretos en corpus largos.
- Preguntas y respuestas sobre documentos multi-salto: en HotpotQA con preguntas de ~32K tokens, la respuesta gold aparece en la salida en el 80,0% de los casos frente al 76,7% del original (n=60).
- Razonamiento matematico con contexto largo: MATH-500 niveles 1-3 con thinking y expulsion durante la generacion obtuvo 12/12 respuestas correctas en formato `\boxed{}` tanto en el original como con el 30% conservado.
- Evaluacion de calidad en contexto largo: LongBench-v2 con contextos de hasta 64K tokens da 59,9% de precision frente al 60,4% del original (n=182), util para validar pipelines de lectura de documentos.
- Despliegue en una sola GPU de 96 GB: el autor reporta al menos 16 secuencias a 128K (144 tok/s) y al menos 32 a 32K (330 tok/s) con el 30% conservado, frente a 8 secuencias a 32K del original.
- Investigacion sobre compresion de cache KV: el codigo y los routers permiten reproducir los experimentos del articulo Ark y comparar configuraciones de `keep` (0,3 frente a 0,5) y `min_budget`.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA RTX PRO 6000 (96 GB) con transformers, decodificacion greedy y thinking desactivado salvo en matematicas. Se compara el modelo original (sin expulsion) con el 30% de bloques conservados.

| Prueba | Original | 30% conservado |
|---|---|---|
| LongBench-v2, contextos hasta 64K (n = 182) | 60,4% | 59,9% |
| HotpotQA, preguntas a ~32K, respuesta gold en salida (n = 60) | 76,7% | 80,0% |
| Needle retrieval a 8K / 32K / 128K (72 prompts) | 100% | 100% |
| Recuperacion dificil a 8K y 32K (media de 6 celdas) | 86,1 | 83,6 |
| Perplejidad en respuestas de documentos largos (LongAlign) | 4,28 | 4,80 |
| MATH-500 niveles 1-3 con thinking, correctas y en `\boxed{}` (n = 12) | 12/12 | 12/12 |

Con `keep=0.5` la recuperacion dificil sube a 88,2 y la perplejidad de LongAlign baja a 4,62. El autor advierte que las muestras son pequenas (8-12 prompts por celda de recuperacion o matematicas, de modo que un prompt mueve la puntuacion entre 8 y 12,5 puntos) y que las filas de LongBench-v2, HotpotQA y needle se midieron antes de anadir el presupuesto minimo y el fijado de tokens del prompt.

Memoria y rendimiento:

| Metrica | Original | 30% conservado | 30% conservado, FP8 |
|---|---|---|---|
| Cache KV de atencion, una secuencia a 128K | 2.640 MB | 793 MB | 412 MB |
| Cache KV de atencion, una secuencia a 256K | 5.280 MB | 1.585 MB | 823 MB |
| Prefill a 256K (con kernel) | 37,3 s | 28,9 s | 29,8 s |
| Secuencias a 128K en GPU de 96 GB | 4 | al menos 16 (144 tok/s) | al menos 16 (10,9 GB extra) |
| Secuencias a 32K en GPU de 96 GB | 8 | al menos 32 (330 tok/s) | no disponible |

La decodificacion se situa en torno a 90-100 ms por token en ambos modelos; el perfil muestra que el kernel de atencion supone aproximadamente el 1% de ese tiempo y el resto es sobrecarga de Python y de lanzamiento de kernels.

## Requisitos de hardware

- VRAM: unos 70 GB libres, de los cuales los pesos FP8 del modelo base ocupan aproximadamente 60 GB; la cache KV de atencion por secuencia es de 793 MB a 128K (412 MB en FP8) y de 1.585 MB a 256K (823 MB en FP8).
- GPU: el autor midio en una NVIDIA RTX PRO 6000 de 96 GB; se requiere GPU NVIDIA con CUDA y Triton para el kernel rapido.
- En GPU de consumo: no disponible en la informacion proporcionada; el requisito de ~70 GB libres descarta GPUs consumer habituales.
- Despliegue: el codigo vive en el repositorio y se usa mediante `forward_chunked` con transformers; no esta integrado con `model.generate()`, vLLM, SGLang, llama.cpp ni MLX. Sin CUDA y Triton, el kernel cae a una referencia PyTorch lenta. Existe un modo `--tiny` para comprobar el flujo en CPU con un modelo aleatorio pequeno.
- Latencia y throughput: decodificacion de ~90-100 ms por token en ambos modelos; prefill a 256K de 28,9 s con el 30% conservado frente a 37,3 s del original; 144 tok/s con al menos 16 secuencias a 128K y 330 tok/s con al menos 32 secuencias a 32K en una GPU de 96 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alvaroir/ark-qwen4-35b-a3b | 20.490 parametros de router sobre Qwen4-35B-A3B-FP8 | Hasta 256K medidos | LongBench-v2 59,9%; needle 100%; cache 793 MB a 128K | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (original) | 35B (A3B) | Hasta 256K medidos | LongBench-v2 60,4%; needle 100%; cache 2.640 MB a 128K | No disponible en la informacion | Modelo base en Hugging Face |
| alvaroir/ark-qwen3.5-0.8b | No disponible | No disponible | No disponible | No disponible | Lanzamiento hermano en Hugging Face |

La comparativa con otras alternativas de compresion de cache KV no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No integrado con motores de servicio: funciona mediante `forward_chunked` con transformers, no con `model.generate()`, vLLM, SGLang, llama.cpp ni MLX.
- Solo NVIDIA para velocidad: sin CUDA y Triton el kernel cae a una referencia PyTorch lenta.
- Deriva en respuestas de documentos largos: la perplejidad en respuestas de LongAlign es un 12% superior al original con el 30% conservado (8% con el 50%), y las salidas largas greedy difieren mas del original.
- Muestras pequenas en las evaluaciones: 8-12 prompts por celda de recuperacion o matematicas, con variaciones de 8-12,5 puntos por prompt.
- Sin fijado de tokens del prompt, 4 de 12 respuestas matematicas perdieron el formato solicitado; el autor recomienda `pin_tokens` con los primeros 64 y los ultimos 512 tokens del prompt.
- `min_budget=4096` es necesario porque el 30% de un prompt corto resulta insuficiente para hechos densos.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 tiene su propia licencia no detallada aqui; conviene verificarla antes de produccion.
- La model card se corta en la seccion de limitaciones, por lo que puede haber advertencias adicionales no recogidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvaroir/ark-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Lanzamiento hermano: https://huggingface.co/alvaroir/ark-qwen3.5-0.8b
- Articulo Ark: https://arxiv.org/abs/2612.06276
- Datasets citados: https://huggingface.co/datasets/THUDM/LongAlign-10k, https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M, https://huggingface.co/datasets/hotpotqa/hotpot_qa, https://huggingface.co/datasets/allenai/tulu-3-sft-mixture, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
