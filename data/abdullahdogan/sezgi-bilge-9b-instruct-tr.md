# abdullahdogan/Sezgi-Bilge-9B-Instruct-TR

## Resumen

Sezgi-Bilge-9B-Instruct-TR v0.3 es un ajuste fino instructivo en turco de 9.000 millones de parámetros desarrollado por Abdullah Doğan a partir del modelo base abierto de TÜBİTAK BİLGEM, Bilge-9B-base. El modelo está orientado a conversación en turco y a la invocación de herramientas (tool calling y function calling), con un formato de chat ChatML y soporte nativo de esquemas JSON para herramientas. Responde de forma directa, sin sección de razonamiento separada.

La versión v0.3 añade un entrenamiento de preferencias (DPO) sobre las respuestas generadas por la propia v0.2, con pares elegidos y rechazados seleccionados mediante comprobaciones programáticas de corrección (reglas cumplidas, números correctos, llamadas a herramientas con valores válidos). El modelo se distribuye con licencia comunitaria Bilge 1.0 y pesos en safetensors, además de variantes GGUF Q8_0 y Q4_K_M para llama.cpp.

Su relevancia radica en ser uno de los pocos ajustes instructivos en turco con soporte explícito de tool calling sobre una base abierta nacional, con un registro de investigación público y reproducible que documenta el proceso completo de entrenamiento, incluidos los intentos fallidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, según etiquetas del repositorio) |
| Parámetros totales | 9B (según nomenclatura del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit NF4 (usado en evaluación), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia comunitaria Bilge) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base de TÜBİTAK BİLGEM, una arquitectura transformer con etiquetas de la familia Qwen3 en el repositorio. El ajuste se realizó en dos etapas. La primera (que produjo la v0.2) consistió en un ajuste con LoRA de rango 64 sobre el modelo base en bf16 sin cuantizar, incluyendo las filas de embedding y salida de los tokens especiales de tool call. Los datos de instrucción provienen de una mezcla de cinco conjuntos: MarulAI/Marul-SFT-TR, openeurollm/EuroMultiSynth-Instruct, openai/gsm8k, CohereLabs/aya_dataset y atasoglu/turkish-tool-calling-10k.

La segunda etapa (v0.3) aplicó DPO sobre las respuestas de la propia v0.2. Los pares de preferencia se construyeron con un programa que verificaba cada respuesta (cumplimiento de reglas, corrección numérica, validez de los valores en las llamadas a herramientas), marcando como elegida la respuesta correcta y como rechazada la incorrecta. El autor advierte explícitamente que los conjuntos de evaluación ya no son independientes, porque los datos de preferencia se construyeron tras analizar errores en esos tests.

## Capacidades

- Generación de texto conversacional en turco con respuestas directas, sin sección de razonamiento separada.
- Tool calling y function calling mediante esquemas JSON pasados en el parámetro `tools`, con salida en etiquetas de llamada a herramienta y lectura de resultados desde mensajes con rol `tool`.
- Razonamiento de múltiples pasos limitado: soporta encadenar una llamada a herramienta y responder tras recibir el resultado, aunque con errores frecuentes en aritmética de varios pasos.
- Comprensión de preguntas de opción múltiple (ARC-TR, HellaSwag-TR, PIQA-TR), respondiendo con la letra solicitada.
- Capacidad multilingüe limitada al turco como idioma principal; no se declaran otros idiomas.
- Soporte de agentes con confirmación humana: el formato de tool call está pensado para sistemas donde una persona o un programa valida la llamada antes de ejecutarla.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en turco para redacción, explicación y respuesta de preguntas: el modelo está ajustado específicamente para chat en turco con formato ChatML y respuestas directas, adecuado para atención al usuario en ese idioma.
- Sistemas de agentes con herramientas en entornos turcos: integración de llamadas a funciones mediante esquemas JSON (por ejemplo, consulta de estado de envíos con una función `kargo_takip`), con validación humana de cada llamada antes de ejecutarla.
- Automatización de atención al cliente con derivación a herramientas: el modelo puede decidir cuándo invocar una función y responder tras recibir el resultado, siempre que se añada una capa de confirmación para evitar llamadas con valores inventados.
- Clasificación y resolución de preguntas de opción múltiple en turco: con un 69,3 % en ARC-TR y 73,2 % en PIQA-TR, es utilizable en tareas de evaluación educativa o filtrado de preguntas, aunque con sesgo hacia la opción A en HellaSwag.
- Generación de borradores y resúmenes en turco: para documentos internos o contenidos donde el coste de revisión humana sea aceptable y no se requiera precisión aritmética.
- Prototipado de pipelines de function calling en investigación: el registro de investigación público y los tests propios (160 ítems de tool calling) permiten reproducir y comparar experimentos sobre la misma base Bilge-9B.
- Evaluación comparativa de ajustes sobre una base abierta: sirve como referencia frente a otros fine-tunes del mismo modelo base, como Kıvılcım, en condiciones idénticas de cuantización 4-bit NF4 y decodificación greedy.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en Kaggle T4 con cuantización 4-bit NF4, decodificación greedy y penalización de repetición 1.0:

