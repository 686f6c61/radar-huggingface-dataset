# maxgfr/s5-lite

## Resumen

s5-lite es un modelo de decisión de 17 millones de parámetros publicado por el desarrollador independiente maxgfr bajo licencia Apache 2.0. No es un modelo generativo: recibe un estado, una pregunta y un conjunto de opciones (cada una con una definición de una línea) y devuelve, en un único forward pass, probabilidades calibradas sobre esas opciones. Está construido sobre el encoder Ettin-17M (familia ModernBERT) afinado en su totalidad y se distribuye como un único archivo GGUF de 20,7 MB en cuantización q8_0 que se ejecuta en el navegador vía WebAssembly en torno a 20 ms por decisión.

Su rasgo distintivo es la arquitectura que el autor llama "iso": a diferencia del formato habitual de los modelos de clasificación zero-shot, donde cada opción atiende a las demás y a su propia clave, aquí cada opción atiende únicamente al estado, a la pregunta y a su propia definición. La clave que se asigna a la opción (`billing`, `yes`, `A`) nunca llega al modelo, de modo que reordenar las opciones o renombrar las claves no puede alterar las probabilidades; es una propiedad garantizada por construcción y verificada con tests exactos, no medida empíricamente.

Es relevante ahora como artefacto de investigación reproducible: el autor publica la pre-registración, los resultados fallidos incluidos y un informe técnico, y advierte explícitamente que este checkpoint se publicó sin pasar las compuertas de calidad previstas. Sirve como banco de pruebas para decisiones que el usuario redacta a medida, no como clasificador de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin-17M, familia ModernBERT) con atención "iso" entre estado, pregunta y opciones |
| Parámetros totales | 17.060.097 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8_0 (archivo publicado, 20,7 MB); pesos f32 de referencia para comparación |
| Idiomas soportados | inglés únicamente (no existe versión en francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor propio skycmd; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin-17M, un ModernBERT de 17 millones de parámetros, y se afina en su totalidad. La innovación es el enmascaramiento de atención "iso": el estado atiende solo al estado; la pregunta atiende al estado y a la pregunta; cada opción i atiende al estado, a la pregunta y a la opción i únicamente, compartiendo posiciones. Cada opción se lee exclusivamente a través de su definición, nunca a través de su clave. El estado se codifica una sola vez y se reutiliza para todas las preguntas que se hagan sobre él. De esta construcción se derivan dos garantías comprobadas con tests exactos (tolerancia 1e-6, en nativo y en WASM): la reordenación de opciones no cambia ninguna probabilidad y el renombrado de claves, incluido el intercambio de sí y no, tampoco.

El entrenamiento se realizó con mlx-rs en Rust puro sobre el dataset `LocalLLaMA/typed-decisions`. Este checkpoint concreto (`long-b-s0`) es una ejecución más larga de 8.000 pasos de la configuración iso, añadida para la demo fuera de las tres apuestas pre-registradas de la fase s5 (que fallaron todas) y seleccionada por NLL de validación; se publicó sin compuerta de calidad. La construcción de datos de entrenamiento (`sky-data s5-build`) no se republica, aunque las fuentes están fijadas en DATA_LICENSES.md. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO; el pipeline es de clasificación zero-shot, no generativo.

## Capacidades

- Clasificación zero-shot con opciones definidas por el usuario: devuelve probabilidades calibradas sobre un conjunto arbitrario de opciones en un solo forward pass.
- Invariancia a reordenación de opciones y a renombrado de claves, garantizada por construcción.
- Reutilización del estado codificado para múltiples preguntas sobre el mismo contexto.
- Ejecución en navegador mediante WebAssembly, con latencia en torno a 20 ms por decisión.
- Despliegue en Node, Python, CLI y servidor a través del motor skycmd.
- Cuantización q8_0 con deriva de calibración medida (ECE entre −0,0045 y +0,0173 según el conjunto de test).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de decisión, no un LLM.

## Casos de uso

- Clasificación de intenciones en prototipos: dado un turno de usuario como estado y un conjunto de intenciones con definiciones de una línea, el modelo devuelve la distribución de probabilidad sobre ellas; útil para iterar sobre definiciones antes de fijar un esquema definitivo.
- Detección de fin de turno en demos interactivas: el estado es el historial de conversación y la pregunta es si el turno ha terminado; la latencia de 20 ms y la ejecución en WASM permiten probarlo directamente en el navegador sin backend.
- Enrutamiento de herramientas en fase de diseño: con opciones como "buscar", "calcular" o "responder", cada una con su definición, sirve para explorar esquemas de enrutamiento antes de comprometerse con un modelo mayor.
- Etiquetado exploratorio de pequeños lotes: para conjuntos de cientos de ejemplos donde el usuario redacta las categorías, el modelo ofrece una primera asignación con probabilidades que permiten priorizar la revisión manual.
- Investigación sobre calibración y robustez: el checkpoint, sus resultados y sus fallos documentados permiten reproducir experimentos sobre invariancia a etiquetas, sensibilidad a paráfrasis y deriva de cuantización.
- Educación y demostración de arquitecturas de atención restringida: el código en Rust y el informe técnico permiten estudiar cómo el enmascaramiento "iso" elimina por construcción ciertos sesgos posicionales y de etiqueta.
- Filtrado previo de bajo coste en local: para descartar candidatos evidentes antes de invocar un modelo mayor, siempre con umbrales por tarea y sin usarlo como guardrail directo.

## Benchmarks y rendimiento

| Conjunto | Exactitud [IC 95 %] | Nota |
|---|---|---|
| typed-decisions test (2.000 preguntas) | 0,696 [0,675; 0,716] | oscar-1-17m obtiene 0,682 en los mismos registros |
| amazonpolarity (zero-shot) | 0,771 | clase mayoritaria 0,523 |
| wikitoxic toxicaggregated (zero-shot) | 0,674 | clase mayoritaria 0,509 |
| hwu64 (zero-shot, 8 opciones) | 0,763 | contaminación vía teacher no descartada |
| sib200 en (zero-shot, 7 opciones) | 0,549 | clase mayoritaria 0,250 |
| casos de demo en inglés | 21 / 30 | compuerta del 90 % no superada |

Robustez y coherencia (conjuntos de test fuera de entrenamiento):

| Prueba | Resultado |
|---|---|
| Reasignación de etiquetas (intercambio sí/no) | 0 % de cambios, garantizado |
| Definiciones parafraseadas | 26 % de respuestas cambian (0,696 → 0,602) |
| Distractores (JevOut-lite) | 6,8 % de cambios con el peor distractor |
| Cuantización q8_0 frente a f32 | ECE varía entre −0,0045 y +0,0173; +0,0037 en typed-decisions (0,0883 → 0,0920) |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en q8_0 (archivo de 20,7 MB más overhead del motor); los pesos f32 de referencia ocupan aproximadamente 68 MB.
- GPU: no requiere GPU; está diseñado para CPU y para ejecución en navegador vía WASM.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, incluidos dispositivos móviles con soporte WASM.
- Opciones de despliegue: motor skycmd (binario `skycmd`, disponible vía `cargo install --git https://github.com/maxgfr/skycmd sky-serve`), con soporte para navegador, Node, Python, CLI y servidor. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia: en torno a 20 ms por decisión en el navegador; no se publican datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s5-lite | 17,06 M | no disponible | Clasificación zero-shot con atención "iso", motor propio | Apache 2.0 | GGUF en Hugging Face, demo en Spaces |
| oscar-1-17m | 17 M (aproximado) | no disponible | Clasificación zero-shot; 0,682 en typed-decisions test | no disponible | no disponible |
| Ettin-17M (base) | 17 M | no disponible | Encoder ModernBERT; base del afinado | no disponible | Hugging Face |
| Modelos de clasificación zero-shot de mayor tamaño (p. ej. familia DeBERTa NLI) | cientos de millones | 512 típicamente | Clasificación por inferencia natural | variable | Hugging Face |

La comparación directa con oscar-1-17m solo está documentada en el conjunto typed-decisions, donde s5-lite supera ligeramente (0,696 frente a 0,682). No se dispone de datos de benchmarks comparables con otros clasificadores zero-shot en la información proporcionada.

## Limitaciones y advertencias

- Tareas desequilibradas sí/no: en cuatro conjuntos de test (biasframes intent y sex, wikitoxic insult y threat) rinde peor que responder siempre la clase mayoritaria; sobrepredice la clase positiva rara. No debe usarse como guardrail sin umbrales por tarea.
- Calibración: los finalistas de 2.000 pasos de la misma configuración eran infraconfiados en decisiones tipadas (confianza media 0,59 para una exactitud de 0,71 en validación); las temperaturas se ajustaron en un conjunto de validación dominado por otras fuentes y no se midieron en este checkpoint.
- Sin escalado controlado: con los datos de calibración pre-registrados, Learn-then-Test no certificó ningún umbral de aceptación con α ≤ 10 %. Con todas las preguntas de calibración en inglés, que no son intercambiables con el banco, aceptaría el 11,5 % del banco con α = 5 % y el error de esas respuestas es del 7,0 %: la garantía no sobrevive al cambio de distribución.
- Robustez a la redacción: el 26 % de las respuestas cambian al parafrasear las definiciones; la robustez es aprendida, no garantizada.
- Solo inglés; no hay versión en francés ni en castellano.
- Publicado sin compuerta de calidad: es un artefacto de demostración e investigación, no un clasificador de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de asignación errónea de probabilidad en opciones mal definidas o fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción.
- No es compatible con el ecosistema llama.cpp, lo que limita su integración en pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s5-lite
- Demo en Spaces: https://huggingface.co/spaces/maxgfr/s5-lite
- Space del proyecto: https://huggingface.co/spaces/maxgfr/skycmd
- Código fuente (Rust): https://github.com/maxgfr/skycmd
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s5-october-2026
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Pre-registración: https://github.com/maxgfr/skycmd/blob/main/docs/s5-prereg.md
- Guía "Use it for real": https://maxgfr.github.io/skycmd/use/
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset de evaluación: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset de evaluaciones: https://huggingface.co/datasets/maxgfr/skycmd-evals
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1
