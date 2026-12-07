# beileng/rewrite4-medium-q4km

## Resumen

rewrite4-medium es un modelo de lenguaje especializado en la reescritura de novelas web chinas, desarrollado por el usuario beileng. No es un modelo de generación desde cero, sino una herramienta de "eliminación del tono de IA": recibe un texto narrativo producido por otro modelo (con marcas de probabilidad de estilo artificial insertadas por un clasificador externo jevnovel3 0.8B) y devuelve una versión reescrita que suena más humana, preservando la trama y la personalidad de los personajes. Está afinado a partir de Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros.

La versión publicada en este repositorio es una cuantización GGUF Q4_K_M de 17,0 GB (15,8 GiB), pensada para ejecución local con llama.cpp. El modelo incorpora un cabezal de decodificación especulativa MTP (multi-token prediction) reentrenado y un modo de razonamiento previo (cadena de pensamiento de aproximadamente 6.000 a 10.000 caracteres) antes de emitir el texto final. Su ámbito es exclusivamente el chino (zh) y está orientado a un caso de uso muy concreto dentro del ecosistema de novela web.

Es relevante ahora por dos motivos: representa un ejemplo de modelo vertical hiperespecializado (escritura creativa china) y porque el propio autor advierte en la model card de que esta versión muestra signos de sobreajuste y produce abundantes errores gramaticales en algunos escenarios, recomendando no usarla todavía en producción. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) con cabezal MTP de decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo (llama-server -c 16384); max_tokens de generación recomendado: 10.240 |
| Tipos de cuantizacion | Q4_K_M (este repo); familia: BF16, FP8 (W8A8), NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se afina mediante una combinación de LoRA estratificado con rangos efectivos ajustados por módulo y destilación KL on-policy. El conjunto de datos de entrenamiento es la versión v15 del dataset rewrite-v15, publicada por el mismo autor, orientada a la reescritura de novelas web chinas. El modelo genera primero una cadena de pensamiento de diagnóstico (detección de fórmulas de estilo artificial, calcos de traducción, exceso de descomposición de acciones y problemas de ritmo) y después el texto reescrito.

La innovación técnica destacada es un cabezal MTP (multi-token prediction) reentrenado para decodificación especulativa, que acelera la generación en llama.cpp (--spec-type draft-mtp --draft-max 2). El autor indica que la versión se entrenó con especial atención a tres ejes: expresión NSFW, preservación de formato frontend (etiquetas HTML y barras de estado) y consistencia multilingüe/dialectal. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia al corpus v15.

## Capacidades

- Reescritura de texto narrativo en chino con eliminación de estilo artificial ("去 AI 味").
- Generación de cadena de pensamiento de diagnóstico antes del texto final (etiquetas think).
- Preservación de trama, personalidad de personajes y restricciones del texto original.
- Mantenimiento de formato frontend: etiquetas HTML y barras de estado sin alteración.
- Expresión NSFW especializada (según la model card).
- Consistencia de registro multilingüe y dialectal dentro de textos en chino.
- Decodificación especulativa mediante cabezal MTP integrado.
- Entrada con marcas de puntuación de estilo artificial por frase (formato 【0.xxx】 o 【NA】).
- No es un modelo de creación desde cero ni de continuación de novelas.

## Casos de uso

- Limpieza de textos generados por otros LLM: un pipeline recibe la salida de un modelo generativo, la puntúa con jevnovel3 0.8B y pasa el resultado marcado a rewrite4-medium para obtener una versión con tono más humano antes de publicar en plataformas de novela web.
- Edición asistida para autores de web novel: el modelo diagnostica en su cadena de pensamiento los problemas de estilo (calcos, repeticiones, ritmo) y ofrece una reescritura que el autor puede revisar y adoptar.
- Preservación de formato en publicaciones serializadas: al mantener etiquetas HTML y barras de estado, encaja en flujos que publican capítulos con maquetación incrustada sin romper el renderizado.
- Localización de registro dentro del chino: adapta diálogos y descripciones a un registro más natural manteniendo dialectos y variantes, útil para editoriales digitales.
- Investigación sobre detección y mitigación de estilo artificial: sirve como banco de pruebas para estudiar cómo se manifiesta el "tono de IA" en narrativa china y qué transformaciones lo reducen.
- Procesamiento por lotes en local: con la cuantización IQ4_XS (14,4 GB) o Q4_K_M (17,0 GB) puede ejecutarse en una GPU de 16-24 GB para reescribir capítulos completos de forma privada, sin enviar textos a servicios en la nube.
- Preprocesado para entrenamiento de modelos creativos: generar pares (texto artificial, texto reescrito) como datos de preferencia o de destilación.

