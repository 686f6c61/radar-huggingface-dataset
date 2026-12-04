# nativ-community/medgemma-2-E4B-it-8bit

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en dominios sanitarios, construido sobre la arquitectura Gemma 4. Combina comprensión de texto e imagen con razonamiento y tool calling nativo, y en esta variante E4B añade además transcripción de audio médico. El checkpoint que nos ocupa es una conversión no oficial a formato MLX con cuantización afín de 8 bits, publicada por el usuario nativ-community para ejecutar el modelo localmente en Apple Silicon.

El modelo declara aproximadamente 8.000 millones de parámetros totales (incluyendo embeddings por capa) y 4.500 millones de parámetros efectivos en su configuración densa. La longitud de contexto configurada es de 131.072 tokens compartidos entre entrada y salida, con validación de contexto largo reportada por Google hasta 128K tokens. Está pensado para aplicaciones de salud: resumen de historiales clínicos, extracción de campos de informes y recetas, y preguntas fundamentadas en referencias proporcionadas por el desarrollador.

La relevancia de esta ficha radica en que permite desplegar un modelo médico multimodal en hardware de consumo Apple sin depender de infraestructura en la nube, a costa de una cuantización que puede alterar las salidas y de una licencia restrictiva orientada a desarrolladores de IA sanitaria. No se trata de un modelo para diagnóstico directo, sino de una base para construir aplicaciones que requieren verificación humana independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (codificadores de visión y audio, proyecciones multimodales, decodificador de texto) |
| Parametros totales | 7.941.100.874 (≈8B, incluyendo embeddings por capa) |
| Parametros activos | 4.500 millones efectivos (modelo denso E4B, no MoE) |
| Longitud de contexto | 131.072 tokens compartidos entre entrada y salida; validación reportada a 128K |
| Tipos de cuantizacion | Afín de 8 bits con tamaño de grupo 64; codificadores de visión y audio, proyecciones multimodales y parámetros no cuantizables en coma flotante original |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations terms de Google) |
| Formato de pesos | safetensors (MLX), 8,89 GB en disco |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 en configuración densa E4B, con codificadores separados para visión y audio cuyas salidas se proyectan al espacio del decodificador de texto mediante proyecciones multimodales. El modelo acepta texto, imágenes, vídeo y audio como entrada, y produce texto como salida. La variante E4B se distingue por incorporar transcripción de audio médico además de la comprensión imagen-texto. La cuantización aplicada en este checkpoint es afín de 8 bits con grupo de 64, dejando en coma flotante los módulos sensibles (codificadores, proyecciones y parámetros no cuantizables) para preservar la calidad multimodal.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones específicas como decodificación especulativa o atención lineal más allá de lo que implica la arquitectura Gemma 4. El modelo soporta un modo de razonamiento activable mediante la bandera `--enable-thinking` en MLX-VLM, que emite etiquetas think antes de la respuesta final, y tool calling nativo para conectar herramientas externas como consultas FHIR, recuperación SQL y flujos en Python.

## Capacidades

- Generación de texto y razonamiento multimodal sobre texto, imágenes, vídeo y audio.
- Comprensión de imágenes médicas: extracción de campos de informes de laboratorio, recetas e informes clínicos.
- Transcripción de audio médico (dictado) en la variante E4B.
- Tool calling / function calling nativo para integrar herramientas externas (FHIR, SQL, Python).
- Razonamiento multi-paso activable mediante modo thinking (etiquetas think).
- Resumen de historiales clínicos y respuesta a preguntas fundamentadas en referencias aportadas por el desarrollador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de informes de laboratorio: el modelo recibe la imagen de un informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su comprensión imagen-texto y su contexto de 128K para procesar documentos extensos.
- Resumen de historiales clínicos: con 131.072 tokens de contexto compartido, puede ingerir historiales largos y generar resúmenes estructurados para revisión por parte de personal sanitario.
- Transcripción de dictado médico: la variante E4B acepta audio y produce transcripción textual, útil para digitalizar notas dictadas en consulta.
- Asistente de preguntas fundamentadas: el desarrollador proporciona referencias (guías clínicas, protocolos) en el contexto y el modelo responde citando ese material, reduciendo el riesgo de respuestas no fundamentadas.
- Integración con sistemas FHIR: mediante tool calling nativo, el modelo puede consultar recursos FHIR y combinar la información recuperada con el razonamiento sobre el caso.
- Automatización de flujos de recuperación SQL: el modelo puede generar y ejecutar consultas contra bases de datos clínicas mediante herramientas conectadas, útil en pipelines de analítica sanitaria.
- Prototipado local en Apple Silicon: gracias a la conversión MLX de 8 bits (8,89 GB), investigadores pueden validar ideas sobre Mac antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la conversión fue verificada para carga e inferencia básica, pero que esas comprobaciones no miden precisión clínica y que la cuantización puede afectar a las salidas. Para evaluaciones upstream se remite a la model card original de Google.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 8,89 GB; el consumo en tiempo de ejecución incluye además la caché de conversación y los búferes de trabajo, por lo que se recomienda al menos 12-16 GB de memoria unificada para contextos moderados.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA en esta conversión concreta.
- Cabe en Mac con 16 GB o más de memoria unificada; para contextos cercanos a 128K se requiere bastante más memoria por la caché de conversación.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por Google: temperature 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este checkpoint, MLX 8-bit) | ≈8B totales, 4,5B efectivos | 131.072 tokens | Texto, imagen, vídeo, audio | health-ai-developer-foundations | Hugging Face (nativ-community) |
| google/medgemma-2-E4B-it (original) | ≈8B totales, 4,5B efectivos | 131.072 tokens | Texto, imagen, vídeo, audio | health-ai-developer-foundations | Hugging Face (google) |
| Otras variantes MLX de MedGemma 2 | no disponible | no disponible | no disponible | health-ai-developer-foundations | Colección nativ-community |

No se dispone de información sobre modelos comparables de otros autores (por ejemplo, alternativas médicas multimodales de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no está destinado a guiar directamente diagnóstico, tratamiento o manejo de pacientes; las salidas requieren verificación independiente.
- La cuantización de 8 bits puede alterar las salidas respecto al modelo original; las comprobaciones de la conversión no miden precisión clínica.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; la model card insiste en la verificación independiente, especialmente en contexto sanitario.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia restrictiva: sujeta a los Health AI Developer Foundations terms de Google y a su política de usos prohibidos; es necesario revisar ambos documentos antes de cualquier uso comercial.
- Es una conversión no oficial de la comunidad (nativ-community), no publicada por Google; la procedencia y atribución se documentan en NOTICE y MODIFICATIONS.txt.
- El contexto de 131.072 tokens es compartido entre entrada y salida, por lo que prompts largos reducen el espacio disponible para la respuesta.
- Solo se documenta despliegue en Apple Silicon vía MLX-VLM; no hay soporte documentado para otras plataformas en este checkpoint.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/nativ-community/medgemma-2-E4B-it-8bit
- Modelo original de Google: https://huggingface.co/google/medgemma-2-E4B-it
- Mejores prácticas del modelo original: https://huggingface.co/google/medgemma-2-E4B-it#best-practices
- Colección de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Demo / aplicación Nativ: https://runnativ.ai/
