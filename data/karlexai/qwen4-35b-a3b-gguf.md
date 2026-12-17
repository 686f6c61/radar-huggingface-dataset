# KarLexAI/Qwen4-35B-A3B-GGUF

## Resumen

KarLexAI/Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones de baja precision en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de Qwen con 35.000 millones de parametros totales, 3.000 millones activos por token y una tabla de embeddings n-gram de 20.000 millones de parametros adicional. El paquete incluye cuatro ficheros entre 19,29 GB y 25,68 GB, disenados para ejecutarse en llama.cpp estandar sin parches.

La particularidad tecnica de esta cuantizacion es que almacena la tabla n-gram (`per_layer_token_embd`) a 2,25 bits (tipo estandar `Q2_0`) en lugar de los 4,5 bits habituales en las cuantizaciones de baja precision de este modelo, liberando unos 5,8 GB de espacio que se reinvierten en los expertos. El resultado son ficheros mas pequenos con menor divergencia KL que los de Unsloth del mismo tamano de fichero, aunque con una parte en GPU mayor.

Es relevante porque permite ejecutar un modelo MoE de 35B con capacidad de vision y razonamiento en GPUs de consumo de 24 GB o en configuraciones de 16 GB con cuantizacion agresiva, manteniendo una precision cercana al BF16 en tareas de texto, tool calling y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla de embeddings n-gram (`per_layer_token_embd`) |
| Parametros totales | 55.518.065.792 (~55,5B, incluyendo tabla n-gram de ~20B); 35B MoE sin contar la tabla n-gram |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_S, IQ2_M (mezcla de tipos de tensor estandar; tabla n-gram en Q2_0 a 2,25 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 90,9 GB |
| Descargas | 45.214 |
| Likes | 14 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35.000 millones de parametros totales y 3.000 millones activos por token, al que se anade una tabla de embeddings n-gram de 20.000 millones de parametros (`per_layer_token_embd`). La cuantizacion KLX mantiene los expertos en tipos de tensor de mayor precision (equivalentes a UD-IQ2_S hasta UD-IQ4_XS segun el fichero) mientras comprime la tabla n-gram a 2,25 bits con el tipo estandar Q2_0, que llama.cpp mapea en memoria desde disco en lugar de cargarla en GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card no documenta innovaciones de decodificacion especulativa ni atencion lineal; el unico elemento diferencial es la estrategia de asignacion de bits entre la tabla n-gram y los expertos. Los ficheros estan verificados con llama.cpp estandar sin modificaciones y soportan texto e imagenes.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think).
- Capacidad de vision: pipeline `image-text-to-text`, con puntuaciones de vision evaluadas en la model card (83,3 a 86,4 segun fichero, frente a 86,0 del BF16).
- Tool calling / function calling: puntuaciones de 86,0 a 87,8, cercanas al 87,2 del BF16.
- Contexto largo: puntuaciones de 95,3 a 98,7 frente a 97,3 del BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistente conversacional local con vision: el modelo acepta imagenes y texto, por lo que puede usarse en aplicaciones de escritorio que describan capturas, documentos escaneados o fotos, ejecutandose en una GPU de 24 GB con el fichero IQ2_S (18,59 GB de pesos en GPU mas cache KV).
- Agentes con tool calling en produccion: las puntuaciones de tool calling (86,0-87,8) son practicamente equivalentes al BF16 (87,2), lo que permite integrarlo en pipelines de agentes que invocan APIs y funciones sin degradacion apreciable.
- Procesamiento de documentos largos: la puntuacion de contexto largo (hasta 98,7 en IQ1_M frente a 97,3 del BF16) lo hace adecuado para resumen y extraccion sobre documentos extensos, siempre que la longitud de contexto del modelo base lo permita.
- Razonamiento en modo thinking para tareas de analisis: el modelo soporta etiquetas think, util para generar cadenas de razonamiento en entornos con presupuesto de VRAM limitado.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: el fichero IQ1_S (13,25 GB en GPU) permite ejecutar un MoE de 35B en GPUs consumer de 16 GB, con una perdida de precision inferior a 1 punto de accuracy frente al BF16 segun la model card.
- Generacion de codigo con caveats: los ficheros mayores tienen peor KLD en texto de codigo (0,088 y 0,083 frente a 0,069 y 0,059 de Unsloth) y menor CRUXEval-O (93,3 y 93,0 frente a 96,3 y 95,7), por lo que es menos recomendable para tareas intensivas de codigo que las alternativas de Unsloth del mismo tamano.
- Evaluacion comparativa de cuantizaciones: util como referencia para investigadores que miden el impacto de la asignacion de bits entre tabla n-gram y expertos en modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (ejecutados con la misma configuracion, una H100 por fichero, BF16 en dos):

