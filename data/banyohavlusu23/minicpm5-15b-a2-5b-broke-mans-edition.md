# banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition

## Resumen

MiniCPM5-15B-A2.5B Broke-Man's Edition es una cuantización GGUF derivada del modelo base `openbmb/MiniCPM5-15B-A2.5B`, un transformer de tipo mixture-of-experts (MoE) de 15.000 millones de parámetros totales con 2.500 millones activos por token. La publica el usuario `banyohavlusu23` y su rasgo diferencial es que, en lugar de cuantizar a 2 bits todos los 160 expertos enrutados por capa (lo que degrada el razonamiento y rompe el tool calling), poda los expertos menos relevantes mediante REAP en cuatro dominios y reajusta el router y los expertos restantes para aproximar la salida de la capa completa en BF16.

El resultado son dos ficheros GGUF de 5,84 GB (128 de 160 expertos) y 4,67 GB (96 de 160 expertos), con expertos en IQ3_S y atención en Q5_K–Q8_0, que caben en 6–8 GB de RAM o VRAM y mantienen el modo de razonamiento nativo y el soporte de herramientas del modelo base. Es relevante ahora porque permite ejecutar un MoE de 15B con razonamiento y agentes en portátiles, Apple Silicon, GPUs de 6–8 GB y dispositivos móviles con `llama.cpp`, `Ollama` o `LM Studio`, a un coste de memoria muy inferior al de las cuantizaciones completas de 160 expertos.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El repositorio ocupa 10,5 GB y acumula 737 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 160 expertos enrutados por capa en el modelo base; 128 o 96 expertos tras poda REAP |
| Parametros totales | 9.563.197.984 (metadatos del Hub); el modelo base se denomina 15B-A2.5B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 32K (fichero de 5 GB) y 65K (fichero de 6 GB), segun memoria disponible |
| Tipos de cuantizacion | IQ3_S en expertos, Q5_K–Q8_0 en atención, matriz de importancia (imatrix) combinada de código y etiquetas think |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 160 expertos enrutados por capa con 2,5B de parámetros activos por token. Esta edición no reentrena el modelo desde cero: aplica una poda de expertos guiada por REAP (Router-weighted Expert Activation Pruning) sobre cuatro dominios, eliminando los expertos con menor contribución en cada capa, y después "cura" (heal) el router y los expertos supervivientes para que la salida de la capa podada se aproxime a la de la capa completa original en BF16. El presupuesto de bits liberado se reinvierte en cuantizar los expertos a IQ3_S y la atención a Q5_K–Q8_0, en lugar de bajar los 160 expertos a ~2 bits.

La matriz de importancia (imatrix) usada para la cuantización se construyó con datos de código y con las etiquetas think del modelo, de modo que se preservan las capacidades de razonamiento y de generación de código. El autor reporta una ablación controlada: un GGUF sin podar de 160 expertos (U160-CT, 5,97 GB) construido con la misma imatrix obtuvo 12/20 en el conjunto de desarrollo, frente a 16/20 del fichero podado de 128 expertos en IQ3_S (5,84 GB). No se detallan el número de tokens de entrenamiento del modelo base ni la composición completa del dataset, que corresponden a la model card de `openbmb/MiniCPM5-15B-A2.5B`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat nativa del modelo base.
- Razonamiento en modo thinking nativo, con campo `reasoning_content` y presupuesto de razonamiento configurable (`--reasoning-budget`).
- Generación de código, con cuantización guiada por imatrix de código para preservar esta capacidad.
- Tool calling y function calling compatibles con la API de OpenAI (`tools` / `tool_calls`), verificado en `llama-server` estándar.
- Uso en flujos agénticos y razonamiento multi-paso, apoyado en el modo thinking y el soporte de herramientas.
- Ejecución en CPU, Apple Silicon (memoria unificada) y compilaciones móviles de `llama.cpp`, gracias a los 2,5B de parámetros activos.
- Capacidades multimodales, de audio o de visión: no disponibles en esta ficha (el pipeline es text-generation).

## Casos de uso

