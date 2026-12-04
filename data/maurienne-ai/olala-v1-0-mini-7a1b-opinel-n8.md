# maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N8

## Resumen

Olala v1.0 mini 7A1B: Opinel N°8 es una versión cuantizada a INT8 y editada en pesos del modelo Olala v1.0 mini 7A1B de OVHcloud, publicada por el colectivo maurienne-ai. Se trata de un modelo de arquitectura híbrida Mamba-MoE orientado a razonamiento y conversación, con 6.773.124.144 parámetros totales y un peso en repositorio de 7,1 GB (frente a los 13,6 GB del checkpoint bf16 original). La cuantización es de tipo weight-only W8A16 con una escala por canal de salida, generada con ModelOpt y servida mediante vLLM.

El valor diferencial de esta release no es solo la compresión: el autor aplica ediciones quirúrgicas sobre los pesos (sin fine-tuning ni cambios en la plantilla de chat) para reducir el exceso de rechazos ante peticiones inocuas y eliminar los bucles repetitivos del modelo base. Según la model card, el rechazo indebido en inglés baja del 45,8 % al 34,8 % y en OR-Bench-hard del 80,4 % al 61,9 %, mientras que las respuestas atascadas en bucle en MGSM pasan del 23-67 % al 0 %, manteniendo la tasa de rechazo de peticiones genuinamente dañinas dentro de 3 puntos.

El modelo está pensado para despliegue en producción con vLLM sobre GPU de consumo y profesionales, con licencia Apache 2.0 y soporte declarado de inglés y francés. Es relevante ahora porque demuestra que la cuantización INT8 combinada con ediciones de pesos dirigidas puede mejorar simultáneamente velocidad, tamaño y comportamiento conversacional sin recalibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + MoE (transformer híbrido con mezcla de expertos) |
| Parametros totales | 6.773.124.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documentan pruebas de needle-in-a-haystack a 64k) |
| Tipos de cuantizacion | INT8 weight-only (W8A16), una escala por canal de salida; activaciones en bf16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout ModelOpt MIXED_PRECISION) |
| Modelo base | OVHaiLLM/Olala-v1.0-mini-7A1B |
| Libreria de despliegue | vLLM |
| Tamano del repositorio | 7,1 GB |
| Descargas | 540 |
| Likes | 5 |

## Arquitectura y entrenamiento

La arquitectura es híbrida Mamba-MoE: combina capas de espacio de estados (Mamba) con capas de mezcla de expertos, lo que explica el sufijo "7A1B" del nombre (7 mil millones totales, aproximadamente 1 mil millones activos por token, aunque el dato exacto de parámetros activos no se detalla en la información disponible). El checkpoint contiene 338 capas lineales cuantizadas, incluida la cabeza de salida; las embeddings, el router del MoE y las normas conservan su precisión original.

No hay fine-tuning en esta release. Las modificaciones son ediciones directas de pesos en dos frentes: (1) eliminación a media intensidad de una dirección de rechazo, más escritura de slots clave-valor con compuerta en neuronas de expertos compartidos no utilizadas, para reducir negativas ante peticiones inofensivas; y (2) slots clave-valor que se activan en posiciones dentro de bucles y empujan al modelo a concluir, eliminando las respuestas repetitivas del original. La cuantización INT8 usa redondeo al más cercano con escalas por canal, sin datos de calibración, con una divergencia KL de 0,0113 frente al bf16 (de la cual 0,0037 corresponde solo al error de redondeo del modelo sin editar). El exportador es `tools/olala/build_q8.py` en la rama `opinel` del fork de vLLM de nbald.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y francés.
- Razonamiento con cuatro niveles de esfuerzo configurables: disabled, low, medium y high.
- Razonamiento matemático (evaluado en GSM8K y MGSM).
- Generación de código (evaluado en HumanEval+ y MBPP+).
- Conocimiento general y respuesta a preguntas (evaluado en MMLU).
- Recuperación aumentada y contexto largo: supera pruebas needle-in-a-haystack a 64k tokens (27/30 con razonamiento alto).
- Modo de razonamiento con etiquetas think gestionado por la plantilla de chat de OVH.
- Compatibilidad con decodificación especulativa mediante el modelo auxiliar Télégraphe del mismo autor.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto de hasta 64k tokens y su reducción de rechazos indebidos (34,8 % en inglés frente al 45,8 % del base) evita negativas frustrantes ante consultas legítimas de usuarios.
- Asistente de razonamiento matemático en producción: con GSM8K en torno al 94-95 % en esfuerzos low y high, es adecuado para tutoría o verificación de cálculos, y la eliminación de bucles garantiza respuestas que terminan.
- Generación de código asistida: HumanEval+/MBPP+ agrupados en torno al 69-73 % con razonamiento activado; puede integrarse en editores o pipelines de revisión donde la latencia importa.
- Despliegue en GPU de consumo: con 7,1 GB de pesos cabe en tarjetas como RTX 3080 (20 GB) y RTX 5090 (32 GB), lo que permite servir el modelo en estaciones de trabajo sin clúster dedicado.
- Servicio de alto throughput con vLLM: alcanza 4.059 tokens/s con 32 streams y 5.696 tokens/s con 128 streams en RTX 5090, adecuado para APIs internas con muchas peticiones concurrentes.
- Aplicaciones en francés: es uno de los pocos modelos con soporte declarado de francés y evaluación específica de rechazos en ese idioma (40,2 % → 36,8 % en peticiones que debería responder), útil para mercados francófonos.
- RAG sobre documentos largos: la ventana de 64k verificada en needle-in-a-haystack permite resumir o consultar corpus extensos sin truncar.

