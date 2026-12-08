# MachinePulseAI/karpo-decision-31B-NVFP4

## Resumen

Karpo Decision 31B NVFP4 es una cuantizacion de 4 bits (pesos y activaciones en FP4 e2m1) del modelo karpo-decision-31B, desarrollado por MachinePulseAI. No es un modelo generativo de proposito general: es un modelo de decision que devuelve respuestas tipadas (eleccion, "noul" o puntuacion) sobre peticiones con estado, y se evalua con el llamado Decision Index 0.3, un indice que agrega 37 benchmarks en cinco categorias. La version NVFP4 esta pensada para GPUs Blackwell, incluidas las de 24 GB, y es la copia mas rapida y pequena de la familia, a costa de una perdida pequena pero medible frente a BF16 y FP8.

El modelo base emplea una arquitectura basada en gemma4 con 60 capas de decodificador de texto y una torre de vision, lo que le permite procesar entradas de imagen y texto. Esta version cuantiza todas las proyecciones lineales del decodificador (q, k, v, o, gate, up, down) con compresion compressed-tensors en formato nvfp4-pack-quantized, aplica SmoothQuant con alpha 0.5 para mitigar valores atipicos en activaciones y mantiene en BF16 los embeddings, la torre de vision y la lectura final en FP32.

Su relevancia practica es el despliegue en hardware Blackwell de gama no empresarial: los pesos ocupan 19,4 GiB y el modelo puede servirse en tarjetas de 24 GB con pasadas de hasta unos 18.400 tokens, con un rendimiento de 9.007 tokens/s con 8 clientes concurrentes frente a 4.807 del BF16. El precio es una caida de 0,39 puntos en el indice publico frente a BF16 y un 2,17% de preguntas que cambian su respuesta principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (gemma4) con 60 capas de texto y torre de vision; modelo de decision con salida tipada |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por pasada en el servidor; pasadas de hasta ~13.600 tokens (23 GiB) o ~18.400 tokens (24 GiB) en tarjetas de 24 GB |
| Tipos de cuantizacion | NVFP4 (FP4 e2m1, grupos de 16 con escala e4m3 y escala float32 por tensor); BF16 en embeddings, escalares de capa y torre de vision; FP32 en la lectura final |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo gemma4 con 60 capas de decodificador de texto y una torre de vision, orientado a tareas de decision con formato de salida tipado: eleccion entre opciones, "noul" (sin respuesta valida) y puntuacion. Esta version NVFP4 cuantiza cada proyeccion lineal del decodificador (q, k, v, o, gate, up, down) tanto en pesos como en activaciones, con valores FP4 e2m1 agrupados de 16 en 16, una escala e4m3 por grupo y una escala float32 por tensor. Los pesos se redondearon al vecino mas cercano, sin GPTQ, y las escalas por tensor de las activaciones estan calibradas.

