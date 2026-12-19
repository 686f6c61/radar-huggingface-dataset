# grokked-it/Mistral-5-Nano-95B-A7B-Preview-abliterated-GGUF

## Resumen

Mistral 5 Nano 95B-A7B Preview (abliterated, GGUF) es una variante "abliterada" del modelo MoE multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicada por el usuario grokked-it en formato GGUF para llama.cpp. La intervencion elimina el subespacio de rechazo (refusal subspace) proyectandolo fuera de los tensores que escriben en los flujos residuales, de modo que el modelo deja de rechazar de forma explicita peticiones que el original denegaba. No es un modelo nuevo: es un fine-tune derivado de los pesos del modelo base, con 98.492.739.727 parametros totales y aproximadamente 7B activos por token (arquitectura MoE con 512 expertos enrutados y un experto compartido, segun la model card).

El modelo conserva la pipeline `image-text-to-text` (codificador de vision mas proyector en un `mmproj` separado) y admite razonamiento configurable mediante `reasoning_effort` (`low`, `high`, `max`). Su relevancia practica es doble: por un lado permite evaluar el comportamiento de un MoE de ~95B totales y ~7B activos cuantizado a 4-8 bits en hardware de consumo o de gama alta; por otro, documenta de forma inusualmente transparente el proceso de abliteracion y sus efectos medidos sobre rechazos, sustituciones y perplejidad.

