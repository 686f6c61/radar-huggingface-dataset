# mradermacher/Gemma-4-22B-A4.20B-i1-GGUF

## Resumen

Gemma-4-22B-A4.20B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Nitral-AI/Gemma-4-22B-A4.20B-it, un fine-tune conversacional de la familia Gemma 4 de Google con arquitectura de mezcla de expertos (MoE) y poda de expertos mediante la tecnica REAP. El modelo base conserva 20.948.991.566 parametros totales, de los cuales aproximadamente 4.200 millones se activan por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia.

Este repositorio no contiene los pesos originales en precision completa, sino 23 cuantizaciones GGUF (desde IQ1_S de 7,0 GB hasta Q6_K de 18,9 GB) generadas con imatrix para maximizar la calidad por bit. Esta pensado para desarrolladores que quieran ejecutar el modelo en hardware de consumo o en servidores modestos mediante llama.cpp u Ollama, sin necesidad de GPUs de datacenter.

La relevancia actual reside en que combina el ecosistema Gemma 4 con un esquema MoE podado que reduce los parametros activos, algo poco habitual en modelos abiertos de este tamano, y lo empaqueta en formatos GGUF listos para desplegar. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y poda de expertos (REAP) |
| Parametros totales | 20.948.991.566 |
| Parametros activos | 4.200.000.000 (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en (segun model card; el modelo base podria soportar mas, no confirmado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Nitral-AI/Gemma-4-22B-A4.20B-it parte de la familia Gemma 4 de Google y aplica un esquema de mezcla de expertos con poda selectiva de expertos mediante REAP (Router-weighted Expert Activation Pruning). El resultado es un modelo de aproximadamente 21.000 millones de parametros totales con unos 4.200 millones activos por token, lo que reduce el coste de inferencia respecto a un denso del mismo tamano. El fine-tune de Nitral-AI esta orientado a uso conversacional e instrucciones.

Este repositorio de mradermacher no entrena el modelo, sino que produce cuantizaciones GGUF con imatrix (i1) a partir de los pesos en bfloat16. Las cuantizaciones i1 usan una matriz de importancia generada con un corpus de calibracion para preservar mejor los pesos criticos, lo que segun el autor mejora la calidad frente a cuantizaciones estaticas de tamano equivalente. No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, segun la model card.
- Razonamiento de multiples pasos y respuesta a instrucciones (modelo -it).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas.
- Capacidades multilingues: la model card solo declara ingles; no se confirma soporte de otros idiomas.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles ejecutandose en una sola GPU de consumo con cuantizaciones Q4_K_M (14,1 GB) o Q5_K_M (16,0 GB), sin depender de APIs externas.
- Prototipado de aplicaciones de chat en estaciones de trabajo: con la variante Q4_K_S (13,0 GB) cabe en GPUs de 16 GB o en configuraciones con offload parcial a CPU, permitiendo iterar rapidamente sobre prompts y flujos.
- Despliegue en servidores con VRAM limitada: la naturaleza MoE con 4.200 millones de parametros activos reduce el coste por token frente a un denso de 21B, lo que lo hace adecuado para servicios con concurrencia moderada en una unica GPU.
- Evaluacion de modelos MoE podados: investigadores pueden comparar la calidad de las distintas cuantizaciones i1 (desde IQ1_S hasta Q6_K) para estudiar el impacto de la cuantizacion en un modelo con expertos.
- Generacion de texto por lotes en CPU: las variantes IQ2 e IQ3 (7-11 GB) permiten ejecutar el modelo en equipos sin GPU mediante llama.cpp, util para tareas de generacion offline o clasificacion.
- Fine-tuning ligero o destilacion sobre las salidas del modelo: al ser Apache 2.0, se pueden generar datasets sinteticos con el modelo y reutilizarlos en otros entrenamientos.
- Integracion en pipelines de CI para pruebas de regresion de prompts: la version Q4_0 (12,2 GB) ofrece velocidad alta con calidad reducida, adecuada para tests rapidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - IQ1_S / IQ1_M: 7,0-7,3 GB.
  - IQ2_XXS a IQ2_M: 7,9-8,8 GB.
  - Q2_K / Q2_K_S: 8,9-9,0 GB.
  - IQ3_XXS a IQ3_M: 9,5-10,4 GB.
  - Q3_K_S a Q3_K_L: 10,3-11,6 GB.
  - IQ4_XS / Q4_0: 11,7-12,2 GB.
  - Q4_K_S / Q4_1 / Q4_K_M: 13,0-14,1 GB.
  - Q5_K_S / Q5_K_M: 15,0-16,0 GB.
  - Q6_K: 18,9 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M; RTX 4060 Ti 16 GB o RTX 3080 12 GB para IQ4_XS o Q4_K_S; A100/H100 no necesarias para estas cuantizaciones, aunque utiles para servir el modelo base en bfloat16.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones IQ2, hasta 24 GB con Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa y requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles. Al ser MoE con 4.200 millones de parametros activos, se espera un throughput superior al de un denso de 21B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-22B-A4.20B-i1-GGUF (este) | 20,95B | ~4,2B | no disponible | Apache 2.0 | GGUF |
| Gemma-4-22B-A4.20B-GGUF (estatico) | 20,95B | ~4,2B | no disponible | Apache 2.0 | GGUF |
| Nitral-AI/Gemma-4-22B-A4.20B-it (base) | 20,95B | ~4,2B | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; los modelos comparables serian otros MoE podados de la familia Gemma 4 o fine-tunes comunitarios, pero no hay informacion suficiente en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No hay datos publicados de benchmarks, por lo que la calidad real del modelo base y de cada cuantizacion es desconocida.
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el autor como "for the desperate" o "mostly desperate", con degradacion de calidad esperada.
- Q2_K_S esta etiquetada como "very low quality" y Q4_0 como "fast, low quality".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un fine-tune comunitario de Gemma 4; conviene revisar los terminos de la licencia original de Gemma por si hubiera restricciones adicionales no reflejadas en la model card.
- El repositorio ocupa 250,5 GB; descargar solo los ficheros GGUF necesarios.
- No se confirma soporte de tool calling ni de agentes; verificar antes de usarlo en produccion para esos fines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-22B-A4.20B-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-22B-A4.20B-it
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-22B-A4.20B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-22B-A4.20B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