| Fichero | Tamano | Sin tabla n-gram | KLD medio (11 sets) | Accuracy | Tool calling | Contexto largo | Vision |
|---|---|---|---|---|---|---|---|
| BF16 | 111,09 GB | 70,13 GB | 0 | 92,8 | 87,2 | 97,3 | 86,0 |
| KLX-IQ1_S | 19,29 GB | 13,53 GB | 0,185 | 92,0 | 86,8 | 95,3 | 83,3 |
| KLX-IQ1_M | 20,37 GB | 14,61 GB | 0,154 | 91,9 | 87,8 | 98,7 | 85,2 |
| KLX-IQ2_S | 24,63 GB | 18,87 GB | 0,088 | 91,0 | 86,0 | 98,0 | 84,8 |
| KLX-IQ2_M | 25,68 GB | 19,92 GB | 0,078 | 90,9 | 87,2 | 96,7 | 86,4 |
| UD-IQ1_S | 21,27 GB | 9,75 GB | 0,265 | 86,3 | 85,2 | 92,0 | 87,7 |
| UD-IQ1_M | 22,35 GB | 10,83 GB | 0,218 | 88,9 | 88,0 | 98,0 | 87,2 |
| UD-IQ2_XXS | 23,40 GB | 11,88 GB | 0,169 | 89,8 | 86,8 | 97,3 | 87,2 |
| UD-IQ2_XS | 24,47 GB | 12,95 GB | 0,140 | 90,7 | 87,8 | 94,7 | 88,0 |
| UD-IQ2_S | 25,54 GB | 14,02 GB | 0,111 | 91,6 | 88,5 | 95,3 | 87,6 |
| UD-IQ2_M | 26,61 GB | 15,09 GB | 0,093 | 92,5 | 86,0 | 97,3 | 87,7 |

El autor advierte que las diferencias de unos 3 puntos o menos en accuracy, tool calling, contexto largo y vision estan dentro del ruido de ejecucion (intervalos de confianza del 95% de ±2 a ±5 puntos). Las diferencias claras estan en los tamanos mas pequenos: KLX-IQ1_S e IQ1_M pierden menos de 1 punto de accuracy frente al BF16, mientras que UD-IQ1_S pierde 6,4 y UD-IQ1_M pierde 3,8. En codigo, los dos ficheros mayores de KLX estan mas lejos del BF16 que los de Unsloth del mismo tamano (KLD en texto de codigo 0,088 y 0,083 frente a 0,069 y 0,059) y obtienen menor CRUXEval-O (93,3 y 93,0 frente a 96,3 y 95,7).

## Requisitos de hardware

- VRAM para pesos en GPU (con `-ngl 99`): 13,25 GB (IQ1_S), 14,32 GB (IQ1_M), 18,59 GB (IQ2_S), 19,64 GB (IQ2_M). A esto hay que sumar la cache KV.
- La tabla n-gram se mapea en memoria desde disco en llama.cpp y no ocupa VRAM; puede permanecer en SSD.
- GPUs recomendadas: H100 para evaluacion (usada por el autor); cabe en RTX 4090 (24 GB) con IQ1_S, IQ1_M, IQ2_S e IQ2_M anadiendo cache KV moderada; IQ1_S e IQ1_M caben en GPUs de 16 GB.
- Despliegue: llama.cpp estandar (sin parches, segun el autor); formato GGUF compatible con Ollama y otros runtimes basados en llama.cpp. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / accuracy (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KarLexAI Qwen4-35B-A3B KLX-IQ2_S | 35B MoE + 20B tabla n-gram | No disponible | KLD 0,088; accuracy 91,0 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B UD-IQ2_S | 35B MoE + 20B tabla n-gram | No disponible | KLD 0,111; accuracy 91,6 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B UD-IQ2_M | 35B MoE + 20B tabla n-gram | No disponible | KLD 0,093; accuracy 92,5 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B BF16 (base) | 55,5B totales | No disponible | KLD 0; accuracy 92,8 | Apache 2.0 | Pesos completos en HF |

La ventaja de KLX es el tamano de descarga y disco (unos 5,8 GB menos de tabla n-gram) con menor KLD a igual tamano de fichero. La desventaja es que, comparado por tamano sin la tabla n-gram (lo que cuenta para VRAM), los ficheros de Unsloth son mas pequenos para un KLD dado: UD-IQ2_XXS ocupa 11,88 GB con KLD 0,169 frente a 13,53 GB y 0,185 de KLX-IQ1_S.

## Limitaciones y advertencias

- En tareas de codigo, los ficheros mayores de KLX son peores que los de Unsloth del mismo tamano (KLD 0,088 y 0,083 frente a 0,069 y 0,059; CRUXEval-O 93,3 y 93,0 frente a 96,3 y 95,7).
- La parte en GPU de estos ficheros es mayor que la de los ficheros de Unsloth del mismo tamano, porque los expertos son mas grandes; para VRAM cuenta el tamano sin la tabla n-gram.
- Las cuantizaciones de 1-2 bits introducen divergencia respecto al BF16; el autor recomienda tratar diferencias de hasta 3 puntos como ruido.
- La tabla n-gram se lee desde disco bajo demanda; con almacenamiento lento puede afectar la latencia.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico de esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia.
- La model card no documenta la longitud de contexto del modelo base ni requisitos de hardware medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth para comparacion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Ficheros: Qwen4-35B-A3B-KLX-IQ1_S.gguf, Qwen4-35B-A3B-KLX-IQ1_M.gguf, Qwen4-35B-A3B-KLX-IQ2_S.gguf, Qwen4-35B-A3B-KLX-IQ2_M.gguf (en la rama main del repositorio)
