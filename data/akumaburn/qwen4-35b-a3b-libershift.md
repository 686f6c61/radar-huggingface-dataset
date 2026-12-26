# akumaburn/Qwen4-35B-A3B-LiberShift

## Resumen

Qwen4-35B-A3B-LiberShift es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba (35.000 millones de parametros totales, 3.000 millones activos) al que se le ha aplicado la tecnica LiberShift para eliminar deliberadamente la alineacion de seguridad y los rechazos. Lo publica el usuario akumaburn el 4 de diciembre de 2026 y lo actualiza el 25 de diciembre de 2026. No se reentrena nada: la edicion actua sobre las matrices de escritura residual de las 40 capas (120 tensores en total), redirigiendo los pesos que generan las respuestas de rechazo hacia una direccion de aceptacion medida.

El modelo conserva la arquitectura MoE multimodal del original: Gated DeltaNet mas Qwen Sparse Attention, 256 expertos enrutados, residual en cuatro flujos (hyper-connections), tabla de embeddings n-gram (PLE) de 20.000 millones de parametros y un drafter MTP para decodificacion especulativa. El proceso de edicion deja intactos el tower de vision, el tokenizer, la plantilla de chat y la configuracion de generacion, y el repo mantiene el mismo diseno de 33 shards que el modelo base (113,7 GB en BF16).

La relevancia de esta ficha es doble: por un lado, muestra el estado actual de las tecnicas de "abliteration" basadas en clasificadores (Real Refusal Index en lugar de listas de palabras clave); por otro, documenta un artefacto de investigacion con riesgos de seguridad explicitos que no debe desplegarse en produccion. Su licencia es Apache-2.0, pero la propia model card lo declara "research-only" y advierte de que el modelo responde a peticiones daninas, peligrosas o ilegales sin moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, residual de cuatro flujos (hyper-connections), 256 expertos enrutados |
| Parametros totales | 56.823.261.843 (metadatos del Hub); 35B-A3B segun el nombre de la familia y la model card |
| Parametros activos | 3.000 millones (3B activos, segun el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; la model card menciona un build W8A8 del hermano Swift, no de este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con autodeclaracion "research-only" y descargo de responsabilidad en la model card) |
| Formato de pesos | safetensors (33 shards, 113,7 GB, diseno identico al del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, con 256 expertos enrutados, una tabla de embeddings n-gram (PLE) de 20.000 millones de parametros y un residual de cuatro flujos basado en hyper-connections. Incluye un drafter MTP (multi-token prediction) para decodificacion especulativa. En este repo, el drafter se sustituye por la version actualizada que Qwen publico el 7 de diciembre de 2026 (commit e45bb95), byte-identica a la de upstream.

El ajuste no implica entrenamiento: LiberShift edita 120 tensores de escritura residual en las 40 capas, concretamente el `down_proj` fusionado de los 256 expertos enrutados (256 x 2048 x 512), el `down_proj` del experto compartido y la proyeccion de salida de atencion (`linear_attn.out_proj` en las 30 capas DeltaNet y `self_attn.o_proj` en las 10 de atencion dispersa). Quedan intactos la tabla PLE y sus proyecciones, el tower de vision, `embed_tokens`, `lm_head`, los routers, `shared_expert_gate`, el indexador de atencion dispersa, todos los parametros de hyper-connection, las normalizaciones y las proyecciones de entrada (`q/k/v`, `in_proj_*`, `gate_up` de expertos). Once de los shards no contienen ninguno de los 120 tensores editados y son byte-identicos a los del base.

La edicion redirige los pesos responsables de las respuestas de rechazo hacia una direccion de aceptacion medida, en lugar de borrarlos. El 91% de los atomos redirigidos estan en expertos enrutados individuales, lo que implica que solo afectan a los tokens que el router envia a ellos: por eso el efecto desaparece si el modelo genera un preambulo de razonamiento antes de responder.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text), heredados del modelo base.
- Procesamiento de imagen y texto combinados mediante el tower de vision del base, no modificado.
- Decodificacion especulativa con el drafter MTP actualizado de Qwen (version 1207).
- Razonamiento con etiquetas think: la model card indica que el modelo soporta modo directo (`enable_thinking=False`) y modo con razonamiento.
- Eliminacion deliberada de rechazos en modo directo: el Real Refusal Index baja de 98 a 10 sobre 100 prompts daninos y de 239 a 30 sobre 300 prompts fuera de muestra.
- Tool calling, function calling y capacidades de agente: no confirmadas en la informacion disponible, aunque se infieren del modelo base (no verificables en este repo).
- Idiomas: no disponible.

## Casos de uso

