# maxgfr/poucet-demo

## Resumen

Poucet-30 demo build es una compilacion exploratoria del modelo Poucet-30, desarrollado por maxgfr dentro del proyecto neoteny. Se trata de un modelo de lenguaje de tipo transformer con 29,9 millones de parametros, entrenado sobre el dataset BabyLM-2026-Strict junto con Wikipedia y un mundo sintetico generado (neoteny-world). Su proposito no es competir en capacidades generales, sino servir como banco de pruebas para mecanismos de memoria episodica y aprendizaje continuo en modelos pequenos: el modelo escribe y lee "pebbles" (fragmentos de memoria) para recordar hechos que un visitante le cuenta durante una conversacion.

La relevancia de esta build radica en que demuestra, de forma medible, que un modelo de menos de 30 millones de parametros puede recuperar informacion escrita por un usuario en una sesion previa y responder preguntas sobre ella, algo que la base canonica (maxgfr/poucet) no lograba en absoluto. En concreto, la demo build pasa de un 0,2% a un 41,8% de acierto exacto en preguntas sobre marcos de visitante no vistos durante el entrenamiento, y de un 0,0% a un 57,5% en preguntas sobre hechos corregidos.

Es importante subrayar que se trata de una build exploratoria, fuera de la pre-registracion del experimento original (prereg-v1), disenada especificamente para la demo en navegador del proyecto neoteny. El modelo canonico del experimento sigue siendo maxgfr/poucet. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun tags), con modulo de memoria episodica basado en pointer-network |
| Parametros totales | 29.893.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (usado en la evaluacion); safetensors en fp32; no se detallan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de 29,9 millones de parametros etiquetado como "llama" en los tags, con un componente adicional de memoria episodica que el autor describe como pointer-network: el modelo escribe hechos en "pebbles" (unidades de memoria) y posteriormente los recupera mediante un mecanismo de direccionamiento por similitud coseno, con un umbral tau_open que decide si un pebble es suficientemente relevante para leerlo. La evaluacion se realizo sobre ficheros Q8_0 dequantizados a fp32.

El entrenamiento parte de la build canonica maxgfr/poucet (semilla 0, paso 6.000) y anade 3.000 pasos adicionales sobre la misma mezcla de datos mas lineas escritas tal como las teclearian los visitantes, con el fin de que la pagina pueda leer de vuelta lo que un visitante le cuenta. Los datasets declarados son BabyLM-community/BabyLM-2026-Strict, wikimedia/wikipedia y maxgfr/neoteny-world. El autor menciona tecnicas de self-distillation y continual-learning en los tags, pero no se detalla en la informacion disponible la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles a nivel de modelo pequeno (perplejidad humana de 55,0 con memoria desactivada frente a 50,5 de la base canonica).
- Memoria episodica: escribe hechos que el usuario le cuenta y los recupera en preguntas posteriores mediante direccionamiento por coseno con umbral tau_open.
- Correccion de hechos: responde con el valor corregido en el 57,5% de las preguntas sobre un hecho que el visitante rectifico despues.
- Abstención: responde "does not know yet" en el 83,3% de las preguntas sobre hechos que nunca se le contaron.
- Conocimiento de un mundo sintetico generado (neoteny-world): 85,9% de acierto exacto en libro abierto y 0,8% en libro cerrado sobre un almacen de 2.048 hechos.
- Conocimiento canonico: 94,3% de acierto exacto en libro cerrado sobre 512 hechos canonicos.
- Competencia grammatical basica en ingles: 70,5% en BLiMP (67.000 pares).
- Ejecucion en navegador mediante WebAssembly (tag wasm, in-browser) y demo en Hugging Face Spaces.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Demostracion educativa de memoria episodica en modelos pequenos: la build sirve para mostrar, paso a paso, como un modelo escribe y lee recuerdos en una pagina web interactiva, con el explicador interactivo del proyecto como material didactico.
- Investigacion en aprendizaje continuo con modelos de bajo coste: permite experimentar con escritura y recuperacion de hechos sin necesidad de GPUs de gama alta, gracias a sus 29,9 millones de parametros y su formato GGUF.
- Evaluacion de mecanismos de abstención: el modelo esta disenado para decir "does not know yet" cuando no tiene el hecho, lo que lo hace util para estudiar calibracion y rehusamiento en modelos pequenos.
- Prototipado de asistentes con memoria de sesion en el navegador: al ejecutarse via WebAssembly, puede integrarse en demos web que recuerden lo que el usuario teclea sin enviar datos a un servidor.
- Estudio de correccion de hechos: el 57,5% de acierto tras una correccion lo convierte en un banco de pruebas para investigar como actualizan informacion los modelos pequenos.
- Docencia sobre limitaciones de los LLM: sus resultados en BLiMP (70,5%) y su perplejidad permiten ilustrar de forma concreta que un modelo de 30 millones de parametros no alcanza competencia linguistica general.
- Pruebas de pipeline de cuantizacion GGUF: el modelo se distribuye tambien en GGUF Q8_0, lo que permite validar flujos de conversion y despliegue con llama.cpp en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La columna "base canonica" corresponde a maxgfr/poucet. Ambos modelos se leyeron como ficheros Q8_0 dequantizados a fp32.

