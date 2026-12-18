# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 es un checkpoint derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario ismaildlml, orientado a tool calling y function calling bilingüe turco-inglés. Se trata de un ajuste fino mediante LoRA de rango 16 sobre el modelo base, seguido de la fusión del adaptador y una cuantización a 8 bits con bitsandbytes. El resultado es un modelo de 752.792.960 parámetros de pesos completos, con un repositorio de 1,0 GB en formato safetensors, que conserva la arquitectura qwen3_5_text del modelo original.

El modelo resuelve un problema concreto: mejorar la capacidad de invocar funciones y seleccionar herramientas en turco, un idioma con menos cobertura en los modelos generalistas. Según la model card, el ajuste eleva la puntuación BFCL en turco de 25,60% (modelo original) a 66,80% (BF16 e INT8), y en inglés de 64,40% a 82,80-83,20%. La versión INT8 mantiene la precisión del BF16 en BFCL turco con aproximadamente un tercio menos de memoria GPU residente, aunque con un coste notable en velocidad de decodificación.

Es relevante ahora porque demuestra un patrón práctico de especialización lingüística sobre modelos pequeños: adaptar un modelo de menos de 1.000 millones de parámetros a una tarea de tool calling en un idioma de recursos medios, y publicar tres variantes de cuantización (BF16, INT8, W4W8) con métricas comparativas locales. No obstante, el checkpoint es de investigación, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, familia Qwen3.5) |
| Parametros totales | 752.792.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (bitsandbytes); el autor publica tambien BF16 y W4W8 en la coleccion |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | no disponible en el Hub; el modelo base Qwen es Apache-2.0 |
| Formato de pesos | safetensors (8-bit, bitsandbytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y conserva su arquitectura de transformer denso (etiqueta qwen3_5_text). El ajuste se realizó con un LoRA de rango 16 sobre 2.080 ejemplos de entrenamiento (1.633 únicos, con un 70% en turco). Los datos combinan datos sintéticos bilingües con tres fuentes públicas: bilalabic/turkish-tool-calling (CC BY 4.0), Dbmaxwell/turkish-function-calling (MIT) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0), todas filtradas y remuestreadas.

Tras el entrenamiento se fusionó el adaptador en los pesos base y se cuantizó a 8 bits con bitsandbytes. La model card indica que el BF16 se evaluó con el adaptador adjunto antes de la fusión, el INT8 directamente y el W4W8 expandiendo los pesos a BF16. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO; tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Tool calling y function calling en turco e inglés, con selección de herramienta y generación de argumentos (evaluado con BFCL y pruebas mixtas de uso de herramientas).
- Generación de texto y razonamiento básico en ambos idiomas (evaluado con Belebele, XQuAD, TurBLiMP, TurkishMMLU, IFEval y GSM8K).
- Seguimiento de instrucciones (IFEval: 56,19% en INT8).
- Aritmética y resolución de problemas matemáticos sencillos (GSM8K: 51,55% en INT8).
- Comprensión lectora y respuesta a preguntas en turco e inglés (XQuAD F1: 34,47% TR y 69,90% EN en INT8).
- Plantilla de chat con soporte de herramientas (`apply_chat_template` con parámetro `tools`) y opción `enable_thinking=False` para desactivar el modo de razonamiento.
- Capacidad multilingüe limitada a los dos idiomas declarados; no se documenta visión, audio ni otras modalidades.

## Casos de uso

- Automatización de atención al cliente en turco: el modelo puede interpretar peticiones como "A42 numaralı siparişimi iptal et" y emitir una llamada estructurada a `cancel_order` con el argumento `order_id`. Es adecuado porque el ajuste eleva BFCL turco de 25,60% a 66,80%, aunque conviene validar la intención antes de ejecutar la llamada.
- Asistentes de voz o chat para mercados turcos: con 752 millones de parámetros y 970 MiB de memoria residente en INT8, cabe en GPUs modestas y puede desplegarse en edge o en servidores de bajo coste para flujos de atención transaccional.
- Agentes de múltiples pasos en inglés: la puntuación de 90,00% en "Mixed tool use · EN" (INT8) y 93,33% en "New domains · EN" lo hacen viable para orquestación de herramientas en dominios nuevos, siempre con validación de argumentos.
- Clasificación y enrutado de comandos en backends: el modelo puede decidir qué función invocar ante una frase del usuario y devolver JSON con parámetros, integrándose en pipelines de automatización de pedidos, reservas o consultas.
- Prototipado de investigación en PLN turco: útil para comparar cuantizaciones (BF16, INT8, W4W8) y medir el impacto de la cuantización en tareas de tool calling, con métricas reproducibles publicadas por el autor.
- Evaluación de robustez ante negaciones: el conjunto "Command pairs" (cambiar `iptal et` por `iptal etme`) permite estudiar cómo el modelo distingue órdenes de prohibiciones; el autor reporta 47,00% en INT8 frente a 53,00% en BF16, lo que lo convierte en banco de pruebas para mejorar el manejo de negaciones.
- Despliegue en entornos con memoria limitada: la versión INT8 usa 970,27 MiB residentes y 1.007,71 MiB de pico con batch 1 × 128 tokens en una NVIDIA L4, lo que permite servir el modelo en GPUs de 16 GB compartidas con otros procesos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, comparación local con el Qwen original):

