# birdhackor/tiny-perceptron-course-models

## Resumen

`tiny-perceptron-course-models` es un repositorio educativo publicado por el usuario `birdhackor` que contiene los pesos de un curso en chino tradicional sobre construcción de modelos desde cero. El componente principal son dos variantes entrenadas íntegramente por el autor, sin cargar redes preentrenadas: una de mezcla de expertos (MoE) y otra densa (Dense), ambas con un núcleo de texto compartido y tres entradas perceptivas para imagen, OCR y audio.

El modelo está diseñado para tareas acotadas y explícitamente definidas: peticiones de texto finitas en chino, clasificación de tres clases de Fashion-MNIST, lectura de 12 caracteres tradicionales en una región ROI de 1 a 4 caracteres, clasificación de temas de audio bancario de MInDS-14 y generación de peticiones de calculadora que un ejecutor real resuelve. No es un asistente generalista.

Es relevante como material didáctico y como referencia reproducible de entrenamiento desde cero, con conjuntos de datos fijados por hash, recetas de entrenamiento, resultados de test completos y comparación entre arquitecturas MoE y Dense en el mismo marco de evaluación. El repositorio también conserva experimentos de capítulos anteriores y una extensión basada en Qwen3-VL y Whisper que no forma parte del entrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención multi-cabeza (4 query heads, 2 KV heads), 4 capas, width 256, FFN hidden 512; variantes MoE (4 expertos FFN por capa, top-2) y Dense |
| Parametros totales | MoE: 5.447.107 (incluye tres entradas perceptivas); Dense: 2.288.067 |
| Parametros activos | MoE: 3.036.928 por token de texto; Dense: 1.981.184 |
| Longitud de contexto | 512 posiciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino (zh), según la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con `model-config.json`, `tokenizer.json` e `inference-manifest.json`) |

## Arquitectura y entrenamiento

El núcleo de texto es un transformer de 4 capas con 4 query heads y 2 KV heads, dimensión 256 y FFN de 512. En la variante MoE cada capa almacena 4 expertos FFN y selecciona 2 por token; la variante Dense usa un único FFN por capa. Un tokenizer de caracteres de 550 tokens, construido solo con los datos de entrenamiento del curso, sirve a las tres modalidades. Las entradas de imagen, OCR y audio pasan por cabezas perceptivas ("接頭") que proyectan sus características al espacio del núcleo de texto. Los parámetros de las tres entradas perceptivas son 91.907 (imagen), 126.829 (OCR) y 88.147 (audio).

El entrenamiento se organiza en 12 etapas de referencia más ramas objetivo. Los hitos publicados son `moe-pretrain` (1.000 pasos, seleccionado en 250), `moe-sft` (8.000 pasos, seleccionado en 8.000), `moe-joint` (4.000 pasos, seleccionado en 1.000) y `dense-joint` (10.000 pasos, seleccionado en 1.000). En la última etapa MoE los pesos de pérdida de tool, numeric y native-voice son 4/1/4; en Dense son 4/4/1. La selección de pesos se hizo por validación. No se documenta uso de RLHF ni DPO. El conjunto de datos está fijado por SHA-256 e incluye 28.876 ejemplos de entrenamiento, 2.435 de validación y 3.734 de test, con 8.962 archivos en total (JSONL, imágenes, audio y notas de origen).

## Capacidades

- Generación de texto en chino para un conjunto finito de peticiones y formatos enseñados en el curso; no es un asistente de conocimiento abierto.
- Clasificación de imágenes de Fashion-MNIST en tres clases de prendas y de composiciones de dos celdas con relación de posición.
- OCR restringido a 12 caracteres tradicionales conocidos, sobre una región ROI continua de 1 a 4 caracteres proporcionada por el usuario; no localiza texto ni lee páginas completas.
- Clasificación de temas de audio bancario (dirección, app, tarjeta) a partir de características de audio conectadas directamente al núcleo de texto, sin ASR intermedio.
- Generación de peticiones de calculadora en JSON que un ejecutor real resuelve, con evaluación separada de validez JSON, parámetros correctos, ejecución y respuesta final.
- Conversación multi-turno limitada al contexto enseñado, con 512 posiciones de contexto.
- No se documenta soporte de tool calling general, agentes autónomos, visión abierta, audio general ni modo de razonamiento extendido.

## Casos de uso

- Docencia de entrenamiento desde cero: el repositorio permite reproducir el pipeline completo (tokenizer, datos fijados por hash, recetas, evaluación) para enseñar cómo se construye un modelo multimodal pequeño sin pesos preentrenados.
- Estudio comparado de MoE frente a Dense en un entorno controlado: las dos variantes comparten tokenizer, contexto y conjunto de test, lo que permite analizar el efecto de la mezcla de expertos con 5,4 M frente a 2,3 M de parámetros.
- Evaluación de pipelines de OCR acotado: como caso de prueba de integración de una cabeza perceptiva que lee una ROI de 1 a 4 caracteres con dos fuentes (Sans y Serif), útil para validar sistemas de lectura de etiquetas cortas.
- Clasificación de audio de atención al cliente: la cabeza de audio clasifica temas bancarios de MInDS-14 sin ASR, lo que sirve como ejemplo de enrutamiento por intención en un flujo de voz.
- Integración de tool calling con ejecutor externo: el modelo genera peticiones de calculadora que un executor resuelve y devuelve al diálogo, útil para estudiar el bucle completo de generación, ejecución y respuesta.
- Prototipado en CPU: con 2,3 M y 5,4 M de parámetros, ambos modelos caben holgadamente en CPU y permiten experimentar con inferencia y evaluación sin GPU.
- Referencia de reproducibilidad: los manifiestos SHA-256 de datos, pesos y resultados permiten auditar experimentos y comparar réplicas.

