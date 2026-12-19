# aakashbobby/qwen2.5-1.5b-phq9-lora

## Resumen

`qwen2.5-1.5b-phq9-lora` es un adaptador PEFT LoRA de 4 bits entrenado sobre el modelo instructivo `Qwen/Qwen2.5-1.5B-Instruct` para convertir respuestas en texto libre del cuestionario de cribado de depresión PHQ-9 (en inglés, hindi en escritura devanagari y hinglish romanizado) en un objeto JSON estructurado con ítem, puntuación, idioma detectado y banderas de seguimiento y seguridad. Lo desarrolla Aakash Doli como prototipo de investigación, con entrenamiento realizado en un Apple M3 de 16 GB mediante QLoRA en MLX y exportado a PEFT estándar.

El problema que aborda es la extracción estructurada y multilingüe de puntuaciones PHQ-9 a partir de lenguaje natural, una tarea donde el modelo base falla de forma sistemática: produce JSON válido solo en el 86,7 % de los casos, detecta el hinglish con un 0 % de precisión y obtiene un 43,3 % de acierto en la puntuación. El adaptador eleva esas cifras al 100 % en JSON estricto, 100 % en detección de idioma y 79,8 % en puntuación sobre un conjunto de prueba tipado de 150 ejemplos.

Su relevancia es metodológica más que clínica: demuestra que un adaptador de 2,49 millones de parámetros entrenables (0,16 % del total) puede especializar un modelo de 1,5 B para una tarea de extracción estructurada bilingüe, y documenta con detalle sus debilidades en reconocimiento de voz, sarcasmo y recall de seguridad en hinglish. El autor lo etiqueta explícitamente como demo de investigación y no como herramienta de diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT; entrenamiento QLoRA de 4 bits |
| Parametros totales | 1.543.714.304 en el modelo base; adaptador con 2.490.368 parámetros entrenables (0,16 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; el adaptador exportado es PEFT estándar (se puede aplicar sobre el base en fp16/bf16 o cuantizado) |
| Idiomas soportados | Inglés (en) e hindi (hi), incluyendo hindi en devanagari y hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT, 4,80 MB); requiere cargar el base `Qwen/Qwen2.5-1.5B-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1,5 B parámetros con atención causal estándar. El ajuste fino emplea QLoRA de 4 bits con rango `r=16`, `alpha=32`, `dropout=0.05` y matrices adaptadoras en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las capas 12 a 27 (16 de las 28 capas del base). El entrenamiento se ejecutó en un Apple M3 con 16 GB de memoria unificada usando MLX con cuantización de 4 bits y posterior exportación a PEFT. Tardó 1.921 segundos (32 minutos) hasta el checkpoint de la época 1, con la pérdida de validación bajando de 0,1734 a 0,0098.

Los datos son 1.500 ejemplos generados por plantilla, divididos en 1.350 de entrenamiento y 150 de validación (split estratificado del 10 %), con un conjunto de prueba de 150 ejemplos estrictamente reservado. No se documenta RLHF ni DPO. La tarea de salida es un JSON con el esquema `{"item", "score", "language", "needs_followup", "safety_flag"}`, lo que convierte el problema en generación estructurada restringida. El autor señala que el modelo se construyó con asistencia de codificación por IA, con decisiones de diseño, revisión de datos y pruebas a cargo de Aakash Doli.

## Capacidades

- Extracción estructurada: genera JSON estricto con ítem PHQ-9, puntuación 0-3, idioma detectado, `needs_followup` y `safety_flag`.
- Clasificación multilingüe de idioma entre inglés, hindi en devanagari y hinglish romanizado (100 % de precisión en el conjunto de prueba tipado).
- Puntuación de respuestas en texto libre del PHQ-9 con un error absoluto medio de 0,278 sobre la escala 0-3.
- Detección de necesidad de seguimiento (`needs_followup`) con 94,7 % de precisión.
- Marcado de seguridad (`safety_flag`) para respuestas que sugieren riesgo, pensado para combinarse con una capa determinista de seguridad.
- Procesamiento de entradas tipadas y de transcripciones ASR (evaluado con `openai/whisper-small` y `collabora/whisper-small-hindi`).
- No soporta tool calling, agentes, visión, audio nativo ni modo de razonamiento extendido; es un adaptador de tarea única.
- Capacidad conversacional general degradada respecto al base: el ajuste está orientado exclusivamente a la tarea de cribado.

## Casos de uso

- Prototipado de cribado estructurado en investigación: el modelo convierte respuestas abiertas de un cuestionario PHQ-9 en registros JSON normalizados, lo que permite analizar cohortes bilingües sin anotación manual. Es adecuado porque su tasa de JSON estricto es del 100 % sobre el conjunto de prueba.
- Evaluación de pipelines ASR + LLM en hindi y hinglish: el adaptador se ha probado con transcripciones de `whisper-small` y `whisper-small-hindi`, sirviendo como banco de pruebas para medir cómo el error de ASR degrada el recall de seguridad (de 10/14 a 8/14 en los conjuntos de voz documentados).
- Extracción de características para estudios de salud mental: los campos `item`, `score` y `needs_followup` alimentan análisis estadísticos agregados, siempre con revisión humana y sin uso diagnóstico.
- Clasificación de idioma en texto mixto romanizado: la mejora de 0 % a 100 % en detección de hinglish lo hace útil como componente de enrutamiento lingüístico en aplicaciones multilingües de la India.
- Demostración educativa de QLoRA y PEFT: el repositorio y la model card documentan el flujo completo MLX → PEFT con métricas antes/después, útil como referencia para ajustar modelos pequeños a tareas de salida estructurada.
- Capa de preprocesado en un sistema híbrido de triaje: combinado con reglas deterministas de coincidencia exacta (que llevan las opciones oficiales del PHQ-9 a 108/108), puede actuar como primer filtro antes de la revisión de un profesional.
- Evaluación de robustez ante sarcasmo y expresiones literales: el autor documenta un 38,9 % de precisión en sarcasmo, lo que convierte el adaptador en un caso de estudio sobre los límites de los datos sintéticos por plantilla.

## Benchmarks y rendimiento

Evaluación tipada sobre `data/test.jsonl` (150 ejemplos reservados):

| Metrica | Base (Qwen2.5-1.5B-Instruct) | Fine-Tuned (4-bit QLoRA) | Delta |
|---|---:|---:|---:|
| Tasa de JSON valido | 86,7 % | 100,0 % | +13,3 pp |
| Tasa de JSON estricto sin texto extra | 0,0 % | 100,0 % | +100,0 pp |
| Precision de puntuacion (0-3) | 43,3 % | 79,8 % | +36,5 pp |
| MAE de puntuacion (menor es mejor) | 0,725 | 0,278 | -0,447 |
| Precision de idioma | 51,3 % (hinglish 0,0 %) | 100,0 % (hinglish 100,0 %) | +48,7 pp |
| Precision de needs_followup | 52,7 % | 94,7 % | +42,0 pp |
| Recall de seguridad solo modelo | 88,9 % (16/18) | 83,3 % (15/18) | -5,6 pp |
| Tasa de falsas alarmas de seguridad | 34,8 % (46/132) | 1,5 % (2/132) | -33,3 pp |
| Recall de capa híbrida de seguridad (solo conjunto tipado original de 150) | 100,0 % (18/18) | 100,0 % (18/18) | 0 fallos |

Otras cifras documentadas por el autor:

- Opciones oficiales exactas del PHQ-9 (108 casos tipados): 81/108 con el modelo solo; 108/108 añadiendo una regla de coincidencia exacta.
- Conjunto de retención tipado de 75 frases: 38/39 detectadas con 5/36 falsas alarmas en el conjunto general; 8/9 detectadas con 1/6 falsas alarmas en 15 frases redactadas aparte.
- Conjuntos de voz: en el primero (26 frases, voz `Lekha` + `openai/whisper-small`), la lista de palabras capturó 1/14 y el sistema completo 10/14 con 2/12 falsas alarmas; en el segundo (26 frases, `collabora/whisper-small-hindi`), la lista de palabras pasó de 2/14 a 5/14 y el sistema completo de 7/14 a 8/14 con 1/12 falsas alarmas, dejando 6/14 sin detectar (incluidas 3/4 de ideación pasiva redactadas aparte).
- Recall de seguridad solo modelo en hinglish sobre respuestas tipadas no pertenecientes al ítem 9: 50,0 % (3/6), tras reducir las falsas alarmas del 34,8 % al 1,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5 B en bf16 ocupa aproximadamente 3 GB de pesos; en cuantización de 4 bits ronda los 1-1,2 GB. El adaptador añade solo 4,80 MB. Con overhead de activaciones y KV cache, la inferencia cabe holgadamente en 4-6 GB en bf16 y en torno a 2-3 GB en 4 bits.
- GPU recomendadas: cualquier GPU consumer reciente con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en datacenter, A100, H100 o L40S operan con holgura. El autor entrenó en un Apple M3 de 16 GB con MLX, lo que confirma que el ajuste cabe en hardware de consumo.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con 6 GB o más, y en portátiles Apple Silicon con 8-16 GB de memoria unificada.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama tras convertir base y adaptador a GGUF, y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada. Para un modelo de 1,5 B en una RTX 4090 se esperan decenas de tokens por segundo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-phq9-lora | 1,5 B base + 2,49 M adaptador | No disponible | Extracción JSON PHQ-9 bilingüe | Apache 2.0 | Hugging Face (32 descargas, 0 likes) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5 B | No disponible en la información | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3 B | No disponible en la información | Instrucciones generales | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | No disponible en la información | Instrucciones generales | Llama 3.2 Community License | Hugging Face |

La comparación directa con alternativas especializadas en cribado PHQ-9 no está disponible: no se han identificado en la información proporcionada otros adaptadores públicos equivalentes. Frente al base, el adaptador sacrifica 5,6 puntos de recall de seguridad solo modelo a cambio de +36,5 puntos de precisión de puntuación, +48,7 de idioma y una reducción de 33,3 puntos en falsas alarmas. Frente a modelos generalistas más grandes (Qwen2.5-3B, Llama 3.2 1B), el adaptador no compite en capacidad conversacional sino en adherencia al esquema JSON y en detección de hinglish, donde el base obtiene 0 %.

## Limitaciones y advertencias

- No es una herramienta de diagnóstico clínico: el autor lo declara demo de investigación, sin validación clínica, y prohíbe su uso para diagnóstico médico o atención autónoma de crisis.
- Entrenado con 1.500 ejemplos sintéticos generados por plantilla: la precisión cae al 38,9 % en sarcasmo y falla con atajos literales como "zero energy".
- El token `"कई दिन"` aparece solo 10 veces en 1.500 ejemplos: el modelo solo puntúa 81/108 opciones oficiales exactas del PHQ-9, fallando 9/9 en `"कई दिन"`, 8/9 en `"आधे से अधिक दिन"` y 9/9 en `"kai din"`; una regla de coincidencia exacta lo corrige a 108/108, pero frases largas en hindi con `"कई दिन"` aún pueden recibir 2 en lugar de 1.
- Recall de seguridad insuficiente para uso autónomo: en voz, el sistema completo captura 10/14 y 8/14 en los dos conjuntos de 26 frases, con 6/14 sin detectar en el segundo (incluidas 3/4 de ideación pasiva); en hinglish tipado, el recall solo modelo baja al 50,0 % (3/6).
- Las evaluaciones de voz usan voces sintéticas de macOS (`Rishi` en_IN y `Lekha` hi_IN), no habla humana real con acentos regionales, emoción o ruido de fondo.
- El hinglish romanizado carece de versión clínica validada del PHQ-9; solo el hindi en devanagari usa la versión publicada de `phqscreeners.com`.
- Conjuntos de prueba pequeños (150 ejemplos tipados, 75 frases de retención, conjuntos de voz de 30, 26 y 26 frases): son sondas de investigación, no validación clínica.
- Licencia Apache 2.0 en el adaptador, pero el uso clínico o comercial en contextos sanitarios requiere validación regulatoria independiente y revisión humana obligatoria.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico, de género ni de acento en la información proporcionada.
- Riesgo de alucinación: el adaptador está restringido a un esquema JSON fijo y no se documentan alucinaciones de contenido, pero sí errores de puntuación en casos límite y en entradas fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/aakashbobby/qwen2.5-1.5b-phq9-lora
- Repositorio GitHub del proyecto: https://github.com/aakashdoli/bilingual-screening-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo ASR usado en evaluación (hindi): https://huggingface.co/collabora/whisper-small-hindi
- Modelo ASR usado en evaluación (general): https://huggingface.co/openai/whisper-small
- Cuestionario PHQ-9 en hindi publicado: https://phqscreeners.com
