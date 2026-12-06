# ilhamfp/Pasal-Gemma-4-E4B-Evidence-v2

## Resumen

Pasal Gemma 4 E4B Evidence v2 es un adaptador LoRA sobre el modelo google/gemma-4-E4B-it, desarrollado por ilhamfp en el contexto de la competición White Circle Halo. Su función es especializada y acotada: recibe una afirmación (claim) y un conjunto de pasajes numerados extraídos de sentencias judiciales indonesias, y devuelve un veredicto junto con el subconjunto mínimo de identificadores de pasaje que lo sustentan. Los tres veredictos posibles son `didukung` (respaldado), `dibantah` (contradicho) y `tidak_cukup` (evidencia insuficiente).

El modelo no es un LLM autónomo, sino un adaptador PEFT que requiere cargar por separado el modelo base Gemma 4 E4B-it. Está entrenado exclusivamente para el dominio legal indonesio, con datos de sentencias del Tribunal Supremo y del Tribunal Constitucional. Incluye además la capacidad de emitir llamadas a herramientas simuladas en JSON crudo, lo que permite integrarlo en flujos de agente que consulten fuentes externas.

Es relevante ahora porque demuestra un patrón de especialización verticalizada: un adaptador de 9,07 millones de parámetros LoRA que, según los resultados de desarrollo del autor, iguala o supera a controles de mayor alcance en tareas de lectura de evidencia legal, con un coste de entrenamiento mínimo (una época, 1.714 ejemplos). La licencia Apache 2.0 facilita su reutilización comercial, aunque los datos y etiquetas judiciales presentan caveats importantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B-it |
| Parámetros totales | 9.076.736 parámetros LoRA (adaptador); base no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones que soporte Gemma 4) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Gemma 4 E4B-it, un modelo multimodal de la familia Gemma 4 (la carga de ejemplo usa `AutoModelForImageTextToText`), con atención en implementación eager y precisión bfloat16. La configuración LoRA es rango 16, alpha 32, sin autocast de dtype del adaptador (`autocast_adapter_dtype=False`), con semilla 42. Se entrenó durante una época sobre 1.714 ejemplos, lo que produjo 215 actualizaciones del optimizador con un batch efectivo de 8 y learning rate 0,00002.

Los datos de entrenamiento combinan 1.522 filas legales procedentes de 403 familias de casos antiguos y 192 peticiones sintéticas originales de herramientas. El dataset público es exactamente el archivo barajado usado para este adaptador e incluye una configuración de control solo legal y procedencia para cada fila. Las etiquetas judiciales fueron generadas y revisadas por IA, sin validación independiente por parte de juristas. Las identificaciones de los pasajes se protegen mediante alias locales al caso en los datos liberados. La decodificación recomendada es muestreo con temperatura 0,2, top_p 0,95, top_k 64 y máximo 512 tokens nuevos, con `enable_thinking=False`.

## Capacidades

- Lectura de evidencia legal: dado un claim y pasajes numerados de sentencias, emite un veredicto (`didukung`, `dibantah`, `tidak_cukup`) y el conjunto mínimo de IDs de pasaje que lo sustentan.
- Emisión de llamadas a herramientas simuladas en JSON crudo, sin formato Markdown, para integración en pipelines de agente.
- Comprensión de texto legal en indonesio, incluyendo terminología de tribunales supremos y constitucionales.
- Generación de texto estructurado y respuestas concisas orientadas a la tarea.
- No dispone de capacidad de búsqueda: solo procesa los pasajes que se le proporcionan.
- No se documentan capacidades multilingües más allá del indonesio, ni visión, audio o modo de razonamiento extendido (el ejemplo desactiva el thinking).

## Casos de uso

