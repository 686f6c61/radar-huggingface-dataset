# lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face bajo licencia Apache 2.0. El modelo parte de la arquitectura transformer densa de Qwen2.5, con 1.543.714.304 parametros totales, y ha sido entrenado sobre 2.000 preguntas multi-salto del dataset MuSiQue (de 2 y 3 saltos) cuyas soluciones docentes fueron reescritas por el modelo gpt-oss-120b mediante una tecnica denominada Exemplar-Guided Rewriting (EGR).

La innovacion principal no reside en la arquitectura, que es la original de Qwen2.5-1.5B-Instruct, sino en la estrategia de destilacion: las respuestas del profesor se reformulan imitando el estilo de las respuestas propias del alumno a la misma tarea, lo que reduce la discrepancia de distribucion entre el texto docente y el que el modelo pequeno es capaz de generar. El entrenamiento se realizo con semilla 42 y se publican ramas intermedias correspondientes a la primera y segunda epoca de un total de tres.

El modelo es relevante como caso de estudio de destilacion eficiente para razonamiento multi-salto en un presupuesto de 1.500 millones de parametros, un tamano que cabe en GPU de consumo. No obstante, su alcance es acotado: esta especializado en preguntas encadenadas en ingles y sus resultados en tareas generales (MATH, IFEval, MBPP) son moderados en comparacion con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-1.5B-Instruct original: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, sin modificaciones estructurales por parte del autor del ajuste. No se anaden capas nuevas ni se altera el tokenizador; el ajuste es puramente de pesos mediante SFT.

El entrenamiento se realizo sobre 2.000 preguntas de MuSiQue de 2 y 3 saltos, con soluciones generadas por gpt-oss-120b y posteriormente reescritas mediante Exemplar-Guided Rewriting: cada solucion docente se reformula en el estilo de las respuestas que el propio Qwen2.5-1.5B produce para la misma tarea. El dataset asociado es lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites, configuracion `egr`. Se entrenaron tres epocas y se publican ramas con los pesos tras la primera y la segunda (epoch-1 y epoch-2). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la base instruct.
- Razonamiento multi-salto: el entrenamiento especifico sobre MuSiQue busca mejorar la capacidad de encadenar 2 o 3 pasos de inferencia sobre contexto documental.
- Resolucion de preguntas con evidencia dispersa, tarea central del dataset de entrenamiento.
- Razonamiento matematico basico (MATH, 34,3 % de acierto).
- Generacion de codigo a nivel introductorio (MBPP, 34,5 % de pass rate).
- Seguimiento de instrucciones con formato (IFEval, 31,5 %).
- Razonamiento de sentido comun y cientifico basico (ARC-Challenge, 62,9 %).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning autonomo: no documentadas; el multi-salto aqui se refiere a razonamiento sobre contexto, no a uso de herramientas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Preguntas encadenadas sobre documentacion tecnica: el modelo puede responder consultas que requieren combinar dos o tres fragmentos de un corpus, su tarea de entrenamiento directa, siempre que el contexto se le entregue en el prompt.
- Extraccion de respuestas con evidencia en pipelines de RAG: adecuado para entornos donde el recuperador entrega varios pasajes y el modelo debe sintetizar la respuesta cruzando informacion.
- Prototipado de asistentes de investigacion en ingles: su tamano de 1.500 millones de parametros permite iterar rapidamente en una sola GPU de consumo durante el desarrollo.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible (semilla 42, ramas por epoca) para estudiar el efecto de EGR frente a SFT clasico.
- Clasificacion y respuesta sobre FAQ multietapa: preguntas del tipo "que requisito se menciona en el documento A que afecta al procedimiento del documento B" encajan con su entrenamiento.
- Filtrado y verificacion de respuestas en pipelines de anotacion: puede usarse como modelo barato de primera pasada para descartar respuestas mal fundamentadas antes de recurrir a un modelo mayor.
- Experimentos academicos de razonamiento multi-salto en ingles con recursos limitados, dado que cabe en GPU consumer y la licencia Apache 2.0 permite redistribucion.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 44,9 |
| MuSiQue | Exact match | 35,9 |
| MATH | Accuracy | 34,3 |
| IFEval | Accuracy | 31,5 |
| ARC-Challenge | Accuracy | 62,9 |
| MBPP | Pass rate | 34,5 |

No se proporcionan en la informacion disponible los resultados del modelo base Qwen2.5-1.5B-Instruct en estos mismos benchmarks, por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-5 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe holgadamente en GPU de consumo; tambien puede ejecutarse en CPU con llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repositorio).
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI (etiqueta text-generation-inference presente), llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR (este) | 1,54 B | no disponible | SFT sobre 2.000 preguntas MuSiQue con EGR | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible | SFT + preferencias de Qwen | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | no disponible | SFT + preferencias de Qwen | Qwen Research License | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 128 K | SFT + RLHF de Meta | Llama 3.2 Community License | Hugging Face |

La comparacion cuantitativa de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada; los benchmarks publicados solo cubren este modelo.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se limita a 2.000 ejemplos de MuSiQue en ingles; el rendimiento en dominios fuera de ese formato puede degradarse respecto al modelo base.
- Riesgo de sobreajuste al estilo de respuesta del profesor reescrito: el modelo puede reproducir patrones de formato de las soluciones EGR aunque la evidencia no los respalde.
- Riesgo de alucinacion en preguntas multi-salto cuando la evidencia no esta presente en el contexto, comportamiento comun en modelos de 1,5 B.
- Idiomas: solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Benchmarks medidos con solo tres ejecuciones y sin intervalos de confianza publicados; la variabilidad puede ser apreciable en un modelo de este tamano.
- IFEval de 31,5 % y MBPP de 34,5 % indican un seguimiento de instrucciones y una capacidad de codigo limitados; no es adecuado como modelo principal para agentes o generacion de codigo en produccion.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero el autor no ofrece garantias ni soporte; conviene verificar el cumplimiento de la licencia del modelo base y del dataset MuSiQue en el despliegue final.
- No se documentan en la informacion disponible evaluaciones de sesgo, toxicidad ni robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
