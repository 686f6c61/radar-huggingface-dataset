# mradermacher/finerich_27B-i1-GGUF

## Resumen

finerich_27B-i1-GGUF es una colección de cuantizaciones GGUF en formato imatrix del modelo multimodal inclusionAI/finerich_27B, publicada por el usuario mradermacher. El modelo base está orientado a comprensión de documentos, reconocimiento óptico de caracteres (OCR), grounding visual y respuesta a preguntas sobre imágenes (visual question answering), tareas para las que se entrenó mediante GRPO (Group Relative Policy Optimization), según las etiquetas de la model card.

El modelo cuenta con 26.895.998.464 parámetros en sus pesos completos (aproximadamente 27B), y esta publicación ofrece 24 variantes cuantizadas que van desde 7,8 GB (i1-IQ1_S) hasta 22,2 GB (i1-Q6_K), además del archivo imatrix de 0,1 GB para generar cuantizaciones propias. El repositorio ocupa 306,6 GB y acumula 3.656 descargas desde su creación el 23 de diciembre de 2026.

Su relevancia radica en que permite ejecutar un modelo de 27B especializado en visión y documentos en hardware de consumo mediante llama.cpp u otros runners compatibles con GGUF, algo inviable con los pesos completos en precisión original. La cuantización con imatrix (i1) busca preservar mejor la calidad que las cuantizaciones estáticas equivalentes en tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de visión; detalles de la arquitectura no publicados en la información disponible) |
| Parámetros totales | 26.895.998.464 (aproximadamente 27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1 con imatrix); también disponible versión estática en el repositorio finerich_27B-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); los archivos mmproj para la parte de visión están en el repositorio estático finerich_27B-GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base inclusionAI/finerich_27B: no se especifica si emplea un transformer estándar, una variante multimodal con encoder visual separado ni el número de capas o cabezas de atención. Los metadatos de Hugging Face lo clasifican en el pipeline de visual-question-answering y las etiquetas incluyen document-understanding, optical-character-recognition, visual-grounding y visual-question-answering, lo que confirma su naturaleza multimodal con entrada de imagen y texto.

Respecto al entrenamiento, la única señal explícita es la etiqueta "grpo", que indica el uso de Group Relative Policy Optimization, una técnica de aprendizaje por refuerzo empleada habitualmente para mejorar el razonamiento y la fidelidad de las respuestas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. La cuantización i1 fue generada por mradermacher con imatrix, un método que pondera la cuantización según la importancia de los tensores, obteniendo normalmente mejor perplejidad que las cuantizaciones K estándar de tamaño comparable.

## Capacidades

- Comprensión de documentos: extracción e interpretación de contenido en documentos escaneados o fotografías, según la etiqueta document-understanding.
- Reconocimiento óptico de caracteres (OCR): transcripción de texto presente en imágenes.
- Grounding visual: localización de elementos, regiones o texto dentro de una imagen.
- Respuesta a preguntas visuales (VQA): respuestas en lenguaje natural a preguntas sobre imágenes.
- Conversación multimodal: la etiqueta "conversational" y el pipeline visual-question-answering indican soporte de interacción por turnos con imágenes.
- Razonamiento mejorado mediante GRPO, orientado a tareas de percepción y extracción.
- Soporte únicamente en inglés, según los metadatos de idioma.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión más allá de tareas de documento o modalidades de audio en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede procesar escaneos de facturas, formularios y contratos para extraer campos estructurados, aprovechando sus capacidades de OCR y document-understanding en una pipeline local con llama.cpp.
- Automatización de atención al cliente con capturas: los usuarios envían capturas de pantalla de recibos o errores; el modelo responde preguntas concretas sobre el contenido gracias a su entrenamiento en VQA.
- Verificación de documentos en procesos de KYC: extracción y grounding visual de datos en documentos de identidad, permitiendo señalar la región de la imagen de la que proviene cada dato.
- Accesibilidad: descripción y transcripción de imágenes para usuarios con discapacidad visual, ejecutando la inferencia en hardware modesto gracias a las cuantizaciones de 8 a 17 GB.
- Indexación de archivos fotografiados: OCR masivo de documentos impresos para construir índices de búsqueda de texto completo en entornos con requisitos de privacidad que impiden enviar documentos a la nube.
- Asistencia en investigación documental: pregunta-respuesta sobre figuras, tablas y diagramas de artículos científicos en inglés, idioma único soportado por el modelo.
- Procesamiento en el borde (edge): las variantes IQ2 e IQ3 (9-14,9 GB) permiten desplegar el modelo en estaciones de trabajo con GPU de consumo para tareas de OCR de baja latencia sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo principal según cuantización: aproximadamente 8-10 GB (IQ1/IQ2, calidad reducida), 12-15 GB (IQ3), 15,5-17,2 GB (IQ4 y Q4), 18,8-22,2 GB (Q5/Q6). A esto debe sumarse la VRAM del archivo mmproj de la parte visual, no incluido en este repositorio (está en finerich_27B-GGUF).
- GPU recomendadas: A100, H100 o L40S para inferencia en producción con cuantizaciones altas; RTX 4090 (24 GB) puede ejecutar Q4_K_M (16,9 GB) y hasta Q6_K (22,2 GB) con margen limitado.
- GPU de consumo: una RTX 3090/4090 de 24 GB admite desde IQ3_S (12,8 GB) hasta Q6_K; tarjetas de 12-16 GB solo son viables con cuantizaciones IQ2 o IQ3, con pérdida notable de calidad; las variantes IQ1 (7,8-8,3 GB) solo se recomiendan como último recurso según el propio autor.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (por ejemplo, llama.cpp server, LM Studio u Ollama si acepta archivos GGUF personalizados). La model card no menciona integración específica con vLLM o TGI, que no suelen consumir GGUF directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada; solo se conoce la existencia de los repositorios hermanos del mismo autor (finerich_27B-GGUF, con cuantizaciones estáticas) y del modelo base inclusionAI/finerich_27B.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/finerich_27B-i1-GGUF (este) | 26,9B | no disponible | no disponible | GGUF i1 (imatrix) | 24 cuantizaciones de 7,8 a 22,2 GB |
| mradermacher/finerich_27B-GGUF | 26,9B | no disponible | no disponible | GGUF estático | Incluye mmproj para visión |
| inclusionAI/finerich_27B | 26,9B | no disponible | no disponible | pesos originales | Modelo base, entrenado con GRPO |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en inglés, el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: inherente a modelos generativos; en tareas de OCR y grounding visual, las cuantizaciones IQ1 e IQ2 pueden degradar la fidelidad de la transcripción.
- Limitaciones de idioma y contexto: el modelo declara únicamente inglés como idioma soportado y la longitud de contexto no está publicada.
- Restricciones de licencia: la licencia no está indicada en el repositorio, por lo que no se puede confirmar el uso comercial sin consultar el modelo base inclusionAI/finerich_27B.
- Para uso multimodal es imprescindible descargar el archivo mmproj del repositorio estático finerich_27B-GGUF; este repositorio solo contiene las cuantizaciones i1 del modelo principal más el imatrix.
- Las cuantizaciones de menor tamaño (IQ1_S, IQ1_M, Q2_K_S) están etiquetadas por el propio autor como de calidad baja o "para desesperados"; no son adecuadas para producción.
- Al ser una cuantización de terceros, no procede del desarrollador original y no ha pasado validación oficial de inclusionAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/finerich_27B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_27B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/finerich_27B-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#finerich_27B-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
