# nativ-community/medgemma-2-E4B-it-mxfp4

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google especializado en dominio sanitario, construido sobre la arquitectura Gemma 4. Combina comprensión de texto e imagen médica con razonamiento y llamada nativa a herramientas (tool calling), y admite además entradas de vídeo y audio. El checkpoint aquí descrito es una cuantización MXFP4 de 4 bits realizada por la comunidad nativ-community, empaquetada en formato MLX para ejecución local en Apple Silicon mediante la librería MLX-VLM.

El modelo base declara aproximadamente 8.000 millones de parámetros totales (incluyendo embeddings por capa) y unos 4.500 millones de parámetros efectivos en configuración densa E4B. Esta versión cuantizada almacena los pesos en 4,92 GB y configura una ventana de contexto de 131.072 tokens compartida entre entrada y salida, con validación de contexto largo reportada por Google hasta 128K tokens.

Su relevancia radica en permitir el desarrollo y prueba de aplicaciones de IA sanitaria de forma local en un Mac, sin depender de infraestructura en la nube, manteniendo capacidades multimodales (imagen, vídeo, audio) y de razonamiento. No obstante, es un punto de partida para desarrollo: sus salidas requieren verificación independiente y no están destinadas a guiar directamente diagnóstico, tratamiento o manejo del paciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con codificadores de visión y audio |
| Parámetros totales | ~7.941.100.874 (dato real de safetensors); Google reporta ~8B incluyendo embeddings por capa |
| Parámetros activos | 4.500 millones efectivos (modelo denso E4B, no MoE) |
| Longitud de contexto | 131.072 tokens (compartidos entre entrada y salida); validación reportada a 128K |
| Tipos de cuantización | MXFP4 4 bits, group size 32 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations terms de Google) |
| Formato de pesos | safetensors (MLX), 4,92 GB de almacenamiento |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 en configuración densa E4B, con aproximadamente 8.000 millones de parámetros totales y 4.500 millones efectivos. Incorpora codificadores dedicados de visión y audio, junto con proyecciones multimodales, lo que le permite procesar texto, imágenes, vídeo y audio y producir salida de texto. En esta exportación cuantizada, los codificadores de visión y audio, las proyecciones multimodales y los parámetros no cuantizables conservan sus valores originales en coma flotante; solo los pesos del transformer principal se almacenan en MXFP4 con group size 32.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se menciona que el modelo soporta razonamiento (modo thinking, activable con la opción `--enable-thinking`) y llamada nativa a herramientas. Google reporta validación de contexto largo a 128K tokens para ambas variantes de tamaño. Los detalles de entrenamiento del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en dominio sanitario, con modo thinking opcional.
- Comprensión de imágenes médicas: extracción de campos de informes, recetas y documentos clínicos.
- Entrada de vídeo (según la model card, los inputs incluyen vídeo).
- Transcripción de audio médico suministrado (dictado clínico).
- Llamada nativa a herramientas (tool calling) para conectar herramientas externas.
- Conexión a flujos externos: consultas FHIR, recuperación sobre SQL y flujos de trabajo en Python.
- Preguntas fundamentadas en referencias proporcionadas por el usuario (grounding sobre contexto aportado).
- Resumen de historiales clínicos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Extracción estructurada de informes de laboratorio: a partir de una imagen de analítica, el modelo extrae nombres de pruebas, resultados, unidades y rangos de referencia en JSON, dejando nulos los campos ausentes. Adecuado por su comprensión de imagen y su capacidad de salida estructurada.
- Resumen de historiales clínicos: condensar notas y registros de texto en resúmenes manejables, aprovechando la ventana de 131K tokens para documentos largos.
- Dictado médico: transcripción de audio clínico suministrado mediante la entrada de audio, útil para documentación de consulta.
- Asistente de preguntas sobre referencias: responder preguntas fundamentadas exclusivamente en guías o documentos aportados por el desarrollador, reduciendo respuestas fuera de contexto.
- Integración con FHIR y SQL: mediante tool calling, el modelo puede orquestar consultas a servidores FHIR o bases de datos SQL para recuperar datos de pacientes y responder en lenguaje natural.
- Prototipado local en Apple Silicon: desarrollo y prueba de aplicaciones sanitarias en un Mac sin infraestructura cloud, gracias al formato MLX y a los 4,92 GB de pesos.
- Automatización de flujos en Python: conexión del modelo a scripts y pipelines de procesamiento de datos clínicos mediante herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento de pesos: 4,92 GB en MXFP4 4 bits; la memoria en ejecución incluye además la caché de conversación y buffers de trabajo.
- Entorno objetivo: Apple Silicon (MLX), ejecución local en Mac.
- GPU recomendadas: no disponible de forma explícita; el formato MLX está orientado a chips Apple (serie M).
- ¿Cabe en GPU de consumo? El formato es específico de Apple Silicon; para GPUs NVIDIA/AMD no es el formato adecuado y no hay datos de compatibilidad en la información disponible.
- Opciones de despliegue: MLX-VLM (`pip install -U mlx-vlm`), con `python -m mlx_vlm.generate`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están indicadas para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este checkpoint, MXFP4 MLX) | ~8B totales / 4,5B efectivos | 131.072 tokens | Texto, imagen, vídeo, audio | health-ai-developer-foundations | Hugging Face, formato MLX |
| google/medgemma-2-E4B-it (modelo base) | ~8B totales / 4,5B efectivos | 128K validados | Texto, imagen, vídeo, audio | health-ai-developer-foundations | Hugging Face |
| Otras variantes MLX de MedGemma 2 (colección nativ-community) | Según variante | Según variante | Texto, imagen, vídeo, audio | health-ai-developer-foundations | Hugging Face |

No se dispone de datos de rendimiento comparado con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No destinado a guiar directamente diagnóstico, tratamiento o manejo del paciente; las salidas requieren verificación independiente.
- La cuantización puede afectar a las salidas; las comprobaciones realizadas por el autor solo verifican carga e inferencia básica, no precisión clínica.
- Licencia sujeta a los Health AI Developer Foundations terms de Google y a su política de usos prohibidos; revisar restricciones para uso comercial.
- Idiomas soportados no disponibles.
- Riesgo de alucinación inherente a modelos generativos; mayor relevancia en contexto clínico.
- Formato MLX específico de Apple Silicon, lo que limita el despliegue en otras plataformas.
- La memoria en ejecución excede el tamaño de los pesos por la caché de conversación y los buffers de trabajo.
- No se han publicado benchmarks en la información disponible, por lo que no puede evaluarse su rendimiento relativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-E4B-it-mxfp4
- Modelo base original: https://huggingface.co/google/medgemma-2-E4B-it
- Colección de variantes MLX: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Demo / aplicación Nativ: https://runnativ.ai/
