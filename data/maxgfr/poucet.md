# maxgfr/poucet

## Resumen

Poucet-30 es un modelo de lenguaje de 29,9 millones de parámetros desarrollado por el autor independiente maxgfr, orientado a la investigación en memoria episódica y aprendizaje continuo en modelos pequeños. Se presenta como una "base de gestación" (seed 0) dentro de un programa experimental más amplio, con etiquetas que remiten a BabyLM, memoria episódica, neotenia, autodestilación y redes de punteros. El modelo se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente para inglés.

La propuesta central es separar el conocimiento en dos componentes: los pesos del modelo (conocimiento de "canon", aprendido durante el preentrenamiento) y un almacén externo de "pebbles" (hechos episódicos consultables en inferencia). Los resultados preinscritos muestran que con el almacén activo el modelo responde correctamente al 84,4 % de preguntas sobre hechos que nunca vio en entrenamiento, mientras que sin almacén cae al 1,0 %, cerca de la línea base trivial del 1,17 %. Esta separación es la que hace relevante al modelo para quienes investigan memorización, recuperación y olvido catastrófico a pequeña escala.

El modelo no es un asistente generalista ni compite en benchmarks estándar de razonamiento o código. Su valor es metodológico: gates preinscritos, controles ablativo (G0t) y experimentos de "noches" de autodestilación con resultados mixtos y documentados públicamente, incluidos los fallos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags: llama, transformers) con mecanismo de memoria episódica externa y pointer network; detalles completos no disponibles |
| Parámetros totales | 29.893.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (fichero GGUF publicado); fp32 en el checkpoint de referencia |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Datasets de entrenamiento | BabyLM-community/BabyLM-2026-Strict, wikimedia/wikipedia, maxgfr/neoteny-world |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 2.760 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Llama de 29,9 millones de parámetros, aumentado con un almacén de memoria episódica ("store" de pebbles) y un componente de pointer network que permite recuperar hechos por dirección. El entrenamiento se realizó sobre el corpus BabyLM-2026-Strict, Wikipedia y el dataset propio neoteny-world, con un total de 6.000 pasos de gestación. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

El programa de entrenamiento está estructurado en gates preinscritos (tag `prereg-v1`) con umbrales fijados de antemano. El gate G0 (lectura en modo open-book) pasa con 84,4 % de exact match frente a un umbral del 70 %, y el control closed-book se mantiene en 0,98 % frente a una línea base de 1,17 %. El gate G0t, que compara el modelo con almacén contra un gemelo sin almacén con el mismo número de tokens humanos, falla en perplejidad (ratio 2,43 frente al umbral de 1,05), aunque un apéndice exploratorio con ventanas crudas reduce el ratio a 1,11 y señala que el schedule de learning rate confunde la comparación. El gate G1 (autodestilización nocturna hacia LoRA o bloques de hábitos) falla: ninguna configuración del grid registrado conserva el canon dentro de los 3 puntos exigidos.

Como innovación destacable, el modelo documenta experimentos de "noches" de autodestilización con replay KL de canon (M3b), noches encadenadas (M5a) y trabajo exploratorio posterior sobre erosión del canon, todos ellos fuera de la preinscripción y reportados con sus fallos. El mejor resultado exploratorio alcanza 55,1 % de exact match closed-book con canon a −1,5 puntos y BLiMP a +0,3 puntos.

## Capacidades