- Verificación de afirmaciones en expedientes judiciales: un despacho introduce un claim y los pasajes relevantes de una sentencia; el adaptador devuelve el veredicto y los IDs mínimos que lo respaldan, acelerando la revisión de fundamentos.
- Asistencia a la investigación jurídica: dado un resumen de alegaciones y los extractos de una resolución, el modelo identifica si la evidencia disponible respalda, contradice o resulta insuficiente, con trazabilidad a pasajes concretos.
- Construcción de pipelines de agente legal: la salida en JSON crudo permite que un orquestador encadene la llamada a una herramienta de búsqueda documental y luego pase los pasajes al adaptador para su evaluación.
- Auditoría de borradores de escritos: el modelo señala qué pasajes de la jurisprudencia citada sostienen cada afirmación del borrador, detectando citas sin respaldo.
- Evaluación comparativa de sistemas de recuperación: al devolver el conjunto mínimo de pasajes necesarios, sirve como componente de evaluación de la calidad de un motor de retrieval legal.
- Formación y simulación docente: en entornos de práctica jurídica, permite generar ejercicios donde el estudiante debe contrastar un claim con extractos y comparar su veredicto con el del modelo.

## Benchmarks y rendimiento

Resultados de desarrollo del autor en comparación con Gemma base sin tocar, la v1 pública y un control solo legal, sobre 70 preguntas legales de desarrollo con una semilla y en H100:

| Configuración | Preguntas legales (de 70) | Herramientas nuevas (de 32) | JSON válido en 20 peticiones | Instrucciones (de 20) | Matemáticas (de 20) | Conocimiento (de 20) |
|---|---|---|---|---|---|---|
| Gemma base sin tocar | 53 | 32 | 20 | 17 | 14 | 18 |
| v1 pública / control solo legal | 69 | 32 | 17 (v1 en H100) | no disponible | no disponible | no disponible |
| Este adaptador (v2) | 68 | 32 | 20 | 17 | 14 | 17 |

El autor indica que existe un benchmark independiente con casos separados y tres semillas de decodificación, pero no se publican sus resultados en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 9,07 millones de parámetros; el requisito real lo marca el modelo base Gemma 4 E4B-it, no disponible en esta ficha.
- La carga de ejemplo usa una GPU única con `device_map={"": 0}` y bfloat16, y se ejecutó en H100 según los resultados de desarrollo.
- No se especifica si el modelo base cabe en GPU de consumo; no disponible.
- Despliegue recomendado según la model card: `transformers` + `peft` con el entorno fijado `public.ecr.aws/whitecircle/halo@sha256:aaeab65...` para reproducir los ajustes de generación.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal Gemma 4 E4B Evidence v2 | Adaptador LoRA legal (indonesio) | 9,07 M (LoRA) | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 E4B-it (base) | Modelo multimodal general | no disponible | no disponible | no disponible | Hugging Face |
| Pasal Gemma 4 E4B Evidence v1 | Adaptador LoRA legal (indonesio) | no disponible | no disponible | no disponible | Hugging Face (público) |
| Control solo legal (matched) | Configuración de entrenamiento | no disponible | no disponible | no disponible | Dataset de entrenamiento |

No se dispone de otros adaptadores legales comparables en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas judiciales fueron generadas y revisadas por IA; no han sido calificadas por juristas independientes, por lo que la fiabilidad de las anotaciones de referencia es incierta.
- El modelo no busca información: solo evalúa los pasajes que recibe, de modo que su calidad depende por completo del retrieval previo.
- El ámbito lingüístico es exclusivamente indonesio; no se documenta soporte para otros idiomas.
- Riesgo de alucinación en la selección de IDs de pasaje o en la emisión de JSON cuando los pasajes son ambiguos o numerosos; no se han publicado métricas de calibración.
- Uso comercial permitido por Apache 2.0, pero la naturaleza de los datos legales (aunque aliasados) exige revisar las obligaciones de protección de datos y secreto judicial en el contexto de despliegue.
- El adaptador requiere cargar el modelo base por separado y respetar la revisión fijada (`292a7e278a400932df35f9fd4b1501edd04133a5`) y los ajustes de decodificación para reproducir los resultados.
- Los benchmarks de desarrollo usan una sola semilla y 70 preguntas; el benchmark independiente con tres semillas no se ha publicado en la información disponible, por lo que la robustez no está confirmada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-Gemma-4-E4B-Evidence-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Benchmark: https://huggingface.co/datasets/ilhamfp/PasalBench-Evidence-ID
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID
- Writeup y ejemplo: https://huggingface.co/spaces/ilhamfp/PasalBench
- Receta y verificación: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID/tree/dbee5d1ee862e4b6e7e35612664a9a457034739a
- Perfil del autor: https://github.com/ilhamfp
