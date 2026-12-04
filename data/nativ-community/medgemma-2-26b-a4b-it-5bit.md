# nativ-community/medgemma-2-26B-A4B-it-5bit

## Resumen

MedGemma 2 26B-A4B-it-5bit es una cuantización en 5 bits del modelo multimodal médico MedGemma 2 26B-A4B-it de Google, publicada por la comunidad nativ-community para su ejecución local en Apple Silicon mediante MLX. El modelo original está construido sobre la arquitectura Gemma 4 en configuración de mezcla de expertos (MoE), con 25.200 millones de parámetros totales y aproximadamente 3.800 millones activos por token según Google, y combina comprensión de texto e imágenes médicas con razonamiento y tool calling nativo.

El checkpoint aquí descrito empaqueta los pesos en formato affine 5-bit con group size 64, reduciendo el almacenamiento a 18,50 GB, y conserva en coma flotante original el codificador de visión, las proyecciones multimodales y los parámetros no cuantizables, mientras que los routers del MoE usan 8-bit affine. Está pensado para desarrolladores que quieran prototipar aplicaciones de salud de forma local sin depender de infraestructura en la nube.

Su relevancia actual radica en que permite desplegar un modelo médico multimodal de gran contexto (262.144 tokens configurados, con validación reportada por Google a 128K) en hardware de consumo Apple, algo impracticable con los pesos originales. No obstante, la propia model card advierte que las comprobaciones realizadas solo verifican carga e inferencia básica, no precisión clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basado en Gemma 4 |
| Parametros totales | 25.805.936.206 (25,2B según Google) |
| Parametros activos | Aproximadamente 3,8B por token |
| Longitud de contexto | 262.144 tokens configurados (entrada y salida compartidas); validación reportada por Google a 128K |
| Tipos de cuantizacion | Affine 5-bit, group size 64; routers MoE en affine 8-bit/group 64; visión y proyecciones en coma flotante original |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations), con política de usos prohibidos |
| Formato de pesos | Safetensors en formato MLX (librería mlx-vlm) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de tipo mezcla de expertos construido sobre Gemma 4. Procesa entradas de texto, imagen y vídeo, y genera únicamente texto. La configuración MoE activa aproximadamente 3,8B de parámetros de los 25,2B totales por cada token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Incluye un codificador de visión y proyecciones multimodales que, en esta cuantización, se mantienen en su precisión original en coma flotante.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original; esa información debería consultarse en la ficha de Google. La innovación destacable de esta publicación concreta es la estrategia de cuantización selectiva: pesos en 5 bits, routers en 8 bits y módulos multimodales sin cuantizar, buscando preservar la calidad del enrutamiento y de la percepción visual. El modelo soporta modo de razonamiento activable mediante la bandera `--enable-thinking` en MLX-VLM.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imágenes: informes de laboratorio, recetas y documentos clínicos.
- Procesamiento de vídeo como entrada (salida solo texto).
- Extracción estructurada de campos (por ejemplo, salida en JSON a partir de una imagen de analítica).
- Tool calling nativo para conectar herramientas externas: consultas FHIR, recuperación sobre SQL y flujos en Python.
- Razonamiento multi-paso con modo thinking activable.
- Respuestas fundamentadas en referencias proporcionadas por el usuario (grounding).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de analíticas: a partir de la imagen de un informe de laboratorio, el modelo devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando en null los campos ausentes. Adecuado por su comprensión de imagen y su contexto amplio para prompts con instrucciones extensas.
- Resumen de historiales clínicos: con 262.144 tokens de contexto configurados, puede ingerir documentos largos y generar síntesis estructuradas para revisión por parte de personal sanitario.
- Asistente de consulta sobre guías clínicas: se le proporcionan referencias en el prompt y responde fundamentado en ellas, reduciendo respuestas fuera de contexto.
- Digitalización de recetas médicas: lectura de imágenes de prescripciones y conversión a registros estructurados para sistemas de farmacia.
- Integración con FHIR y SQL: mediante tool calling puede orquestar consultas a servidores FHIR o bases de datos para recuperar información de pacientes y combinarla con el razonamiento del modelo.
- Prototipado local en Apple Silicon: desarrolladores que necesiten iterar sobre aplicaciones de salud sin enviar datos a la nube pueden ejecutarlo con MLX-VLM en un Mac, gracias a los 18,50 GB de pesos.
- Triaje asistido de documentación: clasificación y priorización de informes médicos entrantes en pipelines internos, siempre con verificación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las comprobaciones realizadas solo cubren carga e inferencia básica y no miden precisión clínica. Para evaluaciones upstream debe consultarse la ficha del modelo original de Google.

## Requisitos de hardware

- Almacenamiento de pesos: 18,50 GB en el checkpoint de 5 bits.
- VRAM/memoria unificada estimada: los 18,50 GB de pesos más la caché de conversación y buffers de trabajo; para contextos largos el consumo crece de forma significativa.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA en este formato.
- Cabe en Mac con memoria unificada de 32 GB o superior; con 24 GB el margen para contexto largo es limitado.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`, ejecución con `python -m mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-5bit (este) | 25,2B totales / ~3,8B activos | 262.144 configurados (128K validados) | MLX safetensors 5-bit | Health AI Developer Foundations | Hugging Face, comunidad |
| google/medgemma-2-26B-A4B-it | 25,2B totales / ~3,8B activos | 262.144 configurados | Safetensors originales | Health AI Developer Foundations | Hugging Face, oficial |
| Variantes MLX de MedGemma 2 (colección nativ-community) | Según variante | Según variante | MLX, distintas precisiones | Health AI Developer Foundations | Hugging Face, comunidad |
| MedGemma 2 6B (tamaño menor de la familia) | No disponible en detalle | No disponible | No disponible | Health AI Developer Foundations | Hugging Face, oficial |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización puede alterar las salidas respecto al modelo original; no se han publicado evaluaciones de degradación.
- Las salidas requieren verificación independiente y no están destinadas a guiar directamente diagnóstico, tratamiento o manejo de pacientes.
- Las comprobaciones del autor solo validan carga e inferencia básica, no precisión clínica.
- Riesgo de alucinación inherente a modelos generativos, especialmente crítico en dominio médico.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de producción.
- Licencia Health AI Developer Foundations con política de usos prohibidos: es obligatorio revisar los términos y la política antes de cualquier uso comercial.
- El contexto efectivo en producción puede ser menor que los 262.144 tokens configurados por el consumo de memoria de la caché.
- Formato MLX limita el despliegue a Apple Silicon; no es portable a stacks CUDA sin reconversión.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-5bit
- Modelo original de Google: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección de variantes MLX: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ (plataforma del autor): https://runnativ.ai/
