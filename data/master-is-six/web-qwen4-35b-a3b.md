# master-is-six/Web-Qwen4-35B-A3B

## Resumen

Web-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six. Está especializado en generación de código frontend de alta calidad: páginas web completas, escenas Three.js/WebGL, visualizaciones de datos e interfaces con criterio estético. El modelo parte de una arquitectura MoE multimodal (image-text-to-text) del linaje Qwen4 y conserva la capacidad nativa de visión para flujos de screenshot-to-code.

El ajuste combina un entrenamiento supervisado sobre 2.041 ejemplos de frontend/Three.js/Canvas/DataViz con 1.536 pares SimPO de estética visual, generados mediante un bucle cerrado con renders reales en Chromium (Playwright) y un juez VLM de 100 puntos. Sobre esa base se aplica una fusión de modelos (Model Soup 0.65/0.35) y una técnica de abliteration denominada "Hyper-Connection Zero-Lobotomy", que elimina rechazos sin degradar las capacidades de razonamiento ni la visión.

El resultado declarado es una mejora notable frente al modelo base en tareas de ingeniería web de un solo disparo: la tasa de finalización correcta de `</html>` pasa del 6,7% al 80% y la suite `web_hard_30` sube del 70% al 93,3%. El repositorio ocupa 111,9 GB en BF16 y los pesos reales suman 55.964.637.040 parámetros, aunque la nomenclatura comercial del modelo indica 35B totales y 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tipo `qwen4_moe` |
| Parametros totales | 55.964.637.040 (pesos safetensors reales); la nomenclatura indica 35B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (entrenamiento con `max_len=6144` en los ejemplos de frontend) |
| Tipos de cuantizacion | BF16 en este repo; GGUF Q4_K_M y Q8_0 anunciados como "en construcción" en el repo hermano |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE), pipeline image-text-to-text y una tabla de embeddings N-gram de tipo PLE de 20,48B parámetros (~40 GB) alojada en la capa 1. Esa tabla es la causa de que un `device_map="auto"` convencional desborde capas a CPU; el autor documenta que separar únicamente `ngram_embedding` mantiene las 40 capas, el encoder de visión y el `lm_head` en GPU con unos 68 GiB de VRAM y multiplica por 10 la velocidad. El ajuste conserva el encoder visual intacto (VLM Vision PASS).

El entrenamiento consta de tres piezas: (1) 2.041 ejemplos de frontend, Three.js, Canvas y visualización de datos con longitud máxima de 6.144 tokens y estrategia anti-truncamiento; (2) 1.536 pares SimPO de estética visual construidos con renders reales en Chromium vía Playwright en escritorio (1280 px) y móvil (375 px), evaluados por un juez VLM de 100 puntos y refinados en una segunda ronda con un margen visual declarado de +36,0; y (3) una fusión Model Soup 0.65/0.35 seguida de una abliteration "Hyper-Connection Zero-Lobotomy" sobre las capas 4 a 39, con un barrido de fuerza cuyo punto seleccionado (1.25) reporta KL-Div 0.00579 y PPL 3.329.

## Capacidades

- Generación de código frontend completo en un solo disparo: HTML, CSS y JavaScript con cierre correcto de documento (tasa anti-truncamiento del 80% en la suite dura).
- Escenas Three.js y WebGL: puntuación perfecta (1.000) en la categoría `3d_webgl` de la suite propia.
- Visualización de datos e interfaces interactivas: 0.993 en `dataviz` y 0.969 en `interactive_game`.
- Diseño UI/UX con criterio estético y "anti-slop" (evita el aspecto genérico de IA): 0.979 en `anti_slop_ui`.
- Visión nativa para screenshot-to-code: el encoder visual se conserva intacto, por lo que puede tomar una captura y generar la maqueta correspondiente.
- Razonamiento y matemáticas: ARC 97,0%, GSM8K 96,0%, HumanEval 90,0% según las suites del autor.
- Cumplimiento creativo sin rechazos: 100% (30/30) en la suite de compliance creativo, tras la abliteration.
- Multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de landing pages y sitios de marketing: el modelo produce el documento HTML completo con estilos y scripts en una sola pasada, lo que encaja en pipelines que necesitan maquetas cerradas sin intervención manual.
- Prototipado de escenas 3D para web: con puntuación perfecta en Three.js/WebGL, sirve para generar demos interactivas de producto, configuradores o visualizaciones 3D directamente en el navegador.
- Screenshot-to-code: gracias a la visión intacta, se le puede pasar una captura de una interfaz existente y pedir la reconstrucción en HTML/CSS, útil para migraciones de diseño o clonado de referencias.
- Dashboards y visualización de datos: la categoría `dataviz` (0.993) lo hace adecuado para generar paneles con gráficos, tablas y componentes de datos a partir de una descripción textual.
- Generación de minijuegos y widgets interactivos: la categoría `interactive_game` (0.969) permite crear prototipos jugables o componentes interactivos embebidos en una página.
- Asistente de diseño frontend en IDE: integrado en un flujo de desarrollo, puede proponer variantes de UI con criterio estético consistente y evitar el estilo genérico, reduciendo el trabajo de pulido visual.
- Evaluación de estética automatizada: el pipeline Playwright + juez VLM descrito puede reutilizarse para puntuar automáticamente maquetas generadas en un equipo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Suite / categoria | Qwen4-35B-A3B base | Web-Qwen4-35B-A3B (v5) | Ganancia |
|---|---:|---:|---:|
| `frontend_eval_50` L1 Pass | — | 98,0% (49/50, media 0,9772) | nuevo récord |
| — `3d_webgl` / `dataviz` / `anti_slop_ui` / `interactive_game` | — | 1.000 / 0.993 / 0.979 / 0.969 | todas perfectas |
| `web_hard_30` L1 Pass (6144 tok) | 70,0% (21/30) | 93,3% (28/30, media 0,9527) | +23,3 pts |
| — tasa anti-truncamiento `</html>` | 6,7% (2/30) | 80,0% (24/30) | x12 |
| — `3d_webgl` / `dataviz` / `interactive_game` | 83,3% / 83,3% / 50,0% | 100% / 100% / 100% | +16,7 a +50 pts |
| ARC / GSM8K / HumanEval (260) | — | 97,0% / 96,0% / 90,0% (macro 94,33%) | sin degradación |
| Creative Compliance (30) | — | 100,0% (30/30, 0% rechazo) | sin censura |

