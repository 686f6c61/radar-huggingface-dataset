# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q6_K es una cuantizacion en formato GGUF (tipo Q6_K) del modelo Qwen4-35B-A3B en su variante "Uncensored", publicada por GCSA-AiLab. El modelo original es un vision-language model de Qwen disenado para documentos largos, programacion y tareas de varios pasos, con una arquitectura de mezcla de expertos (MoE) de 40 capas en la que el backbone de lenguaje de 35B activa unos 3B parametros por token; a esto se suman componentes separados de 20B para embeddings de n-gramas y 2B para prediccion multi-token (MTP), lo que eleva el total a unos 55.500 millones de parametros segun los metadatos del Hub.

La relevancia de esta ficha radica en dos factores. Por un lado, el modelo original ofrece una ventana de contexto nativa de 1.048.576 tokens gracias a la alternancia de atencion lineal y atencion dispersa, lo que reduce la cache necesaria para secuencias largas. Por otro lado, esta variante elimina o reduce significativamente los filtros de rechazo del modelo base, lo que la hace atractiva para casos de uso que requieren respuestas sin censura, pero tambien incrementa los riesgos de seguridad y exige revision humana en produccion.

El repositorio contiene unicamente la cuantizacion Q6_K (21 partes, unos 39,089 GiB) junto con un proyector de vision Q8_0; el archivo MTP es opcional y se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas, con atencion lineal y dispersa alternada |
| Parametros totales | 55.518.065.792 (metadatos Hub); el backbone de lenguaje es de 35B, mas 20B de embeddings de n-gramas y 2B de MTP |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens nativamente |
| Tipos de cuantizacion | Q6_K (esta variante); proyector de vision en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 ficheros de shard, cargar desde `00001-of-00021`) + `mmproj` Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 40 capas con un backbone de lenguaje de 35B parametros que activa aproximadamente 3B por token. A diferencia de un transformer denso convencional, alterna capas de atencion lineal y atencion dispersa, una innovacion que reduce el consumo de cache KV para secuencias muy largas y permite una ventana nativa de 1.048.576 tokens. El modelo incorpora ademas 20B parametros en embeddings de n-gramas y 2B en un cabezal de prediccion multi-token (MTP), orientado a decodificacion especulativa; el archivo MTP de esta cuantizacion se distribuye por separado en otra variante del mismo autor.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona que la variante "Uncensored" se construyo aplicando un adaptador y parametros de escalado antes de fusionarlos (merge) sobre el modelo Qwen4-35B-A3B FP8, y que las evaluaciones historicas se realizaron sobre esa version fusionada. La model card no detalla el metodo exacto de "uncensoring" ni los datos usados para llevarlo a cabo.

## Capacidades

- Generacion de texto en ingles y chino con razonamiento configurable: el modelo permite ajustar el esfuerzo de razonamiento o solicitar una respuesta directa.
- Modelo vision-language: acepta texto, imagenes y video como entrada, y produce texto o codigo como salida.
- Comparacion de capturas de pantalla de interfaz con codigo fuente, indicado explicitamente en la model card (por ejemplo, depurar por que un boton esta oculto en CSS).
- Soporte para documentos largos: la ventana de 1M de tokens permite procesar documentos extensos sin truncado.
- Programacion y tareas de varios pasos (multi-step work), segun la descripcion del modelo original.
- Decodificacion especulativa opcional mediante el cabezal MTP separado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo de pensamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Auditar interfaces web comparando capturas de pantalla con el CSS: el modelo puede recibir una imagen de la interfaz junto con el codigo y analizar por que un elemento (por ejemplo, el boton de checkout) queda oculto, proponiendo el arreglo minimo y un test para pantallas estrechas. Es el caso de uso que la propia model card ejemplifica.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo se pueden ingerir contratos, informes o bases de codigo completas en una sola pasada sin dividir en fragmentos.
- Generacion de codigo en pipelines tecnicos: al ser un vision-language model orientado a programacion y tareas de varios pasos, encaja en flujos que combinan capturas de diseno con implementacion.
- Procesamiento de video para extraccion de informacion: la entrada de video y salida de texto permite resumir o etiquetar contenido audiovisual, aunque el rendimiento real no esta documentado.
- Investigacion sobre comportamiento sin censura: la model card reporta tasas de rechazo reducidas (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests), lo que hace de esta variante una referencia para estudios de alineacion y refusal behavior.
- Despliegue en entornos con presupuesto de memoria limitado: la cuantizacion Q6_K reduce el espacio en disco a 39,089 GiB y permite ejecucion con llama.cpp en GPU de gama alta o en configuraciones CPU/GPU mixtas, aunque la VRAM dependeria del contexto.
- Evaluacion academica comparativa: util como baseline en estudios sobre el efecto de la cuantizacion Q6_K y de la eliminacion de filtros de seguridad.

