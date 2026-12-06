# maxgfr/poucet

## Resumen

Poucet-30 es un modelo de lenguaje de 29,9 millones de parámetros desarrollado por maxgfr dentro del proyecto Neoteny, un marco de investigación sobre aprendizaje continuo y memoria episódica en modelos pequeños. Se entrenó sobre el corpus BabyLM-2026-Strict (el régimen de bajo número de tokens de la iniciativa BabyLM), complementado con Wikipedia y un conjunto sintético propio denominado neoteny-world. Su rasgo distintivo no es el rendimiento en tareas generales, sino la incorporación de un almacén de memoria episódica externo ("store") que le permite responder preguntas sobre hechos que nunca vio durante el entrenamiento.

El modelo se presenta como una "base de gestación" (seed 0) con arquitectura tipo Llama y licencia Apache 2.0. La model card documenta un proceso de validación pre-registrado con puertas de evaluación (G0, K0b, G0c, G0k, G0t) y publica tanto los resultados favorables como los fallidos, algo poco habitual. En la puerta principal, G0, el modelo alcanza un 84,4% de exact match en modo open-book sobre marcos de pregunta retenidos, frente a un 0,98% en closed-book, lo que sugiere que la memoria externa es la que aporta la capacidad de respuesta.

Es relevante ahora por su enfoque: explora si un modelo de menos de 30 millones de parámetros puede adquirir conocimiento factual mediante memoria episódica recuperable en lugar de parámetros, y si ese conocimiento puede consolidarse después en los pesos mediante autodestilización. Los resultados de consolidación (M3, M3b, M5a) son mayoritariamente negativos o exploratorios, y el autor los reporta como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`), con almacén de memoria episódica externo y red de punteros (pointer network) |
| Parametros totales | 29.893.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (fichero canónico publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 29,9 millones de parámetros, aumentado con un mecanismo de memoria episódica: un almacén de "pebbles" (hechos direccionables) consultado mediante una red de punteros, con reglas de conflicto entre hechos hermanos. El entrenamiento se realizó sobre BabyLM-2026-Strict, Wikipedia y el conjunto sintético maxgfr/neoteny-world, en un régimen de "gestación" con un número de tokens humanos comparable al de un niño pequeño (el control G0t se ejecutó con 902 pasos equivalentes). La model card menciona además autodestilización nocturna en bloques de hábitos (habit blocks) y adaptadores LoRA como mecanismo de consolidación posterior.

Las innovaciones técnicas destacables son el propio almacén episódico con recuperación por dirección (AUC 1.000 en la prueba G0k), la autodestilización con replay KL de canon y una búsqueda de línea de compromiso (a ∈ {1, ½, ¼}) para mezclar pesos nuevos y antiguos, y la compilación a WebAssembly para inferencia en navegador. El modelo se distribuye con un fichero GGUF Q8_0 que la model card identifica como base canónica tras verificar que no pierde exactitud frente al checkpoint fp32 (84,4% frente a 84,4% en G0).

## Capacidades

- Generación de texto en inglés con vocabulario y sintaxis propios de un modelo entrenado con presupuesto de tokens reducido (perplejidad de 50,5 en el split de desarrollo de texto humano con memoria desactivada).
- Memoria episódica: responde preguntas sobre hechos almacenados que no aparecen en los pesos, con un 84,4% de exact match en open-book sobre marcos de pregunta retenidos.
- Recuperación por dirección: recall@4 del 100% del hecho correcto a partir de claves de marcos retenidos, con distractores hermanos.
- Conocimiento canónico en closed-book: 93,2% de exact match sobre hechos vistos con frecuencia durante la gestación.
- Competencia gramatical limitada: 70,1% en BLiMP (67k pares) en el paso 6.000.
- Autodestilización nocturna: capacidad experimental de mover hechos nuevos a los pesos (hasta 55,1% de exact match closed-book en la configuración exploratoria M3b).
- Inferencia en navegador mediante WebAssembly, con demo en Hugging Face Spaces y en GitHub Pages.
- Soporte de tool calling, function calling, agentes, visión, audio y modo de razonamiento: no disponible.

## Casos de uso

- Demostración educativa de memoria episódica en modelos pequeños: el modelo y su explicador interactivo permiten mostrar paso a paso cómo un transformer de 30 millones de parámetros recupera un hecho almacenado en lugar de generarlo desde los pesos, útil en docencia e investigación sobre interpretabilidad.
- Investigación sobre aprendizaje continuo: sirve como banco de pruebas reproducible para experimentos de consolidación de conocimiento mediante autodestilización y replay, con puertas de evaluación pre-registradas y código público.
- Prototipado de asistentes con base de conocimiento externa: el patrón store + pointer network se puede replicar para responder preguntas sobre catálogos pequeños (por ejemplo, fichas de producto o entradas de FAQ) sin reentrenar el modelo.
- Inferencia en navegador sin servidor: al compilarse a WebAssembly y publicarse en GGUF Q8_0, puede ejecutarse íntegramente en el cliente para demos de privacidad por diseño, donde los datos no salen del dispositivo.
- Evaluación de técnicas de cuantización en modelos minúsculos: el par fp32/Q8_0 con métricas idénticas (84,4% en ambos) ofrece un punto de referencia para estudiar la degradación por cuantización en modelos por debajo de 50 millones de parámetros.
- Estudio de currículos de bajo presupuesto de tokens: al seguir el régimen BabyLM, es adecuado para comparar estrategias de composición de datos y número de tokens en condiciones controladas.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia / umbral |
|---|---|---|
| G0 open-book exact match (paso 6.000) | 84,4% | umbral ≥ 70% (pasa) |
| G0 closed-book exact match | 0,98% | baseline valor más frecuente 1,17% |
| K0b recall@4 del hecho correcto | 100,0% | umbral ≥ 90% (pasa); azar 0,0% |
| G0c closed-book en hechos canónicos | 93,2% | umbral ≥ 80% (pasa) |
| G0k AUC del coseno de dirección | 1.000 | umbral ≥ 0,98 (pasa) |
| G0t ratio de perplejidad frente a gemelo sin store | 2,43 (102,2 frente a 42,1) | umbral ≤ 1,05 (falla) |
| G0t BLiMP frente a gemelo | 60,0% frente a 61,5% (−1,5 puntos) | dentro de 2 puntos (pasa) |
| BLiMP completo (67k pares, paso 6.000) | 70,1% | no disponible |
| Perplejidad en texto humano (dev, 262k tokens, memoria off) | 50,5 | no disponible |
| G0 a lo largo de la gestación (open/closed) | paso 1.500: 92,2%/0,8%; 3.000: 90,0%/1,4%; 4.500: 86,5%/1,0%; 6.000: 84,4%/1,0% | no disponible |
| M3b exploratorio (mejor noche) | 55,1% closed-book EM, canon 94,5%, BLiMP 67,0% | fuera de pre-registro |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,9 millones de parámetros, unos 120 MB de pesos); alrededor de 30-40 MB en GGUF Q8_0.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; cabe holgadamente en GTX 1050, RTX 3060, RTX 4090, A100 y H100, aunque en estos dos últimos el modelo está muy infrautilizado.
- Cabe en GPU de consumo y en CPU; también en navegador mediante WebAssembly.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), text-generation-inference (el tag `text-generation-inference` figura en el repo) y ejecución WASM en navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poucet-30 | 29,9 M | no disponible | Transformer Llama + memoria episódica externa | Apache 2.0 | Hugging Face, GGUF, WASM |
| SmolLM-135M | 135 M | 2.048 tokens (versión base) | Transformer decoder-only estándar | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Transformer Llama con entrenamiento en 3 billones de tokens | Apache 2.0 | Hugging Face |
| Modelos BabyLM de referencia | 10-100 M | variable | Transformers entrenados con presupuesto tipo BabyLM | variable | Hugging Face (organización BabyLM) |

La comparación directa es difícil: Poucet-30 no compite en rendimiento general con SmolLM o TinyLlama, sino que propone un mecanismo de memoria distinto. Los datos de benchmarks de los modelos alternativos en esta tabla no se han incluido porque no formaban parte de la información proporcionada.

## Limitaciones y advertencias

- El control G0t falla: con el mismo número de tokens humanos, la perplejidad del modelo con memoria desactivada es 2,43 veces la de un gemelo sin store; el autor señala que el calendario de learning rate confunde la comparación, pero el veredicto pre-registrado se mantiene como fallo.
- La consolidación en pesos (M3, puerta G1) falla: todas las configuraciones del grid registrado pierden más de 3 puntos de exact match canónico (entre 8,5 y 70,5 puntos), por lo que no se eligió ninguna configuración nocturna.
- Los resultados M3b y M5a son exploratorios y quedan fuera del pre-registro; en M5a, tras cinco noches consecutivas, el exact match canónico cae 6,5 puntos por debajo de la base y los lotes posteriores se aprenden peor.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- El conocimiento factual depende del almacén externo: sin él, el rendimiento closed-book cae al nivel del baseline trivial (0,98% frente a 1,17%).
- La competencia lingüística general es limitada (BLiMP 70,1%, perplejidad 50,5 en texto humano), coherente con un presupuesto de entrenamiento tipo BabyLM; no es adecuado para generación de texto de producción.
- Riesgo de alucinación en generación libre: no hay datos publicados sobre tasas de factualidad fuera del marco de preguntas evaluado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está pensado para ello y su rendimiento no lo justifica; conviene citar el paper y el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/poucet
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/maxgfr/poucet
- Demo en navegador: https://maxgfr.github.io/neoteny/
- Explicador interactivo: https://maxgfr.github.io/neoteny/explain/
- Paper (DOI): https://doi.org/10.5281/zenodo.24843308
- Paper (PDF): https://maxgfr.github.io/neoteny/paper/neoteny-technical-report.pdf
- Código: https://github.com/maxgfr/neoteny
- Colección Neoteny: https://huggingface.co/collections/maxgfr/neoteny-6b12fef5515611af368a47da
- Dataset BabyLM-2026-Strict: https://huggingface.co/datasets/BabyLM-community/BabyLM-2026-Strict
- Dataset neoteny-world: https://huggingface.co/datasets/maxgfr/neoteny-world
