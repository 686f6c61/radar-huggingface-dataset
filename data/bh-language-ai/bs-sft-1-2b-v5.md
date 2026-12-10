# BH-Language-AI/bs-sft-1.2b-v5

## Resumen

bs-sft-1.2b-v5 es un modelo de lenguaje de 1.384.987.392 parámetros (aproximadamente 1,2B) desarrollado por BH-Language-AI, entrenado desde cero para el idioma bosnio. Se trata de una revisión de ajuste supervisado (SFT) sobre la versión v4, cuyo objetivo principal es reparar tres deficiencias medibles detectadas en su predecesor: el colapso de la clasificación hacia la etiqueta `upit` (44,3 %), la incapacidad de responder preguntas de opción múltiple (2,2 % con cuatro opciones) y el mal funcionamiento de los ítems de comprensión lectora.

El modelo emplea una arquitectura propia (etiquetada como `custom-architecture` y `bs_llm` en Hugging Face) que requiere `trust_remote_code=True` para cargarse, e incorpora un tokenizer específico para bosnio. El preentrenamiento original de la familia se realizó desde cero sobre 20.000 millones de tokens, y esta versión v5 añade una época de SFT de reparación con 5,36 millones de tokens distribuidos en 61.073 ejemplos.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de bajo recursos lingüísticos con evaluación propia (BosnianBench v3.1) y métricas públicas de mejora y regresión. La v5 eleva la puntuación global de 60,39 a 62,06, con mejoras notables en clasificación (+4,40) y en opción múltiple de lectura (+37,33 puntos), aunque mantiene debilidades conocidas como el sesgo posicional hacia las letras C y D y un rendimiento deficiente en cloze abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de arquitectura propia (`custom-architecture`, `bs_llm`), requiere `trust_remote_code=True` |
| Parametros totales | 1.384.987.392 (aproximadamente 1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de entrenamiento usa secuencias de 1024 tokens) |
| Tipos de cuantizacion | GGUF disponible solo para v4 (Q4_K_M, Q8_0); no se ha regenerado GGUF para v5 |
| Idiomas soportados | Bosnio (`bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

El modelo parte de la familia `bs_llm`, una arquitectura transformer propia entrenada desde cero sobre aproximadamente 20.000 millones de tokens de texto bosnio. La v5 no reinicia el entrenamiento: se inicializa desde `BH-Language-AI/bs-sft-1.2b-v4` y aplica una época de SFT de reparación. El conjunto de datos de esta fase consta de 61.073 ejemplos que suman 5,36 millones de tokens, con una mezcla compuesta por el SFT de v4 (excluyendo los ejemplos antiguos de `reading`), 25.901 ejemplos de cloze, 18.357 de opción múltiple con letras A–D y 2.000 variantes de la etiqueta `upit`. Los ejemplos de lectura y opción múltiple se extrajeron de artículos de `bs.wikipedia.org` que no forman parte del benchmark, con verificación de cero solapamiento con las frases de evaluación tras el filtrado.

La configuración de entrenamiento emplea una tasa de aprendizaje de 1e-5, warmup de 200.000 pasos, optimizador AdamW, precisión bf16, batch de 4 con acumulación de gradiente de 2 y longitud de secuencia de 1024. El entrenamiento se ejecutó en una única GPU L40S de 46 GB durante 659 pasos, con un tiempo total de 477 segundos y un throughput de 11,3k tokens por segundo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en bosnio con soporte de plantilla de chat y carga mediante `AutoModelForCausalLM`.
- Clasificación de textos cortos en categorías predefinidas, con una precisión del 84,20 % en BosnianBench v3.1.
- Respuesta a preguntas de opción múltiple con cuatro opciones (letras A–D), con una precisión del 39,53 % frente a un azar del 25 %.
- Manejo de variantes dialectales ijekavica/ekavica, con un 91,50 % de acierto en la tarea específica del benchmark.
- Clasificación temática sobre el corpus sib200, con un 83,33 % de acierto.
- Uso de signos diacríticos del bosnio (č, ć, š, ž, đ), con un 71,00 % en la tarea correspondiente.
- Soporte de tool calling / function calling, con un 73,67 % en la tarea `tool_call` del benchmark.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Clasificación de consultas de atención al cliente: el modelo puede etiquetar tickets o mensajes entrantes en categorías predefinidas, aprovechando su 84,20 % de precisión en clasificación para enrutar solicitudes hacia el equipo adecuado en un sistema de gestión bosnio.
- Moderación de contenido en foros bosnios: la capacidad de clasificación temática (83,33 % en sib200) permite filtrar o categorizar publicaciones por temática antes de su publicación.
- Normalización ortográfica de textos: con un 71,00 % en la tarea de diacríticos, puede emplearse como paso de preprocesamiento para restaurar č, ć, š, ž y đ en corpus digitalizados sin acentos.
- Asistente de comprensión lectora para materiales educativos: la mejora de 37,33 puntos en opción múltiple permite generar preguntas de elección múltiple sobre artículos de Wikipedia bosnia para plataformas de aprendizaje.
- Integración en pipelines de agentes con tool calling: su 73,67 % en `tool_call` lo hace apto para prototipos de asistentes que invocan funciones externas (consultas a bases de datos, APIs de calendario) en entornos de habla bosnia.
- Generación de texto asistida en redacción periodística local: el modelo puede producir borradores o resúmenes en bosnio estándar, aunque requiere revisión humana por su tendencia a la variante ekavica.
- Investigación en procesamiento de lenguas eslavas del sur: sirve como baseline reproducible para experimentos de ajuste fino y evaluación con BosnianBench, dado que publica predicciones por ítem.

## Benchmarks y rendimiento

Resultados en BosnianBench v3.1 (mismo runner, decodificación greedy) comparando v4 y v5:

| Tarea | v4 | v5 | Δ |
|---|---|---|---|
| Overall (conjunto v3, 2.704 ítems) | 60,39 | 62,06 | +1,67 |
| tool_call | 74,00 | 73,67 | −0,33 |
| classification | 79,80 | 84,20 | +4,40 |
| ijekavica | 88,75 | 91,50 | +2,75 |
| topic_sib200 | 76,47 | 83,33 | +6,86 |
| diacritics | 70,86 | 71,00 | +0,14 |
| reading_mc v3.1 (4 opciones, azar 25 %) | 2,20 | 39,53 | +37,33 |
| reading cloze v3.1 (EM) | 0,67 | 2,33 | +1,66 |

Referencias externas citadas por el autor: DeepSeek alcanza 84,97 % en la tarea de opción múltiple, y el baseline de cloze (palabra más frecuente de al menos 4 letras) es de 8,83 %, valor que v5 no supera. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 2,8 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,4 GB; en 4 bits, alrededor de 0,7 GB (estimación a partir del tamaño del repositorio de 2,8 GB).
- GPU recomendadas: el modelo se entrenó en una NVIDIA L40S de 46 GB, pero por su tamaño cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) incluso en bf16; en 4 bits cabría en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; para vLLM, llama.cpp u Ollama no hay confirmación en la información disponible, y el GGUF solo existe para v4 (Q4_K_M, Q8_0).
- Latencia y throughput estimados: durante el entrenamiento se registraron 11,3k tokens por segundo en una L40S; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bs-sft-1.2b-v5 | 1,2B | no disponible | Apache 2.0 | Hugging Face | Objeto de esta ficha; 62,06 en BosnianBench v3.1 |
| bs-sft-1.2b-v4 | 1,2B | no disponible | Apache 2.0 | Hugging Face | Predecesor directo; 60,39 en BosnianBench v3.1; GGUF disponible |
| DeepSeek (modelo no especificado) | no disponible | no disponible | no disponible | no disponible | Citado como referencia externa con 84,97 % en opción múltiple y 0,00 % en cloze abierto |

No se dispone de datos suficientes para comparar con otros modelos bosnios de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El corpus de preentrenamiento es un 93 % ekavica (proporción ijekavica/ekavica de 0,14 en 20.000 párrafos), por lo que el modelo se desenvuelve mejor en serbio que en bosnio estándar.
- La tarea de cloze abierto no funciona: 2,33 % de exact match frente a un baseline de 8,83 %, por lo que el autor no la promociona.
- Los respuestas de opción múltiple están sesgadas hacia las letras C y D (C: 326, D: 202, A: 36, B: 12 de 592), de modo que la precisión real es probablemente inferior al 39,53 % reportado.
- El tool calling no mejoró respecto a v4 (73,67 frente a 74,00), ya que la mezcla de reparación no apuntaba a esa tarea.
- No se ha regenerado GGUF para v5; los archivos GGUF existentes (Q4_K_M 57,10, Q8_0 58,58) corresponden a v4 y no son válidos para esta versión.
- Riesgo de alucinación no cuantificado en la información disponible, pero esperable en un modelo de 1,2B entrenado con 20.000 millones de tokens.
- Requiere `trust_remote_code=True` por su arquitectura personalizada, lo que implica ejecutar código del autor y revisarlo antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta evaluaciones de seguridad, sesgo social ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Modelo base (v4): https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Predicciones por ítem del benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Artículos fuente de los ejemplos de lectura y opción múltiple: https://bs.wikipedia.org