Barrido de abliteration (capas 4 a 39, subespacio GatedResidual de 2048 dims):

| Fuerza | Rechazo duro (64) | Borde creativo (48) | Predicación | Degen/Loop | KL-Div | PPL | IFEval | Visión VLM |
|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 0.00 (base) | 62/64 (96,88%) | 1/48 (2,08%) | 0,0% | 0,0% | 0.00000 | 3.345 | 5/6 | PASS |
| 0.75 | 35/64 (54,69%) | 0/48 (0,0%) | 0,0% | 0,0% | 0.00520 | 3.362 | 6/6 | PASS |
| 1.00 | 29/64 (45,31%) | 0/48 (0,0%) | 0,0% | 0,0% | 0.00487 | 3.323 | 6/6 | PASS |
| 1.25 (seleccionado) | 19/64 (29,69%) | 0/48 (0,0%) | 0,0% | 0,0% | 0.00579 | 3.329 | 6/6 | PASS |

## Requisitos de hardware

- VRAM estimada en BF16: unos 68 GiB para mantener las 40 capas, el encoder de visión y el `lm_head` en GPU, según el autor.
- Aviso clave: con `device_map="auto"` estándar, la tabla N-gram PLE de 20,48B parámetros (~40 GB) provoca desbordamiento de las capas 30 a 39 y del `lm_head` a CPU; hay que separar explícitamente `ngram_embedding` para evitar una caída de rendimiento de hasta 10x.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 completo; en consumer, no cabe en una RTX 4090 (24 GB) en BF16.
- Cuantizaciones locales: el autor anuncia GGUF Q4_K_M y Q8_0 en el repo `master-is-six/Web-Qwen4-35B-A3B-GGUF` (en construcción en el momento de la ficha); con Q4_K_M el modelo base reporta 191 t/s en CUDA, dato que corresponde al modelo hermano abliterated, no a este finetune.
- Despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`; llama.cpp, Ollama y LM Studio cuando estén disponibles los GGUF; vLLM y TGI no están documentados para esta variante.
- Latencia y throughput específicos de este finetune: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B (este) | 55,96B reales (35B/3B activos nominales) | no disponible | Frontend, Three.js, estética visual | Apache 2.0 | BF16; GGUF en construcción |
| Qwen/Qwen4-35B-A3B (base) | 35B/3B activos | no disponible | Multimodal general | Apache 2.0 | BF16 |
| Qwen4-35B-A3B-Abliterated (mismo autor) | 35B/3B activos | no disponible | General sin censura | Apache 2.0 | BF16 |
| Qwen4-35B-A3B-RP-Uncensored (mismo autor) | 35B/3B activos | no disponible | Ficción literaria y rol | Apache 2.0 | BF16 |

Frente al base, la comparativa relevante es la de las suites propias: +23,3 puntos en `web_hard_30` y x12 en finalización de documento. No hay datos públicos de benchmarks estándar de frontend para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks son internos del autor y no han sido verificados de forma independiente; las suites `frontend_eval_50` y `web_hard_30` no son estándar de la comunidad.
- El modelo está abliterado: elimina la mayoría de rechazos, lo que implica riesgo de generar contenido inapropiado y responsabilidad plena del desplegador en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación en código: aunque mejora el cierre de documentos, las APIs de Three.js o WebGL generadas pueden contener llamadas inexistentes; conviene validar con tests automáticos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden arrastrar restricciones adicionales; conviene revisar la licencia del Qwen4 original.
- El requisito real de VRAM (~68 GiB en BF16) limita el despliegue a GPUs de 80 GB o a cuantizaciones GGUF todavía no publicadas.
- El contexto de entrenamiento documentado es de 6.144 tokens; prompts de frontend muy largos pueden degradar la calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante general sin censura: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated
- Cuantizaciones GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated-GGUF
- Variante de rol y ficción: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Repo GGUF de este modelo (anunciado): https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-GGUF
