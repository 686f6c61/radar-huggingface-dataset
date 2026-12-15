# kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 40B-A2.5B en formato ROCmFP4 GGUF es una cuantización de 4 bits del modelo base RecursiveSI/flint-v1.1, un modelo de mezcla de expertos (MoE) orientado a código y agentes con 39,8 mil millones de parámetros totales y aproximadamente 2,5 mil millones activos por token. Lo publica el usuario kingjones777 y está específicamente optimizado para ejecutarse en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", arquitectura gfx1151) mediante el motor de inferencia Super ROC, un runtime open source desarrollado por el mismo autor.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de casi 40B en un chip con memoria unificada de 128 GiB, algo inviable en GPUs de consumo convencionales. El archivo pesa 23,43 GB y combina expertos en ROCmFP4 (4,5 bits con doble escala) con embeddings, salida, atención y expertos compartidos en Q8_0. La licencia es Apache 2.0.

No obstante, el modelo presenta una restricción crítica: utiliza tipos de tensor ROCmFP4 (identificadores ≥ 100) y una arquitectura `flint` que llama.cpp estándar no reconoce, por lo que solo funciona con Super ROC 0.22.7 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo `flint`: 49 capas (14 de atención completa sin codificación posicional, 35 de ventana deslizante de 513 tokens con RoPE), attention sinks aprendidos en todas las capas, 256 expertos enrutados por sigmoide más un experto compartido sin puerta |
| Parámetros totales | 39.785.299.488 (~39,8B) |
| Parámetros activos | ~2,5B |
| Longitud de contexto | Hasta 65.536 tokens con `--context 65536` en Super ROC; 40.960 con la receta por defecto |
| Tipos de cuantización | ROCmFP4 (4,5 bits, doble escala) para expertos; Q8_0 para embeddings, salida, atención, capas 0-1 y expertos compartidos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (23,43 GB, sha256 `3312e974c20a5dfd43963ac40866db41e2ed50314f70808c1972ac5d940c87b1`) |

## Arquitectura y entrenamiento

El modelo base es RecursiveSI/flint-v1.1 (revisión `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`), que comparte arquitectura y base preentrenada con Flint 1.0 pero con un post-entrenamiento nuevo. La arquitectura `flint` combina 14 capas de atención completa sin codificación posicional con 35 capas de ventana deslizante de 513 tokens con RoPE, e incorpora attention sinks aprendidos en todas las capas. El componente MoE consta de 256 expertos enrutados mediante activación sigmoide y un experto compartido sin puerta.

La cuantización se realizó con la receta COHERENT-PAS del autor, la misma empleada en Flint 1.0. En una de las capas, los productos de los expertos enrutados alcanzan 1,2 millones, superando el rango F16 del camino de prompt ajustado (`--recipe tuned`); Super ROC 0.22.0 detecta esa llamada y la repite con un desplazamiento de escala mayor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (idéntica a la de Flint 1.0).
- Especialización declarada en código y agentes (etiquetas `coding`, `agent`).
- Soporte de tool calling / function calling.
- Razonamiento multi-paso orientado a tareas de agente.
- Decodificación especulativa mediante el borrador externo Flint-DFlash2-Q8_0.gguf (433.467.072 bytes), con verificación de cada token contra el modelo principal: las respuestas greedy son idénticas con y sin borrador (12 de 12 solicitudes).
- Prompt lookup (`--prompt-lookup`) para acelerar la generación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local sobre un Ryzen AI Max+ 395: el modelo puede atender peticiones de resumen, prosa y código con 2.500-2.800 tok/s de procesamiento de prompt y 70 tok/s de generación, suficiente para un flujo de trabajo interactivo sin depender de la nube.
- Agentes de programación con tool calling: la combinación de 256 expertos enrutados y ~2,5B activos permite ejecutar bucles de razonamiento multi-paso con llamadas a herramientas manteniendo un coste de cómputo bajo por token.
- Procesamiento de conversaciones largas: con contexto de hasta 65.536 tokens, el modelo puede mantener hilos de conversación extensos o analizar repositorios de código completos en una sola pasada.
- Despliegue en entornos con memoria unificada: al usar 23,43 GB de pesos y memoria unificada de 128 GiB, encaja en estaciones de trabajo con Strix Halo sin necesidad de GPU dedicada de gran VRAM.
- Aceleración mediante decodificación especulativa: en prompts de 832-1.884 tokens, el borrador DFlash2 eleva la generación de ~70 a ~83 tok/s (hasta un 36,2 % más rápido), útil para aplicaciones de baja latencia.
- Evaluación e investigación de cuantizaciones ROCmFP4: el archivo sirve como referencia reproducible para estudiar el impacto de cuantizar expertos MoE a 4,5 bits frente a mantener atención y embeddings en Q8_0.
- Servicio de inferencia con caché de prefijos: Super ROC reutiliza prefijos cacheados, adecuado para escenarios donde muchas consultas comparten un mismo system prompt largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad, medidos en un Ryzen AI Max+ 395 con ROCm 7.2.4, una solicitud a la vez, temperatura 0 y caché de prompt fría (release 0.22.7):

