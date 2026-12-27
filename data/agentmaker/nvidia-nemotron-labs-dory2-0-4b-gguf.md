# AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen
Dory 2.0 4B es un modelo de generacion de texto de NVIDIA (familia Nemotron Labs) con 4.116.202.816 parametros en formato BF16 original. Esta ficha corresponde a la version GGUF cuantizada de forma no oficial por AgentMaker, pensada para ejecutar el modelo en CPU o en GPU compatibles con Vulkan mediante llama.cpp. El modelo esta orientado a generacion conversacional en ingles y emplea un modo de razonamiento ("thinking") controlable mediante presupuestos de tokens.

La relevancia practica de esta publicacion esta en que permite ejecutar un modelo de 4.000 millones de parametros en hardware modesto: un portatil con Core i7-1165G7 y 16 GB de RAM o una GPU de gama de entrada como la Radeon RX 6600 de 8 GB. El autor proporciona cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) junto con mediciones de velocidad y de exactitud de respuestas.

Requiere un runtime que soporte el formato `dory2`; el soporte generico de GGUF no es suficiente. La licencia es OpenMDW 1.1 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Dory 2.0 de NVIDIA Nemotron Labs; no se detalla en la informacion disponible) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (segun los ejemplos de configuracion de la model card) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 GGUF |

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura en la informacion proporcionada: la model card de AgentMaker no describe la estructura interna del transformer, el regimen de atencion ni la composicion del dataset de entrenamiento. Tampoco se indica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El dato tecnico diferencial que si aparece es la capacidad de razonamiento explicito con presupuesto de tokens: el modelo puede generar una fase de "thinking" antes de la respuesta final, controlable en el runtime mediante un limite de tokens de razonamiento independiente del limite total de salida. En los builds probados (fork de llama.cpp en CPU y build Vulkan de SandRunes) se usan campos especificos del runtime como `reasoning_budget_tokens`, `reasoning_control` y `--reasoning on`. El autor documenta con mediciones que la respuesta final puede quedar vacia con `finish_reason: length` si el presupuesto de razonamiento consume toda la salida.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo "thinking" y presupuesto de tokens configurable por peticion.
- Aritmetica sintetica, generacion y razonamiento sobre codigo Python, salida en JSON y problemas de logica (tipos de tarea evaluados en las pruebas del autor).
- Decodificacion greedy y muestreo (la model card cita ajustes recomendados de NVIDIA: temperatura 1,0 y top-p 0,95).
- Compatibilidad con endpoints en formato OpenAI (`/v1/chat/completions`) en los runtimes probados.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso
- Inferencia local en portatil sin GPU: con Q4_K_M (2,69 GB) y la build de llama.cpp que soporta `dory2`, el modelo genera 8,11 tokens/s en un Core i7-1165G7 con 16 GB de RAM, suficiente para asistentes de texto interactivos sin depender de la nube.
- Despliegue en GPU de gama de entrada: con Q5_K_M (3,03 GB) en una Radeon RX 6600 de 8 GB se alcanzan 24,12 tokens/s medianos con un limite de razonamiento de 2.048 tokens, lo que permite chatbots en tiempo real sobre hardware de consumo.
- Automatizacion de tareas con salida estructurada: el modelo genera JSON; en las pruebas del autor Q6_K fue la unica cuantizacion de las tres evaluadas en Vulkan que devolvio los valores correctos en una pregunta JSON complicada, lo que lo hace adecuado para extraccion de campos o validaciones automatizadas.
- Generacion y resolucion de fragmentos de codigo Python: el autor lo evaluo con preguntas sinteticas de Python; es utilizable como asistente de scripting en entornos aislados o con datos que no pueden salir a servicios externos.
- Soporte de calculo y logica paso a paso: los problemas aritmeticos y de logica se resuelven de forma fiable cuando se asigna presupuesto de razonamiento suficiente (7 de 8 aciertos con 1.024 tokens de pensamiento y 1.280 totales en CPU con Q4_K_M y Q5_K_M).
- Entornos air-gapped y prototipado offline: el formato GGUF y los runtimes locales permiten ejecutar el modelo en maquinas sin acceso a internet, con 13,5 GB de tamano de repositorio para el conjunto completo de cuantizaciones.
- Integracion en pipelines propietarios con servidor compatible OpenAI: los runtimes probados exponen `/v1/chat/completions`, lo que facilita sustituir un endpoint de API existente por inferencia local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de tarea y velocidad, que se resumen a continuacion.

Rendimiento en CPU (Ryzen desktop con dos bucles, `per_loop` caching, un hilo de CPU, decodificacion greedy, 8 preguntas cortas sinteticas de aritmetica, Python, JSON y logica):

| Limite de pensamiento | Limite total de salida | Q4_K_M | Q5_K_M |
|---|---:|---:|---:|
| Desactivado | 384 | 1/8 | 2/8 |
| 128 | 384 | 1/8 | 2/8 |
| 256 | 512 | 1/8 | 2/8 |
| 512 | 768 | 4/8 | 4/8 |
| 1.024 | 1.280 | 7/8 | 7/8 |
| Sin limite separado | 2.048 | 6/8 | 5/8 |
| Sin limite separado (muestreo) | 2.048 | 4/8 | 7/8 |

