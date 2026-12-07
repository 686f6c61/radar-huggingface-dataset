# ggml-org/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo medico multimodal desarrollado por Google, publicado originalmente en formato nativo y distribuido aqui en formato GGUF por el equipo de ggml-org para su uso con llama.cpp y llama.app. Se trata de un modelo de arquitectura mixta de expertos (MoE) con 25.233 millones de parametros totales y aproximadamente 4.000 millones activos por token, disenado especificamente para tareas de imagen-texto a texto en el ambito sanitario.

El modelo parte de la familia Gemma 4 y anade un codificador visual, lo que le permite procesar imagenes medicas (radiografias, dermatologia, histologia, etc.) junto con texto. Su ventana de contexto alcanza los 256.000 tokens, lo que lo hace adecuado para historiales clinicos extensos, informes multi-pagina y conversaciones de seguimiento prolongadas.

La relevancia actual de esta ficha radica en que ofrece una version cuantizada y lista para desplegar de un modelo medico de gran tamano, con calibracion especifica mediante imatrix sobre datos biomedicos. Esto permite ejecutar un modelo de 26B en hardware de consumo con una perdida de calidad medida y documentada frente al BF16 original, algo poco habitual en el ambito medico open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 capas, 128 expertos enrutados con 8 activos por token mas una FFN densa compartida, con codificador visual |
| Parametros totales | 25.233.142.046 (aprox. 25,2B) |
| Parametros activos | Aprox. 4B por token |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; mmproj (codificador visual) en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 30 capas, 128 expertos enrutados de los cuales se activan 8 por token, mas una FFN densa compartida. Esta configuracion da un total de 25,2B parametros con solo unos 4B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. Incorpora un codificador visual (mmproj) que permite la entrada de imagenes junto con texto, con un pipeline image-text-to-text.

Las cuantizaciones Q6_K y Q4_K_M de esta distribucion estan calibradas con una imatrix calculada a partir del BF16 sobre una mezcla intercalada 70/30 de los datos de calibracion v6 de bartowski (con conversaciones renderizadas mediante la plantilla de chat de MedGemma) y preguntas y respuestas biomedicas (PubMedQA + MedQA-USMLE). En Q6_K y Q4_K_M, los embeddings, la atencion y la FFN densa compartida se mantienen en Q8_0 para preservar calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el dominio medico.
- Procesamiento de imagenes medicas junto con texto (image-text-to-text): radiologia, dermatologia, histologia y otras modalidades visuales.
- Respuesta a preguntas biomedicas (evaluado sobre PubMedQA y MedQA-USMLE).
- Conversacion multi-turno con contexto muy largo (256K tokens).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Apoyo al diagnostico por imagen: el modelo puede recibir una radiografia o una imagen dermatologica junto con la historia clinica del paciente y generar un informe descriptivo preliminar, gracias a su codificador visual y a su contexto de 256K tokens para incorporar antecedentes completos.
- Revision de historiales clinicos extensos: con 256.000 tokens de contexto puede procesar multiples informes, analiticas y notas de evolucion en una sola pasada y responder preguntas de sintesis sobre el paciente.
- Formacion medica y simulacion de casos: util como tutor interactivo que responde preguntas de tipo USMLE y explica razonamientos clinicos, apoyandose en su calibracion sobre MedQA-USMLE.
- Triaje y clasificacion de consultas: integrado en un sistema de atencion al paciente, puede clasificar sintomas descritos en texto y derivar a especialidad, con la ventaja de ejecutarse en local mediante llama.cpp para preservar la confidencialidad de datos sanitarios.
- Investigacion biomedica asistida: extraccion y resumen de informacion de articulos y bases de datos como PubMedQA, con capacidad de responder preguntas de comprension lectora sobre literatura cientifica.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse con llama.cpp en hardware local (incluida GPU de consumo con Q4_K_M), permite procesar datos de salud sin enviarlos a servicios en la nube.
- Generacion de documentacion clinica: redaccion asistida de resumenes de alta, informes de exploracion o notas de consulta a partir de la informacion aportada por el profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona metricas de divergencia KL de las cuantizaciones frente al BF16:

| Cuantizacion | KL (eval biomedica: PubMedQA + MedQA-USMLE) | Mismo top token | KL (wikitext-2) | Mismo top token |
|---|---|---|---|---|
| Q8_0 | 0,0748 | 93,3 % | 0,1749 | 88,2 % |
| Q6_K | 0,1031 | 92,0 % | 0,1760 | 87,3 % |
| Q4_K_M | 0,1678 | 88,7 % | 0,2992 | 82,5 % |
| Q4_K_M estandar (referencia) | 0,6025 | 77,2 % | 0,9882 | 65,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere unos 50,5 GB solo de pesos; Q8_0 unos 26,9 GB; Q6_K unos 23,2 GB; Q4_K_M unos 16,4 GB. Hay que anadir el codificador visual (mmproj: 1,19 GB en BF16 o 806 MB en Q8_0) y el espacio para el contexto KV cache, que crece con la longitud de contexto usada.
- GPU recomendadas: para BF16, A100 80 GB o H100; para Q8_0, A100 40 GB o dos GPU de 24 GB; para Q6_K y Q4_K_M, GPU de 24 GB como RTX 4090 o A6000.
- Cabe en GPU de consumo: Q4_K_M (16,4 GB) y Q6_K (23,2 GB) caben en una RTX 4090 de 24 GB; Q4_K_M tambien en GPU de 16-20 GB segun la longitud de contexto.
- Opciones de despliegue: llama.cpp y llama.app (comando `llama serve -hf ggml-org/medgemma-2-26B-A4B-it-GGUF:Q4_K_M`), asi como cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (este) | 25,2B totales / ~4B activos | 256K | Imagen-texto a texto | health-ai-developer-foundations | GGUF en Hugging Face |
| Modelos medicos comparables de la familia Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas open source de dominio medico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Uso sanitario: la licencia health-ai-developer-foundations impone terminos especificos para el uso en salud; es obligatorio revisar el enlace de licencia antes de cualquier uso comercial o clinico.
- El modelo no sustituye el juicio clinico profesional; cualquier salida debe ser validada por personal sanitario cualificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en contexto medico donde una respuesta erronea puede tener consecuencias graves.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento uniforme fuera del ingles sin evaluacion previa.
- La cuantizacion Q4_K_M introduce una divergencia medible frente al BF16 (KL 0,1678 en eval biomedica, 88,7 % mismo top token); para casos de alta sensibilidad se recomienda Q8_0 o BF16.
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad en la informacion disponible.
- El tamano del repositorio (238,8 GB) implica requisitos de almacenamiento considerables si se descargan todas las cuantizaciones.
- Capacidades de tool calling y agentes no documentadas; no asumir su disponibilidad en produccion sin validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Herramienta de conversion: https://github.com/ggml-org/convert
- Imatrix de calibracion: https://huggingface.co/pcuenq/medgemma-26b-imatrix
- Datos de calibracion de bartowski: https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a
- Runtime llama.app: https://llama.app