| Tarea (%) | Original Qwen | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Mixed tool use · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Mixed tool use · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| New domains · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| New domains · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Command pairs · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Unwanted calls · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |
| TurBLiMP · gramática | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matemáticas | 51,10 | 53,30 | 51,55 | 30,33 |

Notas metodológicas de la model card: BFCL y las pruebas mixtas cubren 250 ejemplos por idioma; BFCL valida la herramienta seleccionada y sus argumentos con corrección local; las pruebas mixtas usan el prompt por defecto. El test de pares turcos exige que ambas respuestas (orden y prohibición) sean correctas, y la última fila cuenta llamadas no deseadas sobre 200 prohibiciones. Algunas pruebas informaron la selección del checkpoint, y una comprobación separada de 64 casos detectó que el cargador empaquetado W4W8 alteró tres salidas sin cambiar los juicios de corrección.

Rendimiento en NVIDIA L4:

| Batch × tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificación (tokens/s) |
|---|---:|---:|---:|---:|
| 1 × 128 | 970,27 | 1.007,71 | 201,28 | 6,49 |
| 8 × 512 | 970,30 | 1.628,51 | 550,96 | 49,33 |

La model card señala que la decodificación bajó de 22,62 a 6,49 tokens/s respecto al BF16 en la misma L4, y que la precisión en pares de comandos turcos cayó 6 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: unos 970 MiB residentes y 1.007,71 MiB de pico con batch 1 × 128 tokens en INT8 sobre NVIDIA L4; 1.628,51 MiB de pico con batch 8 × 512.
- GPU recomendadas: NVIDIA L4 (medido por el autor); cualquier GPU CUDA con capacidad BF16 y al menos 2 GB de VRAM libre para INT8.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: Transformers 5.21.0 con Accelerate y bitsandbytes 0.51.0 (probado por el autor). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint INT8.
- Latencia y throughput: primer token de 201,28 ms con batch 1 × 128 y 550,96 ms con batch 8 × 512; decodificación de 6,49 tokens/s (batch 1) y 49,33 tokens/s totales (batch 8) en L4. El autor advierte de una caída de 22,62 a 6,49 tokens/s frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (original) | 752,79 M | no disponible | BFCL TR 25,60% | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-ToolCalling-TR-EN (BF16) | 752,79 M | no disponible | BFCL TR 66,80% | no disponible (base Apache-2.0) | colección del autor |
| Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 | 752,79 M | no disponible | BFCL TR 66,80% | no disponible (base Apache-2.0) | Hugging Face |
| Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 | 752,79 M | no disponible | BFCL TR 60,40% | no disponible (base Apache-2.0) | colección del autor |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada; la comparación se limita a las tres variantes publicadas por el mismo autor y al modelo base.

## Limitaciones y advertencias

- La licencia del checkpoint no está declarada en el Hub; el modelo base Qwen es Apache-2.0, pero el autor pide conservar los avisos upstream y revisar los términos de los datos fuente y sintéticos antes de redistribuir. No se confirma permiso explícito para uso comercial del checkpoint.
- La cuantización INT8 degrada la precisión en varias tareas respecto a BF16: "Mixed tool use · TR" baja de 80,00% a 72,00%, "Command pairs · TR" de 53,00% a 47,00% y "New domains · TR" de 77,22% a 73,89%.
- "Unwanted calls · TR" empeora de 43,50% (BF16) a 49,00% (INT8), es decir, más llamadas no deseadas ante prohibiciones.
- La decodificación en L4 cae de 22,62 a 6,49 tokens/s con batch 1, lo que limita el uso interactivo en tiempo real.
- El conocimiento general en turco es bajo: TurkishMMLU de 23,22% en INT8, lo que sugiere un modelo poco fiable para preguntas factuales en ese idioma.
- El conjunto de entrenamiento es pequeño (2.080 ejemplos, 1.633 únicos) y mayoritariamente sintético, con riesgo de sobreajuste a los dominios cubiertos y de generalización limitada a herramientas nuevas.
- La model card advierte de que el ejemplo de inferencia solo imprime la respuesta: hay que confirmar la intención y validar los argumentos antes de ejecutar cualquier llamada.
- Algunas pruebas sirvieron para seleccionar el checkpoint, lo que puede introducir sesgo en las métricas reportadas.
- El cargador empaquetado W4W8 alteró tres salidas en una comprobación de 64 casos, aunque sin cambiar los juicios de corrección.
- Riesgo de alucinación en argumentos de funciones y en respuestas factuales no evaluado de forma específica; no hay datos sobre sesgos.
- No se documenta la longitud de contexto soportada ni el comportamiento en idiomas distintos de turco e inglés.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8
- Colección de los tres checkpoints: https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión del modelo base usada en la comparación: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
