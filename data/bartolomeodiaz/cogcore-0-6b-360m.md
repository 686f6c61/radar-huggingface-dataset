# BartolomeoDiaz/cogcore-0.6b-360m

## Resumen

CogCore 0.6B es un modelo de lenguaje de tipo decoder-only derivado de Qwen/Qwen3-0.6B-Base, afinado por el autor independiente BartolomeoDiaz para una tarea muy concreta: la prediccion de la ejecucion de funciones Python. El modelo recibe el codigo fuente de una funcion y una llamada, y produce una traza paso a paso seguida del valor de retorno (direccion *forward*); o bien, dado un programa y un valor de salida, propone una llamada de entrada que lo produce (direccion *backward*). Esta especializacion lo emparenta con la familia de benchmarks CRUXEval.

El entrenamiento consistio en 360 millones de tokens, mitad trazas de ejecucion de CPython y mitad texto web educativo (FineWeb-Edu), partiendo de los pesos base de Qwen3-0.6B. El resultado es un modelo de aproximadamente 596 millones de parametros totales (los 360M del nombre se refieren a tokens de entrenamiento, no a parametros) con licencia Apache 2.0 y pesos publicados tanto en safetensors como en GGUF.

Su relevancia es la de un modelo pequeno y desplegable en hardware modesto que aborda una capacidad poco habitual: razonamiento sobre semantica operacional de codigo, util para investigacion en interpretacion de programas, generacion de tests o verificacion ligera. No es un modelo conversacional ni un asistente general; es una herramienta de proposito especifico que se invoca con plantillas de prompt fijas y decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF); safetensors en F16 y uso en float32 segun la model card |
| Idiomas soportados | no disponible (entrenado con texto en ingles y codigo Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B-Base, sin modificaciones estructurales documentadas. El ajuste fino se realizo con AdamW y una tasa de aprendizaje maxima de 2e-5 sobre 360 millones de tokens, con una composicion del 50% de trazas de ejecucion de funciones Python y 50% de texto de FineWeb-Edu. Dentro del bloque de trazas, el 70% corresponde a ejemplos en direccion forward y el 30% a direccion backward.

Las funciones de entrenamiento provienen de tres fuentes: el dataset KodCode-V1, kernels de algoritmos escritos a mano y programas generados. El modelo no emplea formato de chat: se invoca con plantillas de texto plano basadas en encabezados (`### Program`, `### Input`, `### Trace`, `### Output`, `### Find`) y decodificacion greedy. El autor publica siete ejemplos en el formato exacto de entrenamiento en `examples/training_examples.jsonl`. No se documenta uso de RLHF ni DPO, ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de salida (*forward*): dada una funcion Python y una llamada concreta, genera una traza de ejecucion paso a paso y el valor de retorno final.
- Prediccion de entrada (*backward*): dado el codigo de una funcion y un valor de salida, propone una llamada de entrada que produce ese valor.
- Razonamiento sobre semantica operacional: simulacion de bucles, recursion, mutacion de variables y expresiones aritmeticas basicas a traves de la traza.
- Generacion de texto general: conserva parte de la capacidad del modelo base gracias al 50% de FineWeb-Edu en el entrenamiento.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso mas alla de la traza interna de la funcion.
- Sin capacidades de vision ni audio.
- Sin modo de razonamiento explicito con etiquetas think.
- Multilingue: no documentado; el entrenamiento se centra en codigo Python y texto en ingles.

## Casos de uso

- Investigacion en interpretacion de programas: usar la direccion forward para obtener trazas ejecutables de funciones y compararlas con la ejecucion real de CPython, midiendo donde diverge el modelo.
- Generacion de casos de prueba: la direccion backward permite proponer entradas que alcanzan un valor de salida objetivo, util para construir tests de cobertura sobre funciones con ramas dificiles de activar.
- Ensenanza de programacion: la traza paso a paso sirve como material didactico para explicar como evoluciona el estado de un algoritmo (por ejemplo, el algoritmo de Euclides del ejemplo de la model card).
- Pre-filtrado en pipelines de evaluacion de codigo: ejecutar el modelo sobre funciones candidatas para detectar comportamientos inesperados antes de lanzar la ejecucion real, ahorrando coste computacional.
- Analisis estatico asistido: complementar herramientas como mypy o pylint con una prediccion del valor de retorno, util en revision de codigo automatizada sobre funciones pequenas.
- Extraccion de invariantes: ejecutar repetidamente la direccion backward con distintos valores de salida para inferir el rango de entradas que produce cada salida, apoyando la documentacion automatica de funciones.
- Prototipado en hardware de consumo: al ser un modelo de 0.6B en F16, cabe en GPUs de gama media y permite iterar rapidamente en experimentos de ejecucion simbolica.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| CRUXEval-O (prediccion de salida, 784 items) | pass@1 | 65.8% |
| CRUXEval-I (prediccion de entrada) | pass@1 | 49.0% |

Las cifras corresponden a decodificacion greedy, con dos ejemplos resueltos por pregunta y respuestas validadas mediante ejecucion real. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada en F16: aproximadamente 1,2 GB para los pesos (596M parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- En float32 (como en el ejemplo de la model card): alrededor de 2,4 GB solo para pesos, con picos de 4 a 5 GB.
- En cuantizacion GGUF Q8: aproximadamente 0,6 GB; en Q4: alrededor de 0,4 GB.
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB de VRAM en cuantizacion.
- Tambien es viable en CPU mediante llama.cpp con el GGUF publicado.
- Opciones de despliegue: transformers (referencia de la model card), llama.cpp con el GGUF, y potencialmente vLLM o TGI por los tags del repositorio, aunque no se documenta configuracion especifica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CRUXEval-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore 0.6B | 596M | no disponible | 65.8% | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-0.6B-Base (modelo base) | 596M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | ~494M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos especializados en CRUXEval de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con alternativas especializadas no es posible con la informacion disponible: no se han publicado cifras de CRUXEval para el modelo base ni para otros modelos en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base afinado, no un modelo conversacional: no responde a instrucciones en lenguaje natural ni mantiene dialogos; requiere las plantillas exactas de entrenamiento.
- Alto riesgo de alucinacion en la traza: el modelo predice la ejecucion sin ejecutarla, por lo que puede producir pasos plausibles pero incorrectos, especialmente en funciones con efectos secundarios, excepciones, estructuras de datos complejas o recursion profunda.
- Rendimiento limitado en la direccion backward (49.0% en CRUXEval-I), lo que restringe su uso como generador de entradas fiable sin validacion por ejecucion.
- Entrenado principalmente sobre funciones Python de cierta complejidad; el comportamiento en otros lenguajes o en codigo con dependencias externas no esta documentado.
- Ventana de contexto no documentada; las funciones largas o las trazas extensas pueden exceder la capacidad efectiva.
- Idiomas soportados no documentados; el texto de entrenamiento parece centrado en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las predicciones; cualquier integracion en produccion debe validar las salidas mediante ejecucion real.
- El script `example.py` ejecuta codigo Python proporcionado por el usuario: solo debe usarse con codigo de confianza, como advierte la propia model card.
- Modelo con cero descargas y un solo like en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-360m
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset KodCode-V1 (mencionado en el entrenamiento): https://huggingface.co/datasets/KodCode/KodCode-V1
- Dataset FineWeb-Edu (mencionado en el entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark CRUXEval (referencia de evaluacion): https://github.com/facebookresearch/cruxeval
- Repositorio llama.cpp (para el GGUF): https://github.com/ggml-org/llama.cpp
