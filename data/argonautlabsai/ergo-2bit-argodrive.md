# argonautlabsai/Ergo-2bit-Argodrive

## Resumen

Ergo 2-bit (Argodrive layout) es una requantizacion derivada de Amazon-FMR/Ergo, el modelo MoE de Amazon publicado originalmente en MXFP4 (4 bits). El autor, argonautlabsai, no tiene relacion con Amazon: se trata de una re-cuantizacion selectiva en la que los expertos enrutados menos utilizados durante la calibracion se comprimen a unos 2 bits mediante una matriz de importancia (imatrix), mientras que los expertos mas usados y todos los tensores no-expertos conservan exactamente los bytes del release original.

El modelo base Ergo es un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parametros totales. El repositorio de esta variante contiene 23.219.175.168 parametros en safetensors, pero esa cifra solo cubre los tensores no-expertos; los ficheros de expertos en el directorio `experts/` completan el modelo de 1,1 billones. La compresion reduce el tamano de 583 GiB a 390,9 GiB y mejora el throughput al leer menos bytes por token.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion selectiva basada en importancia de enrutamiento; por otro, advierte de una restriccion critica de despliegue: el layout de expertos no es GGUF, por lo que llama.cpp, vLLM y transformers no pueden cargarlo. Solo funciona con el motor Argodrive DS4 (CUDA en NVIDIA, Metal en Apple silicon con 128 GB). El modelo esta pensado unicamente para generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Amazon-FMR/Ergo |
| Parametros totales | 1,1 billones (23.219.175.168 en safetensors, solo tensores no-expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos mas usados y tensores no-expertos, bytes originales); IQ2_XXS en up y Q2_K en down para expertos re-cuantizados a ~2 bits |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors con layout de expertos propio de Argodrive DS4 (no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 1,1 billones de parametros totales. El release original de Amazon distribuye 16.128 expertos enrutados en MXFP4, de 34 MiB cada uno. Esta variante mantiene 3.226 expertos en MXFP4 tal como se publicaron y re-cuantiza 12.902 a aproximadamente 2 bits (18,75 MiB cada uno), usando IQ2_XXS para las proyecciones up y Q2_K para las down, guiado por una matriz de importancia calculada sobre el uso de enrutamiento. Todo lo que no es experto enrutado (atencion, expertos compartidos, routers, normas, embedding y cabeza de salida) conserva los bytes exactos del release.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada; esos datos corresponden al modelo base Amazon-FMR/Ergo. La innovacion tecnica destacable es la cuantizacion selectiva por importancia: en lugar de comprimir todos los expertos por igual, se preservan en 4 bits los mas utilizados y se degradan los menos usados, lo que reduce el tamano un 33 % con una perdida de calidad medida y acotada. El modelo no incorpora decodificacion especulativa ni atencion lineal segun la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de prosa en ingles.
- Razonamiento de varios pasos y uso de herramientas en agentes, segun los prompts de calibracion empleados (revision de codigo, uso de herramientas de agente).
- Tareas de codigo, matematicas, ciencia y traduccion, presentes en el conjunto de evaluacion del autor.
- Manejo de contexto largo, segun los prompts de evaluacion que incluyen contexto extenso.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- No se documentan capacidades de vision ni de audio.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Revision de codigo automatizada: el modelo puede analizar diffs y sugerir correcciones en pipelines de integracion continua, aprovechando su rendimiento en tareas de codigo y su capacidad de contexto largo.
- Agentes con uso de herramientas: al soportar tool calling en escenarios de agente, puede encadenar llamadas a funciones en flujos multi-paso, por ejemplo para consultar APIs y sintetizar resultados.
- Generacion de prosa y documentacion tecnica: adecuado para redactar textos largos en ingles, con perplexity de prosa plana de 5,183 en esta variante frente a 4,904 del release.
- Traduccion asistida: el conjunto de evaluacion incluye tareas de traduccion y el modelo mantiene respuestas cercanas al release en esas pruebas.
- Razonamiento matematico y cientifico: util para resolver problemas de matematicas y ciencia en entornos con hardware de gama alta, dado que el modelo requiere 391 GiB de almacenamiento y un motor especifico.
- Despliegue en estaciones de trabajo con multiples GPU: con dos RTX PRO 6000 Blackwell (96 GB cada una) genera 11,3 tok/s en arranque en frio y 13,0 tok/s en repeticion, lo que permite prototipado local de asistentes conversacionales.
- Experimentacion en Apple silicon de 128 GB: un MacBook Pro M5 Max con almacenamiento NVMe externo alcanza 3,1 tok/s en frio y 3,3 tok/s repetido, viable para pruebas y demos.

## Benchmarks y rendimiento

Calidad frente al release, medida con el mismo motor sobre prompts no vistos por la calibracion (11.506 posiciones de transcripciones de chat y 933 tokens de prosa en ingles):

| Variante | Tamano | Perplexity prosa plana | KL respecto al release | Mismo token mas probable |
|---|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4, release) | 583,0 GiB | 4,904 | 0 | 100 % |
| Cambio minimo (un experto raro en 2 bits) | 583,0 GiB | 4,903 | 0,028 | 97,0 % |
| Todos los expertos enrutados en 2 bits | 342,8 GiB | 5,354 (+9,2 %) | 0,232 | 87,8 % |
| 10 % mas usado como release | 366,8 GiB | 5,276 (+7,6 %) | 0,173 | 89,1 % |
| 20 % mas usado como release (este repo) | 390,9 GiB | 5,183 (+5,7 %) | 0,158 | 89,4 % |
| 30 % mas usado como release | 414,9 GiB | 5,145 (+4,9 %) | 0,139 | 90,7 % |

