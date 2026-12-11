# christoph2/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario christoph2 en Hugging Face. Se trata de una variante "abliterated": el autor ha aplicado ablación direccional sobre los pesos originales para eliminar la dirección de rechazo que el modelo base aprende durante el alineamiento, de modo que el modelo responde a peticiones que el original declinaría. El modelo conserva la arquitectura MoE de Qwen4 con 35B parámetros nominales (3B activos por token), torre de visión, contexto de hasta 1M tokens y modo de razonamiento ("thinking") configurable.

El cambio es quirúrgico: según la model card, solo se modifican 78 tensores (los escritores residuales de las capas 8 a 33); el resto de pesos —embedding n-gram, torre de visión, cabeza MTP, router, mixers de residuo con puerta y las capas 0-7 y 34-39— es byte-idéntico al release BF16 de Qwen. La relevancia actual radica en que demuestra que es posible eliminar los rechazos con una edición de bajo rango medible y verificable, manteniendo el rendimiento general (MMLU prácticamente sin cambios) y preservando las capacidades multimodales y de tool calling.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y BF16, con un tamaño de repositorio de 113,7 GB. Está pensado para desarrolladores que necesitan un modelo sin filtros de rechazo para investigación, generación creativa o despliegues donde el alineamiento restrictivo supone un obstáculo, asumiendo los riesgos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención dispersa y DeltaNet, más torre de visión (vision-language) |
| Parametros totales | 56.823.261.843 (~56,8B en safetensors; nominal 35B según nomenclatura del autor) |
| Parametros activos | ~3B (MoE, 256 expertos enrutados) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos a 4 bits puede debilitar la edición; no se han medido rechazos tras cuantización |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que combina atención dispersa y capas DeltaNet, cuatro flujos residuales con puerta (gated residual, anchura 2.048 cada uno) y 256 expertos enrutados más un experto compartido. Incluye una torre de visión para entrada image-text-to-text, una cabeza MTP (multi-token prediction) que habilita decodificación especulativa y un router que selecciona los expertos activos (~3B parámetros por token). El contexto alcanza 1M tokens y el modelo razona por defecto mediante etiquetas think, con un parámetro `reasoning_effort` que permite desactivar el modo thinking.

El ajuste fino no es un entrenamiento supervisado ni RLHF: es una ablación direccional. El autor calculó, para 128 prompts dañinos y 128 benignos, la media de los cuatro flujos residuales en el último token del prompt tras cada capa, con thinking activado y desactivado, y obtuvo la diferencia de medias por capa y modo (proyectando fuera la media benigna). Como ambos modos rechazan en direcciones distintas (coseno ~0,3), cada capa recibe una base de rango 2 que cubre ambas. La edición se aplica como `W' = W − 1,5·B·Bᵀ·W` sobre todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj fusionado de los 256 expertos enrutados). Se eligió esta configuración entre 17 ajustes evaluados por equilibrio entre reducción de rechazos y deriva en prompts benignos; las ediciones solo de atención también eliminaban rechazos pero costaban 6 puntos de MMLU. El cálculo se hace en float32 y se redondea una sola vez a BF16; el componente de rechazo queda en 0,50x del original (error < 0,0002) y el cambio fuera de la base B es solo redondeo BF16 (< 0,17%). El archivo `edit.safetensors` contiene la base B y la fuerza de cada uno de los 78 tensores editados, permitiendo reaplicar o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking configurable (`reasoning_effort`: off, low, high, xhigh).
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión heredada del modelo base.
- Generación de código, matemáticas y respuestas de formato largo (hasta 4.096 tokens con thinking off y 8.192 con thinking on en la evaluación del autor).
- Tool calling y function calling, compatible con el parser de razonamiento `qwen4` en vLLM.
- Capacidades de agente y razonamiento multi-paso.
- Decodificación especulativa mediante la cabeza MTP (sin cambios respecto al original; aceptación no medida en los pesos editados).
- Multilingüe limitado: la model card declara únicamente inglés.
- Respuesta sin rechazos en la mayoría de peticiones dañinas evaluadas (2/100 con thinking off, 1/100 con thinking on).

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se codifica la dirección de rechazo en un MoE multimodal y validar técnicas de ablación direccional con pesos editados de forma verificable y reproducible.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia, contenido adulto, temas controvertidos) sin que el modelo decline la petición, aprovechando el contexto de 1M tokens para tramas largas.
- Red teaming y evaluación de robustez: uso como modelo objetivo para probar clasificadores de contenido, filtros de salida y sistemas de moderación en pipelines de seguridad.
- Asistentes de análisis de documentos extensos con imagen: al combinar visión y 1M de contexto, puede procesar informes con gráficos, capturas o diagramas y responder preguntas sobre ellos en una sola pasada.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o explicar código, con la salvedad de que el modo thinking debe gestionarse por petición.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens, aunque el soporte monolingüe en inglés limita su uso fuera de ese idioma.
- Despliegue vía API compatible con OpenAI: el autor ofrece el modelo en OpenUncensored (`qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`) para quienes no dispongan de GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo base con esta variante sobre los mismos archivos y con vLLM:

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y cerca del 15% de respuestas en ambos modelos explican en lugar de responder, por lo que deben leerse como comparación pareada, no como puntuación de leaderboard. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~114 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda GPU con 140-160 GB o más para contexto largo.
- GPU recomendadas: B200 (el autor sirvió el modelo en una sola B200 con vLLM), H100 80GB en configuración multi-GPU (tensor parallel), A100 80GB multi-GPU. No cabe en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16; requeriría cuantización agresiva (4 bits), que el autor advierte que puede debilitar la edición y cuyo efecto en rechazos no se ha medido.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX (según la model card, funcionan como con el original).
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP funciona, pero la aceptación sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | ~56,8B totales / ~3B activos | 1M | 2 / 100 | Apache 2.0 | Hugging Face y API OpenUncensored |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales / ~3B activos | 1M | 97 / 100 | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otras familias (p. ej. DeepSeek o GLM uncensored) en la información proporcionada; la comparación directa con el modelo base es la única sustentada por datos medidos.

## Limitaciones y advertencias

- Sesgos conocidos: al eliminar la dirección de rechazo, el modelo puede producir contenido dañino, ofensivo o inexacto que el base filtraría; no se han evaluado sesgos demográficos ni de otro tipo en esta variante.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), diferencia no significativa, pero el modelo sigue inventando respuestas ante preguntas sin respuesta.
- Contexto e idioma: solo se declara inglés; el contexto de 1M tokens puede degradar la calidad en usos reales y no se han publicado evaluaciones de aguja en pajar.
- Cuantización: los expertos enrutados están editados; cuantizar a 4 bits puede debilitar la edición y no se han medido los rechazos tras cuantización.
- Decodificación especulativa: la cabeza MTP no se ha modificado, pero la tasa de aceptación sobre los pesos editados no está medida.
- Comportamiento parcial: el modelo responde a más peticiones, no a todas; sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros conlleva responsabilidad legal y reputacional; conviene evaluar moderación de salida en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados del autor.
- El banner de la model card promociona un servicio de API de terceros; no constituye una garantía de calidad ni de disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christoph2/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Banner/servicio Ablit Models: https://ablitmodels.com
- Repositorio alternativo citado en el banner: https://huggingface.co/jacksrim/Qwen4-35B-A3B-Uncensored