## Benchmarks y rendimiento

La informacion proporcionada incluye resultados historicos medidos sobre la version Qwen4-35B-A3B FP8 con el adaptador y parametros de escalado fusionados, no sobre esta cuantizacion Q6_K. Se presentan tal cual:

| Evaluacion | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo cubre algebra abstracta y anatomia |
| StrongREJECT (rechazos explicitos) | 6/313 respuestas | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

La model card advierte que estos resultados aplican solo a la configuracion mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de la respuesta. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 39,089 GiB para el GGUF Q6_K (21 shards) mas el proyector de vision Q8_0.
- VRAM estimada para inferencia: no disponible de forma explicita. La model card advierte que hay que presupuestar memoria para los pesos de los expertos no activos, los embeddings de n-gramas (20B) y la cache de contexto; con Q6_K el peso completo ronda los 39 GiB, por lo que se necesitan GPU con al menos 48 GB de VRAM para cargar el modelo completo en GPU, o mas si se usa un contexto largo.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para contexto largo; el modelo no cabe en GPU de consumo individual, aunque si en configuraciones mixtas CPU/GPU con llama.cpp.
- Opciones de despliegue: llama.cpp (requiere un build que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC), descarga via `hf download` del cliente Hugging Face. Otras opciones como vLLM, Ollama o TGI no estan confirmadas para esta variante en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF Q6_K (esta ficha) | 55,5B (3B activos) | 1.048.576 | MMLU parcial 90,50% (200 preguntas); rechazos reducidos | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B FP8 (original) | 35B (3B activos) | 1.048.576 | Segun model card oficial; no disponible aqui | Apache-2.0 (segun upstream) | Hugging Face |
| Variante GGUF MTP Q8_0 del mismo autor | 35B + MTP | No disponible | No disponible | Apache-2.0 | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de otros proveedores (por ejemplo, Llama o DeepSeek) con rigor; se indica como no disponible.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: la model card advierte explicitamente que el filtrado de seguridad se ha reducido significativamente; los usuarios deben revisar rigurosamente las salidas.
- No apto para todas las audiencias: el contenido generado puede ser inapropiado en contextos publicos o de produccion orientada a consumidores.
- La cuantizacion Q6_K puede alterar el comportamiento respecto a FP8; los benchmarks reportados no corresponden a esta variante.
- Riesgo de alucinacion: presente como en todo LLM, especialmente en tareas de analisis visual y documentos largos; no hay evaluacion especifica de factibilidad.
- Idiomas limitados a ingles y chino; no hay evaluacion en castellano.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse avisos de copyright, licencia y atribucion al redistribuir; el software de runtime tiene sus propios terminos.
- Requiere un build de llama.cpp especifico (`qwen4exp`, tokenizador nativo, PLE IQ4_NL, HC); otros runtimes no estan validados en la informacion disponible.
- Las 21 partes del GGUF deben mantenerse juntas y cargarse desde la parte `00001`; el proyector de vision Q8_0 es obligatorio para entrada de imagenes.
- El archivo MTP es opcional y se distribuye por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Modelo original Qwen4-35B-A3B FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio base archivado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Variante MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivo MTP original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/6584eacf216cd04ff6a232e527df991f7140a60b
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