## Benchmarks y rendimiento

El autor publica una ablación de parámetros de muestreo sobre 4 textos reales de 1.259 a 2.997 caracteres (6 configuraciones × 3 repeticiones = 72 muestras), medida con la puntuación JEV (menor es mejor) y con el porcentaje de frases con puntuación ≥ 0,3. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino una evaluación interna de estilo.

| Grupo de muestreo | Parámetros | Tasa de truncado | JEV medio (original: 0,1662) | Proporción ≥ 0,3 (original: 21,1 %) |
|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3 % |
| Solo sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1 % |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2 % |
| Temperatura baja | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0 % |
| Recomendado | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 17,0 GB de pesos; el autor indica que cabe en tarjetas de 24 GB y recomienda IQ4_XS (14,4 GB) para GPUs de 16 GB.
- Alternativas de la familia: Q3_K_M (13,7 GB, para 16 GB con contexto amplio), Q8_0 (29,0 GB, para 32 GB o más), FP8 (30,4 GB, para 48-72 GB), NVFP4 (19,7 GB, requiere Blackwell y vLLM), BF16 (54,7 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; RTX 4080/4070 Ti Super o similares de 16 GB para IQ4_XS; A100/H100 para FP8 o BF16.
- Cabe en GPU de consumo: sí, en 24 GB con Q4_K_M y en 16 GB con IQ4_XS.
- Despliegue: llama.cpp / llama-server (formato nativo GGUF), vLLM para FP8/NVFP4, y presumiblemente Ollama por ser GGUF (no confirmado en la información).
- Latencia y throughput: no disponibles. El autor menciona que el cabezal MTP acelera la decodificación especulativa con --draft-max 2, y que vLLM con MTP no soporta min_p (error 400).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | 27,3 B denso | 16.384 (config. ejemplo) | Reescritura de novela web china | Apache 2.0 | GGUF, FP8, NVFP4, BF16 en HF |
| Qwen3.8-27B (base) | 27 B denso | no disponible en la información | Modelo generalista multilingüe | según modelo base | HF |
| rewrite3 (generación anterior) | no disponible | no disponible | Reescritura de novela web china | no disponible | HF (según la model card) |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, especialización y licencia.

## Limitaciones y advertencias

- El autor advierte explícitamente de signos de sobreajuste en esta versión, con abundantes errores gramaticales ("大量语病") en algunos escenarios, y recomienda no usarla todavía.
- Solo soporta chino; no está pensado para otros idiomas.
- No es un modelo de creación ni de continuación: únicamente reescribe textos existentes.
- Requiere el INSTRUCTION.txt específico de rewrite4; usar el de rewrite3 o prescindir de él degrada gravemente el resultado.
- Debe desactivarse repetition_penalty (mantener 1,0): incluso 1,02 provoca pérdida de caracteres, sustituciones extrañas y confusión de pronombres.
- Requiere truncado de cola larga: top_k=20 + top_p=0,90; con vLLM y MTP no se puede usar min_p.
- max_tokens debe llegar a 10.240 para evitar truncar textos de 2.500-3.000 caracteres.
- La cadena de pensamiento es larga (6.000-10.000 caracteres), lo que incrementa el coste de generación.
- Riesgo de alucinación y de alterar hechos o personalidad de personajes, documentado en la ablación (por ejemplo, "毁人设" en la línea base antigua).
- Incluye capacidades NSFW; su uso debe cumplir la legislación aplicable y la propia declaración del autor de no emplearlo para generación ilegal.
- Licencia Apache 2.0 permite uso comercial, pero la calidad actual desaconseja producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q4km
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
