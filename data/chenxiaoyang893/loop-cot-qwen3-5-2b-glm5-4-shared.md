# chenxiaoyang893/Loop-CoT-Qwen3.5-2B-GLM5.4-Shared

## Resumen

Loop-CoT-Qwen3.5-2B-GLM5.4-Shared es un checkpoint de 1,88 mil millones de parametros desarrollado por Xiaoyang Chen y colaboradores (entre ellos Yun Luo y Yu Cheng), publicado como parte de un conjunto de 16 modelos de ajuste supervisado con cadenas de razonamiento largas (long-CoT SFT) controladas experimentalmente. El modelo parte de `Qwen3.5-2B-Base` y lo reconvierte ("retrofit") a una arquitectura de transformer con bucle compartido al estilo de GLM-5.4: una seccion prelude de 8 capas, un nucleo compartido de 9 capas que se ejecuta en dos pasadas, y una seccion coda de 7 capas, dando 33 capas efectivas con pesos compartidos entre pasadas.

El problema que aborda es de investigacion: el articulo asociado, *Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?* (arXiv:2612.45939), estudia si compartir pesos entre iteraciones del nucleo reduce la longitud de las cadenas de razonamiento en el razonamiento LLM. Este checkpoint corresponde concretamente al "Method 2" del protocolo (bucle compartido con pesos atados, al estilo de GLM-5.4), lo que permite comparar tratamientos frente a otros de los 16 modelos del estudio.

