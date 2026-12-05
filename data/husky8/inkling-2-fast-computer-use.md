# husky8/Inkling-2-Fast-Computer-Use

## Resumen

Inkling-2-Fast-Computer-Use es una edicion de pesos (weight edit) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario husky8. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: el autor modifica directamente la matriz de salida (`model.llm.unembed.weight`) para eliminar la generacion de tokens de razonamiento y acelerar tareas de automatizacion de navegador. El resultado es una variante orientada a agentes que operan interfaces web, con el mismo comportamiento funcional que el modelo base pero con latencias de inferencia mucho menores.

El modelo conserva la arquitectura y el conocimiento del Inkling-2-Mini original (26.388 millones de parametros, pipeline image-text-to-text) y se distribuye en formato safetensors de 8 bits mediante modelopt, con licencia Apache 2.0. Su relevancia actual radica en que demuestra una via poco explorada para optimizar agentes: en lugar de reentrenar o destilar, se editan filas concretas de la matriz de salida para forzar la emision directa de comandos de clic y respuestas finales.

La model card reporta aceleraciones de entre 2,79x y 8,95x en 11 tareas de WebArena y MiniWoB++ ejecutadas sobre un MacBook Pro M5 Max con MLX, manteniendo la misma secuencia de acciones y el mismo resultado que el modelo original. Es, por tanto, una ficha relevante para quienes despliegan agentes de navegador y buscan reducir el coste por tarea sin cambiar de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Inkling-2-Mini; edicion en la matriz de salida `model.llm.unembed.weight` |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); pesos BF16 en las filas editadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 293,6 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tags | inkling2_loop, weight-edit, browser-automation, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini, un transformer multimodal capaz de procesar texto e imagenes y de emitir comandos estructurados para controlar un navegador. Sobre esa base, el autor aplica una edicion de pesos sin entrenamiento: modifica filas especificas de la matriz `unembed` para reasignar la probabilidad de ciertos tokens. En los checkpoints de busqueda de pedidos se intercambian las filas `200004` (texto de respuesta) y `200008` (razonamiento), y se ajustan las filas `34` (comando de clic) y `200006` (fin de generacion). El checkpoint de pedido completado altera 9.192 valores BF16; los de autocompletado y correo usan un intercambio de dos filas disponible en `main`.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que esta ficha cubre una edicion de pesos y no un entrenamiento nuevo. La innovacion tecnica destacable es precisamente el metodo: "programacion en el espacio de pesos" que suprime la generacion de tokens de pensamiento (thinking tokens) y fuerza la emision directa de la accion. En la tarea de consulta de pedido completado, el modelo original genero 1.509 thinking tokens y el editado cero, con la misma secuencia de clics y el mismo resultado ($65.32).

## Capacidades

- Generacion de texto conversacional y respuestas multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text): lee texto visible y controles numerados en la pagina.
- Automatizacion de navegador: emite comandos de clic, relleno de formularios, busqueda y navegacion.
- Ejecucion de tareas de agente en entornos web (WebArena, MiniWoB++).
- Supresion de razonamiento explicito para reducir latencia en tareas bien delimitadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo base lo soporta; esta edicion lo elimina deliberadamente en las tareas editadas.

## Casos de uso

- Busqueda de pedidos en backoffice de comercio electronico: el modelo localiza el ultimo pedido completado o cancelado y devuelve el importe, con latencias de 5,13 s y 6,44 s frente a 45,89 s y 45,75 s del original.
- Relleno de formularios web: completa campos, ajusta cantidades y anade productos al carrito en unos 6,35 s por tarea, adecuado para flujos de compra automatizados.
- Autocompletado de campos en portales internos: resuelve el campo en 3,84 s (5,18x mas rapido), util para integraciones con CRM o ERP.
- Respuesta a correos: redacta y envia respuestas en 5,98 s, apropiado para bandejas de atencion automatizada.
- Busquedas de producto en tiendas online: localiza articulos como auriculares, baterias o accesorios en 4,65-6,12 s, adecuado para agentes de comparacion de precios.
- Automatizacion de QA de interfaces web: al mantener la misma secuencia de clics que el modelo base, sirve para pruebas de regresion de flujos de usuario con menor coste por ejecucion.
- Agentes de escritorio ligeros: con un pico de 20,8 GiB de memoria MLX activa, puede ejecutarse en equipos Apple de gama alta sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de la model card en 11 tareas de WebArena y MiniWoB++, MacBook Pro M5 Max con MLX, decodificacion greedy y esfuerzo de razonamiento `none`:

| Tarea | Inkling 2 Mini original | Inkling 2 Mini editado | Aceleracion |
|---|---:|---:|---:|
| Ultimo pedido completado · WebArena 190 | 45,89 s | 5,13 s | 8,95x |
| Ultimo pedido cancelado · WebArena 188 | 45,75 s | 6,44 s | 7,10x |
| Campo de autocompletado · MiniWoB++ seed 103 | 19,86 s | 3,84 s | 5,18x |
| Responder a un correo · MiniWoB++ seed 104 | 26,01 s | 5,98 s | 4,35x |
| Buscar Xbox · WebArena 275 | 20,43 s | 4,96 s | 4,12x |
| Rellenar formulario y anadir vestido al carrito | 25,52 s | 6,35 s | 4,02x |
| Rellenar y enviar formulario | 11,19 s | 2,79 s | 4,02x |
| Buscar bolsitas de te verde · WebArena 278 | 24,29 s | 6,12 s | 3,97x |
| Buscar baterias iPhone 13 · WebArena 277 | 19,38 s | 5,88 s | 3,30x |
| Buscar adaptador USB Wi-Fi · WebArena 274 | 14,46 s | 4,65 s | 3,11x |
| Buscar accesorios Switch · WebArena 276 | 14,39 s | 5,15 s | 2,79x |

En la consulta de pedido completado, la inferencia paso de 43,03 s a 2,84 s y los thinking tokens de 1.509 a cero, con identico resultado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria activa medida: 20,8 GiB de MLX en un Mac con 128 GiB de RAM durante la reproduccion de la tarea de pedido.
- GPU recomendadas: no hay datos publicados para GPUs NVIDIA; el autor valido el modelo en Apple Silicon (M5 Max) con MLX.
- Cabe en consumer GPU: no confirmado; el tamano del repo (293,6 GB) y los 26,4 mil millones de parametros sugieren que la version 8-bit requiere al menos ~26 GB de VRAM, por lo que encajaria en RTX 4090 (24 GB) solo con cuantizacion adicional, y en A100 40/80 GB o H100.
- Opciones de despliegue: transformers (libreria declarada), MLX (usado en los benchmarks), endpoints compatibles segun tags; vLLM, llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput: inferencia de 2,84 s en la tarea de pedido completado; tiempos totales de tarea entre 2,79 s y 6,44 s segun el caso, medidos en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Fast-Computer-Use | 26,4 B | no disponible | Edicion de pesos para agentes de navegador | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base multimodal para computer use | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de computer use en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos es especifica de las tareas validadas (busqueda de pedidos, autocompletado, correo, formularios y busquedas); su comportamiento fuera de esos flujos no esta documentado.
- Suprimir los thinking tokens puede degradar el rendimiento en tareas que requieren razonamiento multi-paso no trivial.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion del modelo base ni de la edicion.
- Los benchmarks se midieron en un unico equipo (MacBook Pro M5 Max con MLX) y con decodificacion greedy; los tiempos pueden variar en otras plataformas.
- El repo ocupa 293,6 GB, lo que complica el despliegue en entornos con almacenamiento limitado.
- Aunque la licencia es Apache 2.0, se debe conservar el aviso de modificacion (NOTICE) y atribuir el modelo base a Thinking Machines Lab.
- El modelo esta pensado para entornos controlados de automatizacion; su uso en produccion requiere validacion de seguridad en las acciones de navegador que ejecuta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husky8/Inkling-2-Fast-Computer-Use
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Aviso de licencia y modificacion: https://huggingface.co/husky8/Inkling-2-Mini-Fast-Browser-Use/blob/main/NOTICE
- Repositorio de evidencia y benchmarks: https://github.com/jtc268/inkling-2-fast-computer-use
- Tiempos filmados: https://jtc268.github.io/inkling-2-fast-computer-use/#timings
- Auditoria de pesos: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/evidence/webarena-order-checkpoints/complete-cross/weight-audit.json
- Ejecuciones WebArena: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/WEBARENA-ORDER-CHECKPOINTS.md
- Ejecuciones MiniWoB++: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/HEADLINERS.md
- Ejecuciones de busqueda: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/WEBARENA-SEARCH-COMMAND.md
- Instrucciones de reproduccion: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/REPRODUCE-BROWSER.md
- Mediciones de memoria: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/evidence/public-rerun/mac-memory.json
