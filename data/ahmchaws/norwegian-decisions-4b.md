# ahmchaws/norwegian-decisions-4b

## Resumen

Norwegian Decisions 4B es un modelo de clasificación y enrutamiento de decisiones construido por el usuario ahmchaws sobre Borealis 4B, el modelo noruego de 4B parámetros del National Library of Norway (NbAiLab). No es un modelo de chat: recibe un texto o una imagen y un conjunto de preguntas con opciones cerradas (elección entre 2 y 26 alternativas, sí/no o una puntuación), y devuelve la respuesta, un nivel de confianza calibrado entre 0 y 1 y una decisión de enrutamiento (`auto` o `review`) que indica si debe intervenir una persona.

El modelo resuelve el problema de automatizar decisiones repetitivas sobre contenido en noruego (bokmål y nynorsk) con abstención controlada: en lugar de forzar siempre una respuesta, aplica un umbral de confianza (por defecto 0,91) y deriva a revisión humana los casos dudosos. Está empaquetado en GGUF (3,3 GB) y pensado para ejecutarse en CPU con 8 GB de RAM mediante llama.cpp, sin GPU ni envío de datos a servidores externos.

Su relevancia actual radica en el enfoque de "modelo de decisión" en lugar de LLM generativo: cuantifica la incertidumbre, calibra la confianza sobre 2.576 preguntas de práctica y ofrece una salida estructurada con conjuntos de predicción, lo que facilita integrarlo en pipelines de triaje y enrutamiento con supervisión humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Borealis 4B / Gemma 3), cuantizado a GGUF |
| Parámetros totales | 3.880.263.168 (aproximadamente 4B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en tokens; límite operativo de 20.000 caracteres por texto (aproximadamente 3.000 palabras); los textos más largos se truncan y se envían a revisión humana |
| Tipos de cuantización | GGUF (repo de 3,3 GB; pesos comprimidos a 2,5 GB); niveles concretos no disponibles |
| Idiomas soportados | Noruego bokmål (nb), nynorsk (nn), noruego (no), inglés (en) |
| Licencia | Gemma Terms of Use (uso privado y comercial permitido); código y ajustes bajo Apache 2.0 |
| Formato de pesos | GGUF (ejecutable con llama.cpp); compatible con endpoints |

## Arquitectura y entrenamiento

El modelo se construye sobre Borealis 4B de NbAiLab, un modelo noruego basado en la familia Gemma 3 con capacidad multimodal (texto e imagen). El autor no modifica los pesos del modelo base: los comprime de 4B a GGUF (2,5 GB) y añade una capa de decisión por encima. El mecanismo asigna letras a las opciones y lee la probabilidad de cada letra como respuesta; formula la pregunta dos veces en órdenes distintos para eliminar el sesgo de posición de las opciones. La confianza resultante se calibra sobre 2.576 preguntas de práctica respondidas por el mismo archivo de 2,5 GB, de modo que una confianza del 90 % corresponde aproximadamente a un 90 % de acierto empírico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; la model card indica únicamente que los datos de entrenamiento de Borealis no son completamente públicos. La innovación destacable es el propio paradigma de decisión: salida estructurada con respuesta, confianza calibrada, conjunto de predicción y ruta (`auto`/`review`), con umbral configurable, en lugar de generación libre de texto.

## Capacidades

- Clasificación de texto con opciones cerradas: elección única entre 2 y 26 alternativas, preguntas de sí/no y puntuación ordinal (por ejemplo, "lite", "noe", "svært").
- Clasificación zero-shot: las categorías se definen en tiempo de inferencia, sin reentrenamiento.
- Procesamiento de imágenes (zero-shot image classification) junto con texto, mediante la capacidad multimodal heredada de Borealis/Gemma 3.
- Confianza calibrada (0 a 1) y decisión de enrutamiento `auto` o `review` con umbral ajustable (`model.threshold`, valor por defecto 0,91).
- Conjunto de predicción (`prediction_set`) para conocer las alternativas plausibles.
- Multilingüe en noruego bokmål, nynorsk, noruego genérico e inglés.
- Ejecución local sin GPU mediante llama.cpp, con opción de servidor propio (llama.cpp o vLLM) y endpoint compatible con OpenAI.
- No es un modelo conversacional: no mantiene diálogo ni genera texto libre; la model card advierte explícitamente que cargar el GGUF en una app de chat da como resultado chat plano de Borealis, sin decisión ni confianza.

## Casos de uso

- Triaje de correos de atención al cliente en noruego: el modelo recibe el texto del correo y una pregunta de enrutamiento con opciones (por ejemplo, "Svindel", "Kort", "Lån") y devuelve el equipo destinatario con su confianza; los casos por debajo del umbral se envían a revisión humana.
- Clasificación de reclamaciones y solicitudes con abstención: en flujos de back office, se usa para separar solicitudes urgentes de no urgentes (pregunta sí/no) y derivar automáticamente solo los casos con confianza alta.
- Moderación y priorización de tickets: con preguntas de puntuación ordinal ("lite", "noe", "svært"), se asigna severidad a incidencias y se ordena la cola de trabajo.
- Procesamiento de capturas de pantalla y documentos escaneados: la capacidad de imagen permite clasificar pantallazos (por ejemplo, de apps bancarias) con preguntas de opciones cerradas; en CPU tarda unos 13 segundos por captura grande y menos de 1 segundo con GPU.
- Enrutamiento en aplicaciones de chat locales: mediante `norwegian-decisions serve`, se expone un endpoint compatible con OpenAI que se conecta a Open WebUI, Jan o AnythingLLM para obtener decisiones estructuradas en lugar de respuestas conversacionales.
- Despliegue en muchos equipos sin GPU: al requerir solo 8 GB de RAM y unos 3,5 GB de memoria, es adecuado para instalaciones en portátiles o equipos de oficina donde no hay acelerador gráfico.
- Clasificación zero-shot de contenido en noruego sin datos etiquetados: al definir las opciones en la llamada, se puede prototipar un clasificador nuevo sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí ofrece métricas propias de funcionamiento:

| Métrica | 4B (este modelo) | 12B (norwegian-decisions-12b) |
|---|---|---|
| Preguntas respondidas de forma autónoma | 16 % | 29 % |
| De esas, incorrectas | 3,7 % | 4,0 % |
| Tiempo por pregunta en CPU de 8 núcleos | 1–2 s | 3–6 s |
| Memoria necesaria | aproximadamente 3,5 GB (equipo de 8 GB) | aproximadamente 7 GB (equipo de 16 GB) |
| Tiempo con GPU | aproximadamente 0,1 s | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU usa aproximadamente 3,5 GB de memoria RAM. En GPU, el archivo GGUF de 2,5 GB cabe en tarjetas con 4 GB o más de VRAM.
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; cualquier GPU compatible con llama.cpp acelera la inferencia (aproximadamente 0,1 s por pregunta frente a 1–2 s en CPU).
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 4 GB de VRAM; también funciona sin GPU en equipos con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (descargado automáticamente en la primera ejecución), servidor propio con llama.cpp o vLLM (`server="http://..."`), endpoint compatible con OpenAI mediante `norwegian-decisions serve`, y cliente Python `norwegian_decisions` (rueda 2.3.0).
- Latencia y throughput: aproximadamente 1 segundo por pregunta en CPU de 8 núcleos (2 s para un correo típico), aproximadamente 0,1 s con GPU; imágenes: aproximadamente 13 s por captura grande en CPU de 8 núcleos y menos de 1 s con GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (autonomía / error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| norwegian-decisions-4b | 4B (3,88B) | 20.000 caracteres por texto | 16 % autónomo / 3,7 % error | Gemma Terms of Use | Hugging Face, GGUF, CPU |
| norwegian-decisions-12b | 12B | no disponible | 29 % autónomo / 4,0 % error | Gemma Terms of Use | Hugging Face |
| Borealis 4B (NbAiLab) | 4B | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

El 4B es la versión ligera del 12B del mismo autor: responde menos preguntas de forma autónoma (16 % frente a 29 %) con un error ligeramente menor (3,7 % frente a 4,0 %), pero consume la mitad de memoria y es entre 2 y 3 veces más rápido en CPU. Frente a Borealis 4B, añade la capa de decisión, la calibración de confianza y la abstención, a costa de no ser un modelo conversacional.

## Limitaciones y advertencias

- Menos seguro que la versión 12B, por lo que deriva más preguntas a revisión humana.
- Las imágenes son lentas sin GPU (aproximadamente 13 s por captura grande en CPU de 8 núcleos).
- No es una fuente de hechos y no debe usarse por sí solo para detectar amenazas o fraude.
- Los datos de entrenamiento de Borealis no son completamente públicos, por lo que el modelo podría haber visto parte de los tests; hay riesgo de contaminación en evaluaciones.
- Los textos de más de 20.000 caracteres se truncan y se envían a revisión humana, lo que limita el procesamiento de documentos largos.
- Es un modelo de decisión, no de chat: cargar el GGUF directamente en una aplicación conversacional produce chat plano de Borealis sin confianza ni enrutamiento.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: el uso comercial está permitido, pero sujeto a esas condiciones; el código y los ajustes del autor son Apache 2.0.
- Proyecto independiente no respaldado por el National Library of Norway ni por Google.
- Se recomienda probarlo con textos propios antes de dejarlo decidir de forma autónoma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- Versión 12B: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base Borealis 4B: https://huggingface.co/NbAiLab/borealis-open-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
- Rueda de instalación: https://huggingface.co/ahmchaws/norwegian-decisions-4b/resolve/main/norwegian_decisions-2.3.0-py3-none-any.whl