Es relevante ahora porque el trabajo experimental se centra en matematicas de competicion con cadenas de hasta 32 768 tokens: el modelo obtiene un 28,16 % de macro-media en seis benchmarks con una longitud media de 25 197 tokens, lo que sirve como referencia reproducible para quien quiera replicar o extender el estudio. Su tamano de 1,88B lo hace desplegable en GPU de consumo, y se distribuye con licencia Apache 2.0 y pesos en `safetensors` en `bfloat16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle compartido (prelude 8 capas + nucleo compartido 9 capas x 2 pasadas + coda 7 capas = 33 capas efectivas) |
| Parametros totales | 1.881.833.282 (~1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la model card; el protocolo de entrenamiento filtra a L <= 32 768 y la evaluacion usa max_tokens = 32 768 |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), requiere `trust_remote_code` y código personalizado |

## Arquitectura y entrenamiento

El modelo es un transformer de Qwen3.5-2B-Base reconvertido a un esquema de repeticion de bloques: 8 capas de prelude, seguido de un nucleo de 9 capas que se aplica dos veces compartiendo los mismos pesos ("weight-tied shared loop"), y 7 capas de coda, sumando 33 capas efectivas para unos 1,88B de parametros. Esta es la variante "Method 2 (GLM-5.4-Style Retrofit · Weight-Tied Shared Loop)" del estudio. El codigo no es stock de Transformers, por lo que la carga exige `trust_remote_code=True` y la etiqueta `custom_code` del Hub.

El entrenamiento se hizo sobre el subconjunto de matematicas del dataset `SII-GAIR-NLP/801`, con secuencias de longitud L <= 32 768 y una particion disjunta por problema: 13 324 ejemplos de entrenamiento, 656 de validacion y 1 304 de test. Se realizaron 5 epocas con batch global de 128, optimizador AdamW con tasa de aprendizaje coseno de 4e-5 a 4e-6, 10 pasos de calentamiento y semilla 42. No se documenta en la informacion disponible si hubo RLHF, DPO u otra fase de preferencias, ni el numero total de tokens visto.

## Capacidades

- Razonamiento matematico de competicion con cadenas de pensamiento largas: el protocolo de evaluacion genera hasta 32 768 tokens, con longitudes medias de entre 19 650 y 29 390 tokens segun el benchmark.
- Generacion de texto autoregresiva en ingles.
- Resolucion de problemas con salida verificable por `math-verify` (respuestas de tipo matematico),usado como criterio de evaluacion en el articulo.
- Soporte de `trust_remote_code` para ejecutar la arquitectura de bucle personalizada.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito por etiquetas think. Tampoco se documenta comportamiento multilingue mas alla del ingles.

## Casos de uso

- Reproduccion de investigacion sobre longitud de CoT: el modelo es uno de los 16 checkpoints controlados del estudio y permite comparar el efecto del bucle con pesos compartidos frente a otras variantes experimentales en matematicas de competicion.
- Evaluacion de modelos de razonamiento matematico: util para medir exactitud y longitud media de solucion con `math-verify` sobre AIME, HMMT, IMO-Ans y GPQA-D, replicando el protocolo (temperature 1.0, top_p 0.7, max_tokens 32 768).
- Prototipos de tutoria matematica paso a paso: el modelo genera cadenas muy largas (mas de 20 000 tokens de media), idoneo para generar soluciones detalladas en entornos educativos de investigacion donde se analiza el fundamento intermedio, no solo la respuesta final.
- Linea base para tecnicas de compresion de razonamiento: sirve como referencia "lado bucle" al estudiar si el bucle reduce el numero de tokens necesarios para resolver el mismo problema.
- Inferencia en entornos con presupuesto de GPU limitado: con 1,88B de parametros en bfloat16 ocupa unos 3,8 GB de pesos, por lo que cabe en GPUs de consumo para experimentos de laboratorio.
- Generacion de conjuntos de datos sinteticos de CoT largo para matematicas: su salida de hasta 32 768 tokens puede almacenarse y filtrarse con verificadores automaticos para construir datos de entrenamiento.
- Analisis de trazas de razonamiento: util para estudiar patrones de autorreflexion, verificacion y retroceso en cadenas de decenas de miles de tokens en tareas de tipo IMO.

## Benchmarks y rendimiento

Resultados publicados en las tablas 1 y 2 del articulo, evaluados con `temperature=1.0`, `top_p=0.7`, `max_tokens=32 768`, 8 720 trayectorias en 6 benchmarks y corregidos con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 37,71 | 22,08 | 26,98 | 23,20 | 16,91 | 42,11 | 28,16 |
| Longitud media (tokens) | 22 532 | 26 872 | 26 490 | 26 245 | 29 390 | 19 650 | 25 197 |

No se incluyen en la informacion proporcionada los resultados de los modelos comparados del estudio ni de otros checkpoints del conjunto de 16, por lo que no se puede construir una comparativa numerica con modelos similares.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 3,8 GB solo para pesos (coincide con el tamano del repositorio), mas activaciones y cache KV; en la practica, aproximadamente 5-8 GB en funcion de la longitud generada.
- Con cuantizacion a 8 bits se podria reducir a unos 2-2,5 GB de pesos y a 4 bits a unos 1,2-1,5 GB, pero no se publican conversiones cuantizadas oficiales; habria que generarlas localmente.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bfloat16 sin cuantizar (RTX 3060 Ti, RTX 4070, RTX 4090, L4, A10G). En A100, H100 o L40S sobra capacidad.
- Caveat de longitud: aunque parametros y pesos caben en GPU de consumo, la generacion de hasta 32 768 tokens implica una cache KV importante que puede dominar el consumo de memoria y la latencia; para contextos maximos convendria cuantizar la cache KV o limitar `max_tokens`.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB en bfloat16 y en tarjetas de 6-8 GB con cuantizacion (a generar por el usuario).
- Opciones de despliegue: Transformers con `trust_remote_code=True` (procedimiento documentado). Al usar codigo personalizado de arquitectura en bucle, no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; en la informacion disponible no se documenta ningun backend alternativo.
- Latencia y throughput estimados: no disponibles. La longitud media de salida del orden de 25 000 tokens sugiere latencias altas por consulta en GPUs de consumo, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Loop-CoT-Qwen3.5-2B-GLM5.4-Shared | ~1,88B | no disponible (prototocolo <= 32 768) | Macro 6 benchmarks 28,16 % con 25 197 tokens de media | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| Otros checkpoints del mismo estudio (15 restantes) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | anunciados en el articulo |
| Qwen3.5-2B-Base (modelo base) | ~2B | no disponible | no disponible en la informacion proporcionada | no disponible | mencionado como base del retrofit |
| GLM-5.4 (modelo de referencia para el diseno del bucle) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo pequeno (1,88B) entrenado solo con el subconjunto de matematicas de un dataset; su fiabilidad fuera de ese dominio es baja y las cadenas largas no garantizan correccion.
- La precision macro es de 28,16 % en seis benchmarks, con tan solo 16,91 % en IMO-Ans: los resultados absolutos son bajos y no debe usarse como sistema de resolucion autonomo en produccion.
- Entrenado exclusivamente en ingles; no hay soporte multilingue documentado, por lo que el rendimiento en castellano no esta evaluado.
- Sesgos conocidos: no disponibles en la informacion proporcionada (no hay analisis de sesgo del checkpoint).
- Longitud de contexto: no se publica oficialmente; el protocolo de entrenamiento filtra a 32 768 tokens y la evaluacion usa ese limite, como orientacion practica.
- Carga con codigo personalizado: `trust_remote_code=True` ejecuta codigo del repositorio, lo que implica un riesgo de seguridad y una dependencia de compatibilidad con la version de Transformers.
- Eficiencia: las cadenas de 20 000-30 000 tokens encarecen la inferencia y pueden no ser adecuadas para entornos interactivos con requisitos de latencia.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; el articulo no anade restricciones de uso documentadas.
- Modelo de investigacion con 0 descargas y 0 likes en el Hub en la fecha de consulta: no hay senal de mantenimiento ni de validacion por terceros.
- No se documenta si existen conversiones GGUF para llama.cpp ni pesos cuantizados; su desplegabilidad en stacks fuera de Transformers no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3.5-2B-GLM5.4-Shared
- Articulo (arXiv): https://arxiv.org/abs/2612.45939
- Codigo del proyecto Loop: https://github.com/Lankshdj/Loop
- Dataset SII-GAIR-NLP/801: https://huggingface.co/datasets/SII-GAIR-NLP/801
