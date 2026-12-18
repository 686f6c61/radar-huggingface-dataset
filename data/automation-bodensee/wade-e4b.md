# automation-bodensee/Wade-E4B

## Resumen

Wade-E4B es un modelo multimodal de tipo image-text-to-text desarrollado por Automation Bodensee, obtenido mediante un ajuste fino con LoRA (rango 32, alfa 64) sobre el modelo base google/gemma-4-E4B-it de Google, con los pesos fusionados en el modelo final. Está diseñado como asistente local de oficina y correo electrónico, pensado originalmente para la aplicación MailSort (clasificación de correos, detección de phishing, resúmenes y borradores de respuesta), aunque también funciona como asistente general para resumir, traducir, corregir o extraer tareas pendientes.

La versión publicada es la v3 (diciembre de 2026) y el entrenamiento se realizó íntegramente en local sobre una NVIDIA DGX Spark, incluyendo la generación de datos con un modelo profesor local, sin uso de APIs externas ni servicios en la nube. El modelo está orientado a alemán e inglés, con respuestas de identidad en siete idiomas (alemán, inglés, francés, español, italiano, polaco y neerlandés), y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra un caso de ajuste fino vertical y reproducible sobre un modelo base multimodal pequeño, con mejoras muy marcadas en tareas específicas de correo (clasificación de prioridad del 37,7 % al 95,6 %, detección de phishing de 12,3/14 a 14/14) a costa de una pérdida medible en seguimiento estricto de instrucciones (IFEval baja unos 13 puntos), lo que lo convierte en un ejemplo útil para evaluar compromisos entre especialización y capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4 E4B; ajuste LoRA fusionado |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos, ~15 GB) y GGUF Q8_0 (~8 GB, en el repo Wade-E4B-GGUF) |
| Idiomas soportados | Aleman e ingles (uso principal); respuestas de identidad en DE, EN, FR, ES, IT, PL, NL |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

Datos adicionales del repositorio: tamano del repo 25,9 GB, pipeline image-text-to-text, biblioteca transformers, 46 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de Google con torre de visión congelada, y aplica un ajuste fino LoRA de rango 32 y alfa 64 cuyos adaptadores se fusionan en los pesos base. La torre de visión no se ajusta: la comprensión de imágenes y PDF proviene íntegramente del modelo base. El entrenamiento se llevó a cabo de forma completamente local en una NVIDIA DGX Spark, incluyendo la generación de datos sintéticos mediante un modelo profesor local, el entrenamiento y la evaluación, sin llamadas a APIs externas ni a la nube.

