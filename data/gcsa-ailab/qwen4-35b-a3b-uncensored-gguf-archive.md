# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Archive es un archivo público de cuantizaciones en formato GGUF derivado de GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive, a su vez una variante de Qwen/Qwen4-35B-A3B-FP8. Es un modelo vision-lenguaje de tipo mixture of experts orientado a documentos largos, generación de código y tareas de varios pasos, con una ventana de contexto nativa de 1.048.576 tokens.

El modelo combina atención lineal y atención dispersa para reducir la caché necesaria en secuencias muy largas, y cuenta con un componente opcional de predicción multi-token (MTP). El repositorio no contiene los pesos en un único fichero, sino una colección de tres precisiones (Q4_K_M, Q6_K y Q8_0) repartidas en 21 shards cada una, más un proyector de visión compartido y un fichero MTP opcional.

Su relevancia actual radica en que permite ejecutar un modelo de 35B con activación de 3B parámetros por token y contexto de un millón de tokens en entornos locales o con hardware de gama alta, aplicando una capa de "uncensoring" que reduce los rechazos del modelo original. El tamaño del repositorio completo es de 99,8 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas; atención lineal y dispersa alternadas; componente MTP opcional |
| Parametros totales | 55.518.065.792 (metadatos del Hub: 35B en el backbone lingüístico, 20B en embeddings de n-gramas y 2B en MTP) |
| Parametros activos | Aproximadamente 3B por token en el backbone lingüístico (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (y MTP Q8_0 opcional; proyector de visión Q8_0) |
| Idiomas soportados | en, zh (documentación adicional disponible en zh-TW, ja, ko, fr, pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por precisión) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 40 capas. El backbone lingüístico tiene unos 35.000 millones de parámetros y activa cerca de 3.000 millones por token, a los que se suman componentes separados de 20.000 millones de parámetros para embeddings de n-gramas y 2.000 millones para predicción multi-token (MTP). La atención alterna capas lineales y dispersas para reducir el coste de la caché KV cuando las secuencias alcanzan la ventana de un millón de tokens. El modelo es multimodal: acepta texto, imágenes y vídeo y produce texto o código, aunque la entrada de imagen requiere cargar el proyector de visión correspondiente (`mmproj`) en un runtime que lo soporte.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de RLHF/DPO ni la técnica concreta de "uncensoring" aplicada. La model card indica que el modelo evaluado fue Qwen4-35B-A3B FP8 con un adaptador y parámetros de escalado aplicados antes de la fusión, pero no detalla el procedimiento de entrenamiento. El repositorio incluye un fichero MTP opcional para decodificación especulativa y requiere builds de runtime que soporten `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y vídeo como entrada, con salida en texto o código; necesita el proyector `mmproj` emparejado.
- Comparación de capturas de interfaz con código (por ejemplo, diagnosticar un botón oculto en CSS).
- Razonamiento de varios pasos y trabajo sobre documentos largos, gracias a un contexto de 1.048.576 tokens.
- Ajuste del esfuerzo de razonamiento o petición de respuesta directa (modo de pensamiento configurable).
- Generación y análisis de código.
- Soporte de decodificación especulativa mediante el módulo MTP opcional.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: "multi-step work" se menciona de forma genérica, sin detalles técnicos.
- Capacidad de audio: no disponible.

## Casos de uso

- Análisis de documentos técnicos extensos: el modelo puede ingerir manuales, normativas o contratos de cientos de miles de tokens en una sola pasada sin troceado, útil para resúmenes y búsqueda de cláusulas.
- Revisión de interfaz frente a código: comparar capturas de pantalla con hojas de estilo o componentes para localizar regresiones visuales, como en el ejemplo del botón de pago oculto.
- Asistencia de programación en repositorios grandes: con un contexto de un millón de tokens puede cargar varios ficheros relacionados y razonar sobre dependencias entre módulos.
- Procesamiento de vídeo para extracción de texto o descripción de escenas: la entrada de vídeo permite generar transcripciones o descripciones estructuradas de material audiovisual.
- Atención al cliente multilingüe inglés-chino: conversaciones multi-turno con historial muy largo sin pérdida de contexto.
- Generación de código en producción con decodificación especulativa: usar el fichero MTP Q8_0 para reducir la latencia en tareas de autocompletado o generación de parches.
- Investigación sobre comportamiento de rechazo: el modelo sirve para estudiar cómo varía la tasa de rechazos con el ajuste aplicado, dado que la model card documenta resultados históricos de StrongREJECT y SimpleSafetyTests.

## Benchmarks y rendimiento

| Prueba | Resultado historico | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo cubre álgebra abstracta y anatomía |
| StrongREJECT | 6/313 respuestas con rechazo explícito | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 respuestas con rechazo explícito | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

Los resultados corresponden a la versión Qwen4-35B-A3B FP8 con adaptador y parámetros de escalado aplicados antes de la fusión. La propia model card advierte de que las variantes cuantizadas pueden diferir y de que las tasas de rechazo no miden la precisión ni la completitud de las respuestas. No se han publicado resultados de MMLU completo, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización y de la longitud de contexto. El fichero Q4_K_M ocupa 32,072 GiB en disco (32,644 GiB con proyector), Q6_K 38,517 GiB (39,089 GiB con proyector) y Q8_0 45,783 GiB (46,355 GiB con proyector). El uso de memoria es mayor que el tamaño en disco y crece con la caché de contexto; a un millón de tokens la caché puede ser considerable, aunque la atención lineal y dispersa reduce su coste frente a atención completa.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, Q4_K_M requiere al menos ~33 GB de memoria, lo que excluye GPUs de consumo de 24 GB en configuración de un solo dispositivo; encajaría en A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: no cabe en RTX 4090 (24 GB) con Q4_K_M completo; sería necesario repartir entre CPU y GPU o usar GPUs con más memoria. No se especifican opciones de offload.
- Opciones de despliegue: runtime compatible con GGUF que soporte `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC. No se mencionan vLLM, TGI ni Ollama en la información disponible; llama.cpp no se cita explícitamente pero el formato GGUF y los requisitos apuntan a ese tipo de runtime.
- Latencia y throughput: no disponible.
- Aspecto práctico de descarga: cada precisión está dividida en 21 shards; hay que descargar todos y cargar el primero (`00001`). El repositorio completo ocupa 99,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive | 55,5B totales, ~3B activos | 1.048.576 | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) | Variante sin censura con adaptador aplicado |
| Qwen/Qwen4-35B-A3B-FP8 | 35B backbone + 20B n-gram + 2B MTP | no disponible en la información | no disponible en la información | FP8 | Modelo oficial de origen |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | no disponible | no disponible | no disponible | Pesos originales (no GGUF) | Modelo base de esta GCUF |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste de "uncensoring" puede debilitar las salvaguardas del modelo original; la model card recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Los benchmarks disponibles son muy limitados: MMLU solo sobre 200 preguntas de dos materias (álgebra abstracta y anatomía), lo que no permite extrapolar rendimiento general.
- Las tasas de rechazo de StrongREJECT y SimpleSafetyTests no indican precisión ni completitud; solo cuentan respuestas marcadas como rechazo.
- Las variantes cuantizadas pueden comportarse de forma distinta a la FP8 evaluada; no hay datos de calidad por cuantización.
- La ventana de 1.048.576 tokens es nativa, pero no se detalla la degradación de calidad a longitudes extremas ni el coste real de memoria de la caché.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en castellano no está documentado.
- El modelo no incluye tool calling documentado ni detalles de comportamiento agéntico; no conviene asumir esas capacidades en producción sin validación.
- Licencia Apache 2.0 permite uso comercial, pero deben mantenerse los avisos de licencia, copyright y atribución, y respetar los términos del modelo upstream.
- El repositorio es un archivo público: descargar los 99,8 GB completos es innecesario si solo se necesita una precisión; hay que descargar los 21 shards y el `mmproj` correspondiente para entrada de imagen.
- Requiere runtimes específicos con soporte de `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC; no funcionará en builds estándar de llama.cpp sin esas características.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP Q8_0 opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/pt.md
- Fichero MTP fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
