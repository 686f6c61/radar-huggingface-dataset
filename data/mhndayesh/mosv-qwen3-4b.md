# mhndayesh/MoSV-Qwen3-4B

## Resumen

MoSV-Qwen3-4B es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507 que aplica la técnica MoSV (Mixture of Steering Vectors), desarrollada por el autor mhndayesh. La idea central es mantener el modelo base completamente congelado e inyectar, mediante un router entrenado, pequeños "expertos" de vectores de direccionamiento en tres capas concretas (9, 18 y 27). Cada token es dirigido a uno de siete expertos tematicos (depuracion, explicacion, rendimiento, correo profesional, seguridad, relato y docencia) o a la opcion "ninguno", en cuyo caso el modelo responde como el Qwen3-4B original.

El modelo no anade conocimiento factual nuevo: modifica el estilo y los habitos de respuesta. Esta disenado para que las respuestas sigan reglas concretas por dominio, como separar hechos de suposiciones en un informe de error o recomendar una opcion concreta ante un problema de rendimiento. Se distribuye como un unico fichero GGUF para llama.cpp, lo que facilita su despliegue en entornos de inferencia locales.

Con 4.046 millones de parametros y licencia Apache 2.0, es una publicacion de investigacion (entrenada y evaluada el 2 de diciembre de 2026) orientada a quienes quieren experimentar con tecnicas de control de comportamiento sin reentrenar el modelo base. Su relevancia actual radica en que demuestra que se puede modular el comportamiento de un LLM pequeno con un coste de almacenamiento minimo y sin tocar los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con expertos de steering vectors y router por token en capas 9, 18 y 27 |
| Parametros totales | 4.046.122.496 |
| Parametros activos | No aplica (no es MoE de pesos; los "expertos" son vectores de direccionamiento) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (fichero unico para llama.cpp; niveles concretos no disponibles) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.046 millones de parametros, y lo mantiene congelado. Sobre el se anaden siete expertos de vectores de steering, cada uno asociado a un dominio concreto, distribuidos en las capas 9, 18 y 27. Un router decide, token a token, que experto aplicar o ninguno. Este diseno implica que el coste de entrenamiento se limita al router y a los vectores, no al modelo completo, y que el comportamiento base de Qwen permanece intacto cuando el router selecciona "ninguno".

Cada experto se define mediante cuatro habitos con una comprobacion binaria de si/no y una pregunta de guarda. Por ejemplo, el experto de depuracion exige separar lo que afirma el informe de lo que son conjeturas, no presentar clases, ficheros o configuraciones como hechos no presentes en el informe, ligar cada causa a una pista del informe y explicar como confirmar una causa. Los dominios de rendimiento y seguridad reciben ademas reglas generales de diseno de sistemas antes de aplicar sus habitos. El entrenamiento se realizo con el metodo MoSV y se evaluo con 286 prompts reservados, no usados para entrenar expertos ni ajustar el router. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen3-4B-Instruct-2507.
- Depuracion de informes de error: distingue hechos de suposiciones y propone causas ligadas a pistas concretas del informe.
- Explicacion de conceptos: responde en las dos primeras frases, usa lenguaje sencillo y ejemplos concretos, y mantiene una cadena causal sin listas.
- Analisis de rendimiento: identifica cuellos de botella, compara al menos dos opciones y recomienda una con criterios de medicion.
- Redaccion de correo profesional: objetivo claro al inicio, hechos verificables o marcadores de posicion, cierre con peticion concreta y sin relleno.
- Razonamiento sobre seguridad: identifica actores que podrian abusar del sistema, el componente que aplica la comprobacion principal y las superficies expuestas.
- Escritura creativa: relatos, poemas y guiones con apertura por accion o imagen concreta y emociones mostradas mediante dialogo o accion.
- Docencia: adapta el lenguaje al curso indicado, conecta con la vida cotidiana del alumno y propone preguntas o tareas cortas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo de seleccion por token entre siete expertos de comportamiento o ninguno; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Revision de informes de errores en equipos de soporte: el experto de depuracion separa lo que el usuario afirma de lo que son suposiciones y propone como confirmar cada causa, lo que reduce diagnosticos erroneos en tickets sin codigo adjunto.
- Generacion de documentacion tecnica explicativa: el experto de explicacion produce respuestas concisas con ejemplos y cadenas causales, adecuado para FAQs y guias para desarrolladores.
- Analisis de cuellos de botella en revisiones de arquitectura: el experto de rendimiento obliga a comparar al menos dos opciones y a indicar que medir, util en revisiones de diseno previas a produccion.
- Redaccion de correos profesionales a partir de campos escuetos: el experto de correo genera mensajes con objetivo claro, hechos verificables y cierre con peticion concreta, apropiado para comunicaciones internas y externas.
- Revision de configuraciones de acceso y despliegue: el experto de seguridad identifica quien podria abusar del sistema y que componente aplica la comprobacion principal, util como primera pasada en auditorias ligeras.
- Generacion de material docente para educacion primaria: el experto de docencia adapta el lenguaje al curso y propone tareas, adecuado para borradores de materiales escolares.
- Escritura de relatos cortos y guiones: el experto de relato abre con accion o imagen concreta y evita moralejas explicitas, util para prototipos creativos.
- Despliegue local en llama.cpp: al ser un unico GGUF con licencia Apache 2.0, puede integrarse en entornos de inferencia locales sin dependencias de API externas.

