# ahmchaws/norwegian-decisions-548m

## Resumen

Norwegian Decisions 12B es un modelo de decisión y clasificación zero-shot para textos e imágenes en noruego (bokmål y nynorsk) e inglés, desarrollado por el usuario ahmchaws sobre el modelo base NbAiLab/borealis-open-12b, un modelo noruego de 12B parámetros publicado por la Biblioteca Nacional de Noruega. No es un modelo de chat: su función es responder preguntas de opción múltiple (entre 2 y 26 opciones), preguntas de sí/no o puntuaciones sobre un texto o imagen, devolviendo además una puntuación de confianza calibrada (0 a 1) y una decisión de enrutamiento (`auto` o `review`) que indica si el modelo puede decidir solo o si conviene que lo revise una persona.

El modelo resuelve el problema del enrutamiento y la clasificación fiable en flujos de trabajo en noruego, con un mecanismo de abstención calibrado sobre 2.576 preguntas de práctica que permite ajustar el umbral (por defecto 0,91) para controlar el equilibrio entre cobertura y precisión. Su relevancia actual radica en que ofrece una alternativa local y privada (sin envío de datos a servicios externos) para tareas de triaje, clasificación y decisión documental, con inferencia en GPU de 12 GB o en CPU de 8 núcleos.

La arquitectura subyacente es la de Borealis 12B (transformador multimodal de la familia Gemma 3, según las etiquetas de la model card), cuantizado a GGUF con un tamaño de descarga de aproximadamente 8 GB. El contexto operativo está limitado a unos 20.000 caracteres por texto (aproximadamente 3.000 palabras); los textos más largos se truncan y se envían a revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (familia Gemma 3, segun etiquetas de la model card) |
| Parametros totales | 11.766.034.176 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 20.000 caracteres por texto (aprox. 3.000 palabras); los textos mas largos se truncan y pasan a revision humana |
| Tipos de cuantizacion | GGUF (cuantizacion del modelo base Borealis 12B; no se detallan variantes concretas) |
| Idiomas soportados | Noruego bokmal (nb), noruego nynorsk (nn), noruego generico (no), ingles (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (ejecucion via llama.cpp) y paquete Python propio (`norwegian_decisions`) |

## Arquitectura y entrenamiento

El modelo se construye sobre NbAiLab/borealis-open-12b, un modelo de 12B parámetros de la Biblioteca Nacional de Noruega, que se mantiene sin cambios en su arquitectura y se comprime a aproximadamente 8 GB en formato GGUF para su ejecución local con llama.cpp. La model card describe el proceso de decisión en tres pasos: primero Borealis 12B lee el texto o la imagen; después las opciones se etiquetan con letras y se lee la probabilidad de cada letra como respuesta, formulando la pregunta dos veces en órdenes distintos para que el orden de las opciones no influya en el resultado; finalmente, la confianza se calibra sobre un conjunto de 2.576 preguntas de práctica para que una confianza del 90% corresponda aproximadamente a 9 aciertos de cada 10.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable del sistema es el mecanismo de calibración con abstención: cada respuesta incluye una confianza calibrada y una ruta (`auto` cuando supera el umbral, `review` cuando no), lo que permite usar el modelo como componente de enrutamiento con control explícito del riesgo. La model card incluye una tabla de calibración que muestra, por ejemplo, que con el umbral por defecto de 0,91 el modelo 12B decide solo en 29 de cada 100 preguntas y se equivoca en el 4% de ellas, mientras que con umbral 0,50 decide solo en 95 de cada 100 con un 20% de errores.

## Capacidades

- Clasificación zero-shot de texto e imágenes: selección de una opción entre 2 y 26 alternativas, preguntas de sí/no y puntuaciones sobre una escala de opciones.
- Salida estructurada con respuesta, confianza calibrada (0 a 1), ruta de decisión (`auto` o `review`) y conjunto de predicción (`prediction_set`).
- Calibración ajustable mediante `model.threshold` (valor por defecto 0,91), lo que permite modular el equilibrio entre autonomía y precisión.
- Independencia del orden de las opciones: la pregunta se formula dos veces en órdenes distintos.
- Multimodalidad: acepta una imagen junto al texto (`model.decide("", questions, image="...")`).
- Multilingüe en noruego bokmål, nynorsk, noruego genérico e inglés.
- Integración con servidores propios llama.cpp o vLLM (`server="http://..."`) y exposición de un endpoint compatible con OpenAI (`norwegian-decisions serve`, puerto 8090) para aplicaciones como Open WebUI, Jan, AnythingLLM o LM Studio.
- Ejecución local sin envío de datos a servicios externos, con soporte de GPU y CPU.
- No es un modelo de chat: no mantiene conversaciones multi-turno ni genera texto libre; cada mensaje recibe una decisión.

## Casos de uso

- Enrutamiento de correos y solicitudes de atención al cliente: el modelo clasifica cada mensaje entrante en categorías como "Svindel", "Kort" o "Lån" con confianza calibrada; los casos con confianza inferior al umbral se derivan automáticamente a revisión humana, lo que permite automatizar el triaje sin sacrificar control de errores.
- Clasificación documental en archivos y bibliotecas: con textos de hasta 20.000 caracteres, puede asignar materias o categorías a documentos noruegos en bokmål y nynorsk, usando las opciones definidas por el usuario y la ruta `review` para los documentos ambiguos o demasiado largos.
- Análisis de capturas de pantalla e imágenes: la entrada multimodal permite clasificar imágenes (por ejemplo, capturas de formularios o documentos escaneados) con preguntas de opción múltiple o sí/no, útil en flujos de verificación documental.
- Moderación y priorización de contenido: preguntas de tipo puntuación ("Hvor alvorlig er det?") con opciones como "lite", "noe", "svært" permiten asignar severidad a incidencias y priorizar colas de trabajo.
- Decisión binaria en pipelines de automatización: preguntas de sí/no como "Haster det?" integradas en sistemas de gestión de tickets para marcar urgencias antes de que intervenga un operador.
- Asistente local para aplicaciones de escritorio: mediante el endpoint compatible con OpenAI, herramientas como Open WebUI o Jan pueden consultar el modelo en local para obtener decisiones estructuradas sobre textos introducidos por el usuario, sin conexión a internet.
- Evaluación de riesgo con umbral configurable: en entornos donde el coste de un error es alto, se puede subir el umbral para que el modelo decida solo únicamente en los casos de alta confianza y derive el resto a revisión.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento cuantitativo disponible es la tabla de calibración sobre 2.576 preguntas de práctica:

| Umbral | 12B decide solo (de 100) | 12B errores entre esas decisiones | 4B decide solo (de 100) | 4B errores entre esas decisiones |
|--:|--:|--:|--:|--:|
| 0,50 | 95 | 20% | 88 | 26% |
| 0,60 | 82 | 16% | 68 | 21% |
| 0,70 | 69 | 12% | 49 | 15% |
| 0,80 | 53 | 9% | 32 | 10% |
| 0,91 (por defecto) | 29 | 4% | 16 | 4% |

La model card advierte de que estas cifras se midieron en 2.576 preguntas de práctica, muchas de ellas difíciles de lectura y conocimiento, y que en tareas simples (como ordenar correo) el modelo acierta con más frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB de descarga del modelo; se recomienda GPU de 12 GB o más para el mejor rendimiento.
- GPU recomendadas: la model card cita una RTX 5070 Ti con un rendimiento de unos 0,14 segundos por pregunta; no se detallan otras GPU concretas (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en GPU de 12 GB o más según la model card.
- Alternativa sin GPU: funciona en CPU de 8 núcleos con 16 GB de RAM, a 3-6 segundos por pregunta, con las mismas respuestas.
- Opciones de despliegue: llama.cpp (descargado automáticamente en la primera ejecución), servidor propio llama.cpp o vLLM (`server="http://..."`), endpoint compatible con OpenAI (`norwegian-decisions serve`), y ejecución en Ollama (`ollama run hf.co/ahmchaws/norwegian-decisions-12b`, versión solo-decisión sin confianza ni ruta).
- Latencia y throughput: aproximadamente 0,14 segundos por pregunta en RTX 5070 Ti; 3-6 segundos por pregunta en CPU de 8 núcleos.

## Comparativa con modelos similares

La model card incluye una tabla comparativa parcial con el modelo hermano de 4B:

| Modelo | Tamano | Entradas | Ejecucion local | Uso comercial |
|---|---|---|---|---|
| norwegian-decisions-12b | 12B | Texto, imagenes | Si | Si (terminos Gemma) |
| norwegian-decisions-4b | 4B (segun nombre) | No disponible | Si | No disponible |

No se dispone en la información proporcionada de comparativas con otros modelos de clasificación zero-shot o de decisión de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre ni mantiene conversaciones multi-turno; el uso en aplicaciones de chat requiere el endpoint de decisión.
- Longitud máxima de texto: 20.000 caracteres (aproximadamente 3.000 palabras); los textos más largos se truncan y se envían a revisión humana.
- La versión para Ollama (solo-decisión) no devuelve confianza ni ruta `auto`/`review` y es menos precisa que la versión completa; la model card recomienda usar el endpoint cuando la respuesta importa.
- Cargar el archivo `.gguf` directamente en otra aplicación de chat (LM Studio, Jan) da como resultado el chat plano de Borealis, no el comportamiento de decisión.
- La calibración se midió sobre 2.576 preguntas de práctica; el comportamiento en dominios muy distintos puede variar y el umbral debería validarse en el caso de uso concreto.
- El modelo está orientado al noruego (bokmål y nynorsk) y al inglés; no se garantiza un rendimiento equivalente en otros idiomas.
- Licencia Gemma: uso gratuito para uso privado y empresarial según los Gemma Terms of Use, con las condiciones y restricciones que establece dicha licencia.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo de decisión con abstención, los casos de baja confianza se derivan a revisión, lo que mitiga parcialmente el riesgo.
- El modelo base (Borealis 12B) se mantiene sin cambios y comprimido a 8 GB; no se detallan los efectos de la cuantización sobre la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-548m
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-12b
- Modelo hermano de 4B: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paquete Python: https://huggingface.co/ahmchaws/norwegian-decisions-12b/resolve/main/norwegian_decisions-2.3.0-py3-none-any.whl
- Licencia Gemma: LICENSE-GEMMA.md (referenciado en la model card, sin URL directa disponible)
