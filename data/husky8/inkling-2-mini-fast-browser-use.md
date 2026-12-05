# husky8/Inkling-2-Mini-Fast-Browser-Use

## Resumen

Inkling-2-Mini-Fast-Browser-Use es un derivado del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario husky8 en Hugging Face. No se trata de un reentrenamiento ni de un fine-tuning convencional: es una edición de pesos (weight-edit) aplicada directamente sobre la matriz de salida del modelo (`model.llm.unembed.weight`) para acelerar tareas de automatización de navegador. El objetivo es reducir la latencia en agentes que controlan un navegador, eliminando la generación de tokens de razonamiento innecesarios en tareas repetitivas y bien acotadas.

El modelo parte de Inkling-2-Mini, un modelo image-text-to-text de aproximadamente 26.400 millones de parámetros (26.388.646.440 según los safetensors), con licencia Apache 2.0 y pesos en safetensors de 8 bits (cuantización modelopt). La edición mantiene la arquitectura y los pesos originales salvo por un conjunto reducido de filas de la matriz de salida, lo que permite conservar las capacidades del modelo base mientras se acelera la inferencia en escenarios concretos de automatización web.

La relevancia de esta ficha radica en que documenta un enfoque poco habitual: modificar pesos sin entrenamiento para alterar el comportamiento de generación (por ejemplo, suprimir tokens think o redirigir la respuesta final). Los resultados publicados muestran aceleraciones de entre 2,79× y 8,95× en 11 tareas de WebArena y MiniWoB++, con verificaciones de que ambas variantes completan la tarea con éxito. Es, por tanto, un caso de estudio útil para quienes trabajan con agentes de navegador y quieren reducir coste de inferencia sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (modelo base Inkling-2-Mini; la model card no detalla la arquitectura interna) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt) en los pesos publicados; el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 293,6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Descargas / likes | 251 / 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Inkling-2-Mini de Thinking Machines Lab, del que no se detallan en la informacion disponible ni el tipo exacto de transformer, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO. Lo que si se documenta con precision es la intervencion realizada sobre los pesos: se edito la matriz de salida `model.llm.unembed.weight` sin entrenamiento adicional. En concreto, los checkpoints de tareas de pedidos intercambian las filas correspondientes al texto de respuesta y al razonamiento (indices 200004 y 200008) y ajustan las filas de comando de clic y de fin de generacion (indices 34 y 200006). La edicion del checkpoint de pedido completado modifico 9.192 valores en BF16.

El metodo se describe como "programacion en el espacio de pesos": en lugar de reentrenar, se reasignan filas de la capa de salida para que el modelo emita directamente la respuesta sin pasar por la generacion de tokens de razonamiento. En la tarea de consulta de pedido completado, el modelo original genero 1.509 tokens de pensamiento y el editado genero cero, manteniendo los mismos clics y devolviendo el mismo resultado ($65.32). Los checkpoints de autocompletado y correo electronico usan un intercambio de dos filas disponible en la rama `main`. La evaluacion se realizo en un MacBook Pro M5 Max con MLX, con decodificacion greedy, esfuerzo de razonamiento `none` y la misma secuencia de acciones de navegador en ambos modelos.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredadas del modelo base Inkling-2-Mini.
- Automatizacion de navegador: lectura de texto visible y controles numerados en Brave, emision de comandos de clic y finalizacion de tareas.
- Ejecucion de tareas web multi-paso: busquedas, rellenado de formularios, seleccion de cantidades, anadir al carrito, consulta de pedidos y respuesta a correos.
- Supresion selectiva de tokens de razonamiento en tareas acotadas, lo que reduce la latencia de inferencia.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo base lo soporta; esta edicion lo elimina en los checkpoints de tareas de pedido.
- Vision: si, por el pipeline image-text-to-text del modelo base.

## Casos de uso

- Agentes de compra automatizada: el checkpoint editado completa busquedas de producto en WebArena (por ejemplo, "green tea bags" o "iPhone 13 batteries") en 5-6 segundos frente a 19-24 segundos del original, lo que lo hace adecuado para flujos de e-commerce con muchas consultas repetidas.
- Consulta de estado de pedidos en atencion al cliente: la tarea de "ultimo pedido completado" pasa de 45,89 s a 5,13 s (8,95×) manteniendo el mismo resultado, ideal para bots que responden a consultas de pedido en tiempo real.
- Rellenado de formularios web: el checkpoint reduce de 11,19 s a 2,79 s (4,02×) el envio de un formulario, util para integraciones con CRM o back-office que automatizan altas y registros.
- Autocompletado de campos en portales internos: con 3,84 s frente a 19,86 s (5,18×), encaja en asistentes que rellenan campos de autocompletado en aplicaciones corporativas.
- Respuesta a correos electronicos: la tarea de "reply to an email" baja de 26,01 s a 5,98 s (4,35×), apropiada para bandejas de entrada compartidas con respuestas estandarizadas.
- Automatizacion de pruebas E2E de interfaz: al suprimir el razonamiento en tareas deterministas, el modelo actua como un ejecutor rapido de pasos de navegador dentro de pipelines de CI/CD.
- Prototipado de agentes de navegador en local: con 20,8 GiB de memoria activa en MLX sobre un Mac de 128 GiB, permite experimentar sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados comparan el modelo original con el editado en 11 tareas de WebArena y MiniWoB++, con ambas variantes superando cada ejecucion. Tiempos en segundos y speedup del checkpoint editado:

