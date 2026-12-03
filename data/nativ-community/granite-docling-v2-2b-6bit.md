# nativ-community/granite-docling-v2-2b-6bit

## Resumen

Granite Docling V2 2B · 6-bit es una version cuantizada a 6 bits del modelo IBM Granite Docling V2 2B, publicada por la comunidad nativ-community para su ejecucion en Apple silicon mediante la libreria MLX. El modelo original resuelve la conversion de imagenes de paginas de documentos a DocLang, un formato de marcado que preserva el texto, la maquetacion, las tablas y las formulas matematicas de la pagina de entrada. Esta variante mantiene intacta la pila de vision en BF16 y cuantiza el resto de pesos en 6 bits con cuantizacion afin y tamano de grupo 64, reduciendo el peso a 2,35 GB.

La relevancia de esta ficha radica en que permite ejecutar localmente en un Mac una tarea de vision-lenguaje especializada (OCR estructurado y analisis de maquetacion) sin depender de servicios en la nube. El modelo base cuenta con 2.201.851.376 parametros y una ventana de contexto de 131.072 tokens, y esta disponible bajo licencia Apache 2.0, lo que facilita su integracion en flujos de trabajo comerciales.

Es importante subrayar que este repositorio no es un modelo conversacional de proposito general: es un checkpoint de conversion de documentos que debe usarse con las tareas documentadas del modelo original (por ejemplo, la etiqueta doclang para pagina completa o la variante para tablas). No incluye los pesos del borrador MTP (multi-token prediction) que si podrian acompanar a otras distribuciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) de la familia Granite, adaptado a DocLang; pila de vision en BF16 |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 6 bits (afin, group size 64); vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 2,4 GB; checkpoint de 6 bits de 2,35 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia IBM Granite y combina un codificador de vision con un modelo de lenguaje para la tarea image-text-to-text. Esta version concreta es una cuantizacion del checkpoint original: los pesos del lenguaje se almacenan en 6 bits con cuantizacion afin y tamano de grupo 64, mientras que la pila de vision se conserva en BF16 para preservar la calidad de la percepcion visual. El resultado es un checkpoint de 2,35 GB que cabe holgadamente en memoria unificada de equipos Apple.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF o DPO. Tampoco se documenta aqui ninguna innovacion de decodificacion especulativa activa: la model card indica explicitamente que estos checkpoints son de generacion estandar y que no incluyen los pesos del borrador MTP por separado. El autor senala que cada exportacion fue recargada y verificada con conversiones de pagina completa y de solo tablas, pero aclara que se trata de comprobaciones funcionales y no de una evaluacion con benchmarks.

## Capacidades

- Conversion de imagenes de paginas de documentos a DocLang, preservando texto, maquetacion, tablas y formulas.
- Reconocimiento optico de caracteres (OCR) estructurado sobre imagenes renderizadas de PDF.
- Analisis de maquetacion (layout analysis) de la pagina.
- Reconocimiento de tablas, con un modo especifico para extraer solo tablas.
- Reconocimiento de formulas matematicas.
- Entrada multimodal image-text-to-text mediante plantilla de chat.
- Soporte multilingue en doce idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- No es un modelo conversacional: la model card recomienda usar sus tareas documentadas en lugar de preguntas abiertas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos PDF escaneados: se renderiza cada pagina a imagen y se invoca el modelo con la etiqueta doclang para obtener una representacion estructurada que conserva el orden de lectura y la jerarquia del documento.
- Extraccion de tablas financieras o cientificas: usando la variante de solo tablas, el modelo aisla la estructura tabular de la pagina, lo que resulta util para poblar bases de datos o hojas de calculo a partir de informes en PDF.
- Conversion de articulos academicos con formulas: el reconocimiento de formulas permite reconstruir expresiones matematicas en el marcado de salida, facilitando su posterior renderizado o indexacion.
- Procesamiento local en Mac para entornos con requisitos de privacidad: al ejecutarse con MLX sobre Apple silicon, los documentos no salen del equipo, lo que encaja en despachos juridicos, sanitarios o administraciones con datos sensibles.
- Construccion de pipelines de ingestion documental (RAG): la salida DocLang sirve como paso previo de estructuración antes de trocear y vectorizar el contenido para un sistema de recuperacion aumentada.
- Catalogacion y archivado multilingue: el soporte de doce idiomas permite procesar lotes de documentos en distintos idiomas con un mismo modelo, reduciendo la necesidad de pipelines por lengua.
- Prototipado rapido en estaciones de trabajo Apple: con 2,35 GB de pesos y MLX-VLM, un desarrollador puede montar un prototipo de conversion documental en un portatil sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las comprobaciones realizadas son funcionales (recarga y conversion de pagina completa y de solo tablas) y no una evaluacion comparativa.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el checkpoint pesa 2,35 GB; con overhead de ejecucion y contexto, se recomienda al menos 8 GB de memoria unificada, y 16 GB o mas para contextos largos y lotes de paginas.
- Hardware objetivo: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPU NVIDIA en este formato.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este checkpoint MLX; para esas plataformas habria que usar el modelo base en otro formato.
- Cabe en equipos de consumo: si, en Mac con memoria unificada suficiente; no en GPU de consumo con CUDA en este formato.
- Despliegue: MLX-VLM (version 0.8.2 o superior segun la model card) con Pillow para la carga de imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Granite Docling V2 2B · 6-bit (esta ficha) | 2,2 B | 131.072 | Apache 2.0 | safetensors MLX, Apple silicon |
| IBM Granite Docling V2 2B (base) | 2,2 B | 131.072 | Apache 2.0 | safetensors, multiplataforma |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria (por ejemplo, otros modelos especializados en OCR estructurado o conversion de documentos) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato y la cuantizacion: esta variante ocupa 2,35 GB y esta optimizada para MLX, mientras que el original esta pensado para un espectro mas amplio de plataformas.

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas en lugar de las tareas documentadas puede degradar la calidad de la salida.
- Requiere renderizar las paginas de PDF a imagen antes de la inferencia; no acepta PDF directamente.
- No incluye los pesos del borrador MTP, por lo que no se beneficia de decodificacion especulativa en esta distribucion.
- Al ser una cuantizacion a 6 bits, puede haber una perdida de calidad respecto al modelo base en documentos complejos; el autor no publica una evaluacion comparativa que lo cuantifique.
- Riesgo de alucinacion en la transcripcion de texto, tablas o formulas, especialmente con escaneos de baja calidad o maquetaciones atipicas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma mas alla de los doce idiomas listados: no documentadas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y citar adecuadamente la procedencia.
- Repositorio de comunidad con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion amplia ni de mantenimiento a largo plazo.
- Verificar la version de MLX-VLM (0.8.2) para evitar incompatibilidades con el formato de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Tareas y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-6bit/blob/main/LICENSE
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del autor): https://runnativ.ai/
