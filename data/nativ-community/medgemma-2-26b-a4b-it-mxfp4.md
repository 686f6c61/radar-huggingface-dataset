# nativ-community/medgemma-2-26B-A4B-it-mxfp4

## Resumen

MedGemma 2 26B-A4B-it en formato MXFP4 es una cuantización de 4 bits del modelo multimodal médico de Google, empaquetada en formato MLX para su ejecución local en Apple Silicon. El modelo base, google/medgemma-2-26B-A4B-it, está construido sobre la arquitectura Gemma 4 y combina comprensión de texto e imagen con razonamiento y tool calling nativo, orientado al desarrollo de aplicaciones de salud.

Se trata de un modelo de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales y aproximadamente 3.800 millones activos por token, según indica Google. Esta versión cuantizada reduce el almacenamiento de pesos a 14,56 GB manteniendo el codificador de visión, las proyecciones multimodales y los parámetros no cuantizables en coma flotante original; los routers del MoE usan cuantización afín de 8 bits con grupo de 64.

La relevancia de este checkpoint radica en que permite desplegar un modelo médico multimodal de gran tamaño en hardware de consumo de Apple, con una ventana de contexto configurada de 262.144 tokens (validación de contexto largo reportada por Google hasta 128K tokens). Es una exportación de la comunidad (nativ-community) sujeta a los términos de Health AI Developer Foundations de Google, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), base Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 3.800 millones por token |
| Longitud de contexto | 262.144 tokens configurados (compartidos entre entrada y salida); validación de contexto largo reportada por Google hasta 128K tokens |
| Tipos de cuantizacion | MXFP4 de 4 bits, tamaño de grupo 32; routers MoE en 8 bits afín con grupo 64; visión y proyecciones en coma flotante original |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (other) |
| Formato de pesos | Safetensors en formato MLX (mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo mezcla de expertos construido sobre Gemma 4. Combina un codificador de visión con proyecciones multimodales para procesar texto, imágenes y vídeo, generando salida exclusivamente de texto. La mezcla de expertos activa aproximadamente 3.800 millones de parámetros por token sobre un total de 25.800 millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.

Esta exportación concreta aplica cuantización MXFP4 de 4 bits con tamaño de grupo 32 a los pesos del transformer, mientras que el codificador de visión, las proyecciones multimodales y los parámetros no cuantizables conservan sus valores en coma flotante original. Los routers del MoE se cuantizan en 8 bits afín con grupo 64. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable mediante el flag `--enable-thinking` (etiquetas think).
- Comprensión de imágenes y vídeo como entrada, con salida de texto.
- Extracción de información estructurada de imágenes de informes médicos, recetas y documentos clínicos.
- Tool calling nativo y conexión de herramientas externas (consultas FHIR, recuperación SQL, flujos con Python).
- Responder preguntas fundamentadas en referencias proporcionadas en el contexto.
- Resumen de historiales clínicos y registros médicos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de imágenes de analíticas: el modelo recibe la imagen de un informe de laboratorio y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su capacidad multimodal y de salida estructurada.
- Resumen de historiales clínicos: con una ventana de contexto de hasta 262.144 tokens configurados, puede procesar documentos extensos y generar resúmenes para revisión por parte de profesionales.
- Asistencia en lectura de recetas médicas: extracción de medicamentos, dosis y pautas a partir de imágenes de prescripciones para su integración en sistemas de gestión.
- Preguntas fundamentadas en documentación de referencia: el desarrollador aporta guías clínicas o literatura en el contexto y el modelo responde citando ese material, reduciendo respuestas fuera de las fuentes aportadas.
- Integración con sistemas FHIR y SQL: mediante tool calling nativo, el modelo puede orquestar consultas a registros de salud electrónicos y bases de datos para recuperar información del paciente.
- Automatización de flujos de trabajo clínicos en Python: conexión de herramientas externas para tareas de procesamiento y transformación de datos médicos dentro de pipelines.
- Desarrollo y prototipado local en Apple Silicon: gracias a su formato MLX y a los 14,56 GB de pesos, permite iterar sobre aplicaciones de salud sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la exportación se comprobó para carga e inferencia básica, pero esas comprobaciones no miden precisión clínica. Para evaluaciones del modelo original, se remite a la model card de google/medgemma-2-26B-A4B-it.

## Requisitos de hardware

- Almacenamiento de pesos: 14,56 GB en formato MXFP4; el tamaño del repositorio es de 14,6 GB.
- Memoria en tiempo de ejecución: además de los pesos, se debe sumar la caché de conversación y los búferes de trabajo, por lo que la memoria efectiva supera los 14,56 GB.
- Hardware objetivo: Apple Silicon con MLX; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos Apple con memoria unificada suficiente para pesos más caché; el requisito exacto de memoria unificada no está especificado en la información disponible.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`), ejecutando `python -m mlx_vlm.generate` con los parámetros del modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes de muestreo recomendados por Google: temperatura 1.0, top-p 0.95, top-k 64; para tareas con razonamiento, habilitar `--enable-thinking` y reservar suficientes `--max-tokens` para el razonamiento y la respuesta final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/medgemma-2-26B-A4B-it-mxfp4 | 25,8B totales / ~3,8B activos | 262.144 configurados (128K validados) | MLX MXFP4 4 bits | Health AI Developer Foundations | Hugging Face, ejecución local en Apple Silicon |
| google/medgemma-2-26B-A4B-it (modelo base) | 25,8B totales / ~3,8B activos | 262.144 configurados (128K validados) | Safetensors en coma flotante | Health AI Developer Foundations | Hugging Face |
| Otras variantes MLX de MedGemma 2 (colección nativ-community) | No disponible | No disponible | MLX | Health AI Developer Foundations | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparativo entre estas variantes ni con modelos de la competencia.

## Limitaciones y advertencias

- El modelo es un punto de partida para desarrollo de aplicaciones; las salidas requieren verificación independiente y no están destinadas a guiar directamente diagnóstico, tratamiento o manejo del paciente.
- La cuantización puede afectar a las salidas; las comprobaciones realizadas no miden precisión clínica.
- Sujeto a los términos de Health AI Developer Foundations y a la política de usos prohibidos de Google; el uso comercial está restringido por dicha licencia.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en dominio médico.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- La validación de contexto largo reportada por Google es de 128K tokens, inferior a los 262.144 configurados.
- Requiere hardware Apple Silicon y el stack MLX; no es portable a CUDA sin conversión adicional.
- El checkpoint tiene un número muy reducido de descargas (2) y ningún like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-mxfp4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Sitio de Nativ: https://runnativ.ai/
