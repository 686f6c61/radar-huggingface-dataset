# ConjunctionCreature/Clef-Flash-GGUF

## Resumen

Clef-Flash GGUF es la cuantización no oficial en formato GGUF de Cloudflare/clef-flash, un modelo de decisión de 9.075.566.084 parámetros (aproximadamente 9B) desarrollado por Cloudflare sobre la base de Qwen/Qwen3.5-9B. A diferencia de un modelo generativo de texto, Clef-Flash no escribe respuestas: su cabeza de decisión devuelve una probabilidad o una distribución de probabilidad para cada pregunta planteada sobre un texto de entrada (el `state`), opcionalmente acompañado de imágenes.

El modelo resuelve tareas de clasificación y decisión estructurada: preguntas de sí/no (`noul`), elección entre opciones (`choice`) y puntuación en una escala (`score`). Es relevante porque expone una interfaz de decisión con probabilidades calibradas en lugar de texto libre, lo que facilita el enrutamiento, la moderación y la evaluación automática con umbrales cuantificables.

Esta ficha describe la cuantización publicada por ConjunctionCreature, no el modelo original de Cloudflare. Los ficheros solo funcionan con el runtime gufo y la extensión Clef para gufo; llama.cpp estándar no los ejecuta. La cuantización es Q8_0 con la cabeza de decisión y la primera capa en BF16, y el repositorio incluye además un fichero de proyección visual (`mmproj`) para entrada de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B con cabeza de decisión (no generativa) |
| Parametros totales | 9.075.566.084 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en capas; cabeza de decisión (`dec.*`, `decision.*`) y primera capa (`blk.0.*`) en BF16; fichero de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp build 13043) + `mmproj` BF16 para visión |
| Modelo base | Cloudflare/clef-flash (revisión 22b75507981345858dd152fbd9a6f8c0c4068b0a) |
| Pipeline | text-classification |
| Runtime requerido | gufo 0.43.0 (API de extensión 0.3.111) + extensión Clef para gufo |
| Tamano del repositorio | 10.9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9B parámetros, sobre el que Cloudflare ha añadido una cabeza de decisión que sustituye la generación de tokens por la producción de probabilidades por pregunta. La cuantización conserva en BF16 tanto la cabeza de decisión como la primera capa del transformer, mientras que el resto de capas se cuantizan a Q8_0; el fichero de visión (`mmproj-Clef-Flash-BF16.gguf`, 0.92 GB) es la salida BF16 del conversor sin modificar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión a GGUF se realizó con el conversor de llama.cpp y la cuantización con `llama-quantize` (build 13043), según indica la model card. La validación de la cuantización se hizo comparando las salidas de gufo con el código de Cloudflare ejecutando los pesos BF16 originales: 8 comprobaciones pasan, 3 pasan con confianza alterada y 0 fallan, con una diferencia media de 0.0025 sobre 548 valores comparados y una diferencia máxima de 0.034.

## Capacidades

- Clasificación binaria (`noul`): devuelve la probabilidad de "sí" entre 0 y 1 para una pregunta de sí/no sobre el texto de entrada.
- Elección entre opciones (`choice`): selecciona una opción entre varias y devuelve la opción elegida, su confianza y la probabilidad de cada alternativa.
- Puntuación en escala (`score`): asigna un nivel de una escala y devuelve la puntuación junto con la probabilidad de cada nivel.
- Entrada multimodal: admite imágenes mediante el fichero `mmproj`, que la extensión carga automáticamente si es el único en la carpeta del modelo.
- Procesamiento de múltiples preguntas por petición: el campo `questions` acepta varias preguntas de distinto tipo sobre el mismo `state`.
- Salida estructurada en JSON de una línea con probabilidades, confianza y contadores de tokens de entrada y salida.
- No genera texto libre: no es un modelo conversacional ni de generación, pese a la etiqueta `conversational` del repositorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como `state` y varias preguntas `choice` (equipo responsable) y `noul` (urgencia). Las probabilidades devueltas permiten aplicar umbrales de confianza y derivar a revisión humana los casos con confianza baja.
- Moderación de contenido: preguntas `noul` sobre el texto permiten obtener una probabilidad de incumplimiento y decidir con un umbral configurable, sin depender de la variabilidad de una respuesta generativa.
- Evaluación automática de respuestas: preguntas `score` sobre una respuesta candidata y su contexto devuelven una puntuación por niveles con su distribución de probabilidad, útil para comparar variantes de un sistema.
- Clasificación de documentos con imágenes: con el fichero `mmproj` cargado, el modelo puede recibir capturas de pantalla o documentos escaneados y responder preguntas `choice` o `noul` sobre su contenido.
- Triage de incidencias en pipelines: integrado en un servicio HTTP de gufo, permite clasificar eventos o logs con preguntas estructuradas y consumir la salida JSON directamente en lógica de automatización.
- Control de calidad con umbral de confianza: al devolver la probabilidad de cada opción, el sistema puede aceptar automáticamente las decisiones con `confidence` alta y escalar el resto, algo que un modelo generativo no ofrece de forma nativa.
- Análisis de encuestas o feedback: preguntas `score` sobre comentarios abiertos permiten obtener una valoración por niveles con distribución de probabilidad para agregar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de calidad disponible es la comparación de la cuantización frente a los pesos BF16 originales ejecutados con el código de Cloudflare:

| Métrica | Valor |
|---|---|
| Comprobaciones | 8 pass, 3 pass con confianza alterada, 0 fail |
| Valores comparados | 548 |
| Diferencia media | 0.0025 |
| Diferencia máxima | 0.034 |
| Valores con diferencia > 0.02 | 4 de 548 |

Rendimiento medido por el autor en una GPU integrada AMD Ryzen AI Max+ 395 (Strix Halo): aproximadamente 12.7 GB de memoria GPU con texto y 13.8 GB con una imagen; una petición con una pregunta sobre unos 2.000 tokens de texto tarda 1.15 s con el servidor ya arrancado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12.7 GB con entrada de solo texto y 13.8 GB con una imagen, medido en AMD Ryzen AI Max+ 395 con gufo.
- Tamaño en disco: 9.98 GB el fichero de modelo Q8_0 y 0.92 GB el fichero `mmproj` de visión.
- GPU recomendadas: no disponible en la información proporcionada; el único dato de hardware es la GPU integrada Strix Halo del autor.
- GPU de consumo: no disponible; con 12.7-13.8 GB de memoria GPU, el modelo no cabe en GPUs de consumo con 8 GB o 12 GB y requeriría al menos 16 GB de memoria unificada o dedicada.
- Opciones de despliegue: exclusivamente gufo 0.43.0 con la extensión Clef para gufo (`gufo serve decision --model ...`); llama.cpp estándar no ejecuta estos ficheros.
- Latencia y throughput: 1.15 s por petición con una pregunta sobre unos 2.000 tokens de texto en Ryzen AI Max+ 395; no hay datos de throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Flash GGUF (esta ficha) | 9.075.566.084 | no disponible | Decisión con probabilidades, multimodal | Apache 2.0 | GGUF, solo con gufo + extensión Clef |
| Cloudflare/clef-flash | 9B (según model card) | no disponible | Decisión con probabilidades, multimodal | Apache 2.0 | Pesos originales BF16 |
| ConjunctionCreature/Clef-GGUF | no disponible | no disponible | Decisión con probabilidades | Apache 2.0 | GGUF, versión mayor de la familia |
| Qwen/Qwen3.5-9B | 9B (modelo base) | no disponible | Generación de texto | no disponible | Pesos originales |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de otras familias.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo probabilidades y decisiones; no debe usarse para tareas de generación, resumen o conversación.
- Dependencia de runtime: los ficheros solo funcionan con gufo y la extensión Clef para gufo; llama.cpp estándar no los carga.
- Cuantización no oficial: no está hecha ni respaldada por Cloudflare; el autor indica que se construyó con ayuda de agentes de IA.
- Desviación de la cuantización: 4 de los 548 valores comparados difieren en más de 0.02 respecto a los pesos BF16 originales, con un máximo de 0.034; en 3 de las 11 comprobaciones la confianza cambia.
- Las limitaciones del modelo original de Cloudflare siguen aplicando, según indica la model card del autor.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingüe.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento con entradas largas.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada; al devolver probabilidades en lugar de texto, el riesgo se traslada a una posible sobreconfianza en las decisiones.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; el repositorio incluye un fichero `NOTICE` con el origen y los cambios realizados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ConjunctionCreature/Clef-Flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Licencia del modelo base: https://huggingface.co/Cloudflare/clef-flash/blob/22b75507981345858dd152fbd9a6f8c0c4068b0a/LICENSE
- Versión mayor de la familia: https://huggingface.co/ConjunctionCreature/Clef-GGUF
- Runtime gufo: https://github.com/gufo-org/gufo
- Extensión Clef para gufo: https://github.com/ConjunctionCreature/clef-gufo-extension
- Guía de uso de la extensión: https://github.com/ConjunctionCreature/clef-gufo-extension/blob/main/docs/how-to.md
- Informe de calidad de la cuantización: https://github.com/ConjunctionCreature/clef-gufo-extension/blob/main/docs/QUALITY.md
- Conversor de llama.cpp: https://github.com/ggml-org/llama.cpp
