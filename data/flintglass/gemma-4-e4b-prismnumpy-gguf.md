# flintglass/Gemma-4-E4B-PrismNumPy-GGUF

## Resumen

`flintglass/Gemma-4-E4B-PrismNumPy-GGUF` es la version cuantizada en GGUF del ajuste fino `flintglass/Gemma-4-E4B-PrismNumPy` (Wave 59), un modelo especializado en calculo cientifico con NumPy y SciPy a partir de `google/gemma-4-e4b-it`. Lo desarrolla el usuario de Hugging Face `flintglass` y se publica bajo licencia Apache-2.0, con un unico fichero de pesos `Q4_K_M` de 4,94 GB en un repositorio de 5,3 GB.

El modelo resuelve la generacion de codigo Python vectorizado con NumPy y SciPy, verificado mediante ejecucion real frente a baterias de pruebas visibles y ocultas de precision numerica, broadcasting, tipos de dato y casos extremos. Segun la model card, el ajuste eleva el Pass@1 en el conjunto `hard_test` (n=500) del 28,00% de la base al 41,20% (+13,20 puntos), y reduce la media de tokens de salida de 1669,6 a 871,8 (-47,8%).

Su relevancia actual es practica: demuestra que un ajuste fino con LoRA sobre un modelo de 4B efectivos puede igualar o superar en una tarea numerica acotada a modelos mucho mayores como Qwen3.6-35B-A3B (41,00%) o GPT-OSS-120B (43,00%) en el benchmark propio del autor, manteniendo el consumo de recursos dentro del rango de una GPU de consumo. Es un modelo recien publicado (30 de diciembre de 2026), con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de `google/gemma-4-e4b-it` con ajuste fino LoRA/PEFT (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (unico fichero publicado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-E4B-PrismNumPy-Q4_K_M.gguf`, 4,94 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, identificado por el autor como "Gemma 4 E4B" y descrito como de 4B efectivos, aunque los metadatos del Hub registran 7.463.013.674 parametros totales. Sobre esa base se aplica un ajuste fino con adaptador LoRA/PEFT publicado en `flintglass/Gemma-4-E4B-PrismNumPy`, del que esta version GGUF es la exportacion cuantizada. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni si la base emplea mecanismos MoE o lineales; consignar la fila de parametros activos como no disponible responde a esa ausencia de datos.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismNumPy-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` y verificado en vivo con arneses de ejecucion NumPy y SciPy. Cada solucion se ejecuto para comprobar su correccion frente a suites de pruebas numericas visibles y ocultas, adversarias en cuanto a exactitud numerica, broadcasting, dtype y casos extremos. La seleccion de checkpoint fue estricta sobre el conjunto de validacion (`best_epoch=2`). No se informa en la informacion disponible sobre uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Python vectorizado con NumPy y SciPy para computacion numerica sin E/S en disco, sin bindings a GPU y sin librerias de graficado externas.
- Escritura de rutinas numericas que respetan broadcasting, tipos de dato y casos extremos, con un estilo mas conciso que la base: media de 871,8 tokens de salida frente a 1669,6 en `google/gemma-4-e4b-it`.
- Modo conversacional (`conversational` en los metadatos del Hub) heredado de la base instruccion.
- Despliegue compatible con `llama.cpp` y Ollama mediante un unico fichero GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la base es multilingue, pero no hay datos declarados para esta variante).
- Tool calling, function calling, comportamiento agentico, vision, audio o modo razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado numerico asistido en cuadernos de investigacion: el modelo genera rutinas vectorizadas listas para ejecutar en entornos sin GPU, lo que evita iteraciones manuales de depuracion de broadcasting y dtype en operaciones con arreglos de varias dimensiones.
- Migracion de bucles Python a operaciones NumPy: dada una implementacion basada en bucles, el ajuste busca la formulacion vectorizada equivalente manteniendo el resultado numerico, funcion util en refactorizacion de codigo cientifico heredado.
- Implementacion de utiles de Algebra lineal y estadistica: calculo de normas, descomposiciones, regresiones o funciones de densidad a partir de SciPy, verificables frente a casos de prueba generados automaticamente.
- Generacion de codigo para pipelines de procesamiento de senales: filtrado, interpolacion, transformadas discretas y remuestreo con solo NumPy y SciPy, apropiado para servicios donde no se pueden instalar dependencias nativas pesadas.
- Construccion de conjuntos de pruebas numericas: el modelo puede redactar casos de prueba que cubran precision, valores limite e inestabilidad numerica, ya que su entrenamiento se baso en suites de verificacion ejecutadas.
- Asistente de codigo dentro de un editor con `llama-server -c 8192`: el GGUF `Q4_K_M` se carga en una unica GPU de consumo y responde en local, con una media de 871,8 tokens por solucion, para tareas de autocompletado y correccion de funciones numericas.
- Audicion de rendimiento basico de rutinas: el modelo puede proponer versiones alternativas de un calculo (por ejemplo, precomputar matrices o cambiar el orden de reduccion) para su evaluacion posterior con `timeit`, siempre que se valide el resultado numerico.

## Benchmarks y rendimiento

Resultados del conjunto `hard_test` (n=500) reportados por el autor en la model card. La comparacion es identica para la base y el modelo entrenado.

| Modelo | Pass@1 NumPy+SciPy | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| `flintglass/Gemma-4-E4B-PrismNumPy` (4B efectivos) | 41,20% | 82,8% | 53,8% | 41,2% | 871,8 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |
| Base identica (`google/gemma-4-e4b-it`) | 28,00% | 62,4% | 38,4% | 28,0% | 1669,6 |

Delta del ajuste frente a la base identica: +13,20 puntos de Pass@1, +15,4 puntos de pass visible, +13,2 puntos de pass oculto, +20,4 puntos de higiene y -47,8% de tokens de salida. El autor selecciono el checkpoint solo con validacion (`best_epoch=2`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 y 6 GB con `Q4_K_M` (fichero de 4,94 GB) mas la cache KV; el repositorio completo ocupa 5,3 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti/3070, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) con contexto de 8K segun el ejemplo de arranque.
- GPU de centro de datos: A100, H100 y L40S son sobredimensionadas para este modelo; utiles solo si se necesita servir muchas peticiones concurrentes.
- Despliegue: `llama-server -hf flintglass/Gemma-4-E4B-PrismNumPy-GGUF:Q4_K_M --port 8080 -c 8192`, `ollama run hf.co/flintglass/Gemma-4-E4B-PrismNumPy-GGUF:Q4_K_M`, o cualquier runtime compatible con GGUF (llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada; como referencia cualitativa, la media de 871,8 tokens de salida por solucion reduce coste y tiempo de generacion frente a los 1669,6 de la base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismNumPy-GGUF` | 7.463.013.674 totales (4B efectivos) | no disponible | 41,20% | Apache-2.0 | GGUF en HF |
| `google/gemma-4-e4b-it` (base) | igual que el ajuste | no disponible | 28,00% | no disponible en la informacion | HF |
| `qwen/qwen3.5-35b-a3b` | 35B (MoE, segun nombre) | no disponible | 41,00% | no disponible en la informacion | HF |
| `openai/gpt-oss-120b` | 120B (segun nombre) | no disponible | 43,00% | no disponible en la informacion | HF |
| `qwen/qwen3.5-27b` | 27B | no disponible | 51,60% | no disponible en la informacion | HF |
| `deepseek/deepseek-v3.2` | segun nombre, familia V3.2 | no disponible | 66,40% | no disponible en la informacion | HF |
| `google/gemma-4-31b-it` | 31B | no disponible | 77,00% | no disponible en la informacion | HF |

Contexto de la lectura: el ajuste de 4B efectivos iguala en Pass@1 a Qwen3.6-35B-A3B con un 47,8% menos de tokens generados y una higiene superior (82,8% frente a 75,4%), pero queda muy lejos de Gemma-4-31B-IT (77,00%) y DeepSeek-V3.2 (66,40%). Los datos de contexto y licencia de los modelos comparados no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Benchmark autoreferenciado: los resultados proceden del benchmark propio del autor y del corpus sintetico `flintglass/PrismNumPy-Hard-Corpus`, no de evaluaciones independientes; no hay validacion externa.
- Datos sinteticos: el corpus se genero con `google/gemma-4-26b-a4b-it`, por lo que el estilo de las soluciones esperadas y los casos de prueba pueden reflejar sesgos de ese generador.
- Alcance acotado: el ajuste booster rutinas NumPy y SciPy sin E/S en disco, sin bindings GPU y sin librerias de graficado; fuera de ese dominio el comportamiento deberia considerarse el de la base, no el del especialista.
- Pass@1 absoluto moderado: 41,20% significa que casi seis de cada diez soluciones fallan la verificacion ejecutada; en produccion es obligatorio ejecutar y validar la salida antes de usarla.
- Higiene del 82,8%: un 17,2% de las soluciones presentan problemas de higiene detectados por el arnes, lo que aconseja revision estatica y pruebas unitarias antes de integrar el codigo.
- Riesgo de alucinacion: como modelo generativo de codigo, puede inventar nombres de funciones o firmas de NumPy y SciPy plausibles pero inexistentes; hay que ejecutar siempre.
- Idiomas: no se declaran idiomas soportados para esta variante; el prompt ejemplo y el benchmark estan en ingles.
- Licencia: Apache-2.0 permitiria uso comercial, pero la model card no especifica terminos adicionales de las bases intermedias; conviene revisar los terminos de `google/gemma-4-e4b-it` antes de un despliegue comercial.
- Madurez: repositorio publicado el 30 de diciembre de 2026, con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni comunidad que lo respalde.
- Contexto: la longitud de contexto no esta documentada; el unico valor aparece en un ejemplo de arranque (`-c 8192`).

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismNumPy-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismNumPy
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Fichero de pesos: `Gemma-4-E4B-PrismNumPy-Q4_K_M.gguf` (4,94 GB) en el repositorio del modelo
- Referencias citadas en la model card: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/deepseek/deepseek-v3.2, https://huggingface.co/qwen/qwen3.5-27b, https://huggingface.co/openai/gpt-oss-120b, https://huggingface.co/qwen/qwen3.5-35b-a3b
- Otros enlaces (paper, blog, demo, repositorio de codigo): no disponibles en la informacion proporcionada
