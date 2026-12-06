# jarrelscy/Ergo-NestQuant-1.5-4bit

## Resumen

Ergo NestQuant 1.5/4 es una cuantización comunitaria del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado por Amazon FMR. El modelo original cuenta con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos por token, con una ventana de contexto de 1.048.576 tokens. Esta versión, publicada por el usuario jarrelscy, aplica una técnica propia denominada NestQuant que recodifica los expertos enrutados en un código anidado de 1,5 y 4 bits, permitiendo ejecutar el modelo completo con su contexto máximo en cuatro GPU RTX PRO 6000 Blackwell de 96 GB.

La relevancia de esta ficha radica en que demuestra una vía práctica para servir un modelo de escala de billón de parámetros en hardware de estación de trabajo de gama alta, algo que con cuantizaciones convencionales requeriría clústeres mucho mayores. El truco consiste en mantener todos los expertos residentes en GPU a 1,5 bits y promover dinámicamente un subconjunto de expertos "calientes" a 4 bits mediante lecturas de residuos desde NVMe, guiadas por un predictor de enrutamiento.

Se trata de una publicación comunitaria, no oficial de Amazon, y su uso está sujeto a la licencia Amazon Ergo Open-Weights License. El modelo está orientado a generación de texto, código y conversación en inglés, con soporte para decodificación especulativa mediante un draft denominado DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion global y sliding-window |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (pool KV de 1.057.853 tokens) |
| Tipos de cuantizacion | NestQuant 1,5-bit / 4-bit en expertos enrutados; FP8 en atencion, experto compartido y lineales de capas densas; F32 en embeddings; BF16 en LM head, normas y router; KV cache FP8 en 16 capas globales y BF16 en sliding-window |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | Pesos para vLLM con backend NestQuant (no safetensors/GGUF estandar); descarga de ~633 GB incluyendo el draft DSpark |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer de mezcla de expertos con 1,1 billones de parámetros totales y 55.000 millones activos. La arquitectura combina capas de atención global (16 capas) con capas de atención de ventana deslizante, y emplea expertos enrutados junto con un experto compartido y capas densas. Esta cuantización no modifica la arquitectura: mantiene intactos atención, experto compartido, lineales de capas densas, embeddings, LM head, normas y router tal como los publicó Amazon, y solo recuantiza los expertos enrutados.

La innovación técnica de NestQuant consiste en un código anidado que almacena cada experto a 1,5 bits de forma permanente en GPU (~50 GB por GPU) y promueve un conjunto flotante de expertos calientes a 4 bits (4,19 bits por peso) añadiendo una lectura de residuos desde NVMe, dirigida por un predictor de enrutamiento. Durante el prefill largo, los prompts se procesan en orden por capas con todos los expertos enrutados a 4 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esta ficha describe una cuantización, no un entrenamiento nuevo.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación de código: la model card reporta velocidades de decodificación específicas para código (92-97 tok/s) y etiquetas de coding.
- Razonamiento de múltiples pasos y uso en agentes, con soporte de tool calling y function calling (etiquetas de agent y tool-calling en el conjunto de evaluación).
- Contexto extremadamente largo: hasta 1.048.576 tokens por petición, validado con prueba de aguja en un pajar (needle in a haystack) a 128K, 512K y 768K.
- Decodificación especulativa mediante el draft DSpark (FP8, k=3), con longitud media aceptada de ~2,7 en código y 1,9-2,3 en prosa.
- Servido mediante API compatible con OpenAI y con el endpoint Anthropic `/v1/messages`.
- Capacidades multimodales, de audio o de visión: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un árbol de código extenso y razonar sobre dependencias entre ficheros en una sola petición, algo inviable en modelos de contexto corto.
- Asistentes de código en producción: la decodificación de 92-97 tok/s en código y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para revisión automática, generación de parches y explicación de errores.
- Agentes autónomos de múltiples pasos: el soporte de function calling y el contexto largo permiten mantener el estado de una tarea compleja (herramientas, resultados intermedios, trazas) sin truncar.
- Procesamiento de documentación técnica extensa: resúmenes, extracción de requisitos y preguntas sobre manuales o normativas de cientos de miles de tokens en una sola pasada.
- Atención al cliente con historial largo: conversaciones multi-turno con memoria de todo el historial gracias a la ventana de 1M tokens, útil en soporte técnico especializado.
- Investigación sobre cuantización extrema: el propio modelo sirve como banco de pruebas para estudiar el impacto de la cuantización 1,5/4 bits en la fidelidad de la distribución (KL de 0,071 frente al modelo nativo).
- Evaluación de razonamiento y agentes en contexto largo: útil para experimentos que requieren mantener trazas de razonamiento y resultados de herramientas dentro de la ventana.

## Benchmarks y rendimiento

Datos medidos por el autor en 4x RTX PRO 6000 Blackwell Max-Q (96 GB), límite de 250 W, PCIe sin NVLink, TP4, 4 unidades NVMe y valores por defecto de producción, petición única (c1):