| Tokens de prompt | Prompt sin borrador (tok/s) | Prompt con DFlash2 (tok/s) | Generación sin borrador (tok/s) | Generación con DFlash2 (tok/s) |
|---:|---:|---:|---:|---:|
| 832-857 | 2.549 | 2.480 | 70,5 | 83,3 |
| 1.859-1.884 | 2.825 | 2.723 | 69,9 | 81,3 |
| 8.213-8.238 | 2.661 | 2.444 | 64,4 | 63,5 |
| 32.601-32.626 | 1.570 | 1.470 | 51,5 | 60,0 |

Con la receta por defecto (sin `--recipe tuned`, `--context 40960`), el borrador resulta más lento que el servicio sin borrador a partir de un prompt de 32K. Con la receta ajustada, el rango de variación con borrador va de un 7,6 % más lento (resumen tras 8K) a un 36,2 % más rápido (resumen tras 2K).

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 23,43 GB; se requiere memoria unificada o VRAM suficiente para cargarlo más el contexto (65.536 tokens configurados).
- GPU objetivo: AMD Ryzen AI Max+ 395 con iGPU gfx1151 (Strix Halo) y 128 GiB de memoria unificada; es el único hardware sobre el que se han medido las cifras publicadas.
- GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU consumer; además, los tipos ROCmFP4 y la arquitectura `flint` no están soportados por llama.cpp estándar.
- Opciones de despliegue: exclusivamente Super ROC (release 0.22.7 o superior) con `superroc serve llm`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.549-2.825 tok/s de procesamiento de prompt y 51,5-83,3 tok/s de generación según longitud de prompt y uso de borrador (ver tabla anterior).
- Borrador opcional: Flint-DFlash2-Q8_0.gguf (433.467.072 bytes) de incoai/Flint-DFlash2-GGUF, compatible con Super ROC 0.22.5 o superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 40B-A2.5B ROCmFP4 GGUF (esta ficha) | 39,8B totales / ~2,5B activos | Hasta 65.536 | 70,5-83,3 tok/s gen. en Strix Halo | Apache 2.0 | GGUF para Super ROC |
| Flint 1.0 40B-A2.5B ROCmFP4 GGUF (kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF) | 39,8B totales / ~2,5B activos | No disponible | No disponible | Apache 2.0 | GGUF para Super ROC |
| RecursiveSI/flint-v1.1 (modelo base) | 39,8B totales / ~2,5B activos | No disponible | No disponible | No disponible | Checkpoint original |

Los datos de rendimiento de Flint 1.0 y del modelo base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo usa tipos de tensor ROCmFP4 (≥ 100) y arquitectura `flint`, que llama.cpp estándar no reconoce; solo funciona con Super ROC 0.22.7 o superior.
- Versiones antiguas de Super ROC: las releases anteriores a 0.22.6 podían calcular mal parte de un prompt con `--recipe tuned` si otro programa usaba la GPU simultáneamente; las anteriores a 0.22.0 devuelven logits no finitos en algunos prompts largos con `--recipe tuned`.
- Desbordamiento F16: en una capa, los productos de los expertos enrutados alcanzan 1,2 millones, por encima del rango F16 del camino de prompt ajustado; requiere la detección y repetición con desplazamiento de escala de Super ROC 0.22.0 o posterior.
- Caché de prefijos: una continuación desde un prefijo cacheado no es bit-idéntica a un servicio en frío de la conversación completa; ambas respuestas son válidas, pero difieren por el redondeo. La repetición del mismo prompt sí es idéntica.
- Borrador DFlash2: sin `--recipe tuned` resulta más lento que el servicio sin borrador a partir de un prompt de 32K; debe usarse con la receta ajustada.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingüe.
- Sesgos y alucinación: no se ha publicado información sobre sesgos conocidos ni tasas de alucinación.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero las restricciones de runtime (dependencia de Super ROC) deben evaluarse en producción.
- Rendimiento medido en un único hardware: todas las cifras proceden de un Ryzen AI Max+ 395 con ROCm 7.2.4; no hay datos extrapolables a otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Build Flint 1.0: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Motor de inferencia Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
- Borrador DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
