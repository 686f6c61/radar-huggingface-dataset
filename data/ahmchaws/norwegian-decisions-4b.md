# ahmchaws/norwegian-decisions-4b

## Resumen

Norwegian Decisions 4B es un modelo de clasificación y enrutamiento de decisiones en noruego desarrollado por el usuario ahmchaws, construido sobre el modelo base NbAiLab/borealis-open-4b (una variante de la familia Gemma 3 de 4B parámetros). Su propósito es responder preguntas de opción múltiple, sí/no o puntuación sobre textos e imágenes en noruego (bokmål y nynorsk) e inglés, devolviendo no solo la respuesta sino también una medida de confianza calibrada y una decisión de enrutamiento (`auto` o `review`) que indica si la respuesta puede aceptarse automáticamente o debe revisarla una persona.

El modelo está diseñado para ejecutarse en CPU sin GPU, con un consumo de memoria de aproximadamente 3,5 GB y una latencia de 1-2 segundos por pregunta en un procesador de 8 núcleos. Se distribuye en formato GGUF a través de la librería `norwegian-decisions` (versión 2.3.0), que integra llama.cpp para la inferencia local. Es relevante porque ofrece una solución de clasificación con abstención calibrada para flujos de trabajo en noruego (atención al cliente, triaje documental, routing de correo) sin necesidad de infraestructura GPU ni envío de datos a servicios externos.