El conjunto de datos de ajuste está orientado a tareas de correo y oficina: clasificación de categoría y prioridad, generación de JSON válido, detección de phishing, resúmenes sin nombres inventados, borradores de respuesta, memoria de preferencias en conversación y respuestas de identidad multilingües. El modelo se entrenó con el prompt de sistema compacto que MailSort utiliza en producción para modelos ajustados, lo que explica que con ese prompt el modelo base produzca un 13 % de JSON inválido mientras Wade entrega JSON válido el 100 % de las veces. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con tono informal y uso de emojis propio de la persona Wade.
- Clasificación de correo electrónico: categoría y prioridad, con salida en JSON válido (100 % en el conjunto de prueba de MailSort con prompt corto).
- Detección de indicios de phishing: 14 de 14 correos de phishing detectados y 0 falsas alarmas en el conjunto de prueba.
- Resumen de correos y documentos sin invención de nombres (0 nombres inventados en las pruebas reportadas).
- Redacción de borradores de respuesta, traducción, corrección de texto y extracción de tareas pendientes.
- Comprensión de imágenes y PDF (a través de la torre de visión congelada de Gemma 4), con 8/10 aciertos en el conjunto de 10 casos de imágenes y PDF.
- Memoria de preferencias en conversación: 7/8 aciertos en los casos de memoria del conjunto de prueba.
- Respuestas de identidad en siete idiomas (DE, EN, FR, ES, IT, PL, NL): 19/21 aciertos en v3.
- Modo de razonamiento (thinking) disponible en el modelo base; las evaluaciones publicadas se realizaron con thinking desactivado, como en producción.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Clasificación automática de bandeja de entrada: el modelo asigna categoría y prioridad a cada correo y devuelve JSON válido de forma consistente, lo que permite integrarlo directamente en un pipeline de MailSort o en cualquier cliente de correo que consuma JSON.
- Filtrado y aviso de phishing: analiza el contenido del correo y señala indicios sospechosos con cero falsas alarmas en el conjunto de prueba; adecuado como capa de ayuda complementaria a un filtro antispam real.
- Resumen diario de correos: genera resúmenes de varios mensajes sin inventar nombres ni datos, útil para un digest matutino de la bandeja de entrada.
- Borradores de respuesta: redacta contestaciones en alemán o inglés a partir del hilo, reduciendo el tiempo de respuesta en atención al cliente o comunicaciones internas.
- Asistente de oficina general: traducción, corrección de estilo y extracción de tareas pendientes de correos y documentos, ejecutándose en local sin enviar datos a la nube.
- Procesamiento de facturas y tablas en imagen o PDF: extrae información de documentos escaneados gracias a la torre de visión; conviene revisar los importes calculados porque las sumas exactas de tablas pueden fallar.
- Despliegue en entornos con requisitos de privacidad: al entrenarse y ejecutarse en local y publicarse bajo Apache 2.0, encaja en organizaciones que no pueden enviar correo corporativo a servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor en su conjunto de prueba de MailSort (correos sintéticos, GGUF Q8_0, thinking desactivado, clasificación promediada sobre 3 ejecuciones de 53 correos):

| Metrica MailSort | Gemma 4 E4B (base) | Wade v2 | Wade v3 |
|---|---|---|---|
| Categoria correcta, prompt corto | 83,8 % | 100 % | 100 % |
| Prioridad correcta, prompt corto | 37,7 % | 91,8 % | 95,6 % |
| JSON valido, prompt corto | 86,8 % | 100 % | 100 % |
| Categoria / prioridad, prompt completo | 97,4 % / 53,5 % | 100 % / 95,6 % | 100 % / 97,5 % |
| Phishing detectado (de 14) | 12,3 | 12,0 | 14,0 |
| Falsas alarmas de phishing | 0 | 0 | 0 |
| Nombres inventados en resumenes | 0 | 0 | 0 |
| Formato de respuesta, test set (41 casos) | 39 % | 88 % | 88 % |
| ... de los cuales memoria (8) | 7/8 | 5/8 | 7/8 |
| ... de los cuales identidad en 7 idiomas (21) | 0/21 | 21/21 | 19/21 |
| Formato de respuesta, test set antiguo (33 casos) | 76 % | 97 % | 100 % |
| Imagenes y PDF (10 casos) | 9/10 | 8/10 | 8/10 |

Benchmarks estandar con lm-evaluation-harness (thinking desactivado; tareas generativas en GGUF Q8_0, tareas de conocimiento en bf16):

| Benchmark | Gemma 4 E4B (base) | Wade v2 | Wade v3 |
|---|---|---|---|
| IFEval, strict prompt-level | 84,5 | 72,8 | 71,5 |
| IFEval, strict instruction-level | 89,0 | 81,1 | 79,7 |
| GSM8K, 5-shot (matematicas, EN) | 76,8 | 85,4 | 85,4 |
| MGSM CoT nativo, aleman (matematicas, DE) | 23,2 | 58,0 | 60,4 |
| Global-MMLU, aleman (conocimiento) | 65,1 | 62,9 | 62,7 |
| Global-MMLU, ingles (conocimiento) | 70,2 | 68,7 | 68,4 |
| Belebele, aleman (comprension lectora) | 86,3 | 86,2 | 85,9 |
| Belebele, ingles (comprension lectora) | 92,2 | 90,9 | 90,2 |
| ARC-Challenge (razonamiento, acc_norm) | 56,9 | 55,1 | 54,7 |