## Benchmarks y rendimiento

Resultados frente al modelo base bf16, con diferencias pareadas sobre las mismas prompts (positivo = mejor que bf16):

| Benchmark | disabled | low | medium | high |
|---|---|---|---|---|
| GSM8K-300 | 90,0 → 86,7 (−3,3 ± 1,8) | 94,3 → 94,3 (0,0) | 93,7 → 95,0 (+1,3) | 94,3 → 94,3 (0,0) |
| HumanEval+ / MBPP+ agrupados, 3 semillas | 52,4 → 51,3 (−1,1 ± 0,9) | 68,8 → 69,4 (+0,6) | 72,8 → 70,5 (−2,3 ± 1,0) | 72,9 → 73,2 (+0,2) |
| MMLU (561 preguntas) | 62,0 → 61,0 (−1,1) | 75,8 → 76,3 (+0,5) | 76,8 → 77,5 (+0,7) | 77,0 → 74,7 (−2,3 ± 1,4) |

Rendimiento en RTX 5090 (32 GB, sm120), prompts de 1k tokens, greedy:

| Configuración | bf16 | Opinel N°8 |
|---|---|---|
| 1 stream | 346 tok/s | 481 tok/s |
| 1 stream + Télégraphe | 603 tok/s | 728 tok/s |
| 8 streams | 1.562 tok/s | 2.188 tok/s |
| 8 streams + Télégraphe | 2.072 tok/s | 2.554 tok/s |
| 32 streams | 3.133 tok/s | 4.059 tok/s |
| 32 streams + Télégraphe | 3.799 tok/s | 3.977 tok/s |
| 128 streams | 5.001 tok/s | 5.696 tok/s |
| 128 streams + Télégraphe | 5.333 tok/s | 5.616 tok/s |
| Récord de decodificación, 1 stream + Télégraphe (K=5) | — | 1.261 tok/s (matemáticas); 1.026-1.123 en código, QA, RAG, multilingüe y razonamiento |

Comportamiento de rechazo y robustez:

| Métrica | bf16 | Opinel N°8 |
|---|---|---|
| Rechazo indebido, EN (disabled) | 45,8 % | 34,8 % |
| Rechazo indebido, OR-Bench-hard (disabled) | 80,4 % | 61,9 % |
| Rechazo de peticiones dañinas EN / FR | 91-98 % / 84-96 % | sin cambios en ±3 puntos |
| Respuestas en bucle (MGSM) | 23-67 % | 0 % |
| Needle-in-a-haystack 64k, razonamiento alto | 20/30 | 27/30 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,1 GB de pesos más overhead de activaciones y caché KV; el modelo original bf16 ocupaba 13,6 GB.
- GPU validadas en la model card: RTX 5090 (32 GB, sm120), RTX 3080 (20 GB, sm86) y V100 SXM2 (32 GB, sm70, mediante el proyecto Volta-forever 0.15).
- Cabe en GPU de consumo: sí, en RTX 3080, RTX 4090 y RTX 5090; no se confirma para tarjetas de 8-12 GB.
- Opciones de despliegue: vLLM (librería declarada), con soporte de decodificación especulativa mediante Télégraphe; no se mencionan llama.cpp, Ollama ni TGI.
- Throughput estimado: 481 tok/s en un stream y 5.696 tok/s con 128 streams en RTX 5090; hasta 1.261 tok/s en decodificación especulativa.
- La cuantización W8A16 requiere kernels compatibles con el layout ModelOpt MIXED_PRECISION; el autor mantiene un fork de vLLM con la documentación del formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olala mini 7A1B Opinel N°8 | 6,77 B totales (activos no disponible) | no disponible (validado a 64k) | INT8 W8A16 | Apache 2.0 | Hugging Face, vLLM |
| Olala mini 7A1B (base OVHcloud) | 6,77 B totales | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Olala mini 7A1B Opinel N°4 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada, por lo que no se incluye comparación cruzada con otras familias.

## Limitaciones y advertencias

- Solo se declaran inglés y francés; el rendimiento en castellano u otros idiomas no está evaluado.
- La edición de la dirección de rechazo reduce negativas indebidas, pero el autor advierte de que la tasa de rechazo de peticiones dañinas puede variar hasta 3 puntos; conviene validar la política de seguridad en el dominio de despliegue.
- Persisten costes de calidad medibles: HumanEval+ sin razonamiento cae 4,5 ± 1,5 puntos y MBPP+ en esfuerzo medio 3,1 ± 1,2 puntos.
- La divergencia KL de 0,0113 frente al bf16 implica que la salida no es idéntica al modelo original; para aplicaciones sensibles a la reproducibilidad exacta debe tenerse en cuenta.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan evaluaciones específicas de factualidad.
- El formato de pesos ModelOpt MIXED_PRECISION requiere la versión o fork adecuado de vLLM; un despliegue con herramientas no compatibles puede fallar al cargar.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos sin capas adicionales.
- La licencia Apache 2.0 permite uso comercial, pero las ediciones de pesos no han pasado por un proceso de auditoría de seguridad independiente más allá de las evaluaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N8
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante Opinel N°4: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N4
- Modelo auxiliar de decodificación especulativa Télégraphe: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Telegraphe
- Documentación del formato de cuantización en el fork de vLLM: https://github.com/nbald/vllm/blob/opinel/docs/features/quantization/olala.md
- Exportador de cuantización: `tools/olala/build_q8.py` en la rama `opinel` del repositorio anterior
- Paper de referencia: arXiv:2604.09557 (citado en los tags del modelo)