- Generación de texto en inglés con un vocabulario y una capacidad limitados por sus 29,9 millones de parámetros.
- Recuperación de hechos episódicos desde un almacén externo ("pebbles") mediante pointer network, con recall@4 del 100 % sobre direcciones aleatorias en el conjunto de evaluación.
- Responder preguntas sobre hechos no vistos en entrenamiento cuando el almacén está activo (84,4 % de exact match en open-book).
- Conocimiento de "canon" en pesos: 93,2 % de exact match closed-book sobre hechos vistos con frecuencia durante la gestación.
- Discriminación de direcciones de memoria: AUC de 1,000 al comparar un hecho con un hecho hermano (regla de conflicto activada).
- Capacidad lingüística básica medida con BLiMP: 70,1 % en el paso 6.000.
- Ejecución en navegador vía WebAssembly (tag wasm, in-browser) con el fichero GGUF Q8_0.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en memoria episódica en modelos pequeños: el modelo permite estudiar la separación entre conocimiento en pesos y conocimiento en almacén externo con gates preinscritos y controles ablativo, algo poco habitual en modelos de este tamaño.
- Estudio de olvido catastrófico: los experimentos M3, M3b y M5a documentan cómo la autodestilización de nuevos hechos erosiona el canon existente, lo que sirve como banco de pruebas para técnicas de replay y regularización.
- Demostración educativa en navegador: el fichero GGUF Q8_0 y la etiqueta wasm permiten ejecutar el modelo en el cliente sin backend, útil para enseñar inferencia de LLM en entornos restringidos.
- Evaluación de cuantización: la model card reporta que Q8_0 mantiene exactamente el 84,4 % de G0 frente a fp32, lo que convierte al modelo en un caso de estudio de robustez a la cuantización en modelos diminutos.
- Reproducción de pipelines de evaluación: los gates están definidos en `prereg/gates.yaml` con hash sha256 y leídos por un job documentado, lo que facilita replicar el protocolo en otros modelos pequeños.
- Benchmark de tokenizadores y corpus BabyLM: al entrenar sobre BabyLM-2026-Strict, sirve para comparar estrategias de preentrenamiento con presupuestos de tokens humanos limitados.
- Pruebas de concepto de recuperación aumentada en el borde (edge RAG): el almacén de pebbles y el pointer network ilustran una arquitectura de recuperación externa en un modelo de menos de 30 millones de parámetros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| G0 open-book exact match | 84,4 % | Paso 6.000, dev world, store de 2.048 pebbles con distractores hermanos |
| G0 closed-book exact match | 0,98 % | Línea base most-frequent-value: 1,17 % |
| G0c canon exact match (closed-book) | 93,2 % | Hechos vistos con frecuencia en gestación |
| K0b recall@4 | 100,0 % | Direcciones aleatorias; azar: 0,0 % |
| G0k AUC dirección coseno | 1,000 | Umbral ≥ 0,98; regla de conflicto activada |
| G0t perplejidad (ratio) | 2,43 | Umbral ≤ 1,05; falla. Apéndice con ventanas crudas: 1,11 |
| G0t BLiMP | 60,0 % vs 61,5 % gemelo | Diferencia de 1,5 puntos, dentro del umbral de 2 |
| BLiMP (todos los pares) | 70,1 % | Paso 6.000, 67k pares |
| Perplejidad texto humano | 50,5 | Dev split, 262k tokens, memoria desactivada |
| M3b mejor noche (exploratorio) | 55,1 % closed-book EM | Canon −1,5 puntos, BLiMP +0,3 puntos |
| M5a tras tres noches | Canon −6,5 puntos | Noches 4 y 5 rechazadas por la suite |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (29,9 M de parámetros ≈ 120 MB de pesos) y en torno a 30-40 MB en Q8_0, más el almacén de pebbles y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, e incluso en iGPU. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU y en navegador vía WebAssembly.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama para el fichero GGUF, y ejecución in-browser mediante el tag wasm. El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poucet-30 | 29,9 M | no disponible | Memoria episódica + transformer pequeño | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Modelos BabyLM típicos (p. ej. variantes de 10-100 M) | 10-100 M | variable | Preentrenamiento con presupuesto de tokens humanos | variable, a menudo abierta | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Transformer decoder estándar | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Transformer decoder estándar | Apache 2.0 | Hugging Face |

La comparación directa con modelos de propósito general no es significativa: Poucet-30 no persigue rendimiento en tareas estándar, sino demostrar un mecanismo de memoria episódica con gates preinscritos. Frente a TinyLlama o SmolLM, su tamaño es entre 4 y 37 veces menor y su vocabulario y corpus están restringidos al inglés y a BabyLM. Los datos concretos de benchmarks comparables con otros modelos BabyLM no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El gate G0t falla en perplejidad (ratio 2,43 frente al umbral 1,05): el coste del almacén de memoria no queda separado del schedule de learning rate, y el apéndice exploratorio (ratio 1,11) no cambia el veredicto preinscrito.
- El gate G1 falla: ninguna configuración de autodestilización nocturna conserva el canon dentro de los 3 puntos exigidos; el modelo no incorpora de forma fiable hechos nuevos a los pesos.
- En M5a, tras tres noches encadenadas el canon cae 6,5 puntos por debajo de la base y las noches 4 y 5 son rechazadas por la suite de evaluación.
- El trabajo exploratorio de la issue #36 no cumple sus propios criterios de éxito, según la model card.
- El modelo solo soporta inglés y está entrenado sobre BabyLM-2026-Strict, Wikipedia y neoteny-world; su cobertura lingüística y factual es muy limitada.
- Riesgo de alucinación alto fuera del almacén: closed-book exact match de 0,98 %, prácticamente la línea base trivial.
- No hay datos publicados sobre sesgos; por su corpus y tamaño, cabe esperar sesgos presentes en Wikipedia y BabyLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado para producción generalista y su rendimiento en tareas reales no está evaluado.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- El modelo se declara "gestation base, seed 0": es un artefacto de investigación, no un checkpoint final pulido.

## Enlaces

- Hugging Face: https://huggingface.co/maxgfr/poucet
- Dataset BabyLM-2026-Strict: https://huggingface.co/datasets/BabyLM-community/BabyLM-2026-Strict
- Dataset neoteny-world: https://huggingface.co/datasets/maxgfr/neoteny-world
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Repositorio de código y documentación (referenciado en la model card como "code repository", con `docs/M2.md`, `docs/M2-addendum-g0t.md`, `docs/M3.md`, `docs/M3b.md`, `docs/M5a.md`, `prereg/gates.yaml`): URL no disponible en la información proporcionada
- Ficheros de hábitos exploratorios: `exploratory/m3b/habit-0001.gguf`, `exploratory/m5a/habit-0001.gguf` a `habit-0003.gguf` dentro del repositorio de Hugging Face