La innovacion tecnica principal es la aplicacion de SmoothQuant con alpha 0.5: por cada canal de entrada se aplica un factor max|X|^0.5 / max|W|^0.5 que traslada los valores atipicos de las activaciones hacia los pesos. El factor se pliega en los pesos de las normas previas a q/k/v y gate/up, y en las filas de up_proj para down_proj, de modo que la funcion en BF16 no cambia; la entrada de o_proj se deja intacta. La calibracion uso 512 peticiones de decision solo de texto extraidas de la distribucion de entrenamiento, deduplicadas contra el conjunto publico del Decision Index 0.3 y el resto de conjuntos de evaluacion, nunca con items de evaluacion. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decision tipada: devuelve eleccion entre opciones, "noul" o puntuacion segun el formato de la peticion.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con unos 560 tokens adicionales por imagen.
- Razonamiento y conocimiento evaluados en la categoria Knowledge & Reasoning del Decision Index.
- Comprension del lenguaje, recuperacion y clasificacion, herramientas y automatizacion, y criterio artistico/humano, segun las cinco categorias del indice.
- Manejo de peticiones con estado y contexto largo de hasta 32.768 tokens por pasada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de peticiones en produccion: el modelo puede clasificar consultas entrantes y decidir a que herramienta, cola o modelo derivarlas; su categoria Tools & Automation (88,34 en el indice) es la mas alta de la evaluacion.
- Moderacion y clasificacion de contenido: la salida tipada choice/noul/score permite integrar el modelo en pipelines de decision binaria o multietiqueta sin postprocesar texto libre.
- Seleccion de respuestas en sistemas multi-modelo: dado un conjunto de candidatas, el modelo puntua y elige la mejor, con contexto de hasta 32.768 tokens para incluir el historial completo.
- Preguntas sobre documentos con imagen: la torre de vision permite procesar capturas, formularios o diagramas junto al texto, con un coste de ~560 tokens por imagen.
- Evaluacion automatizada de calidad: el modelo puede actuar como juez con puntuacion tipada en suites internas, aprovechando su formato de salida estructurado.
- Despliegue en estaciones de trabajo con GPU Blackwell de 24 GB: al ocupar 19,4 GiB de pesos, cabe en tarjetas consumer de gama alta de esa generacion para inferencia local con pasadas de hasta ~18.400 tokens.
- Servicio de alta concurrencia: con 9.007 tokens/s a 8 clientes concurrentes en una RTX PRO 6000, es adecuado para endpoints con muchas peticiones cortas de decision.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el Decision Index 0.3 public suite, 140.178 peticiones puntuadas, ejecucion propia del kit oficial en una NVIDIA RTX PRO 6000 Blackwell (96 GB). Intervalos al 95% con remuestreo de grupos de casos.

| Modelo | Indice publico | Knowledge & Reasoning | Language Understanding | Retrieval & Classification | Tools & Automation | Arts & Human Taste |
|---|---|---|---|---|---|---|
| karpo-decision-31B (BF16) | 75,05 | 65,46 | 76,78 | 76,42 | 88,39 | 68,21 |
| karpo-decision-31B-FP8 | 75,12 | 65,74 | 76,78 | 76,44 | 88,33 | 68,35 |
| karpo-decision-31B-NVFP4 | 74,66 | 64,55 | 76,58 | 76,34 | 88,34 | 67,52 |
| NVFP4 − FP8 | −0,46 (−0,70 a −0,23) | −1,19 (−1,95 a −0,49) | −0,20 (−0,59 a +0,21) | −0,10 (−0,37 a +0,19) | +0,01 (−0,28 a +0,28) | −0,83 (−1,35 a −0,21) |
| NVFP4 − BF16 | −0,39 (−0,63 a −0,13) | −0,91 (−1,75 a −0,13) | −0,20 (−0,57 a +0,20) | −0,08 (−0,38 a +0,23) | −0,05 (−0,32 a +0,20) | −0,69 (−1,30 a −0,10) |

Datos adicionales del autor: el 95,38% de las peticiones respondidas conservan la respuesta principal de cada pregunta (FP8: 97,87%) y el 2,17% de las preguntas cambian su respuesta principal (FP8: 0,99%). Los cambios se concentran en ChessBench, GPQA Diamond, HLE, MMLU-Pro y RouterBench. Sin SmoothQuant, el acuerdo con BF16 era del 94,7% en una muestra de 1.850 peticiones, frente al 95,2% con SmoothQuant.

Rendimiento y memoria (misma GPU, ruta nativa FP4):

| Metrica | BF16 | FP8 | NVFP4 |
|---|---|---|---|
| Tamano de descarga | 62,6 GB | 33,3 GB | 20,5 GB |
| Memoria GPU pico sirviendo (hasta 32.768 tokens por pasada) | 83,9 GB | 52,1 GB | 39,8 GB |
| Latencia, una peticion a la vez (mediana / media) | 121 / 609 ms | 92 / 417 ms | 85 / 326 ms |
| Throughput, 8 clientes concurrentes | 4.807 tokens/s | 6.994 tokens/s | 9.007 tokens/s |
| Pasadas empaquetadas sobre 1.849 peticiones, relativo a FP8 | | 1,00 | 1,35 |

