# Ayaka157/RetNet-0.5B

## Resumen

RetNet-0.5B es un modelo de lenguaje de 504.179.896 parametros construido desde cero por el desarrollador independiente Ayaka157. Implementa una red retentiva (RetNet), una arquitectura de attention lineal con decaimiento multi-escala que busca ofrecer el paralelismo de entrenamiento de los transformers junto con la eficiencia de inferencia recurrente de los modelos de estado. El modelo se entrena exclusivamente sobre un corpus de chat en chino y esta pensado como experimento de investigacion sobre arquitecturas alternativas, no como un asistente de proposito general.

El modelo tiene 20 capas, dimension de modelo 1408, 22 cabezas y un vocabulario de 20.000 tokens, con una ventana de contexto de 2048 tokens procesada en chunks de 128. Los pesos se distribuyen en float32 (2,0 GB de repositorio) bajo licencia MIT, con etiquetas que declaran soporte de chino e ingles, aunque el entrenamiento efectivo se realizo sobre un corpus de conversacion en chino.

Su relevancia es doble: por un lado, es una implementacion practica y reproducible de RetNet en Hugging Face con codigo personalizado (`retnet_hf`) y `trust_remote_code=True`; por otro, su model card documenta con inusual honestidad los fallos de entrenamiento y las metricas reales, con una puntuacion agregada de 0,1037 en su propio benchmark. Es un modelo para estudiar arquitecturas lineales, no para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetNet (retentive network, attention lineal con decaimiento multi-escala) |
| Parametros totales | 504.179.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (chunk size 128) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | chino (entrenamiento) e ingles (declarado en metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Capas | 20 |
| Dimension de modelo (d_model) | 1408 |
| Cabezas de attention | 22 |
| Dimension FFN / value | 2816 / 2816 |
| Vocabulario | 20.000 tokens |
| Normalizacion | function-preserving growth layer norm (growth_old_dim 768) |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

RetNet sustituye la attention cuadratica por un mecanismo de retencion con decaimiento por cabeza. En este modelo el decaimiento es multi-escala y aprendible por cabeza (`use_gla`), lo que permite tres modos de computo matematicamente equivalentes: paralelo (entrenamiento), recurrente (decodificacion token a token) y chunkwise (compromiso por bloques). El `config.json` fija `mode` en `parallel` para inferencia, mientras que `generate()` usa `parallel` en el prefill y `recurrent` en la decodificacion. La model card advierte que las tres rutas no son bit a bit identicas y que la mayor diferencia absoluta medida a esta escala es 3,395.

El entrenamiento se realizo en tres tramos (legs) de una epoca cada uno sobre el dataset `chat_pack_v13`, con 552.330.489 slots de tokens (269.561 filas de 2049, de los cuales 16.126.035 son padding). Cada tramo reinicia un cosine completo de 1,1e-4 a 1,1e-5 con 500 pasos de warmup, AdamW de 8 bits, weight decay 0,1 y semilla 1234. El primer tramo corrio en una RTX 3090 de 24 GB (batch 4, 67.390 pasos, 11,316 h, val loss 2,1035); el segundo y el tercero en una RTX PRO 6000 de 96 GB (batch 16, 16.848 pasos, 2,790 h y 2,685 h, val loss 1,9865 y 1,9459). En total se procesaron 3,28496 tokens por parametro. No se documenta RLHF ni DPO.

La model card revela un defecto estructural relevante: 78 de las 82 matrices afines del mecanismo de crecimiento de anchura son exactamente cero, y el 67,08 % de todos los elementos de peso son cero. Los canales anadidos durante el crecimiento de anchura nunca se activaron porque `gamma_new` se inicializo a cero, lo que corta el gradiente hacia las entradas nuevas. Ademas, las cabezas 16 a 21 presentan valores de `msr.gamma` de 0,5430, compatibles con weight decay desacoplado de AdamW sobre el schedule integrado y no con aprendizaje real: esas cabezas nunca recibieron gradiente.

## Capacidades

- Generacion de texto conversacional en chino: mantiene el hilo de una conversacion y sostiene una persona o rol.
- Manejo de contexto multi-turno dentro de la ventana de 2048 tokens.
- Generacion de texto fluido y gramaticalmente coherente en chino, segun la verificacion del autor.
- No soporta de forma fiable recuperacion de hechos, aritmetica, salida estructurada ni generacion de codigo (puntuaciones de 0,0000 en las categorias Coding, Math, Structured y Continuation del benchmark propio).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision ni audio.
- No se documenta modo de razonamiento explicito; la model card menciona fugas de etiquetas think (59,61 % de los items), lo que sugiere que el corpus de entrenamiento contenia ese tipo de marcado.

## Casos de uso

- Investigacion sobre arquitecturas lineales: el modelo sirve como referencia reproducible para estudiar el comportamiento de RetNet a escala 0,5B, comparar los modos paralelo, recurrente y chunkwise, y medir la equivalencia numerica entre rutas de computo.
- Experimentos de decodificacion eficiente: la ruta recurrente permite evaluar el coste de inferencia de un modelo lineal frente a un transformer de tamano comparable en tareas de generacion larga.
- Generacion de dialogos sinteticos en chino: puede producir respuestas conversacionales de estilo coloquial para aumentar corpus de chat, siempre con revision humana por su baja fiabilidad factual.
- Prototipado de personajes y roleplay: el modelo mantiene una persona a lo largo de varios turnos, lo que permite construir demos de chat con personajes dentro de la ventana de 2048 tokens.
- Docencia y divulgacion: su model card detallada y sus fallos documentados lo convierten en un caso de estudio util para explicar inicializacion de pesos, crecimiento de anchura y weight decay en cursos de entrenamiento de LLM.
- Pruebas de integracion de codigo personalizado: sirve para validar flujos de `trust_remote_code=True`, carga de safetensors y empaquetado de arquitecturas no estandar en transformers.
- No se recomienda para atencion al cliente, generacion de codigo en produccion, extraccion de datos estructurados ni tareas aritmeticas, dado que sus puntuaciones en esas categorias son nulas o cercanas a cero.

## Benchmarks y rendimiento

Resultados del benchmark propio `bench_v3` (1.020 items, 15 categorias, una sola semilla):

| Categoria | n | Puntuacion |
|---|---|---|
| Safety | 35 | 0,2857 |
| Multi-turn | 90 | 0,2667 |
| Roleplay | 100 | 0,2000 |
| Consistency | 70 | 0,1429 |
| Robustness | 50 | 0,1000 |
| QA | 120 | 0,1000 |
| Cloze | 120 | 0,0250 |
| Bilingual | 45 | 0,0222 |
| Instruction following | 80 | 0,0125 |
| Language | 90 | 0,0111 |
| Structured | 60 | 0,0000 |
| Coding | 25 | 0,0000 |
| Math | 25 | 0,0000 |
| Continuation | 60 | 0,0000 |
| Long context | 50 | 0,0000 |

Total ponderado: 0,1037 (IC 95 %: 0,032-0,130). Fuga de etiquetas think: 59,61 %. Truncamiento: 72,94 % de los items alcanzaron el limite de tokens nuevos (presupuesto de 16 a 160 tokens frente a una respuesta mediana de entrenamiento de unos 570 tokens). Entre los 276 items no truncados, la tasa de fuga es 0,00 y la puntuacion sube a 0,15217. El autor advierte que con una sola semilla los numeros por categoria carecen de potencia estadistica.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,0 GB solo para pesos, mas activaciones y cache; en la practica, entre 3 y 4 GB con un batch pequeno.
- El modelo se entreno en una RTX 3090 de 24 GB (batch 4) y en una RTX PRO 6000 de 96 GB (batch 16), lo que indica que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien funciona en CPU para pruebas, aunque con mayor latencia.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 8 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF o cuantizados limita estas alternativas.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modo recurrente de RetNet deberia ofrecer decodificacion con coste constante por token, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| RetNet-0.5B | 504 M | 2048 | RetNet (attention lineal) | MIT | 0,1037 en bench_v3 propio |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer denso | Apache 2.0 | Benchmarks estandar publicados por el autor |
| SmolLM2-360M | 362 M | 8192 | Transformer denso | Apache 2.0 | Benchmarks estandar publicados por el autor |

La comparacion directa no es posible con datos homogeneos: RetNet-0.5B solo reporta su benchmark interno, sin resultados en MMLU, HumanEval ni GSM8K, mientras que los transformers densos de tamano similar publican evaluaciones estandar. En terminos de arquitectura, RetNet-0.5B es el unico de los tres con attention lineal y modo recurrente, pero su calidad medida en tareas objetivas es muy inferior a la de los modelos densos de su categoria.

## Limitaciones y advertencias

- Calidad general baja: puntuacion agregada de 0,1037 en su propio benchmark, con cero en codigo, matematicas, salida estructurada, continuacion y contexto largo.
- Defecto de entrenamiento documentado: el 67,08 % de los pesos son cero y 78 de las 82 matrices afines del crecimiento de anchura nunca se activaron; las cabezas 16 a 21 no recibieron gradiente.
- Riesgo alto de alucinacion: el autor lo describe como "texto fluido pero poco fiable" y descarta la recuperacion factual.
- Ventana de contexto corta (2048 tokens) para los estandares actuales, con chunks de 128 que pueden degradar el rendimiento en prompts largos.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; el corpus es un conjunto de chat en chino de origen publico (`r1_110k_sft`, `i_wonder_why`, `better_ruozhiba` y una base mixta anterior) cuyas caracteristicas no se detallan.
- Fuga de etiquetas think en el 59,61 % de los items del benchmark, lo que puede contaminar las respuestas en produccion.
- Truncamiento del 72,94 % de los items evaluados, lo que indica que el modelo tiende a generar respuestas mas largas que el presupuesto de evaluacion.
- Restricciones de licencia: MIT permite uso comercial, pero el autor advierte de que los datos de entrenamiento provienen de corpus publicos y recomienda verificar las condiciones de esas fuentes antes de reutilizar el modelo.
- No se distribuyen el tokenizer, el dataset `chat_pack_v13` ni los logs de entrenamiento, lo que limita la reproducibilidad completa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar `retnet_hf` antes de desplegarlo.
- Las tres rutas de computo (paralela, recurrente, chunkwise) no son bit a bit identicas; la diferencia absoluta maxima medida es 3,395, lo que puede afectar a la reproducibilidad de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/RetNet-0.5B
- Repositorio de codigo, benchmark e informe tecnico: https://github.com/Ayaka157/RetNet