| Metrica | Valor |
|---|---|
| Contexto maximo / KV cache | 1.048.576 tokens por peticion (pool KV 1.057.853 tokens) |
| Expertos 4-bit (calientes) | 53 de 256 por capa en configuracion de 1M (pool de 17,7 GiB por GPU) |
| Prefill 8K | 1.341 tok/s |
| Prefill 32K | ~2.150 tok/s |
| Prefill 64K | 2.201-2.371 tok/s |
| Prefill 128K | ~2.016 tok/s |
| Decode en codigo | 92-97 tok/s (draft DSpark, FP8, k=3; longitud aceptada ~2,7) |
| Decode en prosa | 67-81 tok/s (longitud aceptada 1,9-2,3) |
| Decode a ~1M de contexto | 77 tok/s |
| Proporcion de expertos activados a 4 bits en decode | ~56-63% en vivo (oraculo por ventana de 2K ~60%, prior estatico ~39%) |
| Proporcion de expertos activados a 4 bits en prefill | 100% (cada chunk de prefill de >=256 tokens nuevos) |
| KL(nativo ‖ este), texto retenido | 0,071 ± 0,001 con prefill completo a 4 bits (NLL 1,1519 frente a 1,1494 nativo) |
| KL en ruta de decode (mezcla 1,5/4 bits) | 0,140 |
| Needle in a haystack (profundidad 0,5) | acierto a 128K, 512K y 768K; fallo a 1M |
| Terminal-bench 4 | en progreso |

El KL se midió sobre 130.919 posiciones retenidas (153 segmentos de chat, código, razonamiento, agentes y tool calling públicos no usados en calibración; top-64 log-probs más estimación de cola). "Nativo" se refiere a la publicación MXFP4 de Amazon.

## Requisitos de hardware

- GPU: 4x RTX PRO 6000 Blackwell de 96 GB cada una (configuración mínima documentada). Cada GPU mantiene todos los expertos a 1,5 bits (~50 GB por GPU) más un pool de slots de 4 bits de 17,7 GiB por GPU.
- RAM de host: ~256 GB recomendados; `RING_RAM_GB` por defecto 33 por GPU (132 GB totales) mantiene parte de los residuos en RAM fijada. En hosts con menos de 256 GB puede bajarse (por ejemplo `RING_RAM_GB=16`), a costa de prefill más lento.
- Almacenamiento: ~650 GB libres en NVMe rápido; la descarga completa es de ~633 GB incluyendo el draft DSpark. Los residuos de expertos a 4 bits suman ~360 GB y pueden repartirse en stripe entre varias unidades.
- Ancho de banda de SSD: determina la velocidad de prefill. Caja de referencia con 4 unidades a 13,1, 6,8, 6,8 y 6,4 GiB/s.
- No cabe en GPU de consumo (RTX 4090, etc.); requiere hardware profesional Blackwell.
- Despliegue: vLLM con el backend NestQuant (repositorio `jarrelscy/nestquant`, rama `ergo`, directorio `sm120/serve/ergo`), mediante Docker con NVIDIA container toolkit y el script `start_ergo.sh`. El servidor expone API OpenAI y Anthropic en el puerto 8001.
- Primer arranque: 10-20 minutos (compilación de kernels y carga de pesos).
- Latencia y throughput: ver tabla de benchmarks (prefill 1.341-2.371 tok/s según longitud; decode 67-97 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Hardware minimo documentado |
|---|---|---|---|---|---|
| Ergo NestQuant 1.5/4 (esta ficha) | 1,1T / 55B | 1.048.576 | NestQuant 1,5/4 bits | amazon-ergo-open-weight-license | 4x RTX PRO 6000 Blackwell 96 GB |
| Amazon-FMR/Ergo (original) | 1,1T / 55B | 1.048.576 | MXFP4 nativo | amazon-ergo-open-weight-license | no disponible en la informacion |
| Otras cuantizaciones comunitarias de Ergo | 1,1T / 55B | 1.048.576 | no disponible | amazon-ergo-open-weight-license | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no una publicación oficial de Amazon; el autor recomienda tratarla como tal.
- El modelo solo soporta inglés según la model card.
- La prueba needle in a haystack falla a 1M de contexto (acierta hasta 768K), por lo que el contexto máximo teórico no equivale a recuperación fiable en el extremo.
- La fidelidad respecto al modelo nativo no es perfecta: KL de 0,071 con prefill a 4 bits y 0,140 en la ruta de decode con mezcla 1,5/4 bits; puede haber degradación en tareas sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de sesgo.
- El rendimiento depende críticamente del ancho de banda de los SSD NVMe; en configuraciones de un solo disco el prefill será más lento.
- Requiere hardware muy específico (Blackwell SM120) y una pila de software propia; no es desplegable en infraestructura convencional ni en GPU de consumo.
- Uso comercial restringido por la Amazon Ergo Open-Weights License, que incluye una Política de Uso Aceptable (Anexo A); es necesario revisar el texto completo antes de cualquier despliegue en producción.
- Terminal-bench 4 aún está en progreso, por lo que no hay resultados completos de evaluación agéntica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jarrelscy/Ergo-NestQuant-1.5-4bit
- Modelo base Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Repositorio NestQuant (rama ergo): https://github.com/jarrelscy/nestquant
