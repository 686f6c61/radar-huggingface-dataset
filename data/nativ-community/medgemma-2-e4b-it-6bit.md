# nativ-community/medgemma-2-E4B-it-6bit

## Resumen

MedGemma 2 E4B it es un modelo multimodal de Google especializado en comprensión de texto e imágenes médicas, construido sobre la arquitectura Gemma 4. Esta ficha concreta es una cuantización de 6 bits (afín, group size 64) realizada por la comunidad nativ-community para su ejecución local en Apple Silicon mediante la librería MLX-VLM. El checkpoint resultante ocupa 7,02 GB de pesos y mantiene los codificadores de visión y audio, las proyecciones multimodales y los parámetros no cuantizables en su precisión original en coma flotante.

El modelo resuelve tareas de extracción de información clínica, resumen de historiales médicos, transcripción de audio dictado y razonamiento con soporte de tool calling nativo, lo que permite conectarlo a herramientas externas como consultas FHIR, recuperación sobre SQL o flujos en Python. Google reporta aproximadamente 8.000 millones de parámetros totales (incluyendo embeddings por capa) y 4,5 mil millones de parámetros efectivos para la variante densa E4B. La configuración de contexto alcanza 131.072 tokens compartidos entre entrada y salida, con validación de contexto largo a 128K tokens según el autor original.

Su relevancia actual radica en que permite desarrollar aplicaciones de IA sanitaria de forma local en equipos Mac, sin depender de infraestructura en la nube, manteniendo las capacidades multimodales del modelo original. No obstante, se trata de una exportación comunitaria con comprobaciones limitadas de carga e inferencia básica, no de precisión clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (codificadores de visión y audio, proyecciones multimodales) |
| Parametros totales | 7.941.100.874 (aprox. 8B incluyendo embeddings por capa) |
| Parametros activos | 4,5B efectivos (modelo denso E4B) |
| Longitud de contexto | 131.072 tokens (compartidos entre entrada y salida); validación a 128K tokens según Google |
| Tipos de cuantizacion | Afín de 6 bits, group size 64; codificadores y parámetros no cuantizables en coma flotante original |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations terms de Google) |
| Formato de pesos | safetensors (MLX), 6-bit |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 E4B it de Google, una variante densa de la familia Gemma 4 adaptada al dominio médico. Combina un decodificador de lenguaje con codificadores de visión y audio y proyecciones multimodales que permiten entradas de texto, imagen, vídeo y audio con salida exclusivamente de texto. La variante E4B emplea 4,5 mil millones de parámetros efectivos sobre un total de aproximadamente 8 mil millones, incluyendo embeddings por capa.

Esta ficha es una cuantización afín de 6 bits con group size 64 realizada por nativ-community. Los codificadores de visión y audio, las proyecciones multimodales y los parámetros no cuantizables conservan su precisión en coma flotante original. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas al modelo original. Google documenta validación de contexto largo a 128K tokens para ambas variantes de tamaño y recomienda ajustes de muestreo concretos (temperatura 1.0, top-p 0.95, top-k 64).

## Capacidades

- Generación de texto y razonamiento médico con modo de pensamiento opcional (etiquetas think) activable mediante `--enable-thinking`.
- Comprensión de imágenes médicas: extracción de campos de informes de laboratorio, recetas y documentos clínicos.
- Comprensión de vídeo como entrada multimodal.
- Transcripción de audio médico dictado.
- Tool calling y function calling nativo para conectar herramientas externas.
- Soporte de flujos agénticos multi-paso con razonamiento encadenado.
- Integración con herramientas de consulta FHIR, recuperación sobre SQL y ejecución de flujos en Python.
- Resumen de historiales médicos y respuesta a preguntas fundamentadas en referencias proporcionadas por el usuario.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de informes de laboratorio: el modelo procesa la imagen de un informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su comprensión de imagen médica y salida de texto controlada.
- Resumen de historiales clínicos: con 131K tokens de contexto puede ingerir documentos extensos y generar resúmenes para revisión humana, manteniendo trazabilidad sobre las referencias aportadas.
- Dictado médico y transcripción: la entrada de audio permite transcribir notas dictadas por personal sanitario, integrable en flujos de documentación clínica.
- Asistente de preguntas fundamentadas: responde consultas apoyándose exclusivamente en referencias que el usuario proporciona, útil para consulta documental interna con verificación posterior.
- Integración con FHIR y SQL: mediante tool calling puede consultar registros sanitarios estructurados y bases de datos para recuperar información de pacientes en entornos de desarrollo.
- Prototipado local en Apple Silicon: desarrolladores que necesitan iterar sobre aplicaciones sanitarias sin enviar datos a la nube pueden ejecutar el modelo en un Mac con MLX-VLM, reduciendo exposición de datos sensibles.
- Investigación en IA médica multimodal: sirve como base para experimentos de extracción de información, evaluación de pipelines multimodales y comparación de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que la exportación fue comprobada para carga e inferencia básica, sin medición de precisión clínica.

## Requisitos de hardware

- Pesos en disco: 7,02 GB (repositorio de 7,1 GB).
- VRAM/unified memory estimada: los pesos requieren unos 7 GB; el consumo en tiempo de ejecución incluye además la caché de conversación y los buffers de trabajo, por lo que se recomienda disponer de margen adicional (orientativamente 10-12 GB de memoria unificada para contextos moderados).
- Plataforma: Apple Silicon con MLX y MLX-VLM; no está pensado para GPU NVIDIA.
- GPU recomendadas: no aplica en el sentido convencional; requiere chips Apple (M1/M2/M3/M4) con memoria unificada suficiente.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con al menos 16 GB de memoria unificada; en GPU de consumo NVIDIA no es el formato objetivo.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| nativ-community/medgemma-2-E4B-it-6bit | 7,94B totales / 4,5B efectivos | 131.072 | Texto, imagen, vídeo, audio | health-ai-developer-foundations | MLX safetensors 6-bit |
| google/medgemma-2-E4B-it (original) | 7,94B totales / 4,5B efectivos | 131.072 | Texto, imagen, vídeo, audio | health-ai-developer-foundations | safetensors (precisión original) |
| Otras variantes MLX de MedGemma 2 | No disponible | No disponible | No disponible | health-ai-developer-foundations | MLX (distintas cuantizaciones) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo destinado al desarrollo de aplicaciones, no a guiar diagnóstico, tratamiento o manejo de pacientes; las salidas requieren verificación independiente.
- La cuantización a 6 bits puede alterar las salidas respecto al modelo original; no se han medido efectos sobre precisión clínica.
- Las comprobaciones realizadas por el autor de la exportación se limitan a carga e inferencia básica.
- Riesgo de alucinación inherente a modelos generativos, especialmente crítico en dominio sanitario.
- Idiomas soportados no documentados en esta ficha.
- Licencia sujeta a los términos Health AI Developer Foundations de Google y a su política de usos prohibidos; es necesario revisar ambas antes de cualquier uso comercial.
- El consumo real de memoria incluye caché de conversación y buffers, por encima de los 7 GB de pesos.
- Formato específico para Apple Silicon (MLX); no es portable directamente a otros runtimes sin conversión.
- Solo 2 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/medgemma-2-E4B-it-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección de variantes MLX: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Demo/aplicación Nativ: https://runnativ.ai/
