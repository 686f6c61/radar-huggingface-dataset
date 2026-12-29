# litert-community/Ministral-3-14B-Instruct-2512

## Resumen

Ministral-3-14B-Instruct-2512 en formato LiteRT-LM es una conversión cuantizada a int4 del modelo Ministral-3-14B-Instruct-2512 de Mistral AI, publicada por la comunidad litert-community para ejecutarse con LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivos. El modelo original es un transformer de 14 000 millones de parámetros con capacidad de visión, pero esta conversión conserva únicamente la modalidad de texto y recorta la ventana de contexto a 4 032 tokens frente a los 256k del original.

Su relevancia radica en que permite ejecutar un modelo de 14B en el GPU de un Mac con Apple silicon (validado en un Apple M5 Max con 64 GB) con un archivo de 6,85 GB (variante light) y un consumo de hasta 8,9 GB de memoria, alcanzando 601 tokens/s de lectura de prompt y 67,9 tokens/s de generación en la prueba publicada. Está pensado para preguntas cortas y textos de pocas páginas, no para casos que requieran contexto largo.

La ficha se publicó el 24 de diciembre de 2026 y la última actualización es del 29 de diciembre de 2026; el repo acumula 104 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-14B-Instruct-2512; no se detalla en la model card) |
| Parametros totales | 14B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4 032 tokens (recortada respecto a los 256k del modelo original) |
| Tipos de cuantizacion | int4 (dos variantes: int4_light de 6,85 GB e int4 de 7,90 GB) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | litertlm (LiteRT-LM) |
| Tamano del repo | 14,8 GB |
| Libreria | litert-lm |
| Runtime minimo | LiteRT-LM 0.20.0 |
| Capacidades declaradas | vision: false, audio: false, thinking: false |
| Backends | gpu (por defecto gpu) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) del modelo base; únicamente indica que se trata de una cuantización a int4 de `mistralai/Ministral-3-14B-Instruct-2512` y que el modelo base es un transformer de 14B con soporte de visión. Esta conversión elimina la parte de imagen y reduce el contexto a 4 032 tokens.

La innovación principal de esta publicación no está en el modelo sino en el runtime: LiteRT-LM de Google ejecuta el archivo `.litertlm` en el GPU de Apple silicon, con backend GPU por defecto y un manifiesto (schema 0.1.6) que declara las variantes, la longitud de contexto y la versión mínima del runtime. La variante *light* es la recomendada; la variante int4 anterior (7,90 GB) se mantiene por compatibilidad.

## Capacidades

- Generación de texto y respuesta a instrucciones en formato chat con mensajes de sistema, usuario y asistente.
- Conversaciones multi-turno mediante `create_conversation` y `send_message_stream` en la API de Python.
- Extracción y manipulación de información en textos cortos (fechas, resúmenes, reescritura, copia de cadenas de dígitos).
- Capacidad multilingüe declarada para 11 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Prompt de sistema por defecto de Mistral AI (aprox. 540 de los 4 032 tokens) que instruye al modelo a usar herramientas para hechos dudosos o a decir que no los tiene.
- Sin capacidad de visión, audio ni modo de razonamiento extendido (thinking declarado como false).
- No se documenta soporte de tool calling ni de agentes en esta conversión.

## Casos de uso

