# nativ-community/medgemma-2-E4B-it-mxfp8

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en dominio sanitario, construido sobre la arquitectura Gemma 4. Combina comprensión de texto médico, imágenes clínicas y audio (transcripción de dictado médico) con razonamiento y tool calling nativo. El checkpoint que nos ocupa es una cuantización MXFP8 (8 bits, group size 32) realizada por la comunidad nativ-community para ejecución local en Apple Silicon mediante MLX-VLM.

El modelo base declara aproximadamente 8.000 millones de parámetros totales (incluyendo embeddings por capa) y 4.500 millones de parámetros efectivos para la variante densa E4B. El safetensors del checkpoint cuantizado registra 7.941.100.874 parámetros reales y un peso en disco de 8,65 GB. La ventana de contexto configurada es de 131.072 tokens compartidos entre entrada y salida, con validación de contexto largo reportada por Google hasta 128K tokens.

Su relevancia radica en permitir el desarrollo de aplicaciones de IA sanitaria de forma local en hardware Apple, sin depender de APIs externas, manteniendo las capacidades multimodales del modelo original. La licencia Health AI Developer Foundations impone restricciones específicas de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con codificadores de visión y audio |
| Parametros totales | 7.941.100.874 (safetensors del checkpoint); ~8B reportados por Google incluyendo embeddings por capa |
| Parametros activos | 4.500 millones efectivos (modelo denso E4B, no MoE) |
| Longitud de contexto | 131.072 tokens (entrada y salida compartidos); validación a 128K tokens |
| Tipos de cuantizacion | MXFP8 8 bits, group size 32 (checkpoint actual); codificadores y proyecciones en coma flotante original |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations terms de Google) |
| Formato de pesos | safetensors (MLX, librería mlx-vlm) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4, un transformer multimodal que integra un codificador de visión, un codificador de audio y proyecciones multimodales sobre el núcleo de lenguaje. La variante E4B es densa (no MoE) con 4.500 millones de parámetros efectivos y aproximadamente 8.000 millones totales al contabilizar los embeddings por capa. El checkpoint MXFP8 cuantiza únicamente los pesos del transformer de lenguaje a 8 bits con group size 32, manteniendo los codificadores de visión y audio, las proyecciones multimodales y los parámetros no cuantizables en su precisión de coma flotante original.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas. La model card menciona que el modelo soporta razonamiento (modo thinking) y tool calling nativo, lo que sugiere etapas de post-entrenamiento orientadas a instrucciones y uso de herramientas, aunque sin cifras concretas. La cuantización fue verificada únicamente para carga e inferencia básica, sin medición de precisión clínica.

## Capacidades

- Generación de texto y razonamiento médico, con modo de razonamiento activable mediante la bandera `--enable-thinking`.
- Comprensión de imágenes clínicas: extracción de campos de informes de laboratorio, recetas e informes médicos.
- Comprensión de vídeo como entrada multimodal.
- Transcripción de audio médico (dictado) mediante el codificador de audio.
- Tool calling y function calling nativo, con conexión a herramientas externas como consultas FHIR, recuperación SQL y flujos en Python.
- Razonamiento multi-paso y uso en agentes.
- Resumen de historiales clínicos y respuesta a preguntas fundamentadas en referencias proporcionadas por el usuario.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de informes de laboratorio: el modelo recibe una imagen del informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su comprensión de imagen y salida estructurada.
- Resumen de historiales clínicos: con 131K tokens de contexto puede procesar documentos extensos y generar resúmenes para revisión profesional.
- Dictado médico a texto: el codificador de audio permite transcribir notas de voz de profesionales sanitarios en local.
- Asistente de preguntas sobre documentación clínica: responde consultas fundamentadas en referencias que el desarrollador inyecta en el prompt, reduciendo respuestas no soportadas.
- Integración con FHIR y SQL: mediante tool calling puede consultar registros sanitarios estructurados y combinar la respuesta con razonamiento sobre el contexto.
- Prototipado local en Apple Silicon: desarrolladores que necesitan iterar sobre aplicaciones sanitarias sin enviar datos a la nube pueden ejecutar el checkpoint MXFP8 en un Mac con MLX-VLM.
- Procesamiento de vídeo clínico: análisis de grabaciones con entrada multimodal para extracción de información textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las evaluaciones upstream del modelo original de Google, pero no incluye cifras propias ni comparativas numéricas.

## Requisitos de hardware

- Peso en disco del checkpoint: 8,65 GB (MXFP8).
- VRAM/unified memory estimada para inferencia: superior a 8,65 GB por la caché de conversación y buffers de trabajo; se recomienda al menos 16 GB de memoria unificada y 24-32 GB para contextos largos.
- Hardware objetivo: Apple Silicon (MLX). No se distribuye en formato compatible con CUDA de forma nativa.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente; no aplica a A100, H100 ni RTX 4090 sin conversión a otro formato.
- Despliegue: MLX-VLM (`python -m mlx_vlm.generate`), con soporte de `--image`, `--audio` y `--enable-thinking`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B MXFP8 (este) | ~8B totales / 4,5B efectivos | 131.072 | Texto, imagen, vídeo, audio | health-ai-developer-foundations | safetensors MLX |
| google/medgemma-2-E4B-it | ~8B totales / 4,5B efectivos | 131.072 | Texto, imagen, vídeo, audio | health-ai-developer-foundations | safetensors |
| Otras variantes MLX de MedGemma 2 | no disponible | no disponible | no disponible | health-ai-developer-foundations | safetensors MLX |

El checkpoint es una cuantización del modelo original de Google; la comparativa relevante es frente al modelo sin cuantizar (mayor precisión, mayor peso en disco) y frente a otras variantes MLX de la misma colección publicadas por nativ-community.

## Limitaciones y advertencias

- Los resultados requieren verificación independiente; el modelo no está destinado a guiar directamente diagnóstico, tratamiento o manejo de pacientes.
- La cuantización MXFP8 puede alterar las salidas respecto al modelo original; las comprobaciones realizadas solo cubren carga e inferencia básica, no precisión clínica.
- La licencia Health AI Developer Foundations impone términos y una política de usos prohibidos que deben revisarse antes de uso comercial.
- Riesgo de alucinación inherente a modelos generativos, especialmente crítico en dominio sanitario.
- Idiomas soportados no documentados en la información disponible.
- El checkpoint está orientado a MLX y Apple Silicon; no es directamente desplegable en ecosistemas CUDA sin conversión.
- Solo 2 descargas y 0 likes en el momento de la consulta: comunidad pequeña y poca validación externa.
- El contexto de 131K tokens consume memoria adicional por caché de conversación y buffers, lo que puede limitar su uso en equipos con poca memoria unificada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/nativ-community/medgemma-2-E4B-it-mxfp8
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección de variantes MLX: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Aplicación Nativ: https://runnativ.ai/