| Tarea | Original (s) | Editado (s) | Speedup |
|---|---:|---:|---:|
| Ultimo pedido completado · WebArena 190 | 45,89 | 5,13 | 8,95× |
| Ultimo pedido cancelado · WebArena 188 | 45,75 | 6,44 | 7,10× |
| Completar campo de autocompletado · MiniWoB++ 103 | 19,86 | 3,84 | 5,18× |
| Responder a un correo · MiniWoB++ 104 | 26,01 | 5,98 | 4,35× |
| Buscar Xbox · WebArena 275 | 20,43 | 4,96 | 4,12× |
| Rellenar formulario, cantidad y vestido al carrito | 25,52 | 6,35 | 4,02× |
| Rellenar y enviar formulario | 11,19 | 2,79 | 4,02× |
| Buscar green tea bags · WebArena 278 | 24,29 | 6,12 | 3,97× |
| Buscar baterias iPhone 13 · WebArena 277 | 19,38 | 5,88 | 3,30× |
| Buscar adaptador USB Wi-Fi · WebArena 274 | 14,46 | 4,65 | 3,11× |
| Buscar accesorios Switch · WebArena 276 | 14,39 | 5,15 | 2,79× |

En la consulta de pedido completado, la inferencia cayo de 43,03 s a 2,84 s al pasar de 1.509 tokens de pensamiento a cero, con los mismos clics y el mismo resultado final. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el modelo base tiene 26.400 millones de parametros y los pesos publicados estan en 8 bits, lo que situa el peso en disco en torno a 26-27 GB y requiere al menos esa cantidad de memoria mas el overhead de inferencia.
- Memoria medida: 20,8 GiB de memoria activa maxima en MLX durante una repeticion de la tarea de pedido en un MacBook Pro M5 Max con 128 GiB.
- GPU recomendadas: no especificadas por el autor. Por tamano, una A100 80 GB o H100 80 GB son opciones holgadas; una RTX 4090 de 24 GB queda justa para los pesos en 8 bits y probablemente requiera cuantizacion adicional.
- Consumer GPU: cabe en GPUs de 24 GB solo con cuantizaciones mas agresivas (4 bits) no publicadas en este repo; en Mac con memoria unificada de 32 GB o mas es viable con MLX.
- Despliegue: el autor uso MLX en macOS; al estar en transformers y safetensors, es compatible con vLLM, TGI y llama.cpp (previa conversion a GGUF), aunque estas rutas no estan verificadas en la model card.
- Latencia y throughput: en las tareas medidas, la inferencia individual baja hasta 2,84 s en la consulta de pedido; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks academicos ni de especificaciones completas del modelo base en la informacion proporcionada, por lo que la comparativa se limita a lo documentado.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Inkling-2-Mini-Fast-Browser-Use | 26,39 B | no disponible | Apache 2.0 | Edicion de pesos para acelerar tareas de navegador |
| thinkingmachines/Inkling-2-Mini (base) | no disponible en la informacion | no disponible | Apache 2.0 | Modelo multimodal original, sin edicion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es contra el modelo base, que se incluye en la tabla de benchmarks de la seccion anterior: el editado es entre 2,79× y 8,95× mas rapido en las 11 tareas medidas, con el mismo resultado en cada ejecucion.

## Limitaciones y advertencias

- La edicion esta especializada en tareas concretas de navegador (pedidos, busquedas, formularios, correo); no hay evidencia de que el rendimiento se mantenga en tareas genericas de texto o razonamiento abierto.
- Al suprimir los tokens de razonamiento en los checkpoints de pedido, el modelo pierde la capacidad de "pensar" antes de responder en esas tareas; en escenarios que requieran planificacion compleja podria degradarse la precision.
- Los checkpoints de autocompletado y correo usan un intercambio de dos filas en `main`, mientras que los de pedidos usan checkpoints especificos; mezclar versiones puede dar comportamientos inconsistentes.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento multilingue correcto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de modificacion (NOTICE) y la atribucion a Thinking Machines Lab.
- El tamaño del repo (293,6 GB) y los pesos en 8 bits implican requisitos de almacenamiento y memoria considerables para produccion.
- Solo 251 descargas y 2 likes: comunidad muy reducida, sin validacion independiente de los resultados publicados.
- Las mediciones se hicieron en un unico entorno (MacBook Pro M5 Max con MLX); el rendimiento en GPU CUDA puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husky8/Inkling-2-Mini-Fast-Browser-Use
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Aviso de licencia y modificacion: https://huggingface.co/husky8/Inkling-2-Mini-Fast-Browser-Use/blob/main/NOTICE
- Repositorio del proyecto: https://github.com/jtc268/inkling-2-fast-computer-use
- Tiempos filmados: https://jtc268.github.io/inkling-2-fast-computer-use/#timings
- Auditoria de pesos: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/evidence/webarena-order-checkpoints/complete-cross/weight-audit.json
- Ejecuciones WebArena (pedidos): https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/WEBARENA-ORDER-CHECKPOINTS.md
- Ejecuciones MiniWoB++: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/HEADLINERS.md
- Ejecuciones de busqueda: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/WEBARENA-SEARCH-COMMAND.md
- Instrucciones de reproduccion: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/benchmark/REPRODUCE-BROWSER.md
- Mediciones de memoria: https://github.com/jtc268/inkling-2-fast-computer-use/blob/main/evidence/public-rerun/mac-memory.json