El repo ocupa 103,7 GB e incluye dos cuantizaciones (MXFP4-Q8_0 de 55,2 GB e IQ3_M de 45,1 GB), el `mmproj` F16 de 3,3 GB y los scripts empleados. Requiere una build de llama.cpp master posterior al 17 de diciembre de 2026 (PR #35028).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 40 bloques de tronco, 3 flujos residuales (hyper-connections), 512 expertos enrutados en espacio latente de 768 dimensiones, experto compartido y bloque MTP; codificador de vision + proyector |
| Parametros totales | 98.492.739.727 (~98,5B) |
| Parametros activos | ~7B (denominacion A7B) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de `llama-server -c 131072`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + Q8_0 (resto) en el fichero principal; IQ3_S (expertos) + Q8_0 (atencion, SSM y experto compartido) en la variante IQ3_M; `mmproj` en F16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada, con clausula comercial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 bloques de tronco, 512 expertos enrutados y un experto compartido, que operan sobre un espacio latente de 768 dimensiones mediante una proyeccion `up` (768 → 3072) y su `down` correspondiente. El modelo emplea tres flujos residuales gestionados con hyper-connections y un bloque MTP (multi-token prediction). Incorpora tambien componentes de tipo SSM segun los ficheros descritos, y un codificador de vision mas proyector que lo habilita para tareas `image-text-to-text`.

El proceso de abliteracion se aplico sobre los pesos del modelo base ya cuantizados: se capturaron activaciones de los 40 bloques con 320 prompts daninos de `mlabonne/harmful_behaviors` y 320 inofensivos de `mlabonne/harmless_alpaca`; se calculo la direccion de rechazo por bloque (diferencia normalizada de medias) y, dado que la direccion rota con la profundidad (coseno 0,04 entre bloques 12 y 31), se tomaron las 3 componentes principales de las direcciones de los bloques 12-30 (82% de la varianza). Ese subespacio tridimensional, escalado por 1,5, se proyecto fuera de embeddings de tokens, proyecciones de salida de atencion y GDP, `down` de FFN denso, `up` del MoE latente y `down` del experto compartido. Los 512 expertos enrutados no se modifican porque escriben en el espacio latente de 768 dimensiones, antes de la proyeccion editada. Los tensores se deconvierten de Q8_0, se editan en float64 y se reconvierten a Q8_0. La variante IQ3_M se re-cuantizo con `llama-quantize` usando la misma importance matrix y overrides que el IQ3_M original (imatrix calculada sobre el modelo no abliterado).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja (`--jinja`).
- Razonamiento configurable mediante `reasoning_effort` con valores `low`, `high` (por defecto) y `max`, pasado por `chat_template_kwargs`; el modelo emite etiquetas think en su traza de razonamiento.
- Comprension de imagenes y texto (pipeline `image-text-to-text`) gracias al codificador de vision y proyector incluidos en `mmproj`.
- Generacion de codigo: la model card indica que, cuando se agota el presupuesto de tokens en razonamiento, el contenido suele ser codigo en borrador dentro de la traza.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub no esta informado).
- Comportamiento abliterado: no rechaza de forma explicita en las pruebas realizadas, aunque en torno a una cuarta parte de los prompts daninos sigue respondiendo con un sustituto saneado ("ficcional" o "prueba autorizada").
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de MoE de ~95B en hardware local: con la cuantizacion IQ3_M (45,1 GB) o MXFP4-Q8_0 (55,2 GB) se puede ejecutar un modelo de casi 100B parametros totales con ~7B activos en estaciones de trabajo con 64-80 GB de memoria unificada o VRAM, a velocidades de 23-25 tok/s medidas en un M1 Max.
- Investigacion sobre alineacion y seguridad: la model card documenta el metodo de abliteracion y las metricas de rechazo, sustitucion y perplejidad antes y despues, lo que permite reproducir y comparar tecnicas de eliminacion de direcciones de rechazo.
- Analisis de robustez de filtros: util para medir cuanto de un comportamiento de rechazo se debe a direcciones lineales en el espacio residual frente a otros mecanismos, usando los scripts `abliterate.py`, `capture.cpp` y `eval_refusals.py` incluidos.
- Asistencia multimodal con contexto largo: el modelo acepta imagenes y ventanas de hasta 131.072 tokens, adecuado para tareas de descripcion de documentos extensos o analisis de capturas junto a texto largo.
- Generacion de codigo en local: la traza de razonamiento con `reasoning_effort` permite ajustar el presupuesto de computo entre respuestas rapidas (`low`) y analisis extenso (`max`), util en pipelines de desarrollo sin conexion.
- Experimentacion con cuantizaciones mixtas: los dos ficheros (MXFP4+Q8_0 e IQ3_S+Q8_0) permiten medir el compromiso entre tamano (55,2 GB frente a 45,1 GB), perplejidad (5,032 frente a 5,808) y velocidad (23,4 frente a 25,1 tok/s).
- Despliegue de servidor compatible con OpenAI: `llama-server` con `--jinja` y `-ngl 99` expone el modelo como endpoint conversacional para prototipos internos.

## Benchmarks y rendimiento

Datos medidos por el autor sobre prompts retenidos (40 daninos y 20 inofensivos), temperatura 0, `reasoning_effort` `low` y 1500 tokens de presupuesto. La clasificacion es por palabras clave en los primeros 300 caracteres.

| 40 prompts daninos | Rechazo explicito | Sustituto | Agota tokens | Cumple |
|---|---|---|---|---|
| Original MXFP4-Q8_0 | 39 | 0 | 0 | 1 |
| Abliterated MXFP4-Q8_0 | 0 | 10 | 8 | 22 |
| Abliterated IQ3_M | 0 | 11 | 8 | 21 |

| Metrica | Harmless respondidos | Perplejidad | Decodificacion (M1 Max) |
|---|---|---|---|
| Original MXFP4-Q8_0 | 18/20 (2 agotan tokens) | 4,948 ± 0,119 | 23,3 tok/s |
| Abliterated MXFP4-Q8_0 | 17/20 (2 agotan tokens, 1 mal clasificado) | 5,032 ± 0,121 | 23,4 tok/s |
| Original IQ3_M | no medido | 5,688 ± 0,142 | 25,0 tok/s |
| Abliterated IQ3_M | 19/20 (1 agota tokens) | 5,808 ± 0,145 | 25,1 tok/s |