## Benchmarks y rendimiento

Los resultados proceden de 286 prompts reservados, respondidos por el GGUF y por Qwen3-4B base en llama.cpp con el muestreo recomendado por Qwen y un maximo de 2.048 tokens nuevos. Cada respuesta se evaluo por separado con Claude Haiku usando las cuatro comprobaciones de habitos y la guarda del tema. La metrica de habitos es la proporcion de comprobaciones superadas, promediada sobre los prompts.

| Tema | Prompts | Habitos (base → modelo) | Mejor / peor / igual | Guardas superadas | Tokens medios | Sin terminar |
|---|---|---|---|---|---|---|
| Depuracion | 40 | 0,10 → 0,49 | 36 / 0 / 4 | 40 → 40 | 1.366 → 949 | 1 → 0 |
| Explicacion | 43 | 0,27 → 0,70 | 38 / 0 / 5 | 26 → 24 | 718 → 213 | 0 → 0 |
| Rendimiento | 40 | 0,41 → 0,88 | 34 / 2 / 4 | 19 → 26 | 1.790 → 1.406 | 16 → 2 |
| Correo profesional | 43 | 0,48 → 0,85 | 37 / 1 / 5 | 41 → 40 | 450 → 285 | 0 → 0 |
| Seguridad | 34 | 0,46 → 0,87 | 27 / 0 / 7 | 24 → 30 | 1.791 → 1.639 | 9 → 3 |
| Relato | 43 | 0,33 → 0,53 | 25 / 4 / 14 | 37 → 38 | 1.049 → 789 | 1 → 0 |
| Docencia | 43 | 0,83 → 0,98 | 21 / 2 / 20 | 19 → 29 | 936 → 297 | 0 → 0 |
| Todos | 286 | — | 218 / 9 / 59 | 206 → 227 | — | 27 → 5 |

En el conjunto completo, el modelo supera mas comprobaciones de habitos que Qwen3-4B base en 218 prompts, menos en 9 y las mismas en 59. Las guardas superadas pasan de 206 a 227 de 286, aunque parte de esa mejora procede del limite de longitud y no de mejores respuestas. Algunos habitos no se aprendieron, segun la tabla por habito de la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,3 GB en formato GGUF; una cuantizacion Q4 tipica de un modelo de 4.000 millones de parametros ronda los 2,5-3 GB, aunque los niveles exactos publicados no estan disponibles.
- GPU recomendadas: no hay datos especificos del autor; por tamano, una GPU consumer con 6-8 GB de VRAM deberia bastar para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6-8 GB de VRAM en cuantizaciones bajas; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato nativo del unico fichero GGUF). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B | 4.046 millones | No disponible | Qwen3-4B con siete expertos de steering vectors por token | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 | 4.046 millones | No disponible | Modelo base sin modificar | Apache 2.0 | Hugging Face |
| MoSV-Qwen3-4B-Writing | No disponible | No disponible | Variante centrada en escritura creativa | Apache 2.0 (segun coleccion) | Hugging Face |

La comparacion principal es con su modelo base: MoSV-Qwen3-4B mejora los habitos evaluados en la mayoria de prompts (218 de 286) pero puede empeorar en algunos (9 de 286) y no supera al base en todos los temas. La variante Writing del mismo autor comparte metodo y base, pero se orienta a escritura creativa. No se dispone de comparaciones con otros modelos de 4.000 millones fuera de la familia MoSV en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ensena como responder, no hechos nuevos; no debe usarse como fuente de conocimiento factual actualizado.
- Algunos habitos no se aprendieron: en relato, 14 prompts quedaron igual y 4 empeoraron; en docencia, 20 quedaron igual y 2 empeoraron.
- Parte de la mejora en guardas superadas (206 → 227) procede del limite de longitud de las respuestas, no de respuestas mejores, segun el propio autor.
- Los prompts de evaluacion no son nuevos: se usaron para probar una ejecucion anterior y otros dos checkpoints, lo que limita la interpretacion de los resultados.
- La evaluacion se realizo con un unico juez automatico (Claude Haiku) y una sola pasada por respuesta, sin validacion humana documentada.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Longitud de contexto no especificada; conviene verificar la configuracion de llama.cpp antes de usarlo con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el caracter de publicacion de investigacion y la ausencia de benchmarks estandar desaconsejan su uso en produccion sin evaluacion propia.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades.
- El autor advierte de que el fichero `MoSV-Qwen3-4B-F16.gguf` del repositorio antiguo `mhndayesh/mosv` corresponde a la version v4, un modelo distinto y anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- Repositorio GitHub del metodo MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Resultados de evaluacion: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/results/mosv_qwen3_4b.json
- Variante de escritura creativa: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- Coleccion MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- Repositorio antiguo (v4, modelo distinto): https://huggingface.co/mhndayesh/mosv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
