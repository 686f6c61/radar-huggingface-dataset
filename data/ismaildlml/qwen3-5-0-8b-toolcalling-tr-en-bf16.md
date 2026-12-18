# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-BF16

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-BF16 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ismaildlml en Hugging Face. El modelo está especializado en tool calling y function calling bilingüe turco-inglés, y se distribuye en precisión BF16 con el adaptador LoRA ya fusionado en los pesos, de modo que puede cargarse directamente con Transformers sin pasos adicionales.

El problema que aborda es el bajo rendimiento del modelo base en turco para la selección y generación de llamadas a herramientas: según la model card, la precisión en BFCL turco pasa del 25,60 % al 66,80 % tras el ajuste. Con 752.393.024 parámetros (aproximadamente 0,8B), el modelo está pensado para entornos con recursos limitados, como GPU de gama media o consumer, y para investigación en function calling multilingüe.

Su relevancia radica en que demuestra que un ajuste LoRA de rango 16 con apenas 2.080 ejemplos puede mejorar de forma sustancial el comportamiento de tool calling en un idioma de recursos medios como el turco, manteniendo además mejoras en inglés y en tareas de seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag del Hub indica `qwen3_5_text`; no se detalla en la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); la model card reporta evaluaciones en INT8 y W4W8 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | no disponible en los metadatos del Hub; la model card indica que los pesos originales de Qwen son Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base; el tag del Hub `qwen3_5_text` sugiere que se trata de un modelo de texto de la familia Qwen 3.5, pero no se especifican capas, tipo de atención ni mecanismos de atención lineal o decodificación especulativa. Lo que sí se documenta es el proceso de ajuste: un LoRA de rango 16 entrenado sobre 2.080 ejemplos (1.633 únicos), con un 70 % de los datos en turco, combinando datos sintéticos bilingües con tres fuentes públicas: `bilalabic/turkish-tool-calling` (CC BY 4.0), `Dbmaxwell/turkish-function-calling` (MIT) y el subconjunto de function calling de `NousResearch/hermes-function-calling-v1` (Apache-2.0), todas filtradas y remuestreadas.

El adaptador LoRA se fusiona en los pesos para producir el checkpoint BF16. La model card también menciona dos checkpoints adicionales en la misma colección (INT8 y W4W8), lo que indica que el autor evaluó el impacto de la cuantización en el rendimiento de tool calling. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de llamadas a herramientas (tool calling) y function calling en turco e inglés, con selección de herramienta y generación de argumentos.
- Manejo de dominios nuevos de herramientas: en la prueba "New domains" el modelo alcanza el 98,33 % en inglés y el 77,22 % en turco.
- Comprensión de pares de comandos y prohibiciones en turco (por ejemplo, distinguir `iptal et` de `iptal etme`), con una tasa de llamadas no deseadas del 43,50 % sobre 200 prohibiciones.
- Seguimiento de instrucciones (IFEval: 57,86 % en BF16).
- Razonamiento matemático básico (GSM8K: 53,30 % en BF16).
- Comprensión lectora y respuesta a preguntas en turco e inglés (XQuAD F1: 35,57 en turco y 70,22 en inglés).
- Capacidad de desactivar el modo de razonamiento mediante el parámetro `enable_thinking=False` en la plantilla de chat.
- No se documentan capacidades de visión, audio ni agentes multi-paso autónomos más allá del tool calling.

## Casos de uso

- Asistentes de atención al cliente en turco: el modelo puede interpretar peticiones como cancelar un pedido y emitir la llamada a la herramienta correspondiente con los argumentos validados, aprovechando la mejora del 25,60 % al 66,80 % en BFCL turco frente al modelo base.
- Automatización de back-office con function calling en inglés: con un 82,80 % en BFCL inglés y un 94,80 % en uso mixto de herramientas, es adecuado para pipelines internos que invocan APIs de gestión de pedidos, reservas o consultas.
- Integración en agentes conversacionales multilingües: el soporte simultáneo de turco e inglés permite atender usuarios en ambos idiomas con un único modelo de 0,8B desplegado en una GPU pequeña.
- Prototipado e investigación en tool calling: el checkpoint sirve como referencia reproducible para estudiar el efecto de LoRA, cuantización INT8/W4W8 y datos sintéticos en el rendimiento de function calling.
- Filtrado y enrutado de comandos en aplicaciones de voz o chat: el modelo puede clasificar si una frase contiene una intención ejecutable y qué herramienta corresponde, aunque requiere validación adicional por su tasa de llamadas no deseadas.
- Evaluación de despliegues en hardware limitado: con 1.443 MiB residentes en una NVIDIA L4 y 22,62 tokens/s en decodificación con batch 1, es viable para entornos de borde o servidores de gama media.
- Generación de datos sintéticos de function calling: al estar ajustado en turco e inglés, puede usarse para ampliar datasets de entrenamiento de otros modelos, siempre que se respeten las licencias de las fuentes.

