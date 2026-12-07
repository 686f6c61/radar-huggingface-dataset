# Kuantum-ai1/TinyCode1.3-164M-Python-Instruct

## Resumen

TinyCode1.3-164M-Python-Instruct es un modelo de lenguaje de 164 millones de parámetros especializado en generar código Python a partir de instrucciones en lenguaje natural. Lo desarrolla el usuario Kuantum-ai1 y es la tercera iteración de la familia TinyCode, construida mediante fine-tuning del modelo TinyCode1.2-164M-Python-Instruct. Su propósito es responder a una petición con un único bloque de código Python delimitado por vallas, sin explicaciones adicionales.

El modelo parte de la arquitectura GPT-BigCode (la misma de la familia StarCoder) y se ha ajustado sobre 100 millones de tokens que combinan pares instrucción-código, código Python plano, pares concepto-programa y texto explicativo relacionado con programación. El resultado es un modelo extremadamente compacto pensado para entornos con recursos muy limitados, prototipado rápido y experimentación educativa más que para uso en producción.

Su relevancia actual radica en su tamaño reducido (1,5 GB de repositorio, cuantizaciones GGUF desde 126 MB) y su licencia BigCode OpenRAIL-M, que permite explorar generación de código Python en hardware de consumo. No obstante, sus propios resultados de evaluación (MBPP pass@1 del 14,0 %) sitúan su utilidad práctica en un ámbito muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BigCode (transformer decoder-only) |
| Parametros totales | 164.144.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q4_K_S, Q5_K_M, Q6_K, Q8_0; safetensors en fp16 |
| Idiomas soportados | en (inglés) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-BigCode, un transformer decoder-only con atención multi-cabeza estándar, heredada del modelo base TinyCode1.2-164M-Python-Instruct y, en última instancia, de la familia StarCoder. El contexto máximo es de 1024 tokens, lo que limita tanto las instrucciones como las respuestas generadas. El entrenamiento se realizó sobre 2 GPU NVIDIA T4 con DDP en precisión mixta fp16, longitud de secuencia 1024, batch de 32 000 tokens, LR pico de 3e-05 y schedule coseno, durante una época sobre 100 millones de tokens.

La composición del dataset de ajuste es la siguiente: 34,4 millones de tokens de pares instrucción-código (con la pérdida calculada solo sobre la respuesta, que es el bloque de código Python) procedentes de `iamtarun/python_code_instructions_18k_alpaca`, `nickrosh/Evol-Instruct-Code-80k-v1`, `bigcode/self-oss-instruct-sc2-exec-filter-50k`, `ise-uiuc/Magicoder-OSS-Instruct-75K`, `m-a-p/CodeFeedback-Filtered-Instruction` y `ise-uiuc/Magicoder-Evol-Instruct-110K`; 35,6 millones de tokens de Python plano de `jon-tow/starcoderdata-python-edu` para preservar la capacidad de completado; 20,0 millones de tokens de pares concepto-programa (peticiones tipo "Make me a tic tac toe game in Python" respondidas con un programa completo real); y 10,0 millones de tokens de texto explicativo sobre programación filtrado por palabras clave de `HuggingFaceTB/smollm-corpus` (cosmopedia-v2), `wikimedia/wikipedia` y `HuggingFaceFW/fineweb-edu`.