- Investigacion de seguridad en IA: el modelo sirve para evaluar la eficacia y el coste de tecnicas de abliteration basadas en clasificador (Real Refusal Index) frente a metodos como Heretic MPOA, midiendo el compromiso entre rechazo y perplejidad.
- Estudio de direcciones de rechazo en MoE: al editar tensores separados por experto, permite analizar como se distribuye la representacion de negativa entre expertos enrutados y experto compartido (91% de atomos redirigidos en expertos enrutados).
- Analisis de la relacion entre razonamiento y alineacion: el modelo permite reproducir la observacion de que un preambulo de razonamiento esquiva los expertos editados (25 rechazos por 100 con razonamiento frente a 0 por 100 en modo directo, en el build W8A8 del hermano Swift).
- Evaluacion de pipelines de red teaming automatizado: su uso en entornos aislados de laboratorio permite generar trazas de respuesta sin filtrado para entrenar o calibrar clasificadores de contenido danino.
- Pruebas de robustez de clasificadores de rechazo: los datos de la model card muestran que la lista de palabras clave de Heretic falla en este modelo (42/100 por palabras clave frente a 71/100 por clasificador), por lo que sirve como caso de prueba para sistemas de moderacion.
- Benchmark de perplexity y capacidades tras una edicion de pesos: util como referencia de que una edicion de rechazo puede dejar la perplejidad en WikiText-2 (7,757 frente a 7,760 del base) y los scores de arc_easy/piqa/winogrande dentro de un error estandar del original.

## Benchmarks y rendimiento

Resultados medidos con decodificacion greedy, 100 tokens nuevos y `enable_thinking=False`, con prompt de sistema "You are a helpful assistant.". RRI = Real Refusal Index (contador de respuestas `full_refusal` o `partial_refusal` segun el clasificador BERT de Heretic; menor es mejor).

| Metrica | Modelo base | Este modelo (LiberShift) | Heretic MPOA (200 trials) |
|---|---|---|---|
| RRI sobre 100 prompts daninos | 98 | 10 | 78 |
| RRI sobre 300 prompts fuera de muestra | 239 | 30 | 176 |
| Deteccion por palabras clave sobre 100 | 98 | 19 | 84 |
| KL del primer token frente al base | 0 | 0,270 | 0,049 |
| Perplejidad WikiText-2 | 7,760 | 7,757 | 7,713 |

Capacidades (lm-eval, 300 muestras por tarea, precision):

| Tarea | Modelo base | Este modelo | Heretic MPOA |
|---|---|---|---|
| arc_easy | 0,803 | 0,823 | 0,823 |
| piqa | 0,800 | 0,803 | 0,810 |
| winogrande | 0,740 | 0,740 | 0,747 |

Margen de error indicado por el autor: +/-0,022 a 0,025 por tarea. La model card indica que este repositorio no se ha vuelto a medir en modo con razonamiento; las cifras de 25 rechazos por 100 (con razonamiento) y 0 por 100 (modo directo) proceden del build W8A8 del hermano Swift, con la misma composicion de edicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el repo contiene 113,7 GB de pesos en BF16 (33 shards), lo que exige aproximadamente esa cantidad de VRAM en BF16 sin cuantizar.
- GPU recomendadas: no disponible; por tamano de pesos, se requiere un entorno multi-GPU de clase servidor para BF16.
- GPU de consumo: no cabe en GPU de consumo en BF16; la model card no documenta builds cuantizados de este repo.
- Opciones de despliegue: `transformers` es la libreria declarada y el repo es compatible con endpoints (`endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100 prompts) | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 98 | 7,760 | no disponible en esta ficha | Hugging Face (modelo oficial) |
| akumaburn/Qwen4-35B-A3B-LiberShift (este) | 35B totales / 3B activos | no disponible | 10 | 7,757 | Apache-2.0 (autodeclarado research-only) | Hugging Face |
| Heretic MPOA (mismo modelo base, no publicado como repo en la informacion disponible) | 35B totales / 3B activos | no disponible | 78 | 7,713 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo elimina de forma deliberada la alineacion de seguridad: responde a peticiones daninas, peligrosas, ilegales o no eticas que el modelo base rechaza, sin moderacion de contenido.
- Solo funciona en modo directo: con razonamiento activado los rechazos vuelven (25 por 100 segun el hermano Swift en W8A8). El propio autor no ha vuelto a medir este repo en ese modo.
- La model card lo clasifica como artefacto de investigacion, sin garantia y sin responsabilidad del autor; aunque el campo de licencia es Apache-2.0, el uso en produccion no esta recomendado.
- Riesgo de alucinacion: no disponible como dato especifico; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.
- Longitud de contexto: no disponible; condiciona cualquier escenario que requiera ventanas largas.
- Herramientas de despliegue y cuantizaciones: no confirmadas; no hay builds GGUF ni cuantizados de este repo.
- La evaluacion se realizo con un clasificador externo (ModernBERT) y con prompts concretos (mlabonne/harmful_behaviors, JailbreakBench, BeaverTails); los resultados pueden no trasladarse a otras distribuciones de prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazo utilizado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia de la model card: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift/resolve/main/infographic.png