Velocidad en CPU (portatil Core i7-1165G7 con 16 GB): 8,11 tokens/s con Q4_K_M frente a 5,78 tokens/s con Q6_K, ambos con dos bucles.

Rendimiento en Radeon RX 6600 (Vulkan, build SandRunes, 8 GB de VRAM, pensamiento a 2.048 tokens dentro de 3.584 de salida total):

| Cuantizacion | Exactas con limite | Exactas sin limite | tok/s mediana con limite | VRAM anadida con limite |
|---|---:|---:|---:|---:|
| Q4_K_M | 6/8 | 6/8 | 25,30 | 2.688 MiB |
| Q5_K_M | 7/8 | 7/8 | 24,12 | 2.962 MiB |
| Q6_K | 7/8 | 7/8 | 23,22 | 3.253 MiB |

## Requisitos de hardware
- VRAM o RAM estimada: Q4_K_M 2,69 GB, Q5_K_M 3,03 GB, Q6_K 3,39 GB y Q8_0 4,39 GB de pesos. En Vulkan el autor mide 2.688 MiB (Q4_K_M), 2.962 MiB (Q5_K_M) y 3.253 MiB (Q6_K) de VRAM adicional con limite de razonamiento.
- Cabe en GPU de consumo: si; probado en Radeon RX 6600 de 8 GB con Q5_K_M y Q6_K. No hay mediciones para tarjetas NVIDIA en la informacion disponible.
- Cabe en CPU: si; probado en Core i7-1165G7 con 16 GB de RAM y en un sobremesa Ryzen.
- Opciones de despliegue: fork de llama.cpp de shan18 (commit 957aeb2e512bf105175ef5992d61d4e1842c9755) en CPU y build Vulkan de SandRunes (commit 06b245e9cf721e1ee8bb570da18bf99c4cac634b). Se recomienda consultar el PR 32766 de llama.cpp upstream para otras builds.
- vLLM, Ollama y TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput: 5,78 a 8,11 tokens/s en CPU (dos bucles) y 23,22 a 25,30 tokens/s medianos en Radeon RX 6600.
- Consumo de contexto: en 4.096 tokens de contexto, reservar 3.584 de salida deja solo 512 tokens para prompt e historial.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sobre el que se cuantiza: `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` (BF16), del que estas cuantizaciones derivan sin fine-tuning ni matriz de importancia.

| Modelo | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | GGUF cuantizado (Q4_K_M a Q8_0) | 2,69-4,39 GB por fichero | OpenMDW 1.1 | Hugging Face, 2.686 descargas |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | GGUF BF16 | no disponible | OpenMDW 1.1 | Hugging Face |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Son builds no oficiales de AgentMaker, cuantizadas directamente del BF16 de NVIDIA sin matriz de importancia ni pesos de terceros; no deben tratarse como versiones oficiales.
- El runtime debe soportar `dory2`: llama.cpp generico con soporte GGUF no es suficiente, lo que reduce la portabilidad frente a otros modelos GGUF.
- El modelo solo declara ingles; el rendimiento en espanol no esta documentado.
- Riesgo alto de respuestas vacias por agotamiento del presupuesto de razonamiento: con 384 tokens totales y sin limite separado ocurrio en 15 de 16 peticiones; incluso con 2.048 tokens totales y decodificacion greedy se agotaron dos peticiones con Q4_K_M y tres con Q5_K_M. Conviene comprobar `finish_reason` igual a `length`.
- Las pruebas del autor se basan en 8 preguntas sinteticas y un unico seed de muestreo (42); no constituyen una evaluacion general del modelo ni un ranking.
- El contexto de 4.096 tokens es limitado: con presupuestos de razonamiento altos queda muy poco margen para el prompt y el historial.
- La cuantizacion afecta a la fiabilidad de salidas estructuradas: en la prueba JSON en Vulkan, solo Q6_K devolvio los valores correctos.
- No hay mediciones de los cuantizados Q5_K_M y Q8_0 en portatil ni datos de consumo de RAM.
- Licencia OpenMDW 1.1: revisar el texto de la licencia antes de uso comercial; no se detallan restricciones especificas en la informacion disponible.
- Sesgos conocidos y tasas de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- Model card de NVIDIA (ajustes de muestreo): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/a08b6fd522cfca5b2a5d63cb075073da944125c9/README.md#api-client
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Fork de llama.cpp con soporte `dory2` (CPU): https://github.com/shan18/llama.cpp/tree/957aeb2e512bf105175ef5992d61d4e1842c9755
- PR upstream de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Build Vulkan de SandRunes: https://github.com/KyaniteLabs/SandRunes/commit/06b245e9cf721e1ee8bb570da18bf99c4cac634b