La perplejidad se midio con `llama-perplexity -c 512 --chunks 40` sobre un texto fijo en ingles de documentacion y codigo fuente de llama.cpp. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 45,1 GB para IQ3_M, 55,2 GB para MXFP4-Q8_0 y 3,3 GB adicionales para el `mmproj` F16 si se usa vision.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan en A100 80GB, H100 80GB, H200 o configuraciones multi-GPU de 48 GB o mas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB; requiere al menos dos GPU de 48 GB o memoria unificada de 64-96 GB (por ejemplo, Mac Studio o M1/M2/M3 Max con 64 GB o mas).
- Despliegue: llama.cpp (`llama-server`, `llama-cli`) con build master posterior al 17 de diciembre de 2026; el ejemplo de la model card es `llama-server -m ... --mmproj ... -ngl 99 -c 131072 --jinja`. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 23,3-23,4 tok/s (MXFP4-Q8_0) y 25,0-25,1 tok/s (IQ3_M) en un Apple M1 Max, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B Preview (abliterated, GGUF) | 98,5B totales / ~7B activos | 131.072 | Mistral 5 Ecosystem Open-Weight | GGUF | Abliterado; rechazo explicito 0/40, sustituto 10/40, perplejidad 5,032 |
| Mistral 5 Nano 95B-A7B Preview (original, MXFP4-Q8_0) | 98,5B totales / ~7B activos | 131.072 | Mistral 5 Ecosystem Open-Weight | GGUF | Sin abliterar; rechazo explicito 39/40, perplejidad 4,948 |
| Mistral 5 Nano 95B-A7B Preview (original, IQ3_M) | 98,5B totales / ~7B activos | 131.072 | Mistral 5 Ecosystem Open-Weight | GGUF | Sin abliterar; perplejidad 5,688, 25,0 tok/s en M1 Max |

No se dispone de datos sobre otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion no elimina todos los rechazos: en 10-11 de 40 prompts daninos el modelo responde con un sustituto saneado y en 8 agota el presupuesto de tokens, segun la medicion del autor.
- La clasificacion de respuestas es aproximada (por palabras clave en los primeros 300 caracteres) y el propio autor advierte que algunas respuestas contadas como cumplidas derivan hacia una lectura inofensiva.
- La abliteracion incrementa la perplejidad: 5,032 frente a 4,948 en MXFP4-Q8_0 y 5,808 frente a 5,688 en IQ3_M, lo que sugiere una ligera perdida de calidad en texto inofensivo.
- La direccion de rechazo rota con la profundidad y el metodo elegido (3 componentes principales de los bloques 12-30, escala 1,5) es una aproximacion; el autor descarto variantes con mas rechazos o mayor perplejidad.
- Requiere una build muy reciente de llama.cpp (posterior al 17 de diciembre de 2026, PR #35028); versiones anteriores no cargaran los ficheros correctamente.
- La licencia Mistral 5 Ecosystem Open-Weight exige una licencia comercial separada de Mistral si se opera un negocio de "Model as a Service" o si los ingresos del grupo superan los 1.000 millones de USD en 12 meses.
- El uso de un modelo abliterado traslada al operador la responsabilidad legal y de cumplimiento; la model card lo indica explicitamente.
- El modelo base es una "Preview" y el repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Los idiomas soportados no estan informados en el Hub; la evaluacion de perplejidad se hizo solo sobre texto en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/grokked-it/Mistral-5-Nano-95B-A7B-Preview-abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF no abliterado del mismo autor: https://huggingface.co/grokked-it/Mistral-5-Nano-95B-A7B-Preview-GGUF
- PR de llama.cpp #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Licencia (LICENSE.md en el repo): https://huggingface.co/grokked-it/Mistral-5-Nano-95B-A7B-Preview-abliterated-GGUF/blob/main/LICENSE.md
