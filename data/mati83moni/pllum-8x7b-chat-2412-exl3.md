# Mati83moni/PLLuM-8x7B-chat-2412-EXL3

## Resumen
PLLuM-8x7B-chat-2412-EXL3 es la cuantizacion oficial de la comunidad del modelo de chat polaco PLLuM-8x7B-chat-2412, desarrollado por el consorcio PLLuM (Polish Large Language Model) y publicado en Hugging Face bajo CYFRAGOVPL. Se trata de un ajuste en castellano de las instrucciones de la ficha, pero el modelo es de tipo chat especializado en polaco e ingles, con arquitectura Mixture-of-Experts derivada de Mixtral-8x7B-v0.1: aproximadamente 46,7 mil millones de parametros totales con 2 expertos activos por token sobre 8 disponibles.

La relevancia de esta version es practica: el modelo original en BF16 ocupa aproximadamente 87 GiB, lo que impide su uso en GPUs de consumo o en nodos de una sola GPU de 24 GB. Esta cuantizacion EXL3 a 3,5 bits por peso (bpw) reduce el peso a 19,29 GiB y permite ejecutar el modelo en una unica GPU de 24 GB, como una NVIDIA L4 o una RTX 4090, manteniendo una ventana de contexto util de hasta 8.192 tokens con cache KV FP16 y de 16.384 tokens con cache KV de 8 bits.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato EXL3 (safetensors), y esta pensado para generar texto en polaco e ingles, con capacidad de conversacion multi-turno y de razonamiento basico. Su relevancia actual radica en que democratiza el despliegue de un modelo de 47B con arquitectura MoE en hardware modesto mediante ExLlamaV3 y servidores compatibles como TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixtralForCausalLM (Mixture-of-Experts dispersa), transformer decoder con 32 capas, 8 expertos y 2 activos por token |
| Parametros totales | Aproximadamente 46,7 mil millones |
| Parametros activos | 2 expertos de 8 por token; dimension feed-forward de 14.336 por experto |
| Longitud de contexto | 32.768 tokens segun config.json; medido hasta 8.192 con cache FP16 y 16.384 con cache de 8 bits en GPU de 24 GB |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) 3,5 bpw en decodificador y 6,0 bpw en lm_head; embedding, norms y router sin cuantizar a 16 bpw |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (safetensors), 3 archivos, rama 3.5bpw |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Mixtral de transformer decoder con atencion de cabezas compartidas por grupos (GQA): 32 cabezas de atencion con 8 cabezas KV, dimension de embedding de 4.096, 32 capas y RoPE con theta 1.000.000. El bloque de feed-forward es una mezcla dispersa de expertos con 8 expertos por capa y 2 activos por token, con dimension interna de 14.336 por experto. El vocabulario tiene 32.003 tokens y el modelo original se distribuye en BF16. Esta cuantizacion se genero con ExLlamaV3 v1.7.6 sobre una NVIDIA L4 de 24 GB en Google Colab, con calibracion por defecto de 250 filas por 2.048 columnas, y tardo 3 horas y 40 minutos. La estrategia de cuantizacion mantiene los embeddings, las capas de normalizacion y el router de expertos sin cuantizar a 16 bpw, uniformiza atencion y expertos a 3,5 bpw y eleva la cabeza de salida a 6,0 bpw.

La model card no detalla el conjunto de datos de preentrenamiento ni el proceso de alineamiento del modelo base mas alla de su naturaleza de modelo de chat. El SNR de salida por capa del decodificador se situa entre 28,6 y 33,2 dB, y la cabeza lm_head alcanza 46,5 dB, lo que indica una degradacion controlada frente al modelo de referencia. El modelo original pertenece a la familia PLLuM, un conjunto de modelos especializados en polaco desarrollado por un consorcio de instituciones polacas.

## Capacidades
- Generacion de texto en polaco e ingles con estilo de chat.
- Conversacion multi-turno con ventana de contexto efectiva de 8.192 tokens en FP16 o 16.384 tokens con cache KV de 8 bits.
- Razonamiento y respuesta a preguntas en polaco, evaluado mediante tareas como Belebele, ARC-Challenge, Global PIQA e INCLUDE.
- Comprension lectora y conocimiento general en polish.
- Capacidades multilingues limitadas a polaco e ingles.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso
- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8.192 tokens en una sola GPU de 24 GB, suficiente para incorporar historial de cliente y politicas de empresa sin segmentar la conversacion.
- Asistentes virtuales para administracion publica polaca: al estar desarrollado por un consorcio polaco y bajo licencia Apache 2.0, puede integrarse en servicios publicos de informacion sin restricciones comerciales, usando su conocimiento del idioma y de terminologia institucional.
- Generacion de resumenes y redaccion de documentos en polaco: la ventana de contexto de 8.192 tokens permite resumir articulos, actas o informes administrativos de varias miles de palabras, con salida coherente y en el idioma nativo.
- Traduccion bidireccional polaco-ingles: el modelo soporta ambos idiomas y puede emplearse para traduccion de correos, documentacion tecnica y contenidos web, con la ventaja de ejecutarse en hardware de gama media.
- Clasificacion y extraccion de informacion de documentos: puede procesar texto polaco extenso y extraer entidades, resumenes estructurados o respuestas a preguntas concretas, integrerandose en pipeline de procesamiento documental.
- Prototipado e investigacion de modelos MoE: al ser una cuantizacion moderna en formato EXL3, sirve para estudiantes e investigadores que quieran reproducir experimentos con un modelo de 47B y arquitectura Mixtral en GPUs de 24 GB usando ExLlamaV3 y TabbyAPI.
- Evaluacion de tecnicas de cuantizacion: los datos publicados de SNR y de rendimiento por contexto permiten emplear este modelo como referencia para comparar cuantizaciones a 3,5 bpw en modelos MoE.

