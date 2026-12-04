# kaitchup/LFM3-1.7B-chimachima-kaiPTQ

## Resumen

LFM3-1.7B-chimachima-kaiPTQ es una coleccion de cinco checkpoints experimentales cuantizados del modelo LiquidAI/LFM3-1.7B, publicados por el usuario kaitchup (The Kaitchup). No se trata de un modelo nuevo entrenado desde cero, sino de un trabajo de compresion post-entrenamiento (PTQ, post-training quantization) que reduce el modelo original de aproximadamente 1,7 mil millones de parametros a ficheros de entre 493 MB y 1,49 GB, manteniendo en lo posible la fidelidad respecto al modelo en BF16.

La relevancia de esta publicacion esta en la tecnica: los checkpoints usan el contenedor GGUF pero no son GGUF convencionales. Incorporan matrices en formatos ITQ y QTIP que llama.cpp y otros runtimes GGUF estandar no pueden cargar; solo el checkpoint de 1,5 GB emplea exclusivamente formatos GGML. Para ejecutarlos hace falta el motor propio kaiLLM del autor. Es, por tanto, material de investigacion sobre cuantizacion de precision mixta, no un artefacto listo para produccion con herramientas convencionales.

El modelo base, LFM3-1.7B de Liquid AI, es un modelo conversacional de generacion de texto con modo de razonamiento (etiquetas think). Esta ficha describe la version cuantizada, cuyas metricas de calidad se miden como tasa de aceptacion esperada (EAR) frente al BF16, no como benchmarks absolutos de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3 de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 955.474.250 (segun safetensors del repo); el modelo base se denomina 1.7B |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precision mixta PTQ con matrices ITQ y QTIP; el checkpoint de 1,5 GB usa solo formatos GGML |
| Idiomas soportados | no disponible (el set de evaluacion incluye texto web en 8 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (contenedor), con matrices ITQ/QTIP no compatibles con llama.cpp |
| Tamano de ficheros | 0,49 GB / 0,74 GB / 0,97 GB / 1,24 GB / 1,49 GB (GB decimales) |
| Motor de inferencia | kaiLLM (0.1.0rc6 o superior para los checkpoints de 750 MB y 1 GB v2.0) |

## Arquitectura y entrenamiento

El modelo no se entrena: se cuantiza. El autor parte de LiquidAI/LFM3-1.7B en BF16 y aplica un esquema de precision mixta por capa, asignando a cada matriz un formato de almacenamiento distinto (ITQ, QTIP o GGML segun el checkpoint). Las 133 vectores de normalizacion, convolucion y RoPE se mantienen en F32, igual que en los GGUF oficiales. Los mapas de calor publicados en la model card detallan el formato de cada matriz.

La calibracion es el punto metodologico interesante: las versiones v2.0 de 500 MB, 750 MB y 1 GB se calibraron sobre las propias trazas de razonamiento de LFM3, no solo sobre texto web. Segun el autor, esto eleva el EAR@10 en el conjunto reservado de 87,1% a 90,4% (750 MB) y de 93,4% a 94,4% (1 GB), y reduce la divergencia KL respecto a BF16 un 43% y un 30% respectivamente. El coste es que estos checkpoints "piensan" mas tiempo y dejan mas preguntas sin respuesta dentro del limite de tokens.

La evaluacion se hizo con el motor de kaiLLM sobre una RTX 3060, comparando contra los 100 tokens mas probables del GGUF BF16 oficial de Liquid AI, sobre 184 secuencias reservadas (433k tokens) en 11 dominios con ponderacion equitativa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Modo de razonamiento con etiquetas think, activable en la generacion.
- Razonamiento sobre problemas tipo MMLU-Pro, MATH-500, HumanEval e IFEval (usados en la evaluacion del autor).
- Generacion de codigo (HumanEval figura entre los conjuntos de evaluacion).
- Seguimiento de instrucciones (IFEval).
- Procesamiento de texto multilingue: el conjunto de evaluacion incluye texto web en 8 idiomas, aunque no se especifica la lista ni el nivel de competencia.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es solo texto.

## Casos de uso

- Investigacion en cuantizacion: reproducir y comparar el esquema de precision mixta ITQ/QTIP frente a GGUF convencional, usando los cinco tamanos como curva de compromiso tamano-calidad.
- Despliegue en hardware muy limitado: el checkpoint de 500 MB (493 MB) permite ejecutar un modelo de ~1,7B en equipos con poca memoria, aceptando una tasa de aceptacion frente a BF16 del 83,2% (EAR@10).
- Evaluacion de calibracion con trazas de razonamiento: el caso de las v2.0 sirve para estudiar como la calibracion sobre cadenas de pensamiento afecta al comportamiento del modelo cuantizado (piensa mas, responde menos dentro de un limite fijo).
- Pruebas de robustez de runtimes: util para verificar el comportamiento de kaiLLM frente a llama.cpp, ya que los ficheros ITQ/QTIP no cargan en runtimes GGUF estandar.
- Prototipado de asistentes conversacionales en local: con temperatura 1.0, top-p 0.95 y top-k 20 y razonamiento activado, segun recomienda el autor, para experimentar con dialogos multi-turno sin depender de la nube.
- Benchmarking interno de infraestructura: el checkpoint de 1,5 GB, al usar solo formatos GGML, permite comparar la ruta estandar frente a la ruta kaiLLM con el mismo modelo base.
- Docencia y divulgacion: los mapas de precision por capa y las curvas EAR@10/EAR@100 son material didactico directo sobre cuantizacion post-entrenamiento.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad frente a BF16 (EAR, Expected Acceptance Rate), no de capacidad absoluta. Conjunto reservado de 184 secuencias (433k tokens) en 11 dominios.

| Checkpoint | Tamano (GB) | EAR@10 (%) |
|---|---:|---:|
| chimachima 500 MB v2.0 | 0,4935 | 83,22 |
| chimachima 750 MB v2.0 | 0,7382 | 90,36 |
| chimachima 1 GB v2.0 | 0,9693 | 94,39 |
| chimachima 1.25 GB | 1,2429 | 95,37 |
| chimachima 1.5 GB | 1,4932 | 97,64 |
| 500 MB anterior (17 nov) | 0,4935 | 80,26 |
| 500 MB primera version | 0,4937 | 77,28 |
| 750 MB anterior (17 nov) | 0,7382 | 87,08 |
| 750 MB primera version | 0,7383 | 87,41 |
| 1 GB primera version | 0,9710 | 93,40 |

Prueba complementaria en 60 preguntas de GPQA Diamond con limite de 8.192 tokens (porcentaje de preguntas sin respuesta): 750 MB v2.0, 38% (version anterior 43%); 1 GB v2.0, 45% (version anterior 45%); BF16, 52%. El propio autor advierte que 60 preguntas son insuficientes para separar estos ficheros.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre ~0,5 GB y ~1,5 GB solo para los pesos, mas overhead de KV cache y activaciones; el total depende del contexto configurado (no disponible).
- GPU recomendadas: no se especifican; el autor valido los checkpoints en una RTX 3060.
- Cabe en GPU de consumo: si, en todas las tarjetas con al menos 2-3 GB de VRAM libre, dado el tamano de los ficheros.
- Despliegue: exclusivamente con kaiLLM (instalacion desde la rama main del repositorio; los checkpoints de 750 MB y 1 GB v2.0 requieren 0.1.0rc6 o superior). No compatible con llama.cpp, Ollama, vLLM ni TGI para los ficheros con ITQ/QTIP; el checkpoint de 1,5 GB usa solo formatos GGML, pero la model card no confirma compatibilidad con llama.cpp.
- Latencia y throughput: no disponibles. El autor menciona que las v2.0 "piensan mas tiempo" que las versiones anteriores, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-chimachima-kaiPTQ (1,5 GB) | 955M (safetensors) | no disponible | EAR@10 97,64% vs BF16 | lfm1.0 | HF, solo kaiLLM |
| LFM3-1.7B-chimachima-kaiPTQ (500 MB) | 955M | no disponible | EAR@10 83,22% vs BF16 | lfm1.0 | HF, solo kaiLLM |
| LiquidAI/LFM3-1.7B (BF16) | ~1,7B (denominacion) | no disponible | referencia | lfm1.0 | HF, runtimes estandar |
| Otros GGUF del mismo modelo base | no disponible | no disponible | no disponible | lfm1.0 | HF, llama.cpp |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros con matrices ITQ y QTIP no cargan en llama.cpp ni en otros runtimes GGUF; dependen de kaiLLM, un motor joven (version 0.1.0rc6) mantenido por el propio autor.
- Caracter experimental: el autor los describe explicitamente como "five experimental kaiPTQ checkpoints" y pide probarlos antes de fiarse de sus numeros.
- Mayor tasa de no respuesta: las v2.0 calibradas con trazas de razonamiento piensan mas y dejan mas preguntas sin contestar dentro de un limite fijo de tokens (38% y 45% en GPQA Diamond frente al 52% de BF16, en una muestra de solo 60 preguntas).
- Perdida de fidelidad medible: incluso el mejor checkpoint queda en 97,64% de EAR@10 frente a BF16; el de 500 MB baja al 83,22%, con degradacion esperable en tareas sensibles.
- Evaluacion limitada: los resultados de capacidad se apoyan en conjuntos usados para calibracion o en muestras pequenas; no hay benchmarks estandar publicados.
- Idiomas: no se declara lista de idiomas soportados ni nivel de competencia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Licencia lfm1.0: conviene revisar el fichero LICENSE antes de cualquier uso comercial, ya que la model card no detalla las restricciones.
- Fechas de publicacion: el repositorio figura creado el 13 de noviembre de 2026 y actualizado el 25 de noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaitchup/LFM3-1.7B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Motor kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers citados en los tags (arXiv): 2605.00649, 2604.18556, 2505.22988, 2406.11235 (titulos no disponibles en la informacion proporcionada)
