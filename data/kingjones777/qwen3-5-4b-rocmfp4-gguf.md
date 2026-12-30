# kingjones777/Qwen3.5-4B-ROCmFP4-GGUF

## Resumen

Qwen3.5-4B-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Qwen3.5-4B de Qwen, publicada por el usuario kingjones777 y optimizada especificamente para AMD Strix Halo (gfx1151), la arquitectura integrada en el Ryzen AI Max+ 395 con hasta 128 GB de memoria unificada. El modelo base es un post-entrenado de la familia Qwen3.5 con 4.205.751.296 parametros, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y con una ventana de contexto configurable de hasta 131.072 tokens en el motor de referencia.

El problema que resuelve es la inferencia eficiente de un modelo multimodal de ~4B en hardware AMD sin GPU discreta de gran VRAM, mediante formatos de cuantizacion propietarios (ROCmFP4 y ROCmFPX) desarrollados para GPUs AMD, con 4,5 bits por peso y dos escalas por cada 32 pesos. La relevancia actual radica en las cifras de rendimiento publicadas: hasta 4.060 tok/s de procesamiento de prompt y 256 tok/s de generacion en Strix Halo con el motor Super Roc 0.28.1, junto con una fidelidad del 92,3 % al 95,5 % en la prediccion del siguiente token respecto al modelo original en precision completa.

La coleccion incluye tres variantes principales nuevas (LEAN, FAST y COHERENT) y cuatro cuantizaciones anteriores (Q4_0 ROCMFP4 COHERENT, Q6_0 ROCMFPX AGENT, Q8_0 ROCMFPX y Q8_0 ROCMFPX AGENT), ademas del proyector multimodal `mmproj-BF16.gguf`. Es importante senalar que estos ficheros requieren un build de llama.cpp con soporte ROCmFPX o el motor Super Roc; no cargan en llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas recurrentes; arquitectura exacta no disponible |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens (configurable via `--context` en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits), ROCmFPX 6-bit (6,5 bits), ROCmFPX 8-bit (8,25 bits), Q4_0, Q6_K, Q8_0; mezclas de 4/6 y 6/8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen3.5-4B mas alla de referenciar que proviene de Qwen3.5-4B-Base y que fue post-entrenado por Qwen. La presencia de "recurrent layers" en la tabla de precision indica una arquitectura hibrida con componentes recurrentes ademas de atencion, aunque el autor no especifica el numero de capas, dimensiones ni el mecanismo exacto. Tampoco se documentan los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que estos datos deben consultarse en la model card de Qwen/Qwen3.5-4B.

El trabajo tecnico del publicador se centra en la cuantizacion: los formatos ROCmFP4 y ROCmFPX estan disenados para GPUs AMD, con 4,5 bits por peso y dos escalas por cada 32 pesos en el caso de ROCmFP4. Las normas y escalas se mantienen en FP32. Cada fichero se genera a partir de los pesos BF16 publicados por Qwen en el Hub, sin reconversion adicional, y se verifica individualmente en hardware real. Las tres variantes nuevas emplean una estrategia de mezcla por capas: LEAN usa ROCmFP4 en capas feed-forward, atencion y recurrentes; FAST anade ROCmFPX de 8 bits en feed-forward y atencion; COHERENT ajusta la mezcla para maximizar la coincidencia con el modelo original. El autor incluye un drafter externo (DFlash2 de oneiron-dev) para decodificacion especulativa en el motor Super Roc.

## Capacidades

- Generacion de texto conversacional multirrondo.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento y generacion de codigo: la model card mide tareas de programacion y textos de codigo de hasta 46.000 tokens.
- Modo de pensamiento (thinking mode) presente en el modelo base, aunque las mediciones publicadas se realizaron con thinking desactivado.
- Contexto largo de hasta 131.072 tokens en el motor de referencia.
- Soporte de chat conversacional (`conversational` en los tags).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Tool calling y uso de agentes: no confirmado en la informacion disponible, aunque uno de los ficheros se denomina AGENT.
- Capacidades multilingues: no disponibles; no se enumeran idiomas soportados.

## Casos de uso

- Inferencia multimodal local en Strix Halo: ejecucion de un modelo imagen-texto de 4B completamente en memoria unificada de un Ryzen AI Max+ 395, sin GPU discreta, usando la variante LEAN (2,4 GB) para cargas con restricciones de memoria.
- Procesamiento de documentos largos con imagenes: la ventana de hasta 131.072 tokens permite analizar contratos, informes o articulos extensos acompanados de figuras y tablas, con la variante COHERENT cuando prima la fidelidad al modelo original.
- Asistente de codigo en estacion de trabajo AMD: los benchmarks del autor muestran mayor velocidad en codigo que en prosa (hasta 117,4 tok/s de generacion en FAST con prompt de 4K), adecuado para autocompletado y revision de codigo en IDE.
- Servicio de chat local con Super Roc: el servidor `superroc serve` expone un endpoint compatible con clientes tipo OpenAI en 127.0.0.1:8080, util para prototipado de aplicaciones conversacionales sin coste de API.
- Evaluacion de cuantizaciones para investigacion: las metricas de coincidencia del siguiente token (89,4 % a 95,5 %) permiten estudiar el compromiso entre tamano, velocidad y fidelidad en formatos de 4 a 8 bits.
- Clasificacion y resumen de imagenes en entornos con memoria unificada: el proyector BF16 de 0,68 GB habilita tareas de vision junto con el LLM en el mismo chip, con throughput de prompt superior a 2.600 tok/s incluso con prompts de 32K.
- Despliegue de agentes conversacionales con decodificacion especulativa: la integracion del drafter DFlash2 reduce la latencia de generacion en el motor Super Roc, aunque la capacidad de tool calling no esta confirmada.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones de velocidad y fidelidad en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de rendimiento, unos 140 W bajo carga, thinking desactivado, temperatura 0, una peticion a la vez, cache de prompt vacia y 128 tokens generados.

