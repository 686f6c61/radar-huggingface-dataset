# kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF es una conversión cuantizada en formato GGUF del modelo NemoChonk Nano 95B A7B Uncensored, un modelo de mezcla de expertos (MoE) desarrollado originalmente por Mistral y editado de forma experimental por AtomicChat. Esta versión concreta, publicada por kingjones777, aplica cuantización ROCmFP4 y MXFP4 optimizada para hardware AMD, en concreto para el Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151) con 128 GiB de memoria unificada, y está pensada para ejecutarse con el runtime Super Roc 0.26.6 o superior.

El modelo cuenta con 98.492.739.727 parámetros totales según los metadatos del Hub, con un esquema MoE que activa aproximadamente 7B parámetros por token (de ahí la nomenclatura A7B). El paquete GGUF ocupa 49,70 GiB repartidos en dos ficheros y el repositorio completo suma 53,4 GB. La receta incluida configura una ventana de contexto de 65.536 tokens, con modo de razonamiento de bajo esfuerzo y ajustes de velocidad medidos en el propio model card.

La relevancia de esta ficha reside en que documenta un caso poco habitual: un modelo MoE de gran tamaño ejecutado localmente en un APU AMD con memoria unificada, con decodificación especulativa mediante un bloque de predicción multi-token embebido (sin modelo draft separado) y velocidades de generación de 79,0 tok/s. Es, además, una conversión que no sigue el estándar GGUF al uso: requiere un lector específico (Super Roc) porque emplea el tipo ROCmFP4 101, algo que los lectores GGUF genéricos pueden rechazar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con bloque de predicción multi-token embebido |
| Parametros totales | 98.492.739.727 |
| Parametros activos | Aproximadamente 7B (denominación A7B) |
| Longitud de contexto | 65.536 tokens (según la receta incluida) |
| Tipos de cuantizacion | Q4_ROCMFP4_FAST y MXFP4 (tipo 101 de ROCmFP4); conserva pesos de mayor precisión donde aplica |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF dividido en dos partes (44.412.962.112 bytes + 8.953.957.568 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de tipo transformer con 98.492.739.727 parámetros totales y aproximadamente 7B activos por token. El model card no detalla el número de expertos, la dimensión de las capas ni la composición del dataset de entrenamiento original, por lo que esos datos deben considerarse no disponibles. La innovación técnica más destacable de esta conversión es la incorporación del bloque de predicción multi-token (multi-token prediction) procedente del modelo base de Mistral: el GGUF de origen de AtomicChat lo omitía y kingjones777 lo ha añadido desde el modelo Mistral original, lo que permite decodificación especulativa sin necesidad de un modelo draft externo.

En cuanto al proceso de conversión, se aplica cuantización ROCmFP4 y MXFP4, preservando los pesos de mayor precisión del modelo original donde corresponde. La receta (`superroc-recipe.json`) fija el contexto en 65.536 tokens, el nivel de esfuerzo de razonamiento en "low" y los ajustes de velocidad medidos. Las peticiones greedy utilizan drafting con el preset suministrado; las peticiones con muestreo usan decodificación estándar en la build probada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo chat, con soporte de razonamiento (modo thinking, controlable mediante el parámetro `reasoning_effort`).
- Razonamiento multi-paso y decodificación especulativa mediante el bloque de predicción multi-token embebido.
- Capacidad de resolución de problemas aritméticos, lógicos y de cálculo temporal (verificado en las pruebas del autor).
- Generación de código en Python y consultas SQLite (verificado en las pruebas del autor).
- Generación y manipulación de JSON estructurado.
- Operaciones bit a bit y traducción (verificado en las pruebas del autor).
- Compatibilidad con API compatible con OpenAI a través de Super Roc (`/v1/chat/completions`).
- Modelo "uncensored" según la denominación de AtomicChat: la edición experimental reduce los filtros de rechazo, aunque el modelo puede seguir rechazando peticiones.
- No soporta visión: es un modelo solo de texto y no incluye proyector de imágenes.
- No hay información sobre soporte de tool calling o function calling nativo.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código Python y consultas SQLite en un entorno de desarrollo sin conexión, aprovechando la ventana de 65.536 tokens para incluir ficheros completos y contexto de repositorio en el prompt.
- Razonamiento matemático y lógico en local: con el modo de razonamiento activado y `reasoning_effort` configurable, es adecuado para resolver problemas aritméticos y de lógica en entornos con requisitos de privacidad, como análisis financiero o auditoría interna, donde los datos no pueden salir de la máquina.
- Generación de JSON estructurado para pipelines de datos: el modelo produce salidas JSON válidas, lo que permite integrarlo como extractor de entidades o generador de payloads en procesos ETL ejecutados en hardware AMD local.
- Chat conversacional multi-turno con contexto largo: la ventana de 65.536 tokens y la velocidad de prefill de 2.601-2.614 tok/s permiten mantener conversaciones extensas con documentos largos adjuntos en un servidor local compatible con OpenAI.
- Experimentación con modelos MoE de gran tamaño en hardware consumer: es un caso de uso en sí mismo para investigadores que quieran estudiar el comportamiento de un MoE de ~98B en un APU con 128 GiB de memoria unificada, con decodificación especulativa integrada.
- Traducción y tareas de procesamiento de texto en lote: la capacidad de traducción verificada y el throughput de generación (79 tok/s en modo greedy) lo hacen viable para procesar lotes de documentos en local sin depender de APIs externas.
- Evaluación de alineación y comportamiento de rechazo: al tratarse de una edición "uncensored", es útil para estudiar diferencias de comportamiento respecto al modelo base de Mistral, siempre con revisión humana de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en hardware concreto:

| Carga de trabajo | Mediana (tok/s) |
|---|---:|
| Prompt sin caché de 16.384 tokens | 2.614 |
| Prompt sin caché de 32.768 tokens | 2.601 |
| Razonamiento greedy en dos prompts de programación | 79,0 |
| Razonamiento con muestreo en los mismos prompts | 74,2 |

Medido en Linux con perfil de energía de rendimiento, Super Roc compilado con ROCm 10.2, una sesión y medianas de tres ejecuciones. La velocidad de prompt corresponde a prefill en frío sin drafting. Como referencia, el modelo NemoChonk Nano original mide 2.639 tok/s de prompt y 79,5 tok/s de generación con los mismos ajustes. La primera versión del paquete, en perfil de energía equilibrado y sin esos ajustes, midió 1.831 y 1.817 tok/s en prompts de 2.048 y 8.192 tokens, y 44,36 tok/s de generación. El autor también probó nueve comprobaciones cortas (aritmética, cálculo temporal, lógica, JSON, Python, SQLite, traducción y operación bit a bit) con y sin drafting, con respuestas idénticas en ambos modos; el propio autor advierte que este conjunto no establece precisión general ni mide comportamiento de rechazo.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 49,70 GiB, más memoria de runtime y contexto. En un Ryzen AI Max+ 395 con 128 GiB de memoria unificada hay margen suficiente para el contexto de 65.536 tokens.
- GPU recomendadas: el model card solo documenta pruebas en AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay información sobre GPUs consumer discretas; el formato ROCmFP4 está orientado a hardware AMD y requiere Super Roc 0.26.6 o superior, que ejecuta NemoChonk, GGUF divididos y el tipo ROCmFP4 101. Los lectores GGUF genéricos pueden rechazar estos pesos.
- Opciones de despliegue: Super Roc 0.26.6 o posterior (servidor compatible con OpenAI mediante `superroc serve`), con la receta incluida (`--recipe auto`, `--cache-disk off`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.601-2.614 tok/s en prompts de 16K-32K tokens; generación de 79,0 tok/s en modo greedy y 74,2 tok/s con muestreo, en una única sesión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF (este) | 98,5B totales / ~7B activos | 65.536 tokens | 2.614 tok/s prefill (16K), 79,0 tok/s generación en Ryzen AI Max+ 395 | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, requiere Super Roc |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / A7B (según nomenclatura) | No disponible | 2.639 tok/s prefill, 79,5 tok/s generación en el mismo hardware | No disponible | Modelo base de Mistral en Hugging Face |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 95B / A7B | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, sin bloque de predicción multi-token |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no hay datos de benchmarks ni de otros modelos MoE comparables en la información disponible. La diferencia principal entre las tres versiones es la inclusión del bloque de predicción multi-token (presente en el modelo de Mistral y en esta conversión, ausente en el GGUF de AtomicChat) y el formato de cuantización específico para AMD.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información sobre sesgos en la documentación disponible; al ser una edición "uncensored", es previsible una menor moderación de contenidos, pero no se documenta su alcance.
- Riesgo de alucinación: el autor advierte explícitamente de que el modelo puede dar respuestas incorrectas; las nueve comprobaciones realizadas no establecen precisión general.
- Limitaciones de contexto o idioma: la receta fija 65.536 tokens de contexto; no hay información sobre idiomas soportados ni sobre el rendimiento fuera del inglés.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license incluye condiciones comerciales y excepciones que deben leerse antes de desplegar o redistribuir; hay que conservar la licencia junto a los pesos.
- Compatibilidad: requiere Super Roc 0.26.6 o superior; los lectores GGUF genéricos pueden rechazar los pesos por el tipo ROCmFP4 101. El GGUF está dividido en dos partes que deben mantenerse en la misma carpeta y verificarse con SHA256SUMS.
- Solo texto: no acepta entradas de imagen ni incluye proyector de visión.
- Comportamiento "uncensored": la denominación es de AtomicChat para su modificación experimental; el modelo puede seguir rechazando peticiones o generar material inseguro, por lo que hay que revisar las salidas antes de confiar en ellas.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y sin validación comunitaria.
- El razonamiento puede consumir tokens de salida antes de que aparezca la respuesta final, lo que afecta al presupuesto de `max_tokens`.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF
- Modelo base (GGUF de AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/blob/2d97c7fa3125be8cd9be881d815518bfcdbe8d71/LICENSE.md
- Repositorio Super Roc (releases): https://github.com/kingjones30/superroc/releases