## Benchmarks y rendimiento
Los resultados declarados por el autor fueron obtenidos en el modelo cuantizado a 3,5 bpw sobre una NVIDIA L4 y evaluados con lm-eval 0.4.13 en modo 0-shot. No tienen verificacion externa.

| Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|
| Comprension lectora (polaco) | Belebele (pol_Latn) | accuracy 0-shot | 75,67 |
| Razonamiento cientifico (polaco) | ARC-Challenge (pl, MT) | accuracy 0-shot | 46,16 |
| Sentido comun (polaco) | Global PIQA (pol_latn) | accuracy 0-shot | 73,00 |
| Conocimiento cultural (polaco) | INCLUDE (Polish) | accuracy 0-shot | 57,85 |

No se han publicado resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM en inferencia: 19,81 GiB de peso mas cache KV con contexto de 2.048 tokens en FP16; 20,55 GiB con 8.192 tokens en FP16; 20,62 GiB con 16.384 tokens y cache KV de 8 bits.
- VRAM pico medida en NVIDIA L4 (24 GB, 22,0 GiB utilizables por CUDA): 20,39 GiB a 2.048 tokens, 21,13 GiB a 8.192 tokens en FP16 y 21,21 GiB a 16.384 tokens con KV de 8 bits.
- GPU recomendadas: NVIDIA L4 de 24 GB, RTX 4090 de 24 GB, RTX 3090 de 24 GB; en general cualquier GPU con al menos 22 GiB utilizables. No cabe en GPUs de 16 GB ni en tarjetas inferiores con esta cuantizacion.
- Opciones de despliegue: ExLlamaV3 (libreria exllamav3), TabbyAPI como servidor, y cualquier frontend compatible con el formato EXL3. No es compatible con llama.cpp, Ollama ni TGI en este formato.
- Latencia y rendimiento estimados: no disponibles en la informacion proporcionada. El modelo fue medido con batch size 1 en una NVIDIA L4.
- La rama con los pesos es la rama 3.5bpw, no la rama main; es necesario descargarla explicitamente con la revision indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PLLuM-8x7B-chat-2412-EXL3 (este) | ~46,7B (2 activos) | 32.768 (16.384 util con KV 8 bits) | Apache 2.0 | EXL3 3,5 bpw | Cuantizacion de la comunidad de un modelo polaco, 19,29 GiB |
| CYFRAGOVPL/PLLuM-8x7B-chat-2412 | ~46,7B (2 activos) | 32.768 | Apache 2.0 | BF16 | Modelo original, aproximadamente 87 GiB en BF16 |
| Mixtral-8x7B-v0.1 | ~46,7B (2 activos) | 32.768 | Apache 2.0 | BF16 | Modelo base de PLLuM; no especializado en polaco ni chat |

No se dispone de datos comparativos de rendimiento frente a estos modelos en tareas de polaco en la informacion disponible.

## Limitaciones y advertencias
- La cuantizacion a 3,5 bpw introduce degradacion de precision frente al modelo original en BF16; el autor informa de SNR de capa entre 28,6 y 33,2 dB, pero no se ha evaluado la perdida de calidad de forma exhaustiva.
- El modelo esta optimizado para polaco e ingles; su rendimiento en otros idiomas no ha sido documentado y probablemente sea inferior.
- Riesgo de alucinacion en tareas de conocimiento factual, especialmente con contextos largos o preguntas fuera del dominio de entrenamiento.
- No soporta tool calling, vision ni agentes multi-paso segun la informacion disponible, lo que limita su uso como orquestador en pipeline automatizados.
- La ventana de 32.768 tokens no cabe en GPUs de 24 GB en FP16; en la practica hay que limitarse a 8.192 tokens, o a 16.384 con cache KV de 8 bits, lo que puede introducir degradacion adicional en contexto muy largo.
- Los benchmarks declarados por el autor no estan verificados externamente y fueron medidos unicamente en la cuantizacion 3,5 bpw sobre una L4, por lo que no son directamente comparables con otros modelos o cuantizaciones.
- El formato EXL3 exige usar ExLlamaV3 o TabbyAPI; no es compatible con ecosistemas como llama.cpp, Ollama, vLLM o TGI, lo que restringe su integracion en infraestructuras existentes.
- La rama de pesos activa es 3.5bpw y no main; descargar la rama por defecto puede dar lugar a un uso incorrecto.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base y del consorcio PLLuM por si se aplican requisitos adicionales.
- Aunque la arquitectura declara 32.768 tokens de contexto, solo se han medido hasta 16.384 en hardware de 24 GB; la estabilidad del modelo a 32.768 tokens no esta validada.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Mati83moni/PLLuM-8x7B-chat-2412-EXL3
- Rama de pesos 3.5bpw: https://huggingface.co/Mati83moni/PLLuM-8x7B-chat-2412-EXL3/tree/3.5bpw
- Modelo base: https://huggingface.co/CYFRAGOVPL/PLLuM-8x7B-chat-2412
- Discusion asociada a la peticion de cuantizacion: https://huggingface.co/CYFRAGOVPL/PLLuM-8x7B-chat-2412/discussions/1
- Modelo base original: https://huggingface.co/mistralai/Mixtral-8x7B-v0.1
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Paper referenciado (arXiv 2511.03823): https://arxiv.org/abs/2511.03823
