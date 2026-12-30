# flintglass/PrismNumPy-4B-GGUF

## Resumen

PrismNumPy-4B-GGUF es la distribucion en formato GGUF del adaptador PEFT LoRA PrismNumPy-4B (Wave 59), desarrollado por flintglass y afinado sobre Qwen/Qwen3.5-4B. Se trata de un modelo denso de 4.205.751.296 parametros especializado en computacion cientifica con NumPy y SciPy: genera rutinas Python vectorizadas y se evalua mediante ejecucion en vivo frente a baterias de pruebas visibles y ocultas de exactitud numerica, broadcasting, dtypes y casos limite.

El objetivo del modelo es resolver un fallo recurrente de los LLM generalistas en codigo cientifico: producir bucles no vectorizados, errores de broadcasting o problemas de precision numerica. Segun la model card, el afinado eleva el Pass@1 en el conjunto `hard_test` (n=500) del 14,00 % al 32,40 % (+18,40 puntos) respecto al modelo base identico, y reduce la longitud media de salida un 22,7 % (de 1076,8 a 831,9 tokens).

La publicacion es relevante por su combinacion de licencia Apache-2.0 en todo el pipeline (modelo base, adaptador, corpus sintetico y pesos cuantizados) y por ofrecer el adaptador en un unico archivo GGUF Q4_K_M de 2,55 GB, desplegable en llama.cpp u Ollama con 8192 tokens de contexto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune LoRA de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo, 2,55 GB) |
| Idiomas soportados | No disponibles declarados en los metadatos del Hub; el modelo base Qwen/Qwen3.5-4B es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,7 GB |
| Dataset de entrenamiento | flintglass/PrismNumPy-Hard-Corpus |
| Seleccion de checkpoint | Solo validacion (`best_epoch=2`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4,2 mil millones de parametros, y se ajusta mediante un adaptador PEFT LoRA publicado por separado en `flintglass/PrismNumPy-4B`. La distribucion GGUF del repositorio actual contiene los pesos fusionados y cuantizados en Q4_K_M (2,55 GB). No se declaran en la model card innovaciones de arquitectura propia: el trabajo diferencial esta en los datos y en el protocolo de verificacion, no en el diseño de la red.

El corpus de entrenamiento es `flintglass/PrismNumPy-Hard-Corpus`, un conjunto sintetico generado con `google/gemma-4-26b-a4b-it` (Apache-2.0) y filtrado mediante ejecucion real con arneses de NumPy y SciPy. Cada solucion se valida frente a baterias de pruebas de exactitud numerica, broadcasting, dtypes y casos limite, tanto visibles como ocultas y adversariales. La model card declara explicitamente que las rutinas son autocontenidas y vectorizadas, sin entrada/salida a disco, bindings de GPU ni librerias de ploteo externas. El numero exacto de tokens de entrenamiento, la composicion porcentual del dataset y el uso de RLHF o DPO no estan disponibles. La seleccion del checkpoint se hizo estrictamente por validacion, con `best_epoch=2`.

## Capacidades

- Generacion de codigo Python cientifico con enfasis en vectorizacion NumPy y SciPy.
- Resolucion de problemas numericos: broadcasting, dtypes, estabilidad numerica y casos limite.
- Redaccion mas concisa que el modelo base en esta tarea: 831,9 tokens medios frente a 1076,8 del base identico.
- Modo conversacional (tag `conversational` en el Hub) heredado del modelo base.
- Compatibilidad con endpoints inference (`endpoints_compatible`) y con llama.cpp y Ollama.
- Multilingue heredado del modelo base Qwen/Qwen3.5-4B, aunque la model card no declara idiomas ni evalua calidad fuera de instrucciones en ingles.
- No se declaran capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito; aunque el modelo base pueda disponer de algunas, no hay evidencia proporcionada sobre su comportamiento tras el afinado.

## Casos de uso

- Generacion de codigo numerico en notebooks y pipelines de analisis: el modelo puede transformar descripciones de operaciones (medias moviles, normalizacion por lotes, correlaciones parciales) en funciones NumPy/SciPy vectorizadas sin bucles Python, que es precisamente la tarea sobre la que se valido.
- Migracion de codigo lento a versiones vectorizadas: dada una funcion con bucles anidados, el modelo reescribe la logica con operaciones sobre ejes y broadcasting; la verificacion por ejecucion del corpus lo hace adecuado para este tipo de refactor controlado.
- Generacion de pruebas unitarias numericas: puede proponer casos de prueba que cubren dtypes, formas y casos limite, aprovechando su exposicion a baterias de tests visibles y ocultas.
- Asistentes de documentacion tecnica para librerias cientificas: explica y ejemplifica funciones de NumPy y SciPy con ejemplos ejecutables, y puede integrarse en un servidor `llama-server` con 8192 tokens de contexto.
- Preprocesado de datos tabulares en entornos con recursos limitados: un archivo Q4_K_M de 2,55 GB permite ejecutar el modelo en un portatil o en un contenedor pequeno para tareas auxiliares de limpieza, normalizacion y transformacion.
- Evaluacion comparativa de code generation numerica en investigacion: su protocolo de verificacion publico (Pass@1 visible/oculto sobre n=500) sirve como referencia reproducible para estudiar tecnicas de filtrado por ejecucion.
- Prototipado de funciones de algebra lineal y estadistica en entornos docentes: el modelo sugiere implementaciones alternativas con `numpy.linalg` o `scipy.stats` y permite al alumno comparar precision y coste.

## Benchmarks y rendimiento

Resultados del conjunto `hard_test` (n=500) publicados en la model card, con base y modelo afinado evaluados bajo el mismo protocolo.

| Modelo | All-NumPy+SciPy Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00 % | 99,2 % | 89,8 % | 77,0 % | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40 % | 99,6 % | 88,0 % | 66,4 % | 948,1 |
| Qwen3.5-27B (qwen/qwen3.5-27b) | 51,60 % | 82,4 % | 64,8 % | 51,6 % | 1292,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00 % | 58,8 % | 53,2 % | 43,0 % | 1785,7 |
| Qwen3.5-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00 % | 75,4 % | 54,4 % | 41,0 % | 1433,1 |
| flintglass/PrismNumPy-4B (4B denso) | 32,40 % | 83,8 % | 44,2 % | 32,4 % | 831,9 |
| Qwen/Qwen3.5-4B (base identico) | 14,00 % | 73,2 % | 22,4 % | 14,0 % | 1076,8 |

Resumen del checkpoint afinado frente al base identico: Pass@1 global de 14,00 % a 32,40 % (+18,40 puntos), tasa visible de 22,4 % a 44,2 %, tasa oculta de 14,0 % a 32,4 %, tokens medios de 1076,8 a 831,9 (-22,7 %) y hygiene de 73,2 % a 83,8 %. No se publican datos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo Q4_K_M ocupa 2,55 GB; con la KV cache para 8192 tokens conviene reservar aproximadamente entre 3,5 y 4 GB de memoria total en GPU, cifra estimada y no publicada por el autor.
- GPU recomendadas para produccion: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores. No requiere A100 ni H100, aunque funcionara en ellas con baja utilizacion.
- CABE en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM en cuantizacion Q4_K_M; tambien puede ejecutarse en CPU mediante llama.cpp u Ollama, aunque latencia y throughput no se han publicado.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismNumPy-4B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismNumPy-4B-GGUF:Q4_K_M`). TGI y vLLM no se han declarado ni verificado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNumPy-4B-GGUF | 4,2 B denso | No disponible (ejemplo con 8192) | 32,40 % | Apache-2.0 | GGUF en llama.cpp y Ollama |
| Qwen/Qwen3.5-4B (base) | 4,2 B denso | Segun modelo base | 14,00 % | Segun modelo base | Hub, varios formatos |
| Qwen3.5-27B | 27 B (no declarado) | Segun modelo base | 51,60 % | Segun modelo base | Hub |
| DeepSeek-V3.2 | No disponible | No disponible | 66,40 % | No disponible | Hub |
| Gemma-4-31B-IT | No disponible | No disponible | 77,00 % | No disponible | Hub |

La comparativa se limita a la tarea cubierta por la model card (generacion de rutinas NumPy/SciPy verificadas por ejecucion). Ningun modelo comparable en el rango de 4 mil millones de parametros aparece evaluado en la informacion disponible; los competidores listados son de 27 B, 31 B y 120 B y superan al modelo en Pass@1 absoluto, mientras que PrismNumPy-4B se acerca al nivel de Qwen3.5-35B-A3B (41,00 %) con un decimo del tamano y una longitud media de salida menor que todos los competidores (831,9 tokens). Los datos de parametros, contexto y licencia de los modelos de la tabla no estan disponibles en la informacion proporcionada salvo lo indicado.

## Limitaciones y advertencias

- Alcance restringido al dominio: las rutinas evaluadas son autocontenidas y vectorizadas, sin entrada/salida a disco, bindings de GPU ni librerias de ploteo; no hay evidencia de rendimiento en codigo que use pandas, PyTorch, Dask o matplotlib.
- Datos sinteticos: el corpus se genero con Gemma-4-26b-a4b-it y se filtro por ejecucion; la distribucion de tareas puede no reflejar codigo cientifico real y los sesgos del generador pueden transferirse.
- Tasa de exito moderada: Pass@1 del 32,40 % implica que aproximadamente dos de cada tres soluciones no pasan la bateria completa, por lo que el modelo no es fiable como generador autonomo sin verificacion por ejecucion.
- Riesgo de alucinacion en API de NumPy y SciPy: el modelo puede invocar funciones con firmas o parametros inexistentes en versiones concretas de las librerias; no se documenta versiones de NumPy ni SciPy empleadas en el arnes.
- Idiomas: los metadatos no declaran idiomas; el afinado se hizo sobre instrucciones en ingles presumiblemente y no hay evaluacion en castellano.
- Contexto: la longitud de contexto real no se declara; el ejemplo de arranque limita a 8192 tokens.
- Uso comercial: licencia Apache-2.0 en modelo, adaptador, corpus y pesos cuantizados, sin restricciones adicionales conocidas; aun asi, la licencia del modelo base Qwen/Qwen3.5-4B no se detalla en la informacion disponible y conviene verificarla antes de produccion.
- Hygiene del 83,8 %: el 16,2 % restante corresponde a salidas con problemas de formato o adherencia, lo que afecta a su uso directo en pipelines sin validacion posterior.
- Sin historial: el repositorio tiene 0 descargas y 0 likes y se creo en la misma fecha de consulta, por lo que no existe evidencia externa de calidad ni mantenimiento.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismNumPy-4B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismNumPy-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
