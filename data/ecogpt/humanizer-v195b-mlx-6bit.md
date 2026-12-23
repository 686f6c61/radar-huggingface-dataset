# ecogpt/humanizer-v195b-MLX-6bit

## Resumen

EcoHuman-1 (MLX 6-bit) es un ajuste fino de tipo "humanizador de escritura" de un solo paso, derivado de `mistralai/Mistral-Large-Instruct-2411` y publicado por Karsten Palmer para la plataforma EcoGPT. Su objetivo es reescribir borradores de texto para que suenen a escritura humana natural, preservando hechos, nombres propios, cifras, citas, URL y estructura de párrafos, sin inventar contenido ni omitir puntos. Es un modelo denso de 122,6B parámetros, orientado a una tarea muy concreta de reescritura estilística en inglés.

La relevancia de esta variante concreta es de despliegue: se distribuye en cuantización afín MLX de 6 bits (`group_size=64`, aproximadamente 101 GiB) para ejecución en Apple Silicon mediante `mlx-lm`, lo que permite servir localmente un modelo de 122,6B en hardware de memoria unificada grande. La familia incluye además versiones BF16, FP8, INT8, NVFP4, W4A16, AWQ, GGUF y MLX en 8, 6, 4 y 3 bits, así como minis destilados de 27B, 14B y 9B.

El modelo está gobernado por la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigación, y solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parámetros totales | 122,6B |
| Parámetros activos | No aplica (modelo denso: 122,6B totales / 122,6B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 6-bit afín (`group_size=64`); la familia incluye BF16, FP8, INT8, NVFP4 híbrido y puro, W4A16, AWQ, GGUF y MLX 8/6/4/3 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License), uso no comercial / investigación |
| Formato de pesos | safetensors (MLX); otras variantes en GGUF y formatos de cuantización estándar |
| Tamaño del repositorio | 99,6 GB |
| Librería | mlx-lm |
| Modelo base | mistralai/Mistral-Large-Instruct-2411 |
| Pipeline | text-generation |
| Parámetros de muestreo certificados | temperature=1.02, top_p=0.96, min_p=0.020, presence_penalty=0.09 |
| Tokens de parada | `["[INST]", "</s>"]` |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parámetros, y se ajusta de forma específica para una tarea de reescritura de voz y estilo ("writing-voice / humanizer"). No se dispone de información pública sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni sobre si se emplearon técnicas de RLHF o DPO en el ajuste posterior.

La innovación destacable no es arquitectónica sino de cuantización y de evaluación: se publica una cuantización MLX afín de 6 bits con `group_size=64` que reduce el peso a unos 101 GiB, y la model card documenta métricas de referencia de "humanización" evaluadas con detectores externos (GPTZero 5.0b, EcoSlop-9B, RegMech) sobre conjuntos como All-112 y `student_docs_30`. El prompt certificado obliga a mantener estructura de párrafos, listas numeradas, hechos, nombres, fechas, citas, URL, marcadores y encabezados de forma literal, y a no añadir conocimiento externo.

## Capacidades

- Generación de texto y reescritura estilística de un solo paso en inglés.
- Humanización de voz: reescritura para que el texto lea como escritura humana natural, manteniendo registro y punto de vista.
- Preservación estricta de contenido: hechos, nombres propios, números, fechas, citas directas, URL, marcadores, encabezados y salvedades se conservan textualmente.
- Mantenimiento de estructura: párrafos, elementos numerados y listas con viñetas.
- Control de longitud: se instruye a mantener la longitud cercana al original.
- Formato de prompt tipo instrucción con delimitadores `[INST] ... [/INST]` y tokens de parada `[INST]` y `</s>`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Reescritura de borradores en inglés para publicaciones: se introduce el borrador en el prompt certificado y el modelo devuelve una versión con voz humana manteniendo hechos y citas; encaja en flujos editoriales donde el estilo es el objetivo y el contenido no debe alterarse.
- Normalización de textos generados por IA en documentación interna: útil para reducir marcas estilísticas típicas de texto sintético en manuales, notas de prensa o correos, siempre que el uso sea no comercial por la licencia MRL.
- Procesamiento por lotes de memorandos y actas en inglés: el prompt exige preservar encabezados de sección, listas numeradas y salvedades, lo que permite reescribir documentos estructurados sin perder puntos.
- Investigación sobre detección de texto generado: el modelo y sus métricas de referencia (GPTZero, EcoSlop-9B, RegMech) sirven como objeto de estudio para evaluar detectores y estudiar su robustez, dentro del marco de investigación que permite la licencia.
- Evaluación de cuantizaciones en Apple Silicon: esta variante MLX 6-bit permite medir el impacto de la cuantización en tareas de reescritura frente a BF16 y FP8 en un Mac con memoria unificada amplia.
- Prototipado local de asistentes de escritura en inglés sobre `mlx-lm`: con el comando de generación documentado y los parámetros de muestreo certificados se puede integrar en un script o servicio local sin infraestructura de GPU dedicada.
- Generación de variantes de un mismo texto para pruebas A/B de estilo: el muestreo con temperature=1.02 produce reformulaciones diversas manteniendo los hechos fijados por el prompt.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas de humanización y detección, no a benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se comparan el maestro BF16 y cuantizaciones primarias; la variante MLX 6-bit no tiene fila propia en la tabla.

