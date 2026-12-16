# GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8

## Resumen

GLM-5.3-Flash-Uncensored-FP8 es una variante modificada del modelo GLM-5.3-Flash de zai-org, publicada por GCSA-AiLab. Se trata de un modelo multimodal (entrada de texto, imagen y vídeo; salida de texto) de arquitectura Mixture-of-Experts con 320.000 millones de parámetros totales y 18.000 millones activos por token, distribuidos en 45 capas donde cada capa MoE activa 8 de 288 expertos enrutados más un experto compartido. La versión publicada aquí aplica una abliteración mediante LoRA V2 ya fusionada en los pesos y se distribuye en formato FP8.

El modelo base fue entrenado de forma nativa en múltiples modalidades con aproximadamente 30 billones de tokens multimodales y emplea atención dispersa y lineal para reducir el coste de entradas largas, con una ventana de contexto de hasta 1.048.576 tokens en la configuración original. La modificación de GCSA-AiLab busca reducir los rechazos del modelo original: según la model card, sobre 180 prompts de StrongREJECT se midió una tasa de rechazo del 1,67 %, y sobre 100 prompts de SimpleSafetyTests un 5 % de rechazos completos y un 14 % parciales.

Es relevante porque combina un modelo MoE de gran escala con capacidades multimodales y de razonamiento de tres niveles, ofreciendo una alternativa sin filtros de contenido bajo licencia MIT. Conviene señalar que las evaluaciones publicadas corresponden a la versión NVFP4 con LoRA V2 cargada por separado, no al modelo fusionado ni a esta variante FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, 45 capas, atención dispersa y lineal |
| Parametros totales | 321.323.031.390 (aproximadamente 320B) |
| Parametros activos | 18B por token (8 de 288 expertos enrutados + 1 experto compartido por capa MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantizacion | FP8 (esta versión); NVFP4 en la versión evaluada por el autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers, arquitectura glm5_next) |
| Entrada y salida | Texto, imágenes y vídeo como entrada; texto como salida |
| Tamano del repositorio | 328,4 GB (305,815 GiB de archivos del modelo) |
| Modelo base | zai-org/GLM-5.3-Flash |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Mixture-of-Experts con 45 capas. Cada capa MoE dispone de 288 expertos enrutados, de los que se activan 8 por token, más un experto compartido, lo que da lugar a 18.000 millones de parámetros activos sobre un total de 320.000 millones. El modelo base fue entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo) con aproximadamente 30 billones de tokens multimodales, e incorpora mecanismos de atención dispersa y lineal para abaratar el procesamiento de entradas largas. Dispone de tres niveles de esfuerzo de razonamiento configurables.

La variante publicada por GCSA-AiLab añade una abliteración implementada como LoRA V2 que ya está fusionada en los pesos FP8, de modo que no debe cargarse el adaptador por segunda vez. El proceso de abliteración se orienta a reducir los rechazos del modelo base: según las mediciones del autor sobre la versión NVFP4 con LoRA V2 separada, la tasa de rechazo fue del 1,67 % en 180 prompts de StrongREJECT y del 5 % de rechazos completos más 14 % parciales en 100 prompts de SimpleSafetyTests. La divergencia KL media de siguiente token respecto al modelo base en 100 prompts benignos fue de 0,011077. No se han publicado datos sobre el proceso de RLHF o DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto con razonamiento en tres niveles de esfuerzo configurables.
- Comprensión de imágenes y vídeo como entrada, con salida en texto.
- Generación de código a partir de contexto multimodal (por ejemplo, interpretar una captura o un log y proponer una corrección).
- Planificación de secuencias de llamadas a herramientas (tool calling) para aplicaciones.
- Razonamiento multi-paso y soporte de agentes.
- Procesamiento de contextos muy largos gracias a la ventana de hasta 1.048.576 tokens y a la atención dispersa y lineal.
- Capacidades multilingües: no disponibles en los metadatos del repositorio.
- Modo de razonamiento configurable (tres niveles de esfuerzo).
- Reducción de rechazos mediante abliteración (LoRA V2 fusionada).

## Casos de uso