## Benchmarks y rendimiento

Resultados de tool calling (porcentaje, salvo la última fila, donde menor es mejor):

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Uso mixto de herramientas · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Uso mixto de herramientas · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| Dominios nuevos · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| Dominios nuevos · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Pares de comandos · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Llamadas no deseadas · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |

Resultados de lenguaje y razonamiento:

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| TurBLiMP · gramática | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matemáticas | 51,10 | 53,30 | 51,55 | 30,33 |

Notas de la model card: BFCL y las pruebas mixtas cubren 250 ejemplos por idioma; BFCL verifica herramienta y argumentos con evaluación local. El test de pares turcos convierte un comando en prohibición y solo pasa si ambas respuestas son correctas. La fila de llamadas no deseadas cuenta llamadas sobre 200 prohibiciones. Algunas pruebas informaron la selección de checkpoint. BF16 se evaluó con el adaptador adjunto antes de fusionar, INT8 directamente y W4W8 expandiendo los pesos a BF16. En una comprobación separada de 64 casos, el cargador empaquetado W4W8 cambió tres salidas sin alterar ningún juicio de corrección.

Rendimiento de inferencia en NVIDIA L4:

| Batch × tokens de entrada | MiB residentes | MiB pico | Primer token (ms) | Decodificación (tokens/s) |
|---|---:|---:|---:|---:|
| 1 × 128 | 1.443,22 | 1.481,52 | 76,00 | 22,62 |
| 8 × 512 | 1.443,25 | 2.100,39 | 388,18 | 174,23 |

El throughput de decodificación es el total del batch y las cifras de memoria corresponden a este checkpoint y runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,44 GiB residentes en BF16 según las mediciones en NVIDIA L4 (1.443,22 MiB), con picos de 1,48 GiB para batch 1 × 128 y 2,10 GiB para batch 8 × 512.
- GPU recomendadas: NVIDIA L4 (mediciones oficiales); cualquier GPU con soporte BF16 y al menos 2-3 GB de VRAM libre debería ser suficiente.
- Cabe en GPU consumer: sí, por el tamaño del modelo (752 millones de parámetros en BF16, unos 1,5 GB de pesos).
- Opciones de despliegue: Transformers 5.21.0 con Accelerate y una GPU CUDA compatible con BF16 (procedimiento documentado en la model card). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, aunque el formato safetensors es compatible con la mayoría de frameworks de inferencia.
- Latencia y throughput: en L4, 76 ms hasta el primer token y 22,62 tokens/s de decodificación con batch 1 × 128; 388,18 ms hasta el primer token y 174,23 tokens/s con batch 8 × 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-BF16 | 752.393.024 | no disponible | BFCL TR 66,80 % | no disponible en el Hub (base Apache-2.0) | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | BFCL TR 25,60 % | Apache-2.0 | Hugging Face |
| Checkpoints INT8 y W4W8 de la misma colección | 0,8B | no disponible | BFCL TR 66,80 % (INT8) y 60,40 % (W4W8) | no disponible | Hugging Face (colección del autor) |

No se dispone de datos de otros modelos comparables de 0,8B especializados en tool calling turco-inglés en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado mayoritariamente con datos sintéticos y de dos fuentes públicas, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: en tool calling, el modelo emitió llamadas no deseadas en 87 de 200 casos (43,50 %) en los que el usuario pedía explícitamente no ejecutar la acción; la model card recomienda confirmar la intención y validar los argumentos antes de ejecutar cualquier llamada.
- Limitaciones de contexto o idioma: solo se declaran turco e inglés; no se especifica la longitud de contexto soportada. El conocimiento en turco es bajo (TurkishMMLU 23,56 %), por lo que no es adecuado para tareas de conocimiento factual en ese idioma.
- Restricciones de licencia: la licencia del checkpoint no está indicada en los metadatos del Hub; la model card señala que los pesos originales de Qwen son Apache-2.0 y pide conservar los avisos upstream y revisar los términos de los datos fuente y sintéticos antes de redistribuir.
- Caveats para producción: la cuantización W4W8 degrada notablemente el rendimiento (BFCL TR 60,40 %, GSM8K 30,33 %); el cargador empaquetado W4W8 alteró tres salidas en una comprobación de 64 casos. Algunas pruebas de evaluación informaron la selección de checkpoint, lo que puede introducir sesgo en los resultados reportados. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión del modelo base usada en las comparativas: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Colección con los tres checkpoints (BF16, INT8, W4W8): https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