| Variante | Tamano | Prompt max. (tok/s) | Generacion max. (tok/s) | Coincidencia con original |
|---|---:|---:|---:|---:|
| LEAN (ROCmFP4-w3) | 2,4 GB | 4.060 | 256 | 92,3 % |
| FAST (ROCmFP5-w3) | 2,7 GB | 3.675 | 226 | 94,2 % |
| COHERENT (ROCmFP5-w3) | 2,9 GB | 3.599 | 194,0 | 95,5 % |
| Q4_0 ROCMFP4 COHERENT (anterior) | 2,53 GB | no disponible | no disponible | 89,4 % |

Detalle por tipo de texto (prompt / generacion en tok/s):

| Variante | Prosa 4K | Codigo 4K | Prosa 32K | Codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 4.037 / 83,5 | 4.060 / 111,0 | 3.118 / 73,4 | 2.910 / 92,5 |
| FAST | 3.669 / 91,7 | 3.675 / 117,4 | 2.899 / 71,6 | 2.667 / 88,9 |
| COHERENT | 3.599 / 79,3 | 3.566 / 108,4 | 2.834 / 70,8 | 2.613 / 95,1 |

Las cifras "hasta" corresponden a la mejor velocidad medida entre estos textos y tres tareas de programacion. La coincidencia con el original se calcula sobre 10.341 posiciones de prosa en ingles, codigo y chats. Los ficheros anteriores con Super Roc 0.20.0 registraron 2.077,3 tok/s de procesamiento de prompt y 63,7 tok/s de generacion (64,5 tok/s en codigo).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: entrenamiento no aplica; para inferencia, los ficheros pesan entre 2,4 GB (LEAN) y 4,42 GB (Q8_0 ROCMFPX AGENT), a lo que se suma el proyector multimodal de 0,68 GB y la cache KV segun contexto. Con 131.072 tokens de contexto el consumo de cache es sustancial; el autor recomienda reducir `--context` para ahorrar memoria.
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 con 128 GB de memoria unificada, es la plataforma medida y optimizada.
- Otras GPU AMD: build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Sin cifras de rendimiento publicadas.
- NVIDIA/consumer GPU: no disponible; los ficheros requieren un build de llama.cpp con soporte ROCmFPX o el motor Super Roc y no cargan en llama.cpp estandar, Ollama ni LM Studio.
- Despliegue: motor Super Roc 0.28.1 o superior (comando `superroc serve`), o fork llama.cpp ROCmFPX. Requiere descargar tambien el fichero `.recipe.json` de la variante y, para decodificacion especulativa, el drafter `qwen3.5-4b-dflash2-Q4_K_M.gguf` de oneiron-dev.
- Latencia y throughput: hasta 4.060 tok/s de prompt y 256 tok/s de generacion en LEAN; 2.613 a 3.118 tok/s de prompt y 70,8 a 95,1 tok/s de generacion con prompts de 32K segun variante y tipo de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-ROCmFP4-GGUF (LEAN/FAST/COHERENT) | 4,21B | hasta 131.072 | 4.060 tok/s prompt, 256 tok/s gen. (Strix Halo) | apache-2.0 | GGUF, solo motor Super Roc / llama.cpp ROCmFPX |
| Qwen/Qwen3.5-4B (original) | 4,21B | no disponible en esta ficha | referencia de fidelidad al 100 % | apache-2.0 | Pesos completos en Hugging Face |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible | apache-2.0 | Pesos base en Hugging Face |
| oneiron-dev/Qwen3.5-4B-DFlash2-GGUF (drafter) | no disponible | no disponible | no disponible | no disponible | GGUF, usado junto al modelo |
| Otras cuantizaciones del mismo modelo (Q8_0 ROCMFPX, 4,42 GB) | 4,21B | hasta 131.072 | no disponible | apache-2.0 | GGUF en este mismo repo |

No se dispone de datos de benchmarks estandar para comparar el rendimiento de tarea frente a alternativas de 4B de otros fabricantes.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio; requieren Super Roc 0.28.1 o el fork llama.cpp ROCmFPX.
- Rendimiento medido exclusivamente en Strix Halo (gfx1151); las cifras para otras GPU AMD son preview sin datos publicados y no hay datos para NVIDIA.
- La fidelidad al modelo original es del 92,3 % (LEAN) a 95,5 % (COHERENT) en la prediccion del siguiente token; existe degradacion respecto al modelo en precision completa.
- El modelo base es de 4B parametros, por lo que cabe esperar mayor riesgo de alucinacion que en modelos de mayor tamano; no hay datos de evaluacion publicados en esta ficha.
- No se documentan sesgos conocidos del modelo base.
- Idiomas soportados no disponibles; las mediciones del publicador se realizaron con prosa y codigo en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; conviene revisar los terminos del modelo original Qwen3.5-4B.
- El contexto maximo de 131.072 tokens depende de la memoria disponible; en 128 GB el autor indica que sin `--context` el servidor elige la longitud maxima que quepa.
- El repositorio ocupa 24,0 GB por incluir todas las variantes; descargar solo los ficheros necesarios.
- Los tipos de tensor ROCmFP4 y ROCmFPX no son reconocidos por el Hub, por lo que la etiqueta oficial de la pagina puede mostrar un valor distinto al real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-ROCmFP4-GGUF
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base preentrenado Qwen/Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Drafter DFlash2 para Qwen3.5 4B: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Motor Super Roc (release 0.28.1): https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Build preview para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Prompts de evaluacion Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