El modelo tiene 3.880.263.168 parámetros totales, un tamaño de repositorio de 3,3 GB y soporta textos de hasta 20.000 caracteres (aproximadamente 3.000 palabras), truncando y enviando a revisión humana los textos más largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 3 (base: NbAiLab/borealis-open-4b) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 20.000 caracteres por texto (aproximadamente 3.000 palabras); textos más largos se truncan y se enrutan a revisión |
| Tipos de cuantizacion | GGUF (cuantización incluida en el repositorio, 3,3 GB) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), noruego (no), inglés (en) |
| Licencia | Gemma Terms of Use (uso privado y comercial gratuito) |
| Formato de pesos | GGUF (ejecutado mediante llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre NbAiLab/borealis-open-4b, un modelo de la familia Gemma 3 de 4B parámetros, cuantizado a formato GGUF para su ejecución en llama.cpp. La arquitectura subyacente es un transformer multimodal capaz de procesar texto e imágenes, lo que permite al modelo responder preguntas sobre capturas de pantalla, recibos o documentos escaneados además de texto plano. El modelo se presenta como una versión ligera del modelo hermano norwegian-decisions-12b, orientada a entornos sin GPU.

No se dispone de información detallada sobre el proceso de entrenamiento: no se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el mecanismo de calibración y abstención: cada respuesta incluye una confianza entre 0 y 1, y un umbral configurable (por defecto 0,91) determina si la respuesta se acepta automáticamente (`auto`) o se envía a revisión humana (`review`). El modelo también devuelve un `prediction_set` con las opciones que no puede descartar y, en preguntas de puntuación, un `expected_score` ponderado por probabilidad.

## Capacidades

- Clasificación de texto en noruego (bokmål y nynorsk) e inglés con opciones personalizadas de 2 a 26 alternativas.
- Preguntas de sí/no (`type: bool`) y preguntas de puntuación (`type: score`) con opciones ordenadas.
- Procesamiento multimodal: lectura de imágenes (capturas de pantalla, recibos, documentos) junto con texto de contexto opcional.
- Calibración de confianza: devuelve `confidence` (0-1), `route` (`auto`/`review`), `abstain`, `route_reason` (`low_confidence`, `truncated`) y `probabilities` por opción.
- Enrutamiento y triaje: asignación de casos a equipos o categorías mediante opciones con descripción.
- Procesamiento por lotes (`decide_batch`) con una imagen por texto.
- Ejecución local sin GPU mediante llama.cpp, con soporte de CPU y GPU.
- Modo de solo texto (`images=False`) para omitir el lector de imágenes.
- Umbral de confianza configurable (`model.threshold`, por defecto 0,91).

## Casos de uso

- Triaje de atención al cliente: el modelo clasifica correos o mensajes entrantes en categorías (por ejemplo, "Svindel", "Kort", "Lån") con opciones descritas, devolviendo la categoría, la confianza y si debe revisarse manualmente. Adecuado por su capacidad de abstención calibrada y su ejecución local sin coste de API.
- Routing de correo electrónico: ordenación automática de bandejas de entrada en noruego con umbral de confianza ajustable; en tareas simples como ordenar correo, el modelo es más seguro y decide solo con más frecuencia.
- Verificación de documentos con imagen: análisis de capturas de pantalla o recibos para responder preguntas como "¿Muestra la imagen un mensaje de error?" o extraer información de facturas, combinando texto e imagen.
- Evaluación de severidad o prioridad: preguntas de puntuación (`type: score`) para clasificar la gravedad de incidencias o la urgencia de solicitudes con un `expected_score` ponderado.
- Procesamiento de formularios y solicitudes: clasificación de solicitudes administrativas en noruego (bokmål y nynorsk) con enrutamiento a departamentos, con revisión humana automática cuando la confianza es baja.
- Cumplimiento y privacidad de datos: despliegue en entornos con requisitos de soberanía de datos, ya que el modelo se ejecuta localmente sin enviar información a servicios externos, sobre CPU con 8 GB de RAM.
- Clasificación zero-shot en pipelines de datos: etiquetado de textos noruegos con categorías definidas en tiempo de inferencia, sin reentrenamiento, gracias a su pipeline de `zero-shot-classification`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona datos de calibración medidos sobre 2.576 preguntas de práctica, que se resumen a continuación:

| Umbral | 4B decide solo (de 100) | 4B incorrectas (de esas) |
|---:|---:|---:|
| 0,50 | 88 | 26% |
| 0,60 | 68 | 21% |
| 0,70 | 49 | 15% |
| 0,80 | 32 | 10% |
| 0,91 (por defecto) | 16 | 4% |

Estos datos comparan el 4B con el 12B en las mismas condiciones; el 12B decide solo en 29 de 100 casos con un 4% de error al umbral 0,91. En tareas simples (como ordenar correo), el modelo es seguro con más frecuencia que en preguntas difíciles de lectura y conocimiento.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,5 GB de memoria; funciona en un equipo con 8 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; el modelo usa GPU si está disponible y CPU en caso contrario. Con GPU la latencia es de aproximadamente 0,1 s por pregunta.
- Cabe en GPU de consumo: sí, por su tamaño (3,3 GB de descarga, cuantizado GGUF), aunque el autor lo orienta a ejecución en CPU.
- Opciones de despliegue: llama.cpp (integrado en la librería `norwegian-decisions`), ejecución local mediante el paquete Python `norwegian-decisions` 2.3.0; compatible con endpoints.
- Latencia y throughput: aproximadamente 1-2 s por pregunta en CPU de 8 núcleos (2 s para un correo típico); aproximadamente 0,1 s con GPU. El modelo 12B tarda 3-6 s en la misma CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| norwegian-decisions-4b | 3,88B | 20.000 caracteres | Clasificación/decisión con abstención calibrada, multimodal, noruego | Gemma Terms of Use | Hugging Face, ejecución local CPU |
| norwegian-decisions-12b | no disponible (12B) | no disponible | Igual que el 4B, mayor precisión | Gemma Terms of Use | Hugging Face |
| NbAiLab/borealis-open-4b | 4B (base) | no disponible | Modelo base noruego (Gemma 3) | no disponible | Hugging Face |

El 4B es la versión ligera del 12B: el 12B decide solo en más casos (29 frente a 16 de 100 al umbral 0,91) con el mismo 4% de error, pero requiere más memoria (aproximadamente 7 GB, equipo de 16 GB) y más tiempo por pregunta. El 4B es más barato de ejecutar y adecuado para despliegues sin GPU o en muchas máquinas, a costa de enviar más preguntas a revisión humana.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo mitiga el riesgo mediante abstención calibrada, pero al umbral por defecto (0,91) el 4% de las respuestas automáticas son incorrectas; bajar el umbral aumenta la tasa de error.
- Limitaciones de contexto: los textos de más de 20.000 caracteres se truncan y se enrutan a revisión (`route_reason: truncated`).
- Limitaciones de idioma: soporte principal para noruego (bokmål y nynorsk) e inglés; no se documenta soporte para otros idiomas.
- Restricciones de licencia: Gemma Terms of Use; el uso privado y comercial es gratuito según el autor, pero deben respetarse los términos de la licencia Gemma.
- Caveats para producción: la calibración se midió sobre 2.576 preguntas de práctica, muchas de ellas difíciles; el rendimiento en dominios muy distintos puede variar. El modelo requiere la librería `norwegian-decisions` y llama.cpp, que se descargan en la primera ejecución. La versión 4B envía más casos a revisión humana que la 12B, lo que puede aumentar la carga de trabajo manual en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- Modelo hermano 12B: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paquete Python (wheel): https://huggingface.co/ahmchaws/norwegian-decisions-4b/resolve/main/norwegian_decisions-2.3.0-py3-none-any.whl
- Licencia Gemma: https://huggingface.co/ahmchaws/norwegian-decisions-4b/blob/main/LICENSE-GEMMA.md
