# nativ-community/medgemma-2-26B-A4B-it-bf16

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en texto e imagen médica, construido sobre la arquitectura Gemma 4 y distribuido bajo los términos Health AI Developer Foundations. Este checkpoint concreto, publicado por nativ-community, es una conversión a formato MLX en precisión BF16 del modelo original, pensada para ejecutar inferencia local en Apple Silicon mediante la librería mlx-vlm. El modelo combina comprensión de texto médico, interpretación de imágenes (informes, recetas, radiografías) y razonamiento con soporte nativo de tool calling.

Se trata de un modelo de mezcla de expertos (MoE) con 25.200 millones de parámetros totales y aproximadamente 3.800 millones activos por token, según datos de Google recogidos en la model card. La ventana de contexto configurada alcanza los 262.144 tokens compartidos entre entrada y salida, aunque la validación de contexto largo reportada por Google se sitúa en 128K tokens. El checkpoint ocupa 51,61 GB en disco y acepta entradas de texto, imagen y vídeo, produciendo únicamente texto.

Su relevancia actual radica en que permite a desarrolladores e investigadores probar localmente un modelo médico multimodal de gran tamaño sin depender de infraestructura cloud, manteniendo el formato BF16 íntegro tras la conversión de layout a MLX. No obstante, el propio autor advierte que las comprobaciones realizadas se limitan a carga e inferencia básica y no miden precisión clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Gemma 4 |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 3,8B por token (según Google) |
| Longitud de contexto | 262.144 tokens configurados; validación a 128K tokens |
| Tipos de cuantizacion | BF16 (este checkpoint); otras variantes MLX en la colección del autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations) |
| Formato de pesos | safetensors en BF16, empaquetado para MLX |
| Entradas | Texto, imagen y vídeo |
| Salida | Texto |
| Tamano del repositorio | 51,6 GB |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 con una arquitectura de mezcla de expertos: 25,2B parámetros totales con aproximadamente 3,8B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. Procesa entradas multimodales (texto, imagen y vídeo) y genera únicamente texto. La conversión realizada por nativ-community preserva los tensores en coma flotante originales tras la transformación de layout a MLX, de modo que los valores numéricos no se alteran.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa información correspondería a la model card original de Google, no incluida en la información proporcionada. Sí se menciona soporte nativo de tool calling y un modo de razonamiento activable mediante la bandera `--enable-thinking`, que emplea etiquetas think para separar el razonamiento de la respuesta final.

## Capacidades

- Comprensión de texto médico: resumen de historiales clínicos, preguntas sobre documentación y extracción de información estructurada.
- Comprensión de imágenes: extracción de campos de informes de laboratorio, recetas y otros documentos médicos escaneados.
- Procesamiento de vídeo como entrada multimodal.
- Razonamiento explícito activable mediante etiquetas think (modo thinking), con presupuesto de tokens separado para razonamiento y respuesta.
- Tool calling nativo: conexión a herramientas externas como consultas FHIR, recuperación SQL y flujos en Python.
- Respuestas fundamentadas en referencias proporcionadas por el usuario en el propio prompt.
- Salida estructurada (por ejemplo JSON) bajo instrucción, útil para extracción de campos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de informes de laboratorio: el modelo recibe la imagen de un informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su comprensión de imagen médica y su ventana de contexto amplia.
- Resumen de historiales clínicos: con 262.144 tokens de contexto configurados, puede ingerir documentos extensos y generar resúmenes, útil para revisión por parte de profesionales.
- Asistente de preguntas sobre documentación médica: responde consultas fundamentadas en referencias que el usuario incluye en el prompt, reduciendo respuestas no ancladas.
- Integración con sistemas FHIR: mediante tool calling, el modelo puede orquestar consultas a registros de salud electrónicos y sintetizar la información recuperada.
- Procesamiento de recetas médicas: extracción de campos (fármaco, dosis, pauta) a partir de imágenes de prescripciones para digitalización.
- Flujos de recuperación SQL sobre bases de datos clínicas: el modelo genera y ejecuta consultas a través de herramientas externas y presenta resultados en lenguaje natural.
- Prototipado local en Apple Silicon: investigadores que necesitan evaluar un modelo médico multimodal sin enviar datos a la nube pueden ejecutarlo con mlx-vlm en un Mac.
- Automatización de pipelines en Python: conexión del modelo a scripts de procesamiento para tareas repetitivas de extracción y clasificación documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este checkpoint remite a la model card original de Google para las evaluaciones upstream, pero no incluye cifras concretas. Las comprobaciones realizadas por el autor se limitan a carga e inferencia básica, sin medición de precisión clínica.

## Requisitos de hardware

- VRAM/ memoria unificada: el checkpoint BF16 ocupa 51,61 GB en disco; la memoria en tiempo de ejecución incluye además la caché de conversación y buffers de trabajo, por lo que se recomienda disponer de bastante más que el tamaño de los pesos.
- Plataforma objetivo: Apple Silicon con memoria unificada, ejecutando MLX y mlx-vlm. No es un checkpoint pensado para GPU NVIDIA con CUDA.
- GPU consumer: en el ecosistema Apple, equipos con 64 GB o más de memoria unificada son el mínimo realista para BF16; configuraciones de 32 GB no permiten cargar el modelo completo en esta precisión.
- GPU de datacenter (A100, H100, RTX 4090): no aplicable directamente a este checkpoint MLX; para esas plataformas habría que usar los pesos originales de Google en otro formato.
- Despliegue: `python -m mlx_vlm.generate` con los parámetros indicados en la model card (`--model`, `--image`, `--prompt`, `--max-tokens`, `--temperature 1.0 --top-p 0.95 --top-k 64`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (este checkpoint MLX) | 25,8B totales / ~3,8B activos | 262.144 configurados (validación 128K) | Health AI Developer Foundations | Hugging Face, formato MLX BF16 |
| google/medgemma-2-26B-A4B-it (original) | 25,2B totales / ~3,8B activos | 262.144 configurados (validación 128K) | Health AI Developer Foundations | Hugging Face, pesos originales |
| Otras variantes MLX de MedGemma 2 (colección nativ-community) | Variable según variante | Variable | Health AI Developer Foundations | Hugging Face, colección del autor |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoría. La comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es un punto de partida para desarrollo de aplicaciones; sus salidas requieren verificación independiente y no están destinadas a guiar directamente diagnóstico, tratamiento o manejo del paciente.
- Las comprobaciones del autor cubren solo carga e inferencia básica, no precisión clínica.
- Licencia Health AI Developer Foundations con política de usos prohibidos asociada; es imprescindible revisar los términos y la política antes de cualquier uso comercial.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en dominio médico.
- Idiomas soportados no documentados en la información disponible.
- La validación de contexto largo reportada por Google es de 128K tokens, inferior a los 262.144 configurados; conviene no asumir calidad uniforme en todo el rango.
- El checkpoint está atado al ecosistema MLX/Apple Silicon; no es portable directamente a CUDA sin reconversión.
- La memoria en tiempo de ejecución excede el tamaño de los pesos por la caché de conversación y los buffers.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-bf16
- Modelo original de Google: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Términos Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Demo en Nativ: https://runnativ.ai/
