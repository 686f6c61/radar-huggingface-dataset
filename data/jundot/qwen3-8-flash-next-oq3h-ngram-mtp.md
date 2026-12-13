# Jundot/Qwen3.8-Flash-Next-oQ3h-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ3h-ngram-mtp es una cuantización mixta de precisión del modelo Qwen/Qwen3.8-Flash-Next, un preestreno experimental de la arquitectura que Qwen empleará en su próxima generación (Qwen4). El modelo original es un mixture-of-experts multimodal (visión-lenguaje) de 125B parámetros totales con 6B activados, complementado por una tabla de embeddings n-gram de 51B parámetros y un módulo de predicción multi-token (MTP) de 4B. Esta versión la publica el usuario Jundot dentro del ecosistema oMLX, una implementación de MLX orientada a Apple Silicon.

La relevancia de esta ficha es doble. Por un lado, documenta una arquitectura novedosa que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual). Por otro, muestra una técnica de cuantización poco común: el formato oQh trellis, que codifica los pesos con códigos de retícula en lugar de niveles afines equiespaciados, logrando una divergencia KL notablemente menor que el formato oQe estándar a igual tamaño de archivo.

El checkpoint ocupa 162,9 GB en disco, pero gracias a la función SSD N-gram Offload de oMLX solo requiere 60,5 GB de memoria residente, ya que la tabla n-gram de 102,4 GB permanece en SSD y se leen únicamente las filas necesarias por token. Está pensado para ejecutarse en hardware Apple con oMLX 0.8.6rc2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual, tabla n-gram y cabeza MTP |
| Parametros totales | 180.000B lógicos (125,744B lenguaje + 51,200B n-gram + 0,449B visión + 2,607B MTP) |
| Parametros activos | 6B (según model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 3-bit, 3.5-bit, 4-bit y 6-bit; affine 4-bit grupo 64 y 8-bit grupos 64 y 128; BF16; media efectiva 3,756 bits/peso (sin n-gram) y 7,239 bits/peso (total) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | safetensors en formato oQh trellis v2 (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que activa 6B de sus 125B parámetros de lenguaje por token. Incorpora tres innovaciones arquitectónicas destacadas: Gated DeltaNet, un mecanismo de atención lineal con estado recurrente con compuerta que reduce el coste de contexto largo; Qwen Sparse Attention (QSA), una atención dispersa propietaria; y flujos residuales con compuerta (Gated Residual). A ello se suma una tabla de embeddings n-gram de 51B parámetros, que actúa como memoria asociativa de secuencias, y una cabeza de predicción multi-token (MTP) de 4B que permite decodificación especulativa y generación de varios tokens por paso. El componente de visión añade 0,449B parámetros, lo que habilita la entrada image-text-to-text.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada. La cuantización se realizó con la herramienta oQ de oMLX, que asigna bits por tensor mediante un planificador y almacena la mayoría de pesos como códigos trellis. Según la model card, el formato oQh reduce la divergencia KL frente al modelo BF16 entre un 51% y un 60% respecto al formato oQe a igual nivel y tamaño de archivo, con una penalización de velocidad de decodificación de solo unos pocos puntos porcentuales.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento matemático y generación de código, con un KL de 0,001 en el conjunto de documentos Python evaluado.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Memoria n-gram asociativa que puede mejorar la coherencia en secuencias largas o repetitivas.
- Capacidades multilingües: la evaluación Aya cubre 7 idiomas, aunque la lista oficial de idiomas soportados no está disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card menciona evaluación con thinking desactivado, lo que implica que el modelo base soporta etiquetas think.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el modelo puede recibir imágenes y texto en un Mac con suficiente memoria unificada, usando oMLX con SSD N-gram Offload para mantener la tabla n-gram fuera de la RAM y responder consultas sobre capturas, documentos escaneados o diagramas.
- Generación de código en entornos de desarrollo con MLX: con un KL de 0,001 en documentos Python, es adecuado para autocompletado y generación de funciones en flujos de trabajo integrados en macOS, siempre que el pipeline acepte el formato oQh.
- Prototipado de investigación sobre arquitecturas Qwen4: al ser un preestreno experimental, sirve para estudiar el comportamiento de Gated DeltaNet y QSA en tareas de razonamiento y contexto largo antes de que la arquitectura sea pública.
- Evaluación de técnicas de cuantización: el checkpoint permite reproducir las comparativas de divergencia KL entre oQe y oQh publicadas por el autor, útil para investigadores que estudien formatos trellis frente a afines.
- Procesamiento de documentos con contexto extenso: la combinación de atención lineal y tabla n-gram facilita tareas de resumen o extracción sobre textos largos, aunque la longitud de contexto no está documentada.
- Traducción y análisis multilingüe: la evaluación Aya en 7 idiomas sugiere competencia en traducción y clasificación de texto en esos idiomas, adecuada para prototipos de localización.
- Inferencia con restricciones de memoria: con 60,5 GB residentes y offload a SSD, permite desplegar un modelo de 125B activados en 6B en equipos que no podrían alojar los 162,9 GB completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de divergencia KL frente al modelo BF16, que se recogen a continuación.

| Nivel | Tamano oQe / oQh | KL Aya (oQe -> oQh) | KL Codigo (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 -> 0,0718 (-53%) | 0,0069 -> 0,0034 (-51%) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 -> 0,0242 (-60%) | 0,0021 -> 0,001 (-52%) |

Esta build concreta (n-gram en BF16) mide KL Aya 0,0221 y KL código 0,001, frente a 0,0242 y 0,001 de la build oQ3h-mtp con tabla n-gram de 4 bits.

## Requisitos de hardware

- Memoria residente: 60,5 GB (56,3 GiB) con SSD N-gram Offload activado, más caché KV y buffers de ejecución.
- Almacenamiento: 162,9 GB en disco para el checkpoint completo, de los cuales 102,4 GB corresponden a la tabla n-gram.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 64 GB para el modo con offload; sin offload se necesitarían más de 160 GB, inviable en equipos de consumo actuales.
- GPU NVIDIA: no compatible de forma nativa, ya que el formato oQh trellis y la librería MLX están diseñados para Apple Silicon. No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido convencional; solo en Mac Studio o MacBook Pro con 64 GB o más de memoria unificada.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. Las versiones anteriores no pueden cargar el checkpoint.
- Latencia y throughput: no disponibles. La model card indica que la decodificación es unos pocos por ciento más lenta que el formato oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3h-ngram-mtp | 180B lógicos, 6B activos | no disponible | Qwen Community 1.0 | MLX/oMLX únicamente | Cuantización trellis de 3,756 bits/peso efectivos |
| Qwen/Qwen3.8-Flash-Next (BF16) | 125B lenguaje + 51B n-gram + 4B MTP | no disponible | Qwen Community 1.0 | Pesos originales | Referencia de calidad; requiere ~325 GB en BF16 |
| Build oQ3e del mismo modelo | Igual | no disponible | Qwen Community 1.0 | MLX estándar | Compatible con cualquier motor MLX; KL Aya 0,06 |
| Build oQ2.5e del mismo modelo | Igual | no disponible | Qwen Community 1.0 | MLX estándar | 48,93 GB; menor calidad que oQ3h |

No se dispone de información sobre modelos alternativos de otros fabricantes con los que comparar directamente en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint solo funciona con oMLX 0.8.6rc2 o superior; versiones anteriores fallan al cargar y otros motores MLX no soportan el formato oQh trellis.
- Requiere hardware Apple Silicon con al menos 64 GB de memoria unificada; no es desplegable en GPUs NVIDIA convencionales.
- El modelo base es un preestreno experimental de la arquitectura Qwen4, por lo que su comportamiento puede diferir del de modelos estables y no se garantiza soporte a largo plazo.
- La licencia Qwen Community 1.0 impone restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en producción.
- La lista de idiomas oficialmente soportados no está documentada; la evaluación Aya cubre 7 idiomas, pero no se especifican cuáles.
- No hay datos publicados sobre sesgos, tasa de alucinación ni robustez en dominios sensibles.
- La longitud de contexto no está disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- El uso de SSD N-gram Offload introduce dependencia de la velocidad de lectura del disco; en SSD lentos puede degradar la latencia.
- Al tratarse de una cuantización de 3,756 bits/peso efectivos, existe una pérdida de calidad respecto al BF16, cuantificada en KL 0,0221 en Aya y 0,001 en código.
- El repositorio no registra descargas ni likes, lo que indica que es una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ3h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
