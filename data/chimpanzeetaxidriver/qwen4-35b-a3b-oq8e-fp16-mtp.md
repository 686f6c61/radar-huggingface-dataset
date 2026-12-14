# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario chimpanzeetaxidriver en Hugging Face, empleando la herramienta oQ de oMLX (v0.8.6rc1) para producir un checkpoint en formato MLX destinado a inferencia en hardware Apple Silicon. El resultado es un modelo multimodal (pipeline image-text-to-text) que conserva visión, lenguaje y una cabeza de predicción multi-token (MTP) para decodificación especulativa.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantización comunitaria sobre modelos MoE grandes: el checkpoint completo ocupa 58,624 GiB con un promedio efectivo de 8,862 bits por peso, lo que lo sitúa en un rango de precisión poco habitual (mezcla de affine 8-bit, FP16 y FP32) pensado para equilibrar calidad y huella de memoria. El repositorio pesa 148,5 GB, aunque el almacenamiento declarado en la model card es de 62,947 GB, diferencia que conviene tener en cuenta al planificar la descarga.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4, con nomenclatura que sugiere 35B parámetros totales y 3B activos por token (MoE). No obstante, el recuento de parámetros del checkpoint cuantizado (56,823B lógicos) incluye la tabla de embeddings N-gram y la cabeza MTP, por lo que no debe interpretarse como el tamaño del modelo base. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y cabeza MTP; cuantizacion mixta oQ |
| Parametros totales | 35,038B en el modelo de lenguaje (35B nominales del modelo base); 56,823B logicos en el checkpoint completo (incluye N-gram embedding de 20,480B, vision 0,447B y MTP 0,859B) |
| Parametros activos | 3B nominales segun el nombre del modelo base (A3B); no verificado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 128 (2,351% de pesos), affine 8-bit grupo 64 (60,779%), FP16 (0,041%), FP32 (0,786%), N-gram affine 8-bit grupo 32 (36,042%); promedio efectivo 8,862 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); almacenamiento total 62,947 GB / 58,624 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con nomenclatura qwen4_moe, que combina atención estándar con capas de expertos dispersos. Esta versión cuantizada añade tres componentes diferenciados: un modelo de lenguaje de 35,038B parámetros lógicos, una torre de visión de 0,447B parámetros (en FP32, 1,664 GiB) que habilita la entrada de imágenes, y una cabeza MTP de 0,859B parámetros (0,849 GiB) orientada a la predicción multi-token para decodificación especulativa. Además, incorpora una tabla de embeddings N-gram de 20,480B parámetros lógicos cuantizada a 8 bits con grupo 32, que representa el 36% de los pesos totales y ocupa 21,458 GiB.

La cuantización se realizó con oQ de oMLX v0.8.6rc1, una herramienta de cuantización de precisión mixta que asigna distintos esquemas según la sensibilidad de cada tensor: la mayor parte del modelo (60,779%) usa affine 8-bit con grupo 64, mientras que una fracción pequeña se mantiene en FP16 y FP32 (0,041% y 0,786% respectivamente), presumiblemente para capas críticas como normas o embeddings. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que el checkpoint se re-cuantizó el 2026-12-12 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento en el modelo de lenguaje subyacente Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: la torre de visión de 0,447B parámetros permite introducir imágenes junto con texto.
- Decodificación especulativa mediante la cabeza MTP de 0,859B parámetros, que predice varios tokens por paso para acelerar la generación.
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque es habitual en la familia Qwen4.
- Razonamiento multi-paso y uso como agente: no confirmado en la información disponible.
- Capacidades multilingües: no disponible; la model card no detalla idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar en formato MLX y usar cuantización de ~8,8 bits/peso, el checkpoint de 58,624 GiB puede cargarse en equipos con memoria unificada de 64 GB o superior, lo que permite ejecutar un MoE de 35B en hardware de sobremesa de Apple.
- Asistentes multimodales en escritorio: la torre de visión integrada permite construir aplicaciones que respondan a capturas de pantalla, diagramas o fotografías sin depender de la nube, usando el pipeline image-text-to-text.
- Generación de texto acelerada por MTP: en escenarios de chat o autocompletado donde la latencia importa, la cabeza de predicción multi-token puede reducir el número de pasos de decodificación, siempre que el runtime MLX la soporte.
- Prototipado de investigación en cuantización: el desglose detallado por tipo de tensor (affine 8-bit grupo 64/128/32, FP16, FP32) lo convierte en un caso de estudio para evaluar el impacto de la precisión mixta en la calidad de un MoE.
- Despliegue de agentes con contexto largo: si el modelo base soporta ventanas amplias (dato no disponible), podría emplearse en tareas de resumen de documentos extensos o análisis de conversaciones multi-turno, aunque la longitud de contexto debe verificarse contra la model card del modelo base.
- Evaluación comparativa de checkpoints cuantizados: sirve para medir la degradación de calidad frente al Qwen4-35B-A3B original en tareas de razonamiento, código o visión, dado que conserva FP32 en una fracción de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 58,624 GiB (62,947 GB) según la model card; se necesita memoria unificada o VRAM suficiente para cargarlo completo, más overhead del runtime.
- GPU recomendadas: al ser un formato MLX, el hardware objetivo son los chips Apple Silicon (M-series) con memoria unificada; no está pensado para GPU NVIDIA de forma nativa.
- Cabe en consumer GPU: no en GPU de consumo convencionales por el tamaño del checkpoint; en Apple Silicon requiere configuraciones de 64 GB o más (Mac Studio, MacBook Pro de gama alta).
- Opciones de despliegue: runtime MLX (librería mlx); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la cabeza MTP está diseñada para mejorar la velocidad de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp (este) | 35B MoE (56,823B logicos en checkpoint) | no disponible | MLX safetensors, ~8,86 bits/peso | Apache 2.0 | Hugging Face, 636 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | safetensors originales | Apache 2.0 (presumible) | Hugging Face |
| Otras cuantizaciones comunitarias del mismo base | 35B MoE | no disponible | GGUF, MLX u otros | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización mixta a ~8,86 bits/peso puede introducir degradación de calidad frente al modelo base en tareas sensibles, especialmente en la tabla N-gram (8 bits, grupo 32) y en las capas affine 8-bit.
- El repositorio pesa 148,5 GB, más del doble que el almacenamiento declarado del checkpoint (62,947 GB); verificar el contenido antes de descargar para no consumir espacio innecesario.
- El modelo está empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA, vLLM o llama.cpp sin conversión.
- No se detallan idiomas soportados ni sesgos conocidos; la ausencia de esta información impide evaluar su idoneidad en entornos multilingües o regulados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica publicada para este checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de la herramienta oQ/oMLX.
- El autor recomienda volver a descargar si se tenía una copia anterior al 2026-12-12, lo que sugiere que versiones previas pueden tener diferencias de cuantización no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
