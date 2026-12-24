# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF es una cuantizacion GGUF, publicada por el usuario Me-Daniel, del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales y 6.700 millones de parametros activos por token, desarrollado por Mistral junto con NVIDIA. El repositorio empaqueta el modelo en cuatro ficheros GGUF (26,8, 30,7, 36,3 y 41,4 GB) pensados para tarjetas graficas de 32, 40 y 48 GB y para Macs con 48 o 64 GB de memoria unificada.

El problema que resuelve este repo no es el modelo en si, sino su despliegue: el original ocupa 58,0 GB y no cabe en hardware de consumo o semipro; las cuantizaciones propuestas aproximan el modelo original con perdidas medidas como divergencia KL de 0,0460 a 0,127, y con el fichero de 30,7 GB (KL 0,092) se obtiene el punto de compromiso para Macs de 48 GB o GPUs de 32 GB dedicadas unicamente a inferencia.

Es relevante ahora porque demuestra que un MoE de 95B puede ejecutarse en llama.cpp de linea principal (release b13445 o superior) en Apple Silicon y en GPUs consumer, con una arquitectura hibrida que reduce el coste de contexto largo: solo 8 capas de atencion mantienen cache creciente y 32 capas recurrentes tienen estado de tamano fijo. El repositorio tiene 78.563 descargas y 8 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas recurrentes; 8 capas de atencion y 32 capas recurrentes |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 128K (referenciada en las mediciones de 32K y 128K) |
| Tipos de cuantizacion | GGUF: DMix-IQ2_XXS (26,8 GB), DMix-Q2_K (30,7 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q3_K_S (41,4 GB); la tabla de embeddings del fichero de 30,7 GB usa Q4_K |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en MXFP4 en 5 capas (expert down-projections) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con activacion dispersa: 95,2B de parametros almacenados y 6,7B activos por token. La arquitectura es hibrida: de las capas, 8 son capas de atencion estandar y 32 son capas recurrentes con estado de tamano fijo. Esta diseno implica que solo las 8 capas de atencion generan una cache KV que crece con el contexto, mientras las 32 recurrentes mantienen un estado constante, de modo que pasar de 32K a 128K de contexto cuesta aproximadamente 1,1 GiB adicionales. En 5 capas las down-projections de los expertos conservan los pesos MXFP4 originales de Mistral sin modificar.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion se ha realizado con metodos mixtos propios (denominados DMix en los ficheros): el de 30,7 GB parte del fichero de 41,4 GB y de un UD-IQ2_XXS de Unsloth (>? la model card cita que el 26,8 GB se compone a partir de Unsloth UD-IQ2_XXS con las up-projections de expertos recodificadas), y las mediciones de calidad son divergencias KL y pruebas sobre 200 prompts de GSM8K y 200 de IFEval.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmetico: la version original obtiene 0,960 en 200 prompts GSM8K y las cuantizaciones mantienen entre 0,950 y 0,975.
- Seguimiento de instrucciones: 0,905 en IFEval para el original; 0,865 a 0,900 en las cuantizaciones.
- Inferencia en llama.cpp de linea principal (release b13445 o posterior) con soporte de multiples slots.
- Ejecucion en Apple Silicon (Metal) y en GPU NVIDIA con CUDA.
- No se documentan capacidades de vision, audio, tool calling ni function calling; la model card indica "solo texto por ahora".

## Casos de uso

- Asistente conversacional de contexto largo en una estacion de trabajo local: el fichero de 30,7 GB cabe en un Mac de 48 GB y su ventana de 128K permite mantener conversaciones o documentos extensos en memoria, con un coste de cache de solo ~1,1 GiB adicional sobre el estado de 32K.
- Procesamiento de documentos en local sin conexion: un MoE de 95B con 6,7B activos ofrece la calidad de un modelo grande con el coste de inferencia de uno pequeno, adecuado para resumir expedientes de clientes en entornos con requisitos de privacidad.
- Inferencia sobre una GPU de 32 GB dedicada (por ejemplo RTX 5090): el fichero de 26,8 GB deja 4,8 GiB libres con 128K de contexto, lo que permitira atender un servidor llama-server con un solo usuario o cargas en lote de baja concurrencia.
- Evaluacion comparativa de cuantizaciones: con KL de 0,0460 (41,4 GB) a 0,127 (26,8 GB), el repo permite elegir un punto de comprobacion de calidad intermedia sin reentrenar, util para estudiar el efecto de la cuantizacion en tareas de aritmetica y seguimiento de instrucciones.
- Generacion de codigo y scripts en entorno de escritorio Apple Silicon: soporte de Metal y llama.cpp b13445 permiten ejecutar el modelo desde CLI o como endpoint local compatible con los APIs de OpenAI via llama-server, con throughput de alrededor de 22 tokens/s en un M5 Pro con el fichero de 30,7 GB.
- Prototipado rapido de aplicaciones de agentes con contexto de hasta 128K: funciona como motor local para pruebas de pipelines que necesitan un modelo grande sin depender de un servicio en la nube.
- Investigacion academica con pocos recursos: research groups con una A100 40GB (fichero de 36,3 GB) o RTX PRO 6000 (fichero de 41,4 GB) pueden reproducir mediciones sobre el modelo sin alquilar clusters.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 200 prompts de GSM8K y 200 prompts de IFEval, comparando cuantizaciones con el original (0,960 GSM8K, 0,905 IFEval):

| Modelo / fichero | Tamano | KL div. | GSM8K | IFEval |
|---|---|---|---|---|
| Original (NemoChonk 95B-A7B-Preview) | 58,0 GB | 0 | 0,960 | 0,905 |
| DMix-IQ2_XXS | 26,8 GB | 0,127 | 0,950 | 0,865 |
| DMix-Q2_K | 30,7 GB | 0,092 | 0,965 | 0,870 |
| DMix-IQ3_XXS | 36,3 GB | 0,059 | 0,960 | 0,880 |
| DMix-Q3_K_S | 41,4 GB | 0,0460 | 0,975 | 0,900 |

Referencias de la model card para otros ficheros publicados: Unsloth UD-IQ2_XXS de mismo tamano presenta KL 0,168 y Unsloth UD-IQ3_XXS presenta KL 0,0537 (con 0,32 GB mas de memoria GPU). El repo indica que, para 30,7, 36,3 y 41,4 GB, el test de IFEval no encuentra una diferencia clara frente al original, aunque el fichero de 30,7 GB queda cerca de detectarla (-0,035, intervalo del 95 % de -0,075 a +0,005). No se publican resultados de MMLU, HumanEval ni otros benchmarks fuera de los mencionados.

## Requisitos de hardware

- Fichero 26,8 GB (DMix-IQ2_XXS): 25,9 GiB de VRAM con 32K y 27,0 GiB con 128K sobre 31,8 GiB utiles de una GPU de 32 GB (RTX 5090); en Mac de 48 GB alrededor de 25,0 / 26,2 GiB de una reserva GPU de 32 o 36 GiB; en GPU de 24 GB con 32 GB o mas de RAM del sistema, llama.cpp puede mover parte de los expertos a RAM.
- Fichero 30,7 GB (DMix-Q2_K): 29,2 / 30,3 GiB en GPU de 32 GB dedicada al modelo; en Mac de 48 GB aproximadamente 28,3 / 29,5 GiB; con 24 GB de VRAM y suficientes expertos en RAM no medido.
- Fichero 36,3 GB (DMix-IQ3_XXS): 34,1 / 35,3 de 40 GiB en una A100 40GB; en Mac de 48 GB necesita aproximadamente 33,3 / 34,5 GiB, superando la reserva por defecto de 32 o 36 GiB a menos que se ajuste `sysctl iogpu.wired_limit_mb`.
- Fichero 41,4 GB (DMix-Q3_K_S): 39,1 / 40,3 de 48 GiB en RTX 6000 Ada, RTX PRO 6000, L40S o A6000; en Mac de 64 GB o mas, alrededor de 38,3 / 39,4 GiB de 43 GiB o mas.
- Mediciones NVIDIA: proceso llama-server en una RTX PRO 6000 tras la carga, sin peticiones, con contexto CUDA incluido, llama.cpp b13448 (3ea58b12), todas las capas en GPU y cache F16.
- Mediciones Mac: sumas de buffers Metal en un M5 Pro de 48 GB (llama.cpp master, flash attention activado, cache F16, un slot); el fichero de 30,7 GB previo rendia unos 22 tokens/s en generacion.
- Despliegue: llama.cpp de linea principal (b13445 o superior), con `llama-server` y la opcion automatica `--fit` activa; las cifras publicadas corresponden a llama-server y no a vLLM, Ollama o TGI, cuya compatibilidad no esta documentada.
- Ajuste manual en Mac: la reserva de memoria GPU por defecto es de 32 o 36 GiB para un Mac de 48 GB y puede elevarse temporalmente con `sudo sysctl iogpu.wired_limit_mb=<MB>` hasta el siguiente reinicio.
- Throughput y latencia: solo se reporta el valor de 22 tokens/s en un M5 Pro con el fichero de 30,7 GB; no se publica resultado equivalente para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B / 6,7B activos | hasta 128K | GSM8K 0,960; IFEval 0,905 | mistral-5-ecosystem-open-weight-license | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Este GGUF (30,7 GB, DMix-Q2_K) | 95B / 6,7B activos | hasta 128K | KL 0,092; GSM8K 0,965; IFEval 0,870 | mistral-5-ecosystem-open-weight-license | Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF |
| Unsloth UD-IQ2_XXS (mismo tamano 26,8 GB) | 95B / 6,7B activos | no disponible | KL 0,168 (24 % peor que este fichero equivalente) | no disponible | no disponible |
| Unsloth UD-IQ3_XXS (tamano comparable a 41,4 GB) | 95B / 6,7B activos | no disponible | KL 0,0537 y 0,32 GB mas VRAM | no disponible | no disponible |
| Qwen4-35B-A3B-GGUF (recomendado por el autor para 24 GB o Mac de 32 GB) | 35B / 3B activos | no disponible | no disponible | no disponible | Me-Daniel/Qwen4-35B-A3B-GGUF (~20 GB) |

## Limitaciones y advertencias

- Modelo base de previsualizacion ("Preview"); la model card no documenta tareas de evaluacion estandar ni datos de entrenamiento o alineacion.
- Solo texto: la model card indica explicitamente "Text only for now"; no hay capacidades de vision, audio ni multimodalidad documentadas.
- Idiomas no disponibles en los metadatos; no se publica la lista de lenguas soportadas ni pruebas multilingues, por lo que no se recomienda asumir calidad en castellano sin evaluacion propia.
- Cuantizacion agresiva: el fichero de 26,8 GB pierde de forma detectable en IFEval (0,865 frente a 0,905 del original); el de 30,7 GB queda cerca del umbral de deteccion en ese mismo test.
- Fichero de 30,7 GB en GPU de 32 GB: solo apto si la tarjeta esta dedicada al modelo y sin aplicaciones u otras GPU activas; deja 1,5 GiB libres a 128K de contexto.
- Los ficheros de 36,3 y 41,4 GB pueden no caber en un Mac de 48 o 64 GB con la reserva de GPU por defecto, requiriendo ajustar `iogpu.wired_limit_mb`.
- El despliegue con llama.cpp con `--fit` en GPU de 24 GB descarga expertos a RAM del sistema y no se ha medido la penalizacion de rendimiento.
- Licencia no estandar (mistral-5-ecosystem-open-weight-license); antes de uso comercial hay que revisar el fichero LICENSE.md del repo, no esta detallada en la informacion disponible.
- Riesgo de alucinacion no evaluado en la model card; las pruebas publicadas se limitan a GSM8K e IFEval, que no miden factualidad.
- El tamano de repo de 350,6 GB indica que la descarga del repositorio completo incluye todos los ficheros GGUF; para un solo fichero hay que descargar selectivamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Comparativa recomendada por el autor para 24 GB o Mac de 32 GB: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Licencia: LICENSE.md (referenciado en la model card; no hay URL absoluta en la informacion disponible)
- No se dispone de enlaces a papers, blogs, repositorios de codigo ni demos en la informacion proporcionada.
