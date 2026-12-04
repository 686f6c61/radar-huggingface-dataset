# nativ-community/medgemma-2-26B-A4B-it-8bit

## Resumen

MedGemma 2 26B-A4B-it-8bit es una cuantización de 8 bits del modelo multimodal médico MedGemma 2 26B-A4B-it de Google, publicada por la comunidad nativ-community para su ejecución local en Apple Silicon mediante MLX. El checkpoint original se construye sobre la arquitectura Gemma 4 y combina comprensión de texto e imágenes médicas con razonamiento explícito y tool calling nativo, orientado al desarrollo de aplicaciones de salud.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales según los safetensors del repositorio (Google declara 25,2B) y aproximadamente 3,8B parámetros activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. Su ventana de contexto configurada es de 262.144 tokens compartidos entre entrada y salida, aunque Google valida long-context a 128K.

La relevancia de esta ficha radica en que permite desplegar un modelo médico multimodal de gran tamaño en hardware de consumo Apple, con pesos en formato MLX safetensors de 8 bits afines (grupo 64) que ocupan 27,96 GB. Es una herramienta para prototipado y desarrollo de aplicaciones de salud, no un sistema clínico: la propia model card advierte de que las salidas requieren verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basada en Gemma 4 |
| Parametros totales | 25.805.936.206 (25,8B); Google declara 25,2B |
| Parametros activos | Aproximadamente 3,8B por token |
| Longitud de contexto | 262.144 tokens configurados (compartidos entrada/salida); validación long-context de Google a 128K |
| Tipos de cuantizacion | Afín 8 bits, group size 64 (solo esta variante en el repo) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations terms de Google) |
| Formato de pesos | safetensors (MLX), 8-bit, 27,96 GB en disco |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos sobre la base Gemma 4, con un codificador visual, proyecciones multimodales y parámetros no cuantizables que conservan sus valores originales en coma flotante. Los routers del MoE se cuantizan en 8 bits afines con grupo 64, mientras que el resto de pesos del transformer también se almacena en 8 bits. Esta configuración permite que un modelo de ~26B totales con ~3,8B activos por token quepa en memoria unificada de equipos Apple con 32 GB o más, a costa de un posible impacto en la precisión respecto al checkpoint original en bf16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset médico, ni si se aplicaron fases de RLHF o DPO. La model card original de Google (enlazada) es la fuente indicada para guía de preparación multimodal, uso de herramientas y evaluaciones upstream. La model card de esta cuantización solo confirma que se verificó la carga y la inferencia básica, sin medir precisión clínica.

## Capacidades

- Comprensión y generación de texto médico: resúmenes de historiales, respuestas a preguntas clínicas y explicaciones de conceptos.
- Comprensión de imágenes: extracción de campos de informes de laboratorio, recetas e imágenes de documentos médicos.
- Entrada de vídeo además de texto e imagen (según la tabla del checkpoint).
- Razonamiento explícito mediante modo thinking, activable con `--enable-thinking` en MLX-VLM.
- Tool calling / function calling nativo, orientado a conectar herramientas externas.
- Integración con flujos FHIR, consultas SQL y ejecución de Python para recuperación aumentada.
- Conversación multi-turno con contexto largo (hasta 262K tokens configurados).
- Salida en texto; no genera imágenes ni audio.

## Casos de uso

- Extracción estructurada de informes de laboratorio: a partir de una imagen de analítica, el modelo devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando campos ausentes como null. Es adecuado por su comprensión de imagen y su capacidad de seguir instrucciones de formato.
- Resumen de historiales clínicos: con la ventana de 262K tokens puede procesar documentos extensos y generar resúmenes multi-sección, útil para revisión rápida por parte de profesionales.
- Asistente de preguntas sobre documentación médica aportada: el usuario proporciona referencias en el prompt y el modelo responde fundamentado en ellas, reduciendo respuestas fuera de contexto.
- Automatización de flujos FHIR: mediante tool calling, el modelo puede emitir llamadas a una API FHIR para recuperar datos de pacientes y componer respuestas, integrándose en pipelines de aplicaciones sanitarias.
- Procesamiento de recetas e informes escaneados: extracción de campos y normalización de texto a partir de imágenes, para digitalización de archivos.
- Prototipado local en Apple Silicon: investigadores y desarrolladores pueden probar flujos multimodales médicos sin enviar datos a la nube, gracias al formato MLX de 8 bits y su ejecución en memoria unificada.
- Soporte a la codificación clínica: con recuperación SQL y Python vía herramientas, el modelo puede ayudar a mapear descripciones a códigos y validar consistencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantización indica únicamente que se comprobó la carga y la inferencia básica, sin evaluar precisión clínica; las evaluaciones upstream deben consultarse en la model card original de Google.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 27,96 GB; el runtime añade caché de conversación y buffers de trabajo, por lo que se recomienda memoria unificada de 32 GB como mínimo y 48-64 GB para contextos largos.
- GPU recomendadas: Apple Silicon con MLX (series M2/M3/M4 Pro, Max y Ultra). No está pensado para GPU NVIDIA en este formato.
- Cabe en hardware de consumo Apple de gama alta; no es viable en GPUs de consumo con 24 GB o menos en este formato.
- Despliegue: MLX-VLM (`python -m mlx_vlm.generate`), con parámetros de muestreo recomendados por Google: temperature 1.0, top-p 0.95, top-k 64.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip Apple y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-8bit (esta ficha) | 25,8B totales / ~3,8B activos | 262K configurados, 128K validados | MLX safetensors 8-bit | health-ai-developer-foundations | Hugging Face, ejecución local Apple |
| google/medgemma-2-26B-A4B-it (original) | 25,2B totales / ~3,8B activos | 262K configurados | Safetensors bf16 (según repo original) | health-ai-developer-foundations | Hugging Face |
| Otras variantes MLX de MedGemma 2 (colección nativ-community) | Según variante (incluye 6B) | Según variante | MLX | health-ai-developer-foundations | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto como punto de partida para desarrollo de aplicaciones; las salidas requieren verificación independiente y no deben guiar directamente diagnóstico, tratamiento o manejo de pacientes.
- La cuantización a 8 bits puede alterar las salidas respecto al modelo original en coma flotante; no se ha medido la precisión clínica de esta variante.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en dominio médico.
- Idiomas soportados no disponibles en la información; no se garantiza calidad multilingüe.
- Licencia sujeta a los términos Health AI Developer Foundations de Google y a su política de usos prohibidos; es necesario revisar restricciones para uso comercial y clínico.
- Contexto configurado de 262K pero validación upstream a 128K; el rendimiento más allá de 128K no está garantizado.
- Requiere hardware Apple Silicon con memoria unificada suficiente; no es portable a GPU NVIDIA en este formato.
- Repositorio con muy pocas descargas y sin likes en el momento de la consulta; conviene auditar la procedencia y comparar con el checkpoint oficial.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-8bit
- Modelo original de Google: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Sitio del autor de la cuantización: https://runnativ.ai/