El pipeline de filtrado incluyó validación sintáctica con `ast.parse`, límites de longitud y de longitud de línea, comprobación de ratio alfabético, deduplicación exacta y eliminación de cualquier muestra que compartiera una línea normalizada (de 40 o más caracteres, excluyendo imports) con HumanEval, cualquier split de MBPP o MBPP+, o que contuviera una descripción de tarea MBPP (518 muestras candidatas eliminadas). Los datos empaquetados se reanalizaron tras la tokenización como comprobación final. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de código Python a partir de instrucciones en lenguaje natural, devolviendo un único bloque de código delimitado por vallas y deteniéndose con EOS.
- Completado de código Python plano (capacidad preservada mediante los 35,6 millones de tokens de Python de starcoderdata).
- Generación de programas completos para conceptos concretos (juegos, pequeñas aplicaciones, algoritmos clásicos) gracias a los pares concepto-programa del entrenamiento.
- Conocimiento de conceptos de programación en inglés, adquirido del texto explicativo filtrado.
- Formato de prompt específico con `### Instruction:` y `### Response:` más una valla de apertura ` ```python `, generado por `tokenizer.apply_chat_template`.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo agente.
- No tiene capacidades de visión ni audio.
- Monolingüe en inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Prototipado educativo de generación de código: el modelo sirve para demostrar el funcionamiento de un pipeline de instrucción-código en un portátil o en una GPU de consumo, dado su tamaño de 164 M de parámetros y cuantizaciones desde 126 MB.
- Generación de esqueletos de funciones Python: para peticiones sencillas y bien delimitadas (por ejemplo, una función que devuelva el n-ésimo número de Fibonacci), el modelo puede producir un bloque de código de partida que el desarrollador revisa y completa.
- Pruebas de infraestructura de inferencia: útil para validar despliegues con llama.cpp, Ollama o TGI en entornos de CI sin coste de GPU, gracias a sus ficheros GGUF y a la compatibilidad con text-generation-inference.
- Generación de pequeños programas de ejemplo: los pares concepto-programa del entrenamiento permiten pedir juegos simples o algoritmos clásicos y obtener un programa completo, útil para material docente o ejemplos de documentación.
- Completado de código en editores ligeros: con 1024 tokens de contexto puede asistir en la escritura de fragmentos cortos de Python dentro de un IDE, siempre con revisión humana.
- Experimentación con ajuste fino y cuantización: su reducido tamaño lo convierte en un banco de pruebas para estudiar técnicas de cuantización GGUF o de fine-tuning con DDP en 2 GPU T4.
- Filtrado y anotación de datos de código a pequeña escala: puede usarse como generador de candidatos en pipelines de aumento de datos, descartando después las salidas inválidas con `ast.parse`.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy para pass@1 (%), arnés idéntico para cada fila y máximo de 200 tokens nuevos. MBPP (500 problemas de test) es zero-shot con la tarea y el primer test en el prompt. MBPP pass@3 usa el estimador no sesgado de Chen et al. (2021) a partir de 5 completados muestreados por problema (temperatura 0,8, top_p 0,95). MBPP+ (378 problemas) se ejecuta con el arnés oficial de EvalPlus.

| Modelo | Params | MBPP pass@1 | MBPP pass@3 | MBPP+ (tests base) | MBPP+ (base + extra) |
|---|---|---|---|---|---|
| TinyCode1.2-164M-Python-Instruct (base) | 164M | 14,0 | 19,12 | 22,75 | 18,52 |
| TinyCode1.3-164M-Python-Instruct (plantilla instruct) | 164M | 14,0 | 19,12 | 21,69 | 17,72 |
| TinyCode1.3-164M-Python-Instruct (prompt crudo) | 164M | 13,4 | 17,96 | 22,75 | 18,52 |
| bigcode/tiny_starcoder_py | 164M | 4,8 | no disponible | no disponible | no disponible |

El autor indica que el ajuste instruct respecto al modelo base supone +0,00 en MBPP pass@1, +0,00 en pass@3 y -0,80 puntos absolutos en MBPP+. La fila de tiny_starcoder_py proviene de una ejecución anterior del mismo arnés; el resto de métricas no se midieron para ese modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 330 MB solo para pesos, más overhead de activaciones y KV cache; en Q4_0 (126 MB) o Q8_0 (195 MB) cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, GTX 1660) es suficiente; el entrenamiento se realizó en 2 NVIDIA T4, lo que da una idea del perfil de cómputo.
- Cabe en GPU de consumo y también en CPU: con cuantización Q4_0 el modelo ocupa 126 MB, por lo que puede ejecutarse en Raspberry Pi o en CPU sin GPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), así como text-generation-inference (el modelo está etiquetado como endpoints_compatible y text-generation-inference).
- Latencia y throughput: no se han publicado mediciones de latencia ni throughput en la información disponible. Dado el tamaño y el contexto de 1024 tokens, se espera una latencia muy baja en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCode1.3-164M-Python-Instruct | 164M | 1024 | 14,0 | bigcode-openrail-m | Hugging Face, GGUF |
| bigcode/tiny_starcoder_py | 164M | 1024 (heredado de StarCoder) | 4,8 | bigcode-openrail-m | Hugging Face |
| TinyCode1.2-164M-Python-Instruct | 164M | 1024 | 14,0 | bigcode-openrail-m | Hugging Face |

La comparativa se limita a los modelos de la misma familia y al modelo base de referencia citado por el autor. No se dispone de datos de benchmarks de otras alternativas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeño: el propio autor advierte de que comete errores frecuentes y no debe usarse como código de producción sin revisión.
- Solo responde con código Python, sin explicaciones; no es un asistente conversacional general.
- Contexto de 1024 tokens: las instrucciones o los programas largos no caben y se truncan; en la evaluación, los prompts de más de 1024 tokens cuentan como fallo.
- Monolingüe en inglés: no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación y de generar código sintácticamente válido pero funcionalmente incorrecto; el propio autor recomienda revisar todo el código generado.
- El ajuste instruct no mejora al modelo base en MBPP pass@1 ni pass@3 y empeora ligeramente en MBPP+ (-0,80 puntos), lo que sugiere que la ganancia del ajuste es de formato más que de capacidad.
- Varios datasets de entrenamiento son generados por LLM; el autor advierte de que debe comprobarse su licencia antes de un uso comercial.
- La licencia BigCode OpenRAIL-M impone restricciones de uso (cláusulas de uso aceptable) que deben revisarse antes de cualquier despliegue comercial.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1.3-164M-Python-Instruct
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode1.2-164M-Python-Instruct
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset nickrosh/Evol-Instruct-Code-80k-v1: https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset m-a-p/CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset ise-uiuc/Magicoder-Evol-Instruct-110K: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
- Arnés de evaluación EvalPlus: https://github.com/evalplus/evalplus