| Checkpoint | Tamaño | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (híbrido NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 está certificado con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se han publicado resultados de benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: la model card indica aproximadamente 101 GiB para la cuantización MLX 6-bit (`group_size=64`); el repositorio ocupa 99,6 GB.
- GPU recomendadas: no hay recomendaciones oficiales para CUDA en esta variante; está pensada para Apple Silicon con memoria unificada de al menos ~101 GiB disponibles (por ejemplo, configuraciones de Mac Studio o Mac Pro de gama alta). Para CUDA, la familia ofrece FP8 (115,0 GiB), NVFP4 híbrido (79,64 GiB), INT8, W4A16 y AWQ.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o 48 GB en esta variante de 6 bits; las alternativas de la familia con menor huella (MLX 4-bit/3-bit, GGUF, AWQ, W4A16 y los minis de 27B, 14B y 9B) son las candidatas para hardware de consumo, sin cifras de VRAM publicadas para ellas en la información disponible.
- Opciones de despliegue: `mlx-lm` para esta variante (comando `python -m mlx_lm generate`); GGUF para llama.cpp/Ollama; los formatos FP8, NVFP4, INT8, W4A16 y AWQ para servidores de inferencia CUDA (vLLM/TGI) según el soporte del backend, no detallado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información disponible solo permite comparar variantes de la propia familia EcoHuman-1, no modelos externos de la misma categoría.

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 MLX 6-bit (este) | 122,6B denso | No disponible | Sin fila propia; ~101 GiB | MRL-0.1 (no comercial) | Hugging Face, librería mlx |
| EcoHuman-1 BF16 | 122,6B denso | No disponible | 89/112 GPTZero; 91/104/91 EcoSlop; 92,9% RegMech | MRL-0.1 | Hugging Face |
| EcoHuman-1 FP8 | 122,6B denso | No disponible | 89/112 GPTZero; 88/105/88 EcoSlop; 93,8% RegMech | MRL-0.1 | Hugging Face |
| EcoHuman-1 NVFP4 híbrido | 122,6B denso | No disponible | 90/112 GPTZero; 93/104/92 EcoSlop; 91,1% RegMech | MRL-0.1 | Hugging Face |
| EcoHuman Mini 27B / 14B / 9B | 27B / 14B / 9B (destilados) | No disponible | No disponible | MRL-0.1 (derivada) | Hugging Face |

Comparativa con modelos externos: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: MRL-0.1 es de uso exclusivamente no comercial y de investigación; cualquier uso comercial requiere una licencia comercial separada de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio `ecogpt/humanizer-v195b-MLX-6bit`.
- Idioma: solo inglés declarado; no hay garantía de comportamiento en castellano ni en otros idiomas.
- Tarea única: está ajustado para reescritura de un solo paso; no se documentan capacidades de razonamiento, código, matemáticas, agentes ni tool calling, y no debe asumirse su calidad en esas tareas.
- Riesgo de alucinación y de omisión: aunque el prompt certificado exige preservar hechos y no inventar detalles, es una instrucción, no una garantía; en producción conviene validar que nombres, cifras, citas y URL se mantienen.
- Dependencia del prompt y del muestreo: los resultados certificados se obtienen con el prompt exacto y los parámetros de decodificación indicados (temperature=1.02, top_p=0.96, min_p=0.020, presence_penalty=0.09); desviarse puede degradar el comportamiento.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al heredar el modelo base, es razonable esperar los sesgos del mismo, pero no hay datos publicados.
- Contexto: la longitud de contexto no está indicada; no debe planificarse su uso con documentos largos sin verificarla.
- Huella de memoria: ~101 GiB en esta cuantización limita el despliegue a equipos Apple Silicon de memoria unificada muy alta.
- Madurez: el repositorio tiene 78 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- NVFP4 híbrido: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- NVFP4 puro: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- MLX 4-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
- GPT de EcoGPT en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
