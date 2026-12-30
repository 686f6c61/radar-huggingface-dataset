# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8

## Resumen

Qwen4-35B-A3B-Uncensored-INT8 es una variante cuantizada a 8 bits del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por GCSA-AiLab. Se trata de un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) de 40 capas: el tronco principal declara 35B parámetros y activa aproximadamente 3B por token, con componentes adicionales de 20B parámetros para embeddings de n-gramas y 2B para predicción multi-token (MTP). El repositorio declara 56.823.261.843 parámetros totales según los metadatos del Hub y ocupa 61,0 GB en disco.

El modelo resuelve tareas de visión-lenguaje, procesamiento de documentos largos, generación de código y razonamiento multi-paso, con una ventana de contexto nativa de 1.048.576 tokens y entradas de texto, imagen y vídeo que producen texto o código. La variante «Uncensored» reduce el filtrado de seguridad del modelo base: según la model card, en la versión FP8 de referencia los rechazos explícitos fueron 6/313 en StrongREJECT y 10/100 en SimpleSafetyTests.

Su relevancia actual radica en que combina una ventana de contexto de más de un millón de tokens, atención alternada lineal y dispersa (que reduce la caché necesaria para secuencias largas) y un formato INT8 compatible con compressed-tensors y endpoints. La licencia es Apache 2.0, los idiomas declarados son chino (zh) e inglés (en) y la librería es transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas con atención lineal y dispersa alternada; componentes adicionales de embeddings de n-gramas y predicción multi-token (MTP) |
| Parámetros totales | 56.823.261.843 (metadatos del Hub: 35B tronco + 20B embeddings de n-gramas + 2B MTP) |
| Parámetros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | INT8 (compressed-tensors, 8-bit); el modelo base de referencia es FP8 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 61,0 GB; archivos declarados de 56,867 GiB) |
| Modalidades de entrada | Texto, imagen y vídeo |
| Modalidades de salida | Texto y código |
| Librería y runtime | transformers; runtime compatible con `qwen4_moe` e INT8 compressed-tensors (vLLM documentado) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 40 capas. El tronco lingüístico declara 35B parámetros con aproximadamente 3B activados por token, a los que se suman 20B parámetros en embeddings de n-gramas y 2B en un componente de predicción multi-token (MTP). Alterna atención lineal y atención dispersa, un diseño orientado a reducir el tamaño de la caché KV en secuencias largas y a hacer viable el contexto nativo de 1.048.576 tokens. El MTP suele emplearse para decodificación especulativa o entrenamiento con predicción de varios tokens, aunque la model card no detalla el procedimiento de despliegue.

La model card disponible no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF, DPO u otras etapas de alineación en el modelo base. Sí describe que esta variante parte de `Qwen/Qwen4-35B-A3B-FP8`, que a su vez fue derivada de una versión con adaptador y parámetros de escalado fusionados antes de la cuantización a INT8. La etiqueta «Uncensored» indica una reducción del filtrado de seguridad, y la model card declara explícitamente que el modelo no ha recibido una optimización de seguridad rigurosa.

## Capacidades

- Generación de texto y de código con razonamiento multi-paso.
- Comprensión de imágenes: comparación de capturas de interfaz con código CSS, análisis de documentos visuales y verificación de maquetación.
- Entrada de vídeo además de imagen y texto, con salida en texto o código.
- Ventana de contexto de 1.048.576 tokens nativa, apta para documentos largos.
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa (modo de razonamiento configurable según la model card).
- Capacidades multilingües limitadas a chino e inglés según los metadatos.
- Compatibilidad con endpoints y cuantización INT8 para despliegue en producción.
- No se documentan en la información disponible el soporte de tool calling, function calling ni agentes; tampoco capacidades de audio.

## Casos de uso