| Medida | Base canonica | Demo build |
|---|---|---|
| Sonda de visitante M6 (314 items, EM libro abierto, ruta de dia) | 0,0% | 8,6% |
| Sonda M6 sin tau_open | 0,0% | 15,9% |
| Sonda M6 con un pebble ensenado por hecho, sin tau_open | 0,3% | 20,7% |
| Sonda M6 con memoria desactivada | 0,0% | 0,3% |
| Marcos de test de visitante (30 visitas, 595 preguntas, ruta de dia) | 0,2% | 41,8% |
| Marcos de test sin tau_open / con pebbles ensenados sin tau_open | 0,2% / 0,2% | 44,5% / 55,5% |
| Marcos de test con memoria desactivada | 0,2% | 1,8% |
| Preguntas sobre un hecho corregido (120): valor corregido | 0,0% | 57,5% |
| Preguntas sobre hechos nunca declarados (240): "does not know yet" | 87,5% | 83,3% |
| Igual, pero la lectura indica memoria (respuesta de otro pebble) | 0,0% | 9,6% |
| Respuestas mostradas con etiqueta de hablante de transcripcion | 100% (se muestra respuesta en el 9,4% de las preguntas) | 0% |
| Control de mundo de desarrollo (80 hechos, ruta de dia) | 3,8% | 67,5% |
| G0: EM libro abierto, mundo de desarrollo, almacen de 2.048 (libro cerrado) | 84,4% (1,0%) | 85,9% (0,8%) |
| EM canonico (libro cerrado, 512 hechos canonicos) | 93,4% | 94,3% |
| BLiMP (67.000 pares) | 70,1% | 70,5% |
| Perplejidad humana, memoria desactivada (262.144 tokens de desarrollo) | 50,5 | 55,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 29,9 millones de parametros, el modelo en fp32 ocupa aproximadamente 120 MB; en Q8_0, alrededor de 30 MB. Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es mas que suficiente. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas las integradas.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante el fichero GGUF, y ejecucion en navegador via WebAssembly (tag wasm). El modelo esta marcado como endpoints_compatible y text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos de la misma categoria. La unica comparacion documentada es contra el propio modelo base canonico maxgfr/poucet, que se recoge en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poucet-30 demo build | 29,9 M | no disponible | apache-2.0 | Hugging Face, GGUF, navegador |
| Poucet-30 canonico (maxgfr/poucet) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Build exploratoria fuera de la pre-registracion prereg-v1: el autor indica explicitamente que no se lee ninguna puerta del experimento sobre ella y que el modelo canonico sigue siendo maxgfr/poucet.
- Rendimiento absoluto bajo: 8,6% de acierto exacto en la sonda M6 y 41,8% en los marcos de test de visitante. El propio autor la describe como "un paso hacia una pagina que lee lo que teclean los visitantes, no una solucion".
- Dependencia del umbral tau_open: el umbral de 0,594 se eligio sobre el conjunto de desarrollo con una regla bilateral; el autor documenta que la regla unilateral pre-registrada se derivo sobre una muestra nula contaminada y que, sobre una nula limpia, daria 0,681 en esta build.
- Fuga de memoria entre pebbles: en el 9,6% de las preguntas sobre hechos nunca declarados, la lectura devuelve una respuesta procedente de otro pebble.
- Conocimiento linguistico limitado: 70,5% en BLiMP y perplejidad humana de 55,0, coherente con un modelo de 30 millones de parametros. No es apto para generacion de texto general de calidad.
- Solo ingles: el unico idioma declarado es en.
- Riesgo de alucinacion y de respuestas incorrectas incluso con memoria activa: el 42,5% de las preguntas sobre hechos corregidos no devuelve el valor corregido.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo no esta pensado para produccion.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones largas sin verificar este dato en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/poucet-demo
- Modelo base canonico: https://huggingface.co/maxgfr/poucet
- Space de demostracion: https://huggingface.co/spaces/maxgfr/poucet
- Demo web: https://maxgfr.github.io/neoteny/
- Explicador interactivo: https://maxgfr.github.io/neoteny/explain/
- Paper (DOI): https://doi.org/10.5281/zenodo.24843308
- Paper (PDF): https://maxgfr.github.io/neoteny/paper/neoteny-technical-report.pdf
- Codigo: https://github.com/maxgfr/neoteny
- Coleccion neoteny: https://huggingface.co/collections/maxgfr/neoteny-6b12fef5515611af368a47da
- Informe final: https://github.com/maxgfr/neoteny/blob/main/docs/REPORT.md
- Issue de la demo build: https://github.com/maxgfr/neoteny/issues/24
- Issue del ultimo experimento: https://github.com/maxgfr/neoteny/issues/54
- Dataset BabyLM-2026-Strict: https://huggingface.co/datasets/BabyLM-community/BabyLM-2026-Strict
- Dataset neoteny-world: https://huggingface.co/datasets/maxgfr/neoteny-world
