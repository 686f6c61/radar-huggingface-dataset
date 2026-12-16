# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B-FP8, publicada por GCSA-AiLab. Se trata de un modelo vision-lenguaje de arquitectura mixture of experts (MoE) orientado a documentos largos, programacion y tareas multi-paso. El backbone de lenguaje tiene 35.000 millones de parametros y activa aproximadamente 3.000 millones por token (de ahi el sufijo A3B), con una ventana de contexto nativa de 1.048.576 tokens.

La variante "Uncensored" se presenta como un ajuste que reduce los rechazos del modelo base: segun la model card, en la version FP8 original con el adaptador aplicado se registraron 6/313 rechazos explicitos en StrongREJECT y 10/100 en SimpleSafetyTests. Esta version concreta esta cuantizada en NVFP4 mediante compressed-tensors, lo que reduce el peso en disco del repositorio a unos 46,9 GB.

Su relevancia radica en combinar una ventana de contexto de un millon de tokens con un modelo MoE de activacion dispersa (3B activos), lo que permite desplegar capacidades de razonamiento y vision a un coste computacional por token mucho menor que un modelo denso de 35B. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas con atencion lineal y dispersa alternada |
| Parametros totales | 35B en el backbone de lenguaje (mas 20B en embeddings n-gram y 2B en multi-token prediction segun la model card) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (compressed-tensors), 8-bit segun tags |
| Idiomas soportados | Zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas que alterna atencion lineal y atencion dispersa para reducir el coste de la cache KV en secuencias largas. El backbone de lenguaje activa unos 3.000 millones de parametros por token sobre un total de 35.000 millones. Ademas incorpora componentes separados: 20.000 millones de parametros en embeddings n-gram y 2.000 millones en multi-token prediction (MTP), segun la model card. El pipeline es image-text-to-text, con entrada de texto, imagenes y video, y salida de texto o codigo.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Si menciona que el modelo permite ajustar el esfuerzo de razonamiento o solicitar una respuesta directa, y que el ajuste "Uncensored" se aplico como adaptador con parametros de escalado fusionados antes de la cuantizacion. No se especifican detalles de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo de razonamiento configurable.
- Generacion y analisis de codigo, incluida la comparacion de capturas de interfaz con el codigo CSS correspondiente.
- Procesamiento de imagenes y video como entrada (pipeline image-text-to-text).
- Ventana de contexto de 1.048.576 tokens para documentos largos.
- Capacidad multilingue limitada a chino y ingles.
- Modo de respuesta directa o razonamiento extendido segun la peticion.
- Reduccion de rechazos respecto al modelo base (variante "Uncensored").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin troceado, manteniendo coherencia entre secciones.
- Revision de interfaces frente a codigo: a partir de una captura de pantalla y el CSS o HTML asociado, el modelo identifica discrepancias (por ejemplo, un boton de checkout oculto) y propone el cambio minimo y un test para pantallas estrechas.
- Asistencia de programacion en repositorios grandes: la ventana de contexto permite cargar varios ficheros y dependencias para tareas de refactorizacion o depuracion multi-archivo.
- Procesamiento de video para extraccion de texto o codigo: el pipeline admite video como entrada, util para transcribir o analizar tutoriales tecnicos y demos de interfaz.
- Razonamiento con esfuerzo configurable: en tareas de matematicas o logica se puede activar el modo de razonamiento extendido; en consultas simples se solicita respuesta directa para reducir latencia.
- Despliegue en produccion con licencia permisiva: la licencia Apache 2.0 y la cuantizacion NVFP4 permiten integrar el modelo en servicios comerciales con menor huella de memoria que la version FP8.
- Evaluacion de seguridad y red-teaming: la variante Uncensored, con tasas de rechazo reducidas, es adecuada para estudiar comportamientos del modelo en entornos controlados de investigacion.

## Benchmarks y rendimiento

La model card solo reporta resultados historicos de la version FP8 con el adaptador aplicado, no de esta cuantizacion NVFP4:

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a algebra abstracta y anatomia |
| StrongREJECT (rechazos explicitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas |

La model card advierte que estos resultados aplican solo a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en disco; la memoria en ejecucion depende del runtime y de la longitud de contexto. Con NVFP4 (4 bits) el peso del backbone de 35B ronda los 17-18 GB, pero hay que sumar los 20B de embeddings n-gram y los 2B de MTP, por lo que el total de pesos se acerca a los 45-50 GB.
- GPU recomendadas: H100 o A100 de 80 GB para contexto largo; GPUs de 48 GB (L40S, A6000) pueden ser suficientes con contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con el conjunto completo de pesos; requeriria offloading o recortes.
- Opciones de despliegue: vLLM (la model card enlaza una guia USAGE.md para vLLM); se requiere un runtime que soporte qwen4_moe y NVFP4 (compressed-tensors). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 | 35B (+22B extra) | ~3B | 1.048.576 | Apache 2.0 | Cuantizado NVFP4, variante Uncensored |
| Qwen4-35B-A3B-FP8 (base) | 35B (+22B extra) | ~3B | 1.048.576 | Apache 2.0 | Version FP8 original, con rechazos mayores |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada; al ser una variante "Uncensored" con rechazos reducidos, es previsible que genere contenido que el modelo base rechazaria.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; la model card advierte que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- Limitaciones de contexto e idioma: solo chino e ingles; el contexto usable depende de los ficheros, el runtime y la memoria disponible, no solo del limite nativo de 1.048.576 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "Uncensored" traslada al usuario la responsabilidad sobre el contenido generado.
- Caveats para produccion: la cuantizacion NVFP4 puede degradar la calidad respecto a FP8; los resultados de MMLU reportados (90,50% sobre 200 preguntas de dos materias) no son representativos del rendimiento global; el modelo tiene 0 descargas y 0 likes, sin evidencia de adopcion en produccion.
- La model card indica que A3B significa ~3B parametros activos por token, pero hay que presupuestar memoria para el resto de pesos expertos, los embeddings n-gram y la cache de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio de archivos fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/tree/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/NVFP4
- Guia de uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/NVFP4/USAGE.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/en.md