Sobre todas las posiciones, el KL de esta variante es 0,187 y el token mas probable coincide en el 88,7 % de los casos.

Prueba de continuacion alojada del proyecto ds4 (112 prompts, 2.591 tokens de respuesta):

| Variante | Tamano | Perplexity de respuesta (modelo alojado: 1,040) | Mismo primer token que el modelo alojado |
|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4), motor propio | 583,0 GiB | 1,058 | 98,7 % |
| Este repositorio, motor propio | 390,9 GiB | 1,140 | 96,7 % |
| GGUF 2-bit del proyecto ds4, su motor | 343 GiB | 1,292 | 93,7 % |

Throughput medido: 11,3 tok/s en frio y 13,0 tok/s repetido en dos RTX PRO 6000 Blackwell Max-Q; 3,1 tok/s en frio y 3,3 tok/s repetido en un MacBook Pro M5 Max de 128 GB.

## Requisitos de hardware

- Almacenamiento: 390,9 GiB para los pesos, mas 17 GiB adicionales en un NVMe rapido para el script de descarga.
- VRAM/RAM unificada: el modelo no cabe en GPU consumer; requiere 128 GB en Apple silicon o varias GPU profesionales con memoria agregada suficiente.
- GPU recomendadas: dos NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB cada una) segun las cifras publicadas; no se documentan otras configuraciones.
- Apple silicon: MacBook Pro M5 Max con 128 GB y almacenamiento NVMe externo por Thunderbolt 5.
- Opciones de despliegue: exclusivamente el motor Argodrive DS4 (CUDA en NVIDIA, Metal en Apple silicon). No es compatible con llama.cpp, vLLM, TGI, Ollama ni transformers.
- Latencia y throughput: 11,3-13,0 tok/s en la configuracion CUDA de referencia; 3,1-3,3 tok/s en la configuracion Apple de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato y motores |
|---|---|---|---|---|---|
| Ergo 2-bit (Argodrive) | 1,1 B totales | no disponible | MXFP4 + IQ2_XXS/Q2_K selectivo | amazon-ergo-open-weight-license | safetensors con layout Argodrive; solo motor DS4 |
| Amazon-FMR/Ergo (release) | 1,1 B totales | no disponible | MXFP4 | amazon-ergo-open-weight-license | formato de Amazon; motores no disponibles en la informacion |
| GGUF 2-bit de Ergo (proyecto ds4) | 1,1 B totales | no disponible | IQ2_XXS/Q2_K en todos los expertos | amazon-ergo-open-weight-license | GGUF; motor propio del proyecto ds4 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento de Amazon: es una re-cuantizacion no oficial y los creditos del modelo corresponden a Amazon.
- El layout de expertos no es GGUF: llama.cpp, vLLM y transformers no pueden cargarlo; solo funciona con el motor Argodrive DS4.
- El recuento de 23B parametros de Hugging Face solo cubre los tensores no-expertos; el modelo completo es de 1,1 billones.
- Perdida de calidad medible: perplexity de prosa +5,7 % y KL de 0,158 respecto al release; el token mas probable coincide en el 89,4 % de las posiciones de escritura.
- Se observo una palabra suelta en otro alfabeto durante el razonamiento previo a un relato corto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de sesgo.
- Soporte unicamente de ingles; no se declaran otros idiomas.
- Licencia amazon-ergo-open-weight-license (other): es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Requiere hardware de gama muy alta (varias GPU de 96 GB o Apple silicon de 128 GB) y almacenamiento NVMe rapido de casi 400 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/argonautlabsai/Ergo-2bit-Argodrive
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio del motor Argodrive DS4: https://github.com/argonautlabsai/argodrive-ds4-kimi-k3.1
- Guia de inicio rapido de Ergo: https://github.com/argonautlabsai/argodrive-ds4-kimi-k3.1/blob/main/tools/ergo/README.md#quick-start
