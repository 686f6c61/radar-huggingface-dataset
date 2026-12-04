# nativ-community/medgemma-2-E4B-it-bf16

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en el dominio sanitario, construido sobre la arquitectura Gemma 4. Combina comprensión de texto médico, imágenes (radiografías, informes de laboratorio, recetas), vídeo y audio, e incorpora razonamiento explícito y tool calling nativo. El checkpoint aquí descrito es una conversión a formato MLX en precisión BF16 realizada por la comunidad nativ-community, pensada para ejecutar el modelo localmente en Apple Silicon.

El modelo resuelve la necesidad de disponer de un asistente sanitario capaz de procesar documentación clínica heterogénea (informes en imagen, notas de dictado, referencias textuales) en un único pipeline, con una ventana de contexto de 131.072 tokens que permite ingerir historiales extensos o múltiples documentos de referencia en una sola conversación.

Esta exportación concreta es relevante para desarrolladores que trabajan en Mac con chips Apple y quieren prototipar aplicaciones de salud sin depender de infraestructura en la nube. Google reporta unos 8B de parámetros totales (incluyendo embeddings por capa) y 4,5B de parámetros efectivos para la variante E4B densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (texto, imagen, video y audio) |
| Parametros totales | 7.941.100.874 (~8B, incluye embeddings por capa) |
| Parametros activos | 4,5B efectivos (modelo denso E4B, no MoE) |
| Longitud de contexto | 131.072 tokens (compartidos entre entrada y salida); validación reportada por Google a 128K |
| Tipos de cuantizacion | Este checkpoint es BF16; no se listan otras cuantizaciones en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (Google), con política de uso prohibido asociada |
| Formato de pesos | safetensors en BF16, empaquetado para MLX (librería mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Gemma 4 y adopta una configuración densa con aproximadamente 8B de parámetros totales y 4,5B efectivos, un esquema de "parámetros efectivos" que Google emplea para describir la capacidad computacional real de la variante E4B. Es multimodal de entrada (texto, imagen, vídeo y audio) con salida exclusivamente textual. Incorpora razonamiento explícito mediante etiquetas think, activables en tiempo de inferencia, y soporte nativo de tool calling.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card remite a la documentación del modelo original de Google para las evaluaciones y la guía de preparación multimodal. Esta exportación MLX preserva los valores originales de los tensores en coma flotante tras la conversión de layout.

## Capacidades

- Generación de texto y razonamiento clínico con modo de pensamiento activable.
- Comprensión de imágenes médicas y documentos: extracción de campos de informes de laboratorio, recetas e informes clínicos.
- Comprensión de vídeo como entrada multimodal.
- Transcripción de audio médico (dictado clínico) mediante entrada de audio.
- Tool calling nativo para conectar herramientas externas (consultas FHIR, recuperación SQL, flujos en Python).
- Razonamiento multi-paso orientado a agentes.
- Resumen de historiales y registros médicos.
- Respuestas fundamentadas en referencias proporcionadas por el usuario (grounding documental).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de informes de laboratorio: a partir de una imagen de analítica, el modelo devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su comprensión de imagen y su salida textual controlada.
- Resumen de historiales clínicos: ingerir notas y documentos extensos aprovechando la ventana de 131K tokens para condensar episodios asistenciales completos en un resumen legible.
- Dictado médico a texto: usar la entrada de audio para transcribir notas de voz de profesionales y convertirlas en texto estructurado.
- Asistente de consulta sobre guías clínicas: cargar protocolos y referencias en el contexto y formular preguntas fundamentadas exclusivamente en esos documentos, reduciendo respuestas fuera de fuente.
- Agente con acceso a FHIR y SQL: mediante tool calling, consultar registros de pacientes en un servidor FHIR o bases de datos relacionales y componer respuestas a partir de los resultados recuperados.
- Prototipado local en Apple Silicon: desarrollar y validar pipelines de salud en un Mac con MLX-VLM antes de desplegar en infraestructura mayor, gracias al formato BF16 y a la integración con mlx-vlm.
- Procesamiento de recetas e informes en imagen: digitalizar documentos manuscritos o escaneados y extraer campos clave para su integración en sistemas de gestión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta exportación remite a las evaluaciones del modelo original de Google (google/medgemma-2-E4B-it) y advierte que las comprobaciones realizadas sobre este checkpoint solo verifican carga e inferencia básica, sin medir precisión clínica.

## Requisitos de hardware

- Peso del checkpoint: 15,88 GB en BF16, lo que fija un mínimo de memoria unificada cercana a esa cifra solo para los pesos.
- Memoria de ejecución adicional: la caché de conversación y los búferes de trabajo incrementan el consumo, especialmente con contextos largos (hasta 131K tokens).
- Plataforma objetivo: Apple Silicon (MLX), con memoria unificada suficiente para alojar pesos y caché; no se especifican modelos de chip concretos en la información disponible.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato MLX; requerirían otra exportación (por ejemplo, safetensors estándar o GGUF).
- Despliegue: MLX-VLM mediante `python -m mlx_vlm.generate`; otras opciones como vLLM, llama.cpp, Ollama o TGI no se documentan para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B (esta exportación MLX) | ~8B totales / 4,5B efectivos | 131.072 | Texto, imagen, vídeo, audio | Health AI Developer Foundations | safetensors BF16 (MLX) |
| google/medgemma-2-E4B-it (original) | ~8B totales / 4,5B efectivos | 131.072 | Texto, imagen, vídeo, audio | Health AI Developer Foundations | safetensors |
| Otras variantes MLX de MedGemma 2 | no disponible | no disponible | no disponible | Health AI Developer Foundations | MLX |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Los resultados requieren verificación independiente y no están destinados a guiar directamente diagnóstico, tratamiento o manejo del paciente.
- Las comprobaciones realizadas sobre esta exportación solo cubren carga e inferencia básica; no miden precisión clínica.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en dominio sanitario.
- Idiomas soportados no documentados en esta ficha; puede haber degradación fuera de los idiomas principales del modelo original.
- Licencia Health AI Developer Foundations con política de uso prohibido: es imprescindible revisar los términos y la PROHIBITED_USE_POLICY antes de cualquier uso comercial o clínico.
- Formato MLX específico para Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin conversión.
- El consumo de memoria crece con la longitud de contexto; contextos cercanos a 131K tokens pueden exceder la memoria unificada de equipos con menos de 32 GB.
- Uso de etiquetas think: si se activa el razonamiento, debe reservarse suficiente presupuesto de max-tokens para razonamiento y respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-E4B-it-bf16
- Modelo original de Google: https://huggingface.co/google/medgemma-2-E4B-it
- Colección de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ (plataforma del autor): https://runnativ.ai/