## Benchmarks y rendimiento

Resultados de la prueba final fija de 3.734 preguntas (una sola pasada por variante, sin usar test para seleccionar):

| Tarea y criterio | MoE | Dense |
|---|---:|---:|
| Texto: contenido conforme a reglas semánticas | 464/560 | 429/560 |
| Texto: cadena objetivo tras normalización | 454/560 | 419/560 |
| Texto: formato especificado correcto | 553/560 | 553/560 |
| Tres clases de prendas: respuesta completa correcta | 357/360 | 356/360 |
| Relación de posición en dos celdas: respuesta completa correcta | 1.427/1.440 | 1.426/1.440 |
| OCR: región especificada correcta tras normalización | 252/324 | 281/324 |
| OCR: CER | 7,32 % | 4,37 % |
| Herramienta: petición correcta, ejecución real y respuesta final (ida y vuelta) | 0/276 | 7/276 |
| Resultado de herramienta ya proporcionado: respuesta final correcta | 551/552 | 468/552 |
| Audio: tema finito correcto | 42/90 | 37/90 |
| Audio con seguimiento conversacional: primera y segunda ronda correctas | 26/60 | 24/60 |

Los criterios originales exigían al menos 80 % por intención de texto y de audio, 90 % de formato, 80 % por clase de prenda y de relación, 80 % de OCR con CER máximo del 10 %, 95 % en ida y vuelta de herramienta y 80 % de aclaración en escenarios no soportados. Ninguna de las dos variantes cumple todos los criterios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (2,3 M y 5,4 M de parámetros en safetensors, 0,2 GB de repositorio completo) la inferencia cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente, y el autor documenta ejecución en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: carga mediante el modelo PyTorch personalizado del curso y `scripts/selftrained/chat.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un proyecto educativo con tareas cerradas y arquitectura propia; no hay referencias a alternativas de la misma categoría ni datos de comparación con otros modelos.

## Limitaciones y advertencias

- Las tareas están estrictamente acotadas: texto finito en chino, tres clases de Fashion-MNIST, 12 caracteres OCR, tres temas de audio y peticiones de calculadora. No hay validación de capacidad general en chino, OCR de escenas arbitrarias, generalización a fuentes no vistas, a hablantes nuevos ni a atención al cliente financiera real.
- Ninguna de las dos variantes supera todos los criterios de capacidad originales; el rendimiento en la ida y vuelta de herramienta es prácticamente nulo (0/276 en MoE, 7/276 en Dense).
- El modelo puede emitir el token UNK visible y el token EOS; los identificadores de rol, modalidad y relleno se enmascaran en la generación.
- Las preguntas, formatos y materiales derivados pueden compartir fuentes; el número de preguntas no equivale al número de materiales independientes. Los audios no tienen identificador de hablante conocido.
- La licencia MIT de los pesos no sustituye las licencias de los datos y fuentes originales: Fashion-MNIST (MIT), MInDS-14 en chino (CC BY 4.0) y Noto CJK Sans/Serif (SIL OFL 1.1).
- La extensión basada en Qwen3-VL y Whisper incluida en el repositorio no es fruto del entrenamiento desde cero y no debe atribuirse a este.
- No se documentan sesgos específicos ni tasas de alucinación; el riesgo de alucinación existe en cualquier generación de texto, pero no se ha medido.
- No se documenta cuantización ni formatos GGUF, por lo que el despliegue en herramientas estándar de inferencia no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/birdhackor/tiny-perceptron-course-models
- Curso "小小感知機 Tiny Perceptron": https://birdhackor.github.io/tiny-perceptron-vlm/
- Código del curso: https://github.com/birdhackor/tiny-perceptron-vlm
- Índice de etapas de entrenamiento v2: https://github.com/birdhackor/tiny-perceptron-vlm/blob/main/docs/selftrained/v2-training-stage-index.json
- Selección final de pesos: https://github.com/birdhackor/tiny-perceptron-vlm/blob/main/docs/selftrained/results/v2-final-training-source-selection.json
- Resultados públicos finales: https://github.com/birdhackor/tiny-perceptron-vlm/blob/main/docs/selftrained/results/v2-final-public-results.json
- Revisión de integridad de resultados: https://github.com/birdhackor/tiny-perceptron-vlm/blob/main/docs/selftrained/results/v2-final-public-results-integrity-review.json
- Manifiesto de datos v2: https://github.com/birdhackor/tiny-perceptron-vlm/blob/main/docs/selftrained/v2-manifest.json
- Capítulo 19 (tarjeta de capacidad): https://github.com/birdhackor/tiny-perceptron-vlm/blob/main/course/chapters/19.md#19.12
- Dataset PolyAI MInDS-14: https://huggingface.co/datasets/PolyAI/minds14/tree/40ce77cb32a384e4d50a568e1ec39ac804019d33