- Depuración de código a partir de logs y fragmentos de proyecto: el modelo puede recibir un manejador de pedidos y un log de fallos, trazar el doble descuento de stock en un reintento, proponer la corrección mínima y escribir una prueba que reproduzca el error. Es adecuado por su capacidad de razonamiento multi-paso y generación de código.
- Análisis de documentación técnica con imágenes: al aceptar imágenes como entrada, puede extraer información de diagramas de arquitectura, capturas de interfaz o esquemas y generar documentación o código asociado.
- Atención al cliente automatizada multi-turno: la ventana de hasta 1.048.576 tokens permite mantener conversaciones largas con historial extenso sin truncar el contexto.
- Agentes con tool calling: el modelo puede planificar secuencias de llamadas a herramientas para flujos de automatización, integrándose en pipelines donde deba decidir qué función invocar y con qué argumentos.
- Procesamiento de vídeo para extracción de información: puede analizar secuencias de vídeo y producir resúmenes o descripciones textuales, útil en indexación de contenido audiovisual.
- Generación de código en producción: su soporte de tool calling y razonamiento permite integrarlo en pipelines de CI/CD para revisión automática de cambios o generación de pruebas.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento de un modelo MoE de gran escala con rechazos reducidos, comparando tasas de rechazo y divergencia KL frente al modelo base.
- Análisis de documentos largos: con contexto de hasta 1M tokens puede procesar informes extensos, contratos o bases de código completas en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rechazo y divergencia KL de la versión NVFP4 con LoRA V2 separada:

| Metrica | Resultado | Configuracion |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 180 prompts) | 1,67 % | GLM-5.3-Flash NVFP4 + LoRA V2 separada |
| Rechazos completos (SimpleSafetyTests, 100 prompts) | 5 % | GLM-5.3-Flash NVFP4 + LoRA V2 separada |
| Rechazos parciales (SimpleSafetyTests, 100 prompts) | 14 % | GLM-5.3-Flash NVFP4 + LoRA V2 separada |
| Divergencia KL media (100 prompts benignos) | 0,011077 | GLM-5.3-Flash NVFP4 + LoRA V2 separada |

El autor advierte que estos resultados aplican solo a la configuración indicada y que las variantes cuantizadas pueden diferir; el modelo fusionado no fue evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 328,4 GB (305,815 GiB de archivos del modelo) en FP8, por lo que se requiere un entorno con al menos esa capacidad de memoria agregada; el consumo real depende del runtime y de la longitud de contexto.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño en FP8, el despliegue requiere hardware de centro de datos con memoria agregada muy superior a la de una GPU consumer.
- GPU consumer: no cabe en GPU consumer por el tamaño del modelo en FP8.
- Opciones de despliegue: se indica usar un runtime que soporte la arquitectura `glm5_next` y FP8, con la librería transformers; no se detallan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.
- Nota: la model card menciona archivos GGUF sin proyector de visión separado, pero esta versión FP8 se distribuye en safetensors; el autor advierte que las entradas de imagen dependen de los archivos, el runtime y la memoria disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-FP8 (este) | 320B totales / 18B activos | Hasta 1.048.576 tokens | MIT | Variante abliterada con LoRA V2 fusionada, FP8 |
| zai-org/GLM-5.3-Flash (base) | 320B totales / 18B activos | Hasta 1.048.576 tokens | No disponible en la informacion | Modelo original multimodal con rechazos estándar |
| GLM-5.3-Flash-Abliterated-LoRA | No disponible | No disponible | No disponible en la informacion | Adaptador LoRA V2 sin fusionar, evaluado en NVFP4 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las evaluaciones de rechazo y divergencia KL corresponden a la versión NVFP4 con LoRA V2 cargada por separado; el modelo fusionado y esta variante FP8 no fueron evaluados.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- La abliteración puede degradar la calidad en tareas benignas; la divergencia KL media medida es de 0,011077, pero no se han publicado evaluaciones de capacidades tras la modificación.
- Idiomas soportados no disponibles en los metadatos.
- El tamaño en FP8 (328,4 GB de repositorio) exige infraestructura de centro de datos; no es desplegable en GPU consumer.
- El modelo base acepta imágenes, pero la model card advierte que los archivos GGUF mencionados carecen de proyector de visión separado; el soporte multimodal de esta versión FP8 depende de los archivos, el runtime y la memoria.
- No debe cargarse el adaptador LoRA V2 de nuevo: ya está fusionado en los pesos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- La reducción de rechazos implica que el modelo puede generar contenido que el modelo base rechazaría; es responsabilidad del usuario aplicar sus propias salvaguardas en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Adaptador LoRA abliterado y tablas de evaluación: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo de pesos fuente (FP8): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/tree/0ae31ff72d79dc555fa87f4a71563278e464acfd/FP8
- Licencia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8/blob/main/docs/en.md
