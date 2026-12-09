# ConwayResearch/woof-selector-4B-4bit-v2.1

## Resumen

Woof Selector 4B 4-bit v2.1 es un modelo compacto especializado en la seleccion de acciones para agentes de navegacion web (browser-use). Lo desarrolla ConwayResearch (bajo la marca Underdog) y su funcion es concreta: dado un objetivo de tarea, el contexto actual de la pagina y un conjunto de acciones candidatas, el modelo elige cual es la siguiente operacion y sobre que elemento ejecutarla. No genera el texto que hay que escribir en los formularios; para eso el autor proporciona modelos complementarios (text fillers) de 4B y 0,8B.

Tecnicamente es un modelo de 4.205.751.296 parametros (unos 4,2 mil millones) construido sobre Qwen3.5-4B mediante post-entrenamiento orientado a tareas de navegador y entrenamiento consciente de cuantizacion (QAT) para su despliegue en 4 bits. Se distribuye en dos formatos: MLX (para Apple Silicon, con computo en BF16 sobre pesos de 4 bits) y GGUF Q4_K_M para runtimes compatibles. El repositorio ocupa 7,8 GB.

Su relevancia radica en que demuestra que un modelo local de 4B, con un entrenamiento especifico, puede superar a modelos mucho mayores y a APIs propietarias en tareas concretas de navegacion: en su evaluacion de 54 tareas web en vivo alcanza un 48,1% de exito frente al 16,7% de Qwen3.5-4B sin ajustar o el 33,3% de Kev-9B post-entrenado. Todo el procesamiento ocurre en local tras la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B, post-entrenado para browser-use); no se detalla mas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX con computo BF16; GGUF Q4_K_M) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY-NC 4.0 (uso no comercial; uso comercial requiere licencia aparte) |
| Formato de pesos | safetensors (MLX), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se somete a post-entrenamiento centrado en tareas de navegador, con entrenamiento consciente de cuantizacion (QAT) para adaptarlo al despliegue en 4 bits. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna mas alla de su origen en Qwen3.5, ni la longitud de contexto soportada.

La innovacion principal es el diseno en dos piezas: el selector decide que accion ejecutar y sobre que objetivo, mientras que un text filler separado genera el contenido textual cuando la accion lo requiere. Esta separacion permite combinar el selector de 4B con un text filler ligero de 0,8B sin perdida de rendimiento en la evaluacion publicada (ambas combinaciones logran 7/10 tareas). El autor recomienda activar Flash Attention en el runtime GGUF y preservar la configuracion, el tokenizer y la plantilla de chat suministrados.

## Capacidades

- Seleccion de la siguiente accion en tareas de navegacion web a partir de la observacion de la pagina y un conjunto de opciones candidatas.
- Razonamiento de un solo paso orientado a mantener el flujo de una tarea de navegador (no es un modelo conversacional general).
- Integracion con harness de ejecucion: el modelo emite la decision, el harness la ejecuta y le devuelve el nuevo estado de la pagina.
- Generacion de texto delegada a los modelos text filler complementarios (Woof-4B textfiller y Woof-0.8B textfiller).
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: si, mediante el bucle selector-harness descrito.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Automatizacion de busquedas de vuelos: el selector interpreta el estado del formulario de busqueda y elige la siguiente accion (rellenar campo, seleccionar fecha, pulsar buscar) en tareas DOM-only evaluadas por el autor.
- Busqueda de alojamiento: gestiona la navegacion por listados y filtros de alojamiento, decidiendo que elemento activar en cada paso del flujo.
- Compras en tiendas online: recorre catalogos, selecciona productos y avanza por el proceso de compra eligiendo la accion adecuada en cada pantalla.
- Reserva de restaurantes: completa flujos de busqueda y reserva sobre paginas con formularios, apoyandose en el text filler para los campos que requieren texto.
- Agentes de navegador autoalojados: al ejecutarse en local tras la descarga, es adecuado para entornos donde los datos de navegacion no pueden salir a servicios externos.
- Pruebas automatizadas de interfaces web: puede emplearse como agente que recorre flujos de usuario definidos y valida que las acciones disponibles producen el resultado esperado.
- Despliegue en Apple Silicon: la variante MLX permite ejecutar el selector en equipos Mac sin GPU dedicada, combinado con el text filler de 0,8B para mantener el consumo bajo.

## Benchmarks y rendimiento

Validacion de un solo paso (estado de navegador fijo, evaluacion con LLM-as-judge):

| Metrica | Resultado |
|---|---|
| Tasa de aceptacion de decision | 96,6% (516/534) |

Evaluacion end-to-end en 10 tareas publicas:

| Modelo | Tareas exitosas | Tasa de exito | Tiempo mediano por tarea |
|---|---:|---:|---:|
| Astra | 9/10 | 90% | 18,30 s |
| Gemini 3.8 Flash | 9/10 | 90% | 12,60 s |
| Woof-4B selector + Woof-4B textfiller | 7/10 | 70% | 10,68 s |
| Woof-4B selector + Woof-0.8B textfiller | 7/10 | 70% | 10,94 s |
| Jev 1.13 | 5/10 | 50% | 6,45 s |
| Kev-9B | 5/10 | 50% | 43,40 s |
| Solar Decide | 5/10 | 50% | 22,90 s |
| Qwen3.5-4B selector + Qwen3.5-4B textfiller | 4/10 | 40% | 16,29 s |
| Qwen3.5-4B selector + Qwen3.5-0.8B textfiller | 4/10 | 40% | 15,01 s |
| Kev-4B | 3/10 | 30% | 7,15 s |
| Kev-4B via OpenRouter | 2/10 | 20% | 3,80 s |
| Bespoke Nimble 9B | 1/10 | 10% | 2,55 s |
| Tev1-4B | 1/10 | 10% | 4,80 s |
| Tev1-0.8B | 0/10 | 0% | 1,80 s |
| CLM-v0.1-8B | 0/10 | 0% | 8,45 s |
| Laya | 0/10 | 0% | 21,35 s |
| GLiNER2.5-Decide | 0/10 | 0% | 0,35 s |

Evaluacion en 54 tareas web en vivo (DOM-only, vuelos, alojamiento, compras y restaurantes, evaluacion con LLM-as-judge):

| Modelo | Tareas exitosas | Tasa de exito | Tasa excluyendo bloqueos anti-bot |
|---|---:|---:|---:|
| Woof-4B | 26/54 | 48,1% | 51,0% |
| Kev-9B Browser Post-trained | 18/54 | 33,3% | 38,3% |
| Qwen3.5-4B | 9/54 | 16,7% | 18,4% |
| Kev-9B | 8/54 | 14,8% | 16,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 4 bits y 4,2 mil millones de parametros, el peso del modelo ronda los 2,1 GB, mas overhead de computo y contexto.
- GPU recomendadas: no especificadas. La distribucion principal es MLX para Apple Silicon; la variante GGUF esta pensada para runtimes compatibles en otras plataformas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano cuantizado a 4 bits, aunque el autor no lo confirma ni indica modelos concretos.
- Opciones de despliegue: MLX (Apple Silicon) y runtimes GGUF compatibles (por ejemplo llama.cpp u Ollama, aunque no se nombran explicitamente). Se recomienda Flash Attention en GGUF.
- Latencia y throughput: en la evaluacion de 10 tareas, el tiempo mediano por tarea fue de 10,68 s con el text filler de 4B y 10,94 s con el de 0,8B, medidos en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Tasa de exito (10 tareas) | Tasa de exito (54 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Woof-4B selector | 4,2B | 70% | 48,1% | CC BY-NC 4.0 | Hugging Face (MLX, GGUF) |
| Kev-9B Browser Post-trained | 9B (aprox.) | 50% | 33,3% | no disponible | no disponible |
| Qwen3.5-4B | 4B (aprox.) | 40% | 16,7% | no disponible | no disponible |
| Astra | no disponible | 90% | no disponible | no disponible | no disponible |
| Gemini 3.8 Flash | no disponible | 90% | no disponible | propietaria | API |

Woof-4B destaca por superar a modelos de mayor tamano (Kev-9B) y a su base Qwen3.5-4B en ambas evaluaciones, con tiempos por tarea competitivos. Astra y Gemini 3.8 Flash obtienen mejores tasas de exito en las 10 tareas publicas, pero son soluciones no locales o propietarias.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en seleccion de acciones de navegador; no es un modelo conversacional general ni un generador de texto autonomo.
- Requiere un harness compatible (Underdog) que ejecute la accion elegida y le devuelva el nuevo estado de la pagina; no funciona de forma aislada.
- Necesita un text filler separado para cualquier accion que implique escribir texto.
- Solo soporta ingles.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada (contacto en license@conway.tech); los componentes upstream conservan sus licencias originales.
- Riesgo de alucinacion en la seleccion de accion no cuantificado; el 96,6% de aceptacion se midio sobre estados fijos y con LLM-as-judge, no en produccion.
- Los benchmarks son mediciones del propio autor; los resultados de terceros provienen de AIMultiple sobre las mismas tareas, lo que limita la comparabilidad con otras evaluaciones.
- En las 54 tareas en vivo, parte de los fallos se debieron a bloqueos anti-bot (la tasa sube al 51,0% excluyendolos), lo que indica dependencia del comportamiento del sitio web.
- No se especifican la longitud de contexto ni el numero de tokens de entrenamiento, lo que dificulta estimar su comportamiento con paginas muy extensas.
- Modelo con muy poca traccion (30 descargas, 2 likes) y sin ecosistema de terceros verificado.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/woof-selector-4B-4bit-v2.1
- Text filler 4B: https://huggingface.co/ConwayResearch/woof-textfiller-4B-4bit-v2.1
- Text filler 0,8B: https://huggingface.co/ConwayResearch/woof-textfiller-0.8B-4bit-v2.1
- Dataset de resultados de AIMultiple: https://huggingface.co/datasets/AIMultiple/aimultiple-decision-models-browser
- Tareas de evaluacion (54 tareas): https://huggingface.co/ConwayResearch/woof-selector-4B-4bit-v2.1/tree/main/evaluation
- Licencia: https://huggingface.co/ConwayResearch/woof-selector-4B-4bit-v2.1/blob/main/LICENSE
- Licencias upstream: https://huggingface.co/ConwayResearch/woof-selector-4B-4bit-v2.1/blob/main/LICENSE-APACHE