En GPUs sin soporte nativo FP4 (no Blackwell), CPU y Apple Silicon, se ejecuta una emulacion con los mismos valores de 4 bits: memoria similar, unas 17 veces mas lenta en la misma GPU y un 1,8% de los campos obtienen otra respuesta principal que con las GEMM FP4.

## Requisitos de hardware

- VRAM estimada: pesos de 19,4 GiB; memoria GPU pico de 39,8 GB sirviendo con pasadas de hasta 32.768 tokens.
- GPU recomendadas: NVIDIA Blackwell (compute capability 10.x o 12.x) con PyTorch 2.14 o posterior para GEMM FP4 nativas; el autor valido en RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU consumer: si, en tarjetas Blackwell de 24 GB con `--max-length` y presupuesto de empaquetado reducidos; con 23 GiB de memoria disponible caben pasadas de ~13.600 tokens y con 24 GiB, ~18.400 tokens (medido con el asignador limitado en la tarjeta de 96 GB, no en una de 24 GB).
- Opciones de despliegue: transformers con compressed-tensors; el autor menciona llm-compressor como herramienta de escritura del formato y un servidor propio con `Decider(token_budget=...)`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: mediana de 85 ms y media de 326 ms por peticion en solitario; 9.007 tokens/s con 8 clientes concurrentes en RTX PRO 6000 Blackwell.
- En hardware no Blackwell: funciona por emulacion, con aproximadamente 17 veces mas latencia en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karpo-decision-31B-NVFP4 | 31,27 B | 32.768 tokens por pasada | 74,66 (autor, no verificado) | apache-2.0 | Hugging Face |
| karpo-decision-31B-FP8 | 31,27 B (8 bits) | 32.768 tokens por pasada | 75,12 (autor, no verificado) | apache-2.0 | Hugging Face |
| karpo-decision-31B (BF16) | 31,27 B | 32.768 tokens por pasada | 75,05 (autor, no verificado) | apache-2.0 | Hugging Face |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision medible: el indice publico cae 0,39 puntos frente a BF16 y 0,46 frente a FP8; la categoria Knowledge & Reasoning pierde 0,91 y 1,19 puntos respectivamente.
- Inestabilidad en respuestas: el 2,17% de las preguntas cambian su respuesta principal respecto a BF16 (FP8: 0,99%), con mayor incidencia en ChessBench, GPQA Diamond, HLE, MMLU-Pro y RouterBench; en tareas donde la respuesta exacta importa, el autor recomienda usar la version FP8.
- Reproducibilidad: las activaciones de 4 bits amplifican las diferencias de ultimo bit, por lo que los resultados pueden variar entre maquinas.
- Rendimiento dependiente del hardware: en GPUs no Blackwell la emulacion es unas 17 veces mas lenta y altera el 1,8% de las respuestas principales.
- Limite de contexto en tarjetas de 24 GB: hay que reducir `--max-length` y el presupuesto de empaquetado; las peticiones largas se parten en trozos.
- Idiomas soportados no declarados en la informacion disponible; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card proporcionada.
- Benchmarks no verificados: los resultados del model-index estan marcados como `verified: false` y proceden de una ejecucion propia del autor.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de calibracion.
- Modelo de decision, no de proposito general: la salida es tipada (choice/noul/score); no debe esperarse generacion de texto libre.
- 11 peticiones no soportadas en la suite de evaluacion por superar los 32.768 tokens junto con su estado.

## Enlaces

- Hugging Face: https://huggingface.co/MachinePulseAI/karpo-decision-31B-NVFP4
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Revision del modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B/tree/1058445af377a288a9f0100adae06bd577ef9ce2
- Version FP8: https://huggingface.co/MachinePulseAI/karpo-decision-31B-FP8
- compressed-tensors (formato de cuantizacion): https://github.com/neuralmagic/compressed-tensors