- Extracción de entidades y fechas en documentos cortos: el modelo responde correctamente a prompts de extracción tipo "Extract the dates from..." en ventanas de hasta 4 032 tokens, adecuado para correos, contratos breves o notas.
- Resumen de cartas y textos de pocas páginas: la ventana de 4 032 tokens cubre documentos de 1-3 páginas; el ejemplo de la model card usa `--prompt "Summarize this letter." < letter.txt`, lo que lo hace útil en pipelines locales de clasificación y resumen.
- Asistentes locales en Mac con Apple silicon: la variante light se ejecuta en el GPU de un Apple M5 Max con 64 GB y unos 8,9 GB de memoria, lo que permite asistentes de escritorio sin conexión con respuestas a 67,9 tokens/s.
- Chat multi-turno conversacional en Python: la API expone conversaciones con mensajes de sistema y streaming, adecuada para prototipos de chat en el escritorio con contexto acotado.
- Traducción y reescritura multilingüe de textos cortos: el modelo declara soporte para 11 idiomas y la model card muestra ejemplos de responder "Now the same in French", útil para tareas de traducción de párrafos.
- Automatización de tareas locales de procesamiento de texto desde línea de comandos: la integración con `litert-lm run --from-huggingface-repo` y `uv` permite ejecutar prompts sobre archivos desde scripts sin levantar un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente publica una prueba de velocidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Lectura de prompt | 601 tokens/s | Prompt de 1 024 tokens, contexto 4 032, Apple M5 Max 64 GB, LiteRT-LM 0.21.0 |
| Generación | 67,9 tokens/s | Respuesta de 256 tokens, decoding greedy (token más probable) |
| Memoria pico | hasta 8,9 GB | Misma prueba |
| Pruebas funcionales | 8 preguntas cortas correctas, chat de 3 preguntas correcto, copia de número de 48 dígitos en 57 prompts largos | macOS 27.3.1, LiteRT-LM 0.20.0, 0.20.1 y 0.21.0 |

## Requisitos de hardware

- VRAM/memoria estimada: hasta 8,9 GB en la prueba publicada con la variante int4_light; el archivo pesa 6,85 GB y el runtime puede generar una caché de 6,8 GB en disco (unos 14 GB de disco en total, reducible a solo la descarga con `--cache no`).
- GPU recomendada según la model card: Apple M5 Max con 64 GB (único dispositivo validado).
- Cabe en GPU de consumo: no hay confirmación en modelos consumer; la model card indica explícitamente que no se probó en Macs con menos memoria ni con otro chip, ni en CPU de Mac, GPU Linux, Windows, teléfonos ni iPads. Para dispositivos más modestos recomienda los modelos 8B y 3B de la misma familia.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior vía CLI (`litert-lm run --from-huggingface-repo=...`) o API Python (`litert_lm.Engine`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 601 tokens/s de prefill y 67,9 tokens/s de decoding en el hardware validado, con decoding greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512 (base, Mistral AI) | 14B | 256k (según la model card) | Pesos originales; licencia no detallada en la información disponible | Hugging Face: mistralai/Ministral-3-14B-Instruct-2512 |
| Esta conversión (litert-community) | 14B | 4 032 | `.litertlm` int4; Apache 2.0 | Hugging Face: litert-community/Ministral-3-14B-Instruct-2512 |
| Ministral-3-8B-Instruct-2512 (litert-community) | 8B | no disponible | LiteRT-LM; licencia no detallada | Hugging Face: litert-community/Ministral-3-8B-Instruct-2512 |
| Ministral-3-3B-Instruct-2512 (litert-community) | 3B | no disponible | LiteRT-LM; licencia no detallada | Hugging Face: litert-community/Ministral-3-3B-Instruct-2512 |

No hay datos de benchmarks comparativos en la información disponible, por lo que la comparación se limita a parámetros, contexto y formato.

## Limitaciones y advertencias

- Contexto muy recortado: 4 032 tokens frente a los 256k del modelo base, lo que invalida el uso en tareas de contexto largo (RAG extenso, resúmenes de libros, bases de código).
- Sin capacidad de visión: la componente de imagen del modelo original fue eliminada en esta conversión.
- Sin modo thinking: la model card declara `thinking: false`, por lo que no hay razonamiento extendido.
- Hardware validado muy limitado: solo se probó en un Apple M5 Max con 64 GB y macOS 27.3.1; no hay validación en otros chips, sistemas operativos o dispositivos.
- Riesgo de alucinación: el prompt de sistema por defecto de Mistral AI recomienda usar herramientas para hechos dudosos o admitir no tenerlos, pero sin tool calling documentado en esta conversión esa salvaguarda puede no estar operativa.
- Licencia Apache 2.0 en la model card, pero conviene verificar las restricciones del modelo base de Mistral AI antes de uso comercial en producción.
- Requiere LiteRT-LM 0.20.0 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El modelo base es de Mistral AI y esta conversión es obra de la comunidad (litert-community); no cuenta con soporte oficial de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ministral-3-14B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Variante 8B: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Variante 3B: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
- Documentación de uv (gestor de ejecución usado en los ejemplos): https://docs.astral.sh/uv/