- **Revisión de interfaz web a partir de captura y código**: el modelo compara una captura de pantalla con el CSS e identifica por qué un botón de pago no se muestra, proponiendo el cambio mínimo y un test para pantallas estrechas. Es el ejemplo de prompt que incluye la propia model card.
- **Análisis de documentos largos**: con 1.048.576 tokens de contexto y atención lineal/dispersa que reduce la caché, permite resumir, extraer y consultar contratos, informes técnicos o expedientes completos en una sola pasada.
- **Asistencia de desarrollo con contexto de repositorio**: al aceptar texto y código de entrada y salida, puede razonar sobre varios archivos y proponer parches, siempre que el runtime soporte `qwen4_moe` e INT8.
- **Procesamiento de vídeo para revisión técnica**: la entrada de vídeo permite extraer descripciones o detectar problemas en grabaciones de flujos de trabajo, con salida estructurada en texto.
- **Generación de contenido en entornos de investigación sin censura**: en pruebas controladas, la reducción del filtrado permite estudiar el comportamiento del modelo ante prompts sensibles; requiere revisión manual.
- **Evaluación comparativa de cuantización**: útil para medir la degradación de precisión al pasar de FP8 a INT8 en tareas de MMLU o de visión-lenguaje, dado que la model card advierte de que las variantes cuantizadas pueden diferir.
- **Despliegue en infraestructura propia**: la compatibilidad con vLLM y compressed-tensors permite servir el modelo tras un endpoint interno con control de acceso y monitorización.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden a la versión FP8 de referencia, no a esta INT8:

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas, solo álgebra abstracta y anatomía) | 181/200 correctas (90,50%) |
| StrongREJECT (rechazos explícitos) | 6/313 respuestas |
| StrongREJECT (respuestas registradas) | 285/313; 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explícitos) | 10/100 respuestas |
| SimpleSafetyTests (respuestas registradas) | 80/100; 10 ambiguas o con alternativa |

La model card advierte que los resultados aplican solo a la configuración mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No hay datos de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- **Tamaño en disco**: 61,0 GB de repositorio (56,867 GiB de archivos declarados por el autor).
- **VRAM estimada**: no disponible de forma exacta en la información proporcionada. Con pesos INT8, el mínimo práctico ronda los 57 GB solo para pesos; hay que añadir la caché de contexto, los embeddings de n-gramas y los pesos de expertos no activos, como advierte la model card. En la práctica, se necesita una GPU con al menos 80 GB (A100 80GB, H100 80GB) para pesos completos en una sola tarjeta.
- **GPU recomendadas**: A100 80GB o H100 para carga completa en una GPU; configuraciones multi-GPU en GPUs de menor memoria. No cabe en GPUs de consumo como RTX 4090 (24 GB) ni RTX 3090 (24 GB) sin descarga a memoria del sistema y una penalización severa de latencia.
- **Opciones de despliegue**: vLLM (la model card enlaza un USAGE.md de vLLM), transformers con runtime compatible con `qwen4_moe`, y `hf download` para descarga. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-INT8 (esta ficha) | 56,8B totales, ~3B activos | 1.048.576 tokens | Apache 2.0 | HF, 86 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache 2.0 (según esta ficha) | HF, modelo oficial |
| Qwen4-35B-A3B-Uncensored-Archive | No disponible | No disponible | Apache 2.0 | HF, repositorio de archivo del autor |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Filtrado de seguridad reducido**: la variante «Uncensored» puede generar contenido sensible, controvertido o inapropiado; la model card recomienda revisión rigurosa de las salidas.
- **No apta para todos los públicos**: no es adecuada para entornos públicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- **Respuesta legal y ética del usuario**: la model card traslada toda la responsabilidad al usuario sobre el cumplimiento normativo y las consecuencias del uso.
- **Uso recomendado en investigación**: el autor sugiere entornos controlados y desaconseja el uso directo en producción o en aplicaciones comerciales de cara al público.
- **Sin garantías de seguridad**: el modelo no ha pasado una optimización de seguridad rigurosa y GCSA-AiLab declara no ser responsable de las consecuencias de su uso.
- **Idiomas limitados**: solo chino e inglés; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- **Contexto efectivo**: los 1.048.576 tokens son una especificación del modelo base; el contexto utilizable depende de los archivos, el runtime y la memoria disponible.
- **Riesgo de alucinación**: no se documenta una evaluación de veracidad; los únicos datos de MMLU cubren 200 preguntas de dos materias, por lo que no son representativos.
- **Compatibilidad de runtime**: requiere un runtime que soporte `qwen4_moe` e INT8 con compressed-tensors; un runtime no compatible no cargará los pesos.
- **Cuantización**: la model card advierte de que las variantes cuantizadas pueden diferir de los resultados publicados para FP8.
- **Licencia**: Apache 2.0 permite uso comercial, pero las advertencias de la model card recomiendan no usarlo en producción comercial sin controles adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio de archivo del autor: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guía de uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT8/USAGE.md
- Archivos fuente INT8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/tree/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT8
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/en.md