Global-MMLU se evaluo con 120 preguntas por asignatura (57 asignaturas, ~6.800 preguntas por idioma). En generacion, las respuestas de Wade con thinking desactivado son entre un 10 % y un 25 % mas cortas que las del modelo base (clasificacion ~80 frente a ~95-100 tokens; chat ~130 frente a ~160 tokens).

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB en bf16 y unos 8 GB en GGUF Q8_0, segun los datos del autor.
- GPU recomendadas para bf16: NVIDIA A100 (40/80 GB), H100, L40S o cualquier GPU con 24 GB o mas (RTX 4090, RTX 5090) para ejecucion holgada.
- En consumer GPU: con GGUF Q8_0 (~8 GB) cabe en tarjetas de 12 GB o superiores; con cuantizaciones menores no documentadas por el autor podria caber en 8 GB, aunque no hay datos publicados al respecto.
- Opciones de despliegue: transformers (safetensors) y llama.cpp u Ollama mediante el repositorio GGUF; el entrenamiento de referencia se hizo en una NVIDIA DGX Spark. No se documentan recetas para vLLM ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta la longitud de salida (10-25 % mas corta que el modelo base con thinking desactivado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wade-E4B (v3) | no disponible (base Gemma 4 E4B) | no disponible | Asistente de correo y oficina, multimodal, aleman/ingles | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base multimodal generalista | Apache 2.0 | Hugging Face |
| Wade-E4B-GGUF | no disponible | no disponible | Version cuantizada Q8_0 (~8 GB) del mismo modelo | Apache 2.0 | Hugging Face |

Frente al modelo base Gemma 4 E4B, Wade mejora de forma clara las tareas de correo (prioridad, JSON valido, phishing, matematicas en aleman: MGSM pasa de 23,2 a 60,4) pero empeora en IFEval (de 84,5 a 71,5 en prompt-level) y ligeramente en conocimiento y comprension lectora (Global-MMLU y Belebele caen entre 0,5 y 2,5 puntos). No se dispone de comparativas con otros asistentes de correo ajustados.

## Limitaciones y advertencias

- Seguimiento de instrucciones: pierde unos 13 puntos en IFEval; la persona de Wade (estilo informal, emojis, formato propio) tiende a imponerse a instrucciones estrictas como "todo en minusculas", "sin comas" o "exactamente 3 vinetas".
- Memoria en conversacion: mejor que en v2 pero no perfecta; en chats reales una preferencia nueva puede no guardarse si las notas ya contienen otros hechos, y un saludo con apodo puede registrarse como "hecho".
- Invencion de valores: ante una fila de tabla inexistente, v3 invento un valor en lugar de indicarlo.
- Idioma de identidad: en casos raros responde en aleman a una pregunta de identidad formulada en ingles.
- Resumenes muy largos: con 50 o mas correos en un mismo prompt puede omitir algunos mensajes.
- Phishing: las indicaciones son una ayuda, no un producto de seguridad; debe mantenerse un filtro de correo real.
- Vision: la torre de vision de Gemma 4 esta congelada y no se ajusto; las sumas exactas de tablas en imagen pueden ser erroneas.
- Riesgo general de alucinacion propio de cualquier LLM; no debe usarse para decisiones legales, medicas o financieras sin revision humana.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los terminos de Gemma 4 deben respetarse igualmente.
- Cobertura idiomatica real limitada a aleman e ingles; el resto de idiomas solo se cubren en respuestas de identidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/automation-bodensee/Wade-E4B
- Version GGUF: https://huggingface.co/automation-bodensee/Wade-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del autor de entrenamiento y evaluacion: https://huggingface.co/BrainDelay
