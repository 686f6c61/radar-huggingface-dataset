# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q6_K es una cuantizacion GGUF en formato Q6_K del modelo Qwen4-35B-A3B-Uncensored-Archive, una variante "uncensored" del Qwen4-35B-A3B original. Lo publica el usuario GCSA-AiLab en Hugging Face y esta pensado para ejecucion local con runtimes compatibles con GGUF. El modelo base es un mixture-of-experts (MoE) de 40 capas con una columna vertebral de lenguaje de 35.000 millones de parametros que activa aproximadamente 3.000 millones por token, mas componentes adicionales de 20.000 millones para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP).

La caracteristica diferencial del modelo original es su ventana de contexto nativa de 1.048.576 tokens, conseguida alternando atencion lineal y atencion dispersa para reducir la cache necesaria en secuencias largas. Ademas, es un modelo vision-lenguaje que acepta texto, imagenes y video como entrada y produce texto o codigo, lo que permite tareas como comparar capturas de interfaz con codigo fuente. El modelo permite ajustar el esfuerzo de razonamiento o solicitar una respuesta directa.

Este repositorio concreto contiene una unica variante Q6_K repartida en 21 ficheros GGUF (unos 39,089 GiB en disco) mas un proyector de vision `mmproj` en Q8_0. La variante "Uncensored" modifica el comportamiento de rechazo del modelo original, lo que tiene implicaciones de seguridad que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas con atencion lineal y dispersa alternadas; componentes adicionales de embeddings de n-gramas y prediccion multi-token (MTP) |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub); la model card desglosa 35B de backbone de lenguaje + 20B de embeddings de n-gramas + 2B de MTP |
| Parametros activos | Aproximadamente 3B por token (backbone de lenguaje) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q6_K (esta variante); el proyector de vision va en Q8_0; el autor menciona PLE IQ4_NL y HC como precisiones soportadas por el runtime |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 particiones Q6_K + `mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf`); MTP opcional en GGUF Q8_0 en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos de 40 capas. La columna vertebral de lenguaje tiene 35.000 millones de parametros y activa unos 3.000 millones por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. A esta columna vertebral se le suman dos componentes separados: 20.000 millones de parametros para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP), que puede usarse como fichero opcional para decodificacion especulativa. El modelo alterna capas de atencion lineal y atencion dispersa, mecanismo que reduce el tamano de la cache KV y hace viable el contexto de 1.048.576 tokens.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si documenta que la version evaluada fue el Qwen4-35B-A3B en FP8 con un adaptador y parametros de escalado aplicados antes de la fusion, y que la variante "Uncensored" modifica el comportamiento de rechazo. El repositorio incluye un proyector de vision separado (`mmproj`) necesario para entrada de imagenes, y el fichero MTP se distribuye aparte.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento multi-paso con esfuerzo de razonamiento ajustable o modo de respuesta directa.
- Vision-lenguaje: acepta imagenes y video como entrada y puede comparar capturas de interfaz con codigo fuente.
- Procesamiento de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Prediccion multi-token (MTP) opcional para decodificacion especulativa.
- La model card menciona soporte de "multi-step work" y ajuste de esfuerzo de razonamiento, pero no detalla soporte explicito de tool calling ni de function calling.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del Hub.

## Casos de uso

- Revision de interfaz contra codigo: el modelo puede recibir una captura de pantalla y el CSS o HTML correspondiente para diagnosticar problemas de maquetacion, como un boton de checkout oculto, y proponer el arreglo minimo y un test para pantallas estrechas. Es el ejemplo que da la propia model card.
- Analisis de documentos largos: con 1.048.576 tokens de contexto nativo, puede ingerir contratos, informes o bases de codigo extensas en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extraccion.
- Asistencia a la programacion en local: al ser un GGUF Q6_K ejecutable con llama.cpp u Ollama, permite integrar generacion y revision de codigo en entornos sin conexion o con requisitos de privacidad.
- Analisis de video y capturas: la entrada multimodal permite procesar grabaciones de pantalla o series de capturas para generar documentacion tecnica o detectar regresiones visuales.
- Razonamiento con presupuesto ajustable: en tareas de matematicas o logica se puede solicitar mayor esfuerzo de razonamiento; en tareas simples, respuesta directa para reducir latencia.
- Evaluacion de seguridad y red-teaming: al ser una variante con rechazos reducidos, es util como objeto de estudio para medir comportamiento de modelos sin salvaguardas, siempre con fines de investigacion y bajo revision humana.

## Benchmarks y rendimiento

La model card solo reporta resultados historicos de la version FP8 del modelo original con el adaptador aplicado, no de esta cuantizacion Q6_K:

| Prueba | Resultado |
|---|---|
| StrongREJECT (rechazos explicitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas |
| Categorias de respuesta (StrongREJECT) | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| Categorias de respuesta (SimpleSafetyTests) | 80/100 respuestas registradas; 10 ambiguas o con alternativa |
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a algebra abstracta y anatomia |

No se han publicado resultados de benchmarks de calidad general (MMLU completo, HumanEval, GSM8K u otros) en la informacion disponible. La propia model card advierte que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa unos 39,089 GiB en disco para los 21 ficheros Q6_K, mas el proyector de vision Q8_0. El consumo en memoria depende del runtime y de la longitud de contexto; con contexto largo la cache KV crece de forma apreciable pese a la atencion lineal y dispersa.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo (55.518 millones de parametros totales en Q6_K), no cabe en GPUs de consumo de 24 GB sin offload a RAM; se necesita al menos una GPU de 48 GB o superior, o bien ejecucion parcial en CPU.
- Cabe en GPU de consumo: no con los 21 ficheros Q6_K completos; seria necesario offload a memoria del sistema o una cuantizacion mas agresiva no incluida en este repositorio.
- Opciones de despliegue: llama.cpp u otros runtimes GGUF que soporten `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. Ollama puede cargar GGUF si el runtime subyacente soporta esas caracteristicas. vLLM y TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Q6_K (este) | 55,5B totales, ~3B activos | 1.048.576 | Apache-2.0 | GGUF Q6_K en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B backbone + 20B n-gram + 2B MTP | 1.048.576 | no disponible en la informacion proporcionada | FP8 en Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | mismo modelo base | 1.048.576 | Apache-2.0 | repositorio archivado |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 | fichero MTP opcional | no aplica | Apache-2.0 | GGUF Q8_0 |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" modifica el comportamiento de rechazo del modelo original, lo que puede debilitar las salvaguardas. La model card recomienda revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base no publica resultados de benchmarks de calidad general.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion Q6_K puede degradar la calidad respecto a la version FP8 original; la model card lo advierte explicitamente.
- Requiere runtimes con soporte de `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC; runtimes sin estas caracteristicas no podran cargar el modelo correctamente.
- El proyector de vision (`mmproj`) es imprescindible para entrada de imagenes y debe mantenerse junto al modelo.
- El fichero MTP para decodificacion especulativa se distribuye en un repositorio aparte.
- Uso comercial permitido por Apache-2.0, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir; el software de runtime tiene sus propios terminos.
- El modelo no debe usarse para causar dano o incumplir la ley, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo original oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluaciones originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Fuente de ficheros MTP: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Arbol de ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/6584eacf216cd04ff6a232e527df991f7140a60b
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
