# fazinahamed/Qwen4-35B-A3B-M4-Air-MSC

## Resumen

Qwen4-35B-A3B-M4-Air-MSC es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario fazinahamed, diseñada específicamente para ejecutarse en un MacBook Air con chip M4 y 16 GB de memoria unificada. El modelo emplea una arquitectura Mixture of Experts (MoE) con 56.376.690.560 parámetros totales según los metadatos del Hub, de los cuales el modelo base activa aproximadamente 3.000 millones por token (denominación A3B).

La innovación principal de esta edición es la estrategia "Mosaic" (MSC): los pesos principales se cuantizan a UD-IQ1_M (10,83 GB) y se complementan con una tabla de búsqueda de mayor precisión en Q8_0 (21,76 GB) que se lee desde el SSD bajo demanda. Esto permite cargar el modelo en 16 GB de memoria unificada manteniendo una calidad cercana a la cuantización Q8_0 de referencia, con una ventana de contexto declarada de 131.072 tokens y un backend llama.cpp con Metal.

El modelo es relevante porque demuestra que es viable ejecutar un MoE de 56.000 millones de parámetros en hardware de consumo con memoria limitada, sacrificando velocidad de acceso a pesos (lecturas desde SSD) a cambio de mantener la precisión. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (denominación A3B del modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Pesos principales UD-IQ1_M; tabla de búsqueda Q8_0; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 32,6 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantización no los detalla.

La innovación técnica de esta edición es el esquema Mosaic (MSC): en lugar de cuantizar todos los pesos a baja precisión, se separan los pesos principales en UD-IQ1_M (10,83 GB) y una tabla de búsqueda en Q8_0 (21,76 GB) que el runtime de llama.cpp con Metal lee desde el SSD cuando es necesario. El autor indica que esta configuración ahorra 862 MB respecto a la edición para RTX 3060 y que ambas variantes respondieron correctamente las mismas 17 de 20 preguntas de su test corto. Se menciona también el uso de imatrix para la cuantización y de decodificación especulativa con dos tokens de borrador en una prueba de recuperación a contexto largo.

## Capacidades

- Generación de texto conversacional en un único turno o multi-turno, con ventana de contexto de 131.072 tokens.
- Razonamiento aritmético y resolución de problemas matemáticos sencillos (el autor reporta aciertos en operaciones como 57 × 23, factoriales, ecuaciones lineales y conversiones de unidades).
- Extracción de información estructurada, como valores de campos en objetos JSON o elementos de listas.
- Operaciones básicas de cadenas y evaluación de expresiones Python simples, aunque con errores documentados en inversión de cadenas y en el operador `^`.
- Conocimiento factual de tipo enciclopédico y traducción de palabras aisladas.
- Conversación con modo de pensamiento desactivable (el autor ejecuta las pruebas con thinking deshabilitado).
- No se documentan capacidades de visión, audio, tool calling ni uso como agente en la información disponible.

## Casos de uso

- Generación de texto en local en un MacBook Air M4 de 16 GB: el modelo está optimizado para este hardware concreto, leyendo la tabla de búsqueda desde SSD, lo que permite disponer de un MoE de 56.000 millones de parámetros sin GPU dedicada.
- Asistente personal conversacional con contexto largo: la ventana de 131.072 tokens permite mantener conversaciones extensas o procesar documentos medianos, aunque el autor solo ha verificado recuperación de códigos explícitos en registros sintéticos, no comprensión global de documentos.
- Extracción de campos en flujos de datos: el modelo resolvió correctamente tareas de extracción de valores de JSON y de listas, por lo que puede emplearse en pipelines ligeros de normalización de datos en local.
- Prototipado y pruebas de concepto sin coste de API: al ser Apache 2.0 y ejecutarse en hardware de consumo, es adecuado para experimentar con un MoE grande antes de escalar a infraestructura.
- Evaluación de técnicas de cuantización extrema: investigadores interesados en IQ1_M, tablas de búsqueda en Q8_0 y decodificación especulativa pueden reproducir los tests incluidos en el repositorio (`evaluation.json`, `runtime/quality_gpu.py`).
- Tareas de preguntas y respuestas cortas con formato estricto: el test del autor exige respuestas solo con el valor, y el modelo cumple en 17 de 20 casos, lo que lo hace utilizable en escenarios de respuesta concisa.
- No se recomienda para generación de código en producción ni para tareas que requieran inversión exacta de cadenas, dado que el autor documenta fallos en esos casos.

## Benchmarks y rendimiento

El autor publica un test propio de 20 preguntas de respuesta corta, comparando esta edición con la cuantización Q8_0 de referencia (Unsloth Q8_0) en CPU AVX2, con decodificación greedy, semilla 1, límite de 24 tokens y pensamiento desactivado.

| Test corto (20 preguntas) | Correctas | Misma respuesta que Q8_0 |
|---|---:|---:|
| Q8_0 (referencia) | 18/20 | Referencia |
| M4 Air MSC (esta edición) | 17/20 | 16/20 |
| RTX 3060 MSC | 17/20 | 16/20 |
| RTX 3060 MSC con MTP | 17/20 | 16/20 |

Discrepancias documentadas: en `Python 10 ^ 6`, Q8_0 devuelve 12 (XOR) y MSC devuelve 1000000; en la inversión de `mosaic`, ambos fallan (`casaim` y `ciaosam`); en `print('lighthouse'[2:5])`, Q8_0 devuelve `ght` y MSC `gho`. En el factorial de 7, Q8_0 añade explicación y el scorer estricto lo rechaza. El autor señala que el test no mide recuperación en documentos largos, razonamiento extendido ni proyectos de código.

En una prueba previa con IQ1_M sobre 130.583 tokens de registros sintéticos, el modelo recuperó 3 de 3 códigos de seis dígitos situados al 4 %, 50 % y 96 % del texto, ejecutada en una NVIDIA A10 con tabla IQ4_NL y borrador de dos tokens. El autor advierte que esta prueba mide recuperación de valores explícitos y no comprensión global ni rendimiento en M4 MacBook Air.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el modelo está diseñado para 16 GB de memoria unificada en un MacBook Air M4; el repo ocupa 32,6 GB en disco (10,83 GB de pesos principales y 21,76 GB de tabla de búsqueda).
- GPU recomendadas: Apple M4 (MacBook Air de 16 GB) como objetivo principal; el autor publica una edición separada para RTX 3060.
- Cabe en consumer GPU: sí, en el MacBook Air M4 de 16 GB mediante la estrategia Mosaic con lectura desde SSD; la edición RTX 3060 está pensada para GPUs de 12 GB.
- Opciones de despliegue: llama.cpp con backend Metal (incluido en el repositorio, con `run.sh` y `run.sh check`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño implica penalización por lecturas de la tabla Q8_0 desde SSD, pero el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-M4-Air-MSC (esta edición) | 56,38 B totales / ~3 B activos | 131.072 | Apache 2.0 | GGUF, 32,6 GB |
| Qwen4-35B-A3B (modelo base) | 56,38 B totales / ~3 B activos | no disponible | Apache 2.0 | Pesos originales en el Hub de Qwen |
| Qwen4-35B-A3B-RTX3060-MSC | 56,38 B totales / ~3 B activos | 131.072 | Apache 2.0 | GGUF, edición para RTX 3060 |
| Qwen4-35B-A3B en Q8_0 (Unsloth) | 56,38 B totales / ~3 B activos | 131.072 | Apache 2.0 | GGUF de alta precisión, referencia del test |

La diferencia entre las tres cuantizaciones del mismo modelo base es la estrategia de precisión y el hardware objetivo: Q8_0 prioriza calidad, la edición RTX 3060 usa UD-IQ2_XXS como punto de partida y la edición M4 Air usa UD-IQ1_M con tabla Q8_0. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización UD-IQ1_M de los pesos principales introduce errores observables: el modelo falla al invertir la cadena `mosaic` y evalúa mal `10 ^ 6` en Python (devuelve 1000000 en lugar de 12).
- El autor recomienda ejecutar los fragmentos de código antes de confiar en ellos, lo que indica riesgo de alucinación en tareas de programación.
- El test de calidad publicado consta solo de 20 preguntas de respuesta corta; no mide recuperación en documentos largos, razonamiento extendido ni proyectos de código.
- La prueba de recuperación a 128K se realizó con una sola semilla, en una NVIDIA A10 con tabla IQ4_NL, y no valida el rendimiento en M4 MacBook Air.
- El rendimiento depende de lecturas desde SSD de la tabla Q8_0; en discos lentos o con poca memoria disponible la latencia puede degradarse, aunque no se publican cifras.
- No se documentan los idiomas soportados por el modelo base en esta ficha.
- El modelo está pensado para generación de texto de un solo usuario; no hay evidencia de soporte para cargas concurrentes ni para tool calling o uso como agente.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad de la cuantización IQ1_M deben tenerse en cuenta antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-M4-Air-MSC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición para RTX 3060: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-RTX3060-MSC
- Resultados de evaluación del autor: `./evaluation.json` (en el repositorio del modelo)
- Script de evaluación: `./runtime/quality_gpu.py` (en el repositorio del modelo)
