# goldnode/gemma-4-E4B-it-gnde-GGUF

## Resumen

Gemma 4 E4B-it es un modelo de lenguaje de la familia Gemma 4 de Google, en su variante instruct (it) y con tamaño efectivo de 4B. Sobre él, el usuario goldnode publica esta colección de cuantizaciones GGUF denominada gnde (Gemma Node), pensada para ejecutar el modelo en GPUs de consumo de 4 GB y 6 GB manteniendo una fidelidad al modelo original superior a la de las cuantizaciones estándar del mismo nombre.

La propuesta diferencial no es un fine-tune, sino una selección de formatos de cuantización guiada por medición (matriz de importancia propia, imatrix) para cada tamaño de tarjeta gráfica. Según la model card, el archivo `IQ3_XXS` (3,33 GB) conserva el mismo siguiente token que el original en el 90,5 % de los casos frente al 81,3 % de un `IQ3_XXS` estándar de 4,01 GB, y el `Q4_K_M` (5,31 GB) alcanza el 97,4 % frente al 92,7 % del estándar.

Es relevante ahora porque permite desplegar un modelo conversacional de la familia Gemma 4 en hardware modesto (desde 4 GB de VRAM o incluso solo CPU) con GGUF, compatible con llama.cpp, Ollama, LM Studio y otros runners, y con licencia Apache 2.0. El repo suma 2.566 descargas y fue actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 (pesos completos segun metadatos del Hub; la nomenclatura E4B indica tamaño efectivo de 4B) |
| Parametros activos | no disponible (no se indica que sea MoE; la variante MoE de la familia es 26B-A4B) |
| Longitud de contexto | no disponible para el modelo base; las mediciones de la model card se realizan con contexto de 8k tokens |
| Tipos de cuantizacion | GGUF: IQ3_XXS y Q4_K_M (cuantizaciones gnde, con matriz de importancia propia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (terminos de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, una variante instruct de la familia Gemma 4 con tamaño efectivo de 4B y 7.518.069.290 parámetros en los pesos completos según los metadatos del Hub. La información disponible no detalla la arquitectura interna (número de capas, atención, etc.), los datos de entrenamiento ni si hubo RLHF o DPO; únicamente se indica que es un modelo conversacional de generación de texto.

La innovación técnica de este repositorio está en el proceso de cuantización: cada archivo se genera desde los pesos completos en precisión original eligiendo los formatos de cuantización por medición para ese modelo y ese tamaño, en lugar de aplicar reglas fijas estándar. Se emplea una matriz de importancia (`gemma-4-E4B-it-gnde.imatrix.gguf`) construida a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). La fidelidad se evalúa con divergencia KL media y coincidencia del siguiente token frente al modelo a precisión completa, sobre 120 conversaciones propias del modelo con ventanas de 512 tokens.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones en su variante instruct (`-it`).
- Ejecución local en GGUF mediante llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos sin GPU: con el archivo `IQ3_XXS` el modelo rinde unos 11 tokens por segundo en un Intel i7-10700K de 8 núcleos (8 hilos), suficiente para un chat interactivo en escritorio.
- Despliegue en tarjetas de 4 GB: el `IQ3_XXS` ocupa 2,7 GB de VRAM a contexto de 8k y alcanza 133 tokens por segundo en una RTX 5060 Ti, dejando margen para el escritorio.
- Despliegue en tarjetas de 6-8 GB: el `Q4_K_M` ocupa 4,0 GB de VRAM a 8k de contexto y genera 92 tokens por segundo en RTX 5060 Ti, con una fidelidad del 97,4 % en coincidencia de siguiente token frente al original.
- Prototipado y evaluación de aplicaciones LLM en portátiles: al ser GGUF, se integra en flujos con Ollama (`ollama run hf.co/goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`) o llama-server sin infraestructura dedicada.
- Inferencia en entornos con presupuesto de memoria ajustado: la comparativa de la model card muestra que el `IQ3_XXS` gnde es 0,7 GB menor que el `IQ3_XXS` estándar y aun así más fiel al original, útil cuando el limite de VRAM es estricto.
- Selección automática de variante por hardware en pipelines de despliegue: la model card ofrece una guía por tamaño de GPU (4 GB, 6 GB, 8 GB, etc.) que permite elegir el archivo adecuado según la tarjeta disponible.
- Chat conversacional con contexto de 8k tokens en local: las mediciones de memoria y velocidad están hechas a esa ventana, por lo que es un escenario validado directamente por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica métricas de fidelidad de cuantización y de velocidad de inferencia:

| Metrica | gnde IQ3_XXS | IQ3_XXS estandar | gnde Q4_K_M | Q4_K_M estandar |
|---|---|---|---|---|
| Tamano del archivo | 3,33 GB | 4,01 GB | 5,31 GB | 5,33 GB |
| Divergencia KL media | 0,082 | 0,310 | 0,0066 | 0,052 |
| Mismo siguiente token que el original | 90,5 % | 81,3 % | 97,4 % | 92,7 % |
| Tokens/s sin GPU (i7-10700K, 8 hilos) | 11 | no disponible | 8 | no disponible |
| Tokens/s en GPU (RTX 5060 Ti) | 133 | no disponible | 92 | no disponible |
| VRAM a contexto 8k | 2,7 GB (tensrun 2,8) | no disponible | 4,0 GB (tensrun 4,2) | no disponible |

Las métricas de fidelidad se midieron frente al modelo a precisión completa sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens; los archivos estándar se generaron desde los mismos pesos con la misma matriz.

## Requisitos de hardware

- VRAM estimada: 2,7 GB con `IQ3_XXS` a 8k de contexto (2,8 GB en tensrun); 4,0 GB con `Q4_K_M` a 8k de contexto (4,2 GB en tensrun).
- GPU recomendadas según la model card: 4 GB para `IQ3_XXS`; 6 GB u 8 GB para `Q4_K_M`. Cada archivo deja aproximadamente 1 GB libre para el escritorio a 8k de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB (con `IQ3_XXS`) y de 6-8 GB (con `Q4_K_M`). Las mediciones de velocidad se hicieron en una RTX 5060 Ti.
- También funciona solo con CPU: 8 tokens/s con `Q4_K_M` y 11 tokens/s con `IQ3_XXS` en un Intel i7-10700K con 8 hilos.
- Opciones de despliegue: llama.cpp (`llama-server -hf goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`), LM Studio, tensrun (`tensrun chat -m goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M --download`) y cualquier programa que lea GGUF.
- Latencia y throughput: los datos publicados son de generación de respuesta en llama.cpp en Linux; no se publican cifras de latencia de primer token (TTFT).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | VRAM a 8k | Fidelidad (mismo siguiente token) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-E4B-it-gnde-GGUF (este) | 7.518.069.290 (E4B) | GGUF gnde (IQ3_XXS, Q4_K_M) | 2,7 GB / 4,0 GB | 90,5 % / 97,4 % | Apache 2.0 | Hugging Face (goldnode) |
| google/gemma-4-E4B-it | 7.518.069.290 (E4B) | pesos completos (precisión original) | no disponible | referencia (100 %) | Apache 2.0 | Hugging Face (google) |
| gemma-4-E2B-it-gnde-GGUF | no disponible | GGUF gnde (Q4_K_S, Q4_K_M) | no disponible | no disponible | Apache 2.0 | Hugging Face (goldnode); el autor indica que E2B es más rápido pero menos capaz |
| gemma-4-12B-it-gnde-GGUF | no disponible | GGUF gnde (Q3_K_M, Q4_K_M) | no disponible | no disponible | Apache 2.0 | Hugging Face (goldnode); requiere 8-10 GB de GPU |
| gemma-4-26B-A4B-it-gnde-GGUF (MoE) | no disponible | GGUF gnde (IQ3_XXS, IQ4_XS, Q4_K_M) | no disponible | no disponible | Apache 2.0 | Hugging Face (goldnode); requiere 12-24 GB de GPU |

## Limitaciones y advertencias

- Las cuantizaciones gnde no son fine-tunes: el comportamiento del modelo, incluidas las salvaguardas y los sesgos introducidos por Google, es el del modelo original.
- Riesgo de alucinación: no se publican tasas de alucinación; al ser un modelo de 4B, el riesgo típico en razonamiento y hechos es mayor que en modelos de mayor tamaño.
- La fidelidad no es del 100 %: con `IQ3_XXS` el 9,5 % de los tokens siguientes difieren del modelo original; con `Q4_K_M`, el 2,6 %.
- Algunos programas seleccionan `Q4_K_M` por defecto si no se especifica etiqueta; en una tarjeta de 4 GB hay que pedir explícitamente `:IQ3_XXS`.
- No se indica la longitud de contexto máxima del modelo base; las mediciones de VRAM y velocidad son a 8k de contexto y no se garantizan más allá de esa ventana.
- Los idiomas soportados no están documentados en la información disponible, por lo que no se puede garantizar cobertura multilingüe.
- La licencia Apache 2.0 citada remite a los términos de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license); conviene revisar dichos términos antes de uso comercial.
- La matriz de importancia se construyó con un extracto de WikiText-103 (licencia CC BY-SA 4.0); esta atribución debe mantenerse.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K), solo métricas de fidelidad y velocidad; falta evidencia de rendimiento en tareas concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Términos y licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio tensrun: https://github.com/goldnode/tensrun
- Variante gnde de Gemma 4 E2B: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Variante gnde de Gemma 4 12B: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Variante gnde de Gemma 4 26B-A4B: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