| Test | Ítems | Base | v0.2 | v0.3 | Kıvılcım | v0.3 frente a v0.2 |
|---|---|---|---|---|---|---|
| ARC-TR | 1.172 | 52,4 % | 63,1 % | 69,3 % | 69,4 % | +6,2, p < 0,001 |
| HellaSwag-TR | 1.554 | 47,4 % | 58,0 % | 60,5 % | 68,3 % | +2,4, p = 0,005 |
| PIQA-TR | 1.838 | 62,2 % | 69,5 % | 73,2 % | 69,0 % | +3,7, p < 0,001 |
| GSM8K-TR | 400 | 55,5 % | 64,8 % | 61,5 % | 68,2 % | −3,2, p = 0,09 |
| Test de herramientas en turco | 160 | 36,9 % | 69,4 % | 67,5 % | 43,8 % | −1,9, p = 0,61 |
| Test de habilidades (parte verificable) | 159 | 54 | 98 | 99 | 103 | 10 ganados, 9 perdidos, p = 1,0 |

Notas del autor: ARC, HellaSwag, PIQA y GSM8K son las versiones turcas de BİLGEM y los números no son comparables con mediciones realizadas de otra forma. El test de herramientas (160 ítems) fue escrito para este proyecto y cubre peticiones completas, dos llamadas, peticiones que no requieren herramienta, respuestas tras resultado de herramienta y peticiones con valor ausente donde lo correcto es preguntar. El test de habilidades consta de 329 preguntas fijadas antes de existir la v0.2, de las cuales 159 son verificables por programa. Kıvılcım es merterbak/Kivilcim-Bilge-9B-Instruct-TR, revisión `18219d3c`, otro ajuste del mismo modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B, en bf16 requeriría aproximadamente 18 GB de VRAM, y en cuantización 4-bit NF4 alrededor de 5-6 GB; el autor evaluó en Kaggle T4 con 4-bit NF4.
- GPU recomendadas: no especificadas por el autor. La evaluación se realizó en Kaggle T4 (16 GB), lo que indica que cabe en GPUs de gama media con cuantización 4-bit.
- Cabe en GPU de consumo: sí, con cuantización 4-bit o mediante los GGUF Q4_K_M y Q8_0; no hay datos oficiales para bf16 en GPUs de consumo.
- Opciones de despliegue: transformers (con `device_map="auto"` y `torch_dtype=torch.bfloat16`), llama.cpp con los GGUF (requiere una build del 12 de diciembre de 2026 o posterior que conozca el tokenizador Bilge; la release v1.1.1 no lo soporta), y text-generation-inference según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Tool test | Licencia |
|---|---|---|---|---|---|---|---|---|
| Sezgi-Bilge-9B-Instruct-TR v0.3 | 9B | No disponible | 69,3 % | 60,5 % | 73,2 % | 61,5 % | 67,5 % | bilge-community-1.0 |
| Kıvılcım-Bilge-9B-Instruct-TR | 9B | No disponible | 69,4 % | 68,3 % | 69,0 % | 68,2 % | 43,8 % | No disponible |
| Bilge-9B-base | 9B | No disponible | 52,4 % | 47,4 % | 62,2 % | 55,5 % | 36,9 % | No disponible |

Sezgi v0.3 supera claramente a Kıvılcım en tool calling (67,5 % frente a 43,8 %) y en PIQA-TR, empatan en ARC-TR y queda por detrás en HellaSwag-TR y GSM8K-TR. Todos los datos provienen de la misma configuración de evaluación del autor (Kaggle T4, 4-bit NF4, greedy).

## Limitaciones y advertencias

- Inventa valores no proporcionados por el usuario en lugar de preguntar: en el test de herramientas solo pregunta en 14 de 50 peticiones con valor ausente. Nunca debe ejecutarse una llamada con efectos reales (pagos, reservas) sin confirmación humana.
- Aritmética de múltiples pasos frecuentemente incorrecta (GSM8K-TR 61,5 %).
- Repeticiones en respuestas largas hasta alcanzar el límite de longitud: 20 de 400 respuestas en GSM8K y 9 de 329 en el test de habilidades.
- Sesgo de opción en HellaSwag: elige la opción A en el 51 % de los ítems, más a menudo de lo que A es correcta.
- Los tests de evaluación ya no son independientes: los datos de preferencia se construyeron tras analizar errores en esos tests, aunque ninguna pregunta de test entró en el entrenamiento.
- Puede producir texto incorrecto, sesgado o inseguro; no debe usarse como única base para decisiones legales, médicas, financieras, de contratación o educativas. Las afirmaciones políticas e históricas no son autoritativas.
- Uso comercial sujeto a la licencia comunitaria Bilge 1.0; consultar los términos en el enlace oficial.
- Penalización de repetición distinta de 1.0 degrada el turco del modelo según las pruebas del autor.
- Los GGUF requieren una build reciente de llama.cpp (12 de diciembre de 2026 o posterior); la release v1.1.1 no reconoce el tokenizador Bilge.
- Cobertura lingüística limitada al turco; no se declaran capacidades en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullahdogan/Sezgi-Bilge-9B-Instruct-TR
- GGUF (Q8_0 y Q4_K_M): https://huggingface.co/abdullahdogan/Sezgi-Bilge-9B-Instruct-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio de código: https://github.com/AbdullahProgrammerX/bilge-9b-instruct-tr
- Registro de investigación (inglés): https://github.com/AbdullahProgrammerX/bilge-9b-instruct-tr/blob/main/docs/RESEARCH_LOG.md
- Registro de investigación (turco): https://github.com/AbdullahProgrammerX/bilge-9b-instruct-tr/blob/main/docs/tr/ARASTIRMA_GUNLUGU.md
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo comparable Kıvılcım: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