- Asistente de código en portátil de 8 GB: cargar el fichero de 6 GB en `llama-server` con `-ngl 99 -c 32768 -fa on` permite autocompletado y explicación de código en inglés con razonamiento activado, sin depender de GPU de gama alta.
- Agente con tool calling en producción ligera: el soporte nativo de `tools`/`tool_calls` y el modo thinking permiten orquestar llamadas a APIs (búsqueda, cálculo, acceso a ficheros) en un servidor con 8 GB de VRAM.
- Despliegue en dispositivos móviles o Apple Silicon: con 2,5B activos por token y 4,67 GB de peso, el fichero de 5 GB cabe en memoria unificada y en compilaciones móviles de `llama.cpp` para asistentes offline.
- Atención al cliente o chat multi-turno en inglés: la ventana de 32K–65K y la plantilla de chat conversacional permiten mantener contexto de conversación largo en hardware modesto.
- Razonamiento con presupuesto controlado: el parámetro `--reasoning-budget 8192` acota el gasto de tokens de pensamiento, útil en pipelines donde el coste por consulta debe limitarse.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la poda de expertos frente a cuantizaciones completas de 160 expertos a 2 bits en tareas de código y razonamiento.
- Prototipado en CI/CD: al ejecutarse en CPU con `llama.cpp`, puede integrarse en runners sin GPU para tareas de generación de código o revisión automatizada de textos en inglés.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias del autor sobre tareas de desarrollo y un conjunto sellado, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Modelo / fichero | Expertos | Tamano | Dev (20 tareas) | Sellado (12 tareas) | Total (32) |
|---|---:|---:|---:|---:|---:|
| Broke-Man's 6GB IQ3_S | 128/160 | 5,84 GB | 16/20 | 8/12 | 24/32 |
| bartowski IQ2_M | 160/160 | 5,81 GB | 13/20 | 6/12 | 19/32 |
| Broke-Man's 5GB IQ3_S | 96/160 | 4,67 GB | no disponible | 8/12 | no disponible |
| mradermacher i1-IQ2_S | 160/160 | 4,58 GB | no disponible | 0/12 | no disponible |
| U160-CT (ablación sin podar) | 160/160 | 5,97 GB | 12/20 | no disponible | no disponible |

El autor reporta una comparación emparejada 5–0 frente a `IQ2_M` (resuelve 5 tareas que `IQ2_M` falla y ninguna al contrario, prueba de signos unilateral p ≈ 0,03). La velocidad de generación medida en una RTX 4060 Laptop de 8 GB con `-ngl 99 -fa on` y `llama.cpp` b12977 es de 96,5 tok/s (`tg128`) para el fichero de 6 GB y 96,8 tok/s para el de 5 GB.

## Requisitos de hardware

- VRAM/RAM estimada: 6,32 GiB a 32K y 7,23 GiB a 65K para el fichero de 6 GB; 5,23 GiB a 32K y 6,13 GiB a 65K para el fichero de 5 GB.
- GPU recomendadas: RTX 4060 Laptop de 8 GB (medición del autor), tarjetas de 6–8 GB; en 12 GB o más el autor recomienda cuantizaciones completas de 160 expertos (Q4_K_M o Q6_K).
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB (fichero de 5 GB) y 8 GB (fichero de 6 GB).
- También ejecutable en CPU, memoria unificada de Apple Silicon y compilaciones móviles de `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (b12977 o posterior, recomendado), `llama-server` con `--jinja`, `Ollama`, `LM Studio`.
- Latencia y throughput: 96,5–96,8 tok/s en RTX 4060 Laptop de 8 GB; no se publican cifras para CPU ni Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B Broke-Man's 6GB | 15B / 2,5B (128/160 expertos) | 65K | Apache 2.0 | GGUF IQ3_S | 24/32 en suite del autor |
| bartowski IQ2_M (base completo) | 15B / 2,5B (160/160 expertos) | no disponible | Apache 2.0 | GGUF IQ2_M | 19/32 en suite del autor |
| mradermacher i1-IQ2_S (base completo) | 15B / 2,5B (160/160 expertos) | no disponible | Apache 2.0 | GGUF IQ2_S | 0/12 en suite sellada |
| Cuantización completa Q4_K_M / Q6_K | 15B / 2,5B (160/160 expertos) | no disponible | Apache 2.0 | GGUF | no disponible (recomendada en 12 GB+) |

## Limitaciones y advertencias

- Solo inglés: el modelo no declara soporte multilingüe, por lo que no es adecuado para castellano sin evaluación previa.
- Es una cuantización de terceros, no un modelo oficial de OpenBMB; la calidad depende de la poda REAP y de la imatrix del autor.
- La poda elimina 32 o 64 expertos por capa; puede degradar dominios no representados en la imatrix (código y etiquetas think).
- Riesgo de alucinación y de bucles de razonamiento propio de cuantizaciones agresivas, mitigado pero no eliminado; el autor recomienda acotar `--reasoning-budget`.
- Los benchmarks son propios y sobre un conjunto reducido (32 tareas), no comparables directamente con MMLU, HumanEval o GSM8K.
- Requiere `llama.cpp` b12977 o posterior para el soporte completo de plantilla y razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base `openbmb/MiniCPM5-15B-A2.5B`.
- El repositorio tiene 737 descargas y 0 likes; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
- Colección de modelos de código: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección de agentes y tool callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Colección de destilados Qwen4: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Repositorio GGUF: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-GGUF
