# mhndayesh/MoSV-Qwen3-4B

## Resumen

MoSV-Qwen3-4B es una variante de investigación del modelo Qwen3-4B-Instruct-2507 en la que el autor (mhndayesh) ha incorporado siete "expertos de direccionamiento" (steering experts) sobre un modelo base congelado. La técnica, denominada MoSV (Mixture of Steering Vectors), mantiene intactos los pesos de Qwen3-4B y añade pequeños vectores de direccionamiento en tres capas del transformer (9, 18 y 27) que un router selecciona token a token, o bien no activa ninguno, en cuyo caso el modelo responde como el Qwen3 original. Los siete expertos cubren dominios concretos: depuración, explicación, rendimiento, correo profesional, seguridad, narrativa y docencia.

El modelo no añade conocimiento factual nuevo: lo que modifica es el estilo y la estructura de las respuestas, empujando al modelo hacia hábitos de respuesta concretos definidos por el autor (por ejemplo, separar hechos de conjeturas en un informe de bug, o responder en las dos primeras frases en preguntas de explicación). Se distribuye como un único archivo GGUF para llama.cpp y está pensado como una publicación de investigación, entrenada y evaluada el 2026-12-02.

Con 4.046 millones de parámetros, licencia Apache 2.0 y un tamaño de repositorio de 4,3 GB, es relevante para quienes quieran experimentar con técnicas de control de comportamiento mediante vectores de direccionamiento sin reentrenar el modelo base, y para quienes necesiten respuestas con un formato muy pautado en dominios técnicos concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con modelo base congelado y mezcla de vectores de direccionamiento (MoSV) en capas 9, 18 y 27 |
| Parámetros totales | 4.046.122.496 |
| Parámetros activos | no disponible (los expertos son vectores de direccionamiento, no subredes MoE de parámetros) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507; no confirmada en la model card) |
| Tipos de cuantización | GGUF (archivo único para llama.cpp); niveles concretos no disponibles |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.046 millones de parámetros que permanece completamente congelado. Sobre él se añaden siete conjuntos de vectores de direccionamiento aplicados en las capas 9, 18 y 27. Un router decide, para cada token, qué experto aplicar o ninguno; en el caso "ninguno" el modelo se comporta como el Qwen3 base sin modificaciones. No se trata de una arquitectura MoE en el sentido habitual (subredes con parámetros activos), sino de una mezcla de vectores que alteran la activación interna sin añadir capacidad paramétrica significativa.

El entrenamiento se centró en inculcar "hábitos de respuesta" por dominio, no en enseñar hechos nuevos. Cada uno de los siete temas tiene cuatro hábitos, cada uno con una comprobación binaria sí/no, más una pregunta de guarda (guard). Los conjuntos de prompts y reglas residen en el código del proyecto (`mosv/behaviors.py` y `GROUPS` en `mosv/branches.py`). Los temas de rendimiento y seguridad reciben primero reglas generales de diseño de sistemas. La evaluación se realizó sobre 286 prompts retenidos (held-out), nunca usados para entrenar expertos ni ajustar el router, con un máximo de 2.048 tokens nuevos y muestreo recomendado por Qwen, juzgados por Claude Haiku con las comprobaciones de hábitos y guarda de cada tema.

## Capacidades

- Generación de texto conversacional en inglés sobre la base de Qwen3-4B-Instruct-2507.
- Depuración estructurada: separa lo que afirma el informe de bug de las conjeturas, no presenta clases, archivos o ajustes como hechos no presentes en el informe, vincula cada causa a una pista y explica cómo confirmarla.
- Explicación didáctica: las dos primeras frases responden a la pregunta, frases cortas, ejemplo concreto y una cadena causa-efecto sin listas ni encabezados.
- Razonamiento sobre rendimiento: identifica hechos limitantes, compara al menos dos opciones y recomienda una, indicando qué medir o el coste de la elección.
- Redacción de correo profesional a partir de unos pocos campos: propósito claro al inicio, hechos explícitos o marcadores entre corchetes, cierre con petición o siguiente paso, sin relleno.
- Razonamiento de seguridad: identifica quién podría abusar del sistema, qué componente aplica la comprobación principal, limita accesos y señala qué queda expuesto.
- Narrativa (cuentos, poemas, guiones): apertura con acción, voz o imagen concreta, detalles específicos, emociones mostradas mediante acción o diálogo y sin moraleja final.
- Docencia a estudiantes de primaria: habla directamente al niño, lenguaje adecuado al curso, conexión con su vida cotidiana y preguntas o tareas cortas.
- Modo "ninguno": comportamiento idéntico al Qwen3-4B-Instruct-2507 base cuando el router no activa ningún experto.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Triaje de informes de bug: el experto de depuración permite procesar descripciones de errores sin código adjunto y obtener respuestas que distinguen hechos de hipótesis y proponen cómo confirmar cada causa, útil en mesas de ayuda técnica.
- Documentación explicativa para usuarios no técnicos: el experto de explicación genera respuestas concisas con ejemplo concreto y cadena causa-efecto, adecuado para FAQs y centros de ayuda.
- Revisión de arquitectura y rendimiento: el experto de rendimiento obliga a comparar al menos dos opciones y a indicar qué medir, lo que encaja en asistentes internos de revisión de diseño de sistemas.
- Generación de correos profesionales a partir de campos estructurados (destinatario, propósito, puntos clave): el experto de correo produce mensajes sin relleno y con cierre accionable, útil en herramientas de CRM o automatización de comunicaciones.
- Asesoramiento básico de seguridad en despliegues: el experto de seguridad estructura respuestas sobre quién podría abusar, qué componente aplica el control y qué queda expuesto, apropiado para checklists de revisión previa a producción.
- Generación de material narrativo breve (cuentos, guiones, poemas) con estilo concreto y sin moraleja: el experto de narrativa sirve para prototipos de escritura creativa.
- Asistencia docente para primaria: el experto de docencia adapta el lenguaje al curso y propone preguntas o tareas, útil en herramientas educativas de refuerzo.
- Investigación sobre control de comportamiento: al mantener el modelo base congelado y publicar el pipeline completo, sirve como banco de pruebas reproducible para estudiar vectores de direccionamiento y enrutado por token.

## Benchmarks y rendimiento

Resultados del test final (`test_after_router_tune`) sobre 286 prompts retenidos, comparando el modelo base (Qwen3-4B) con este modelo. "Hábitos" es la fracción media de las cuatro comprobaciones del tema que supera una respuesta; "mejor / peor / igual" cuenta los prompts en que esta variante supera, empeora o iguala al base; "guard passes" es el número de respuestas que superan la pregunta de guarda; "tokens medios" y "no terminaron" reflejan longitud y finalización.

| Tema | Prompts | Hábitos (base → MoSV) | Mejor / peor / igual | Guard (base → MoSV) | Tokens medios (base → MoSV) | No terminaron (base → MoSV) |
|---|---|---|---|---|---|---|
| Depuración | 40 | 0,10 → 0,49 | 36 / 0 / 4 | 40 → 40 | 1.366 → 949 | 1 → 0 |
| Explicación | 43 | 0,27 → 0,70 | 38 / 0 / 5 | 26 → 24 | 718 → 213 | 0 → 0 |
| Rendimiento | 40 | 0,41 → 0,88 | 34 / 2 / 4 | 19 → 26 | 1.790 → 1.406 | 16 → 2 |
| Correo profesional | 43 | 0,48 → 0,85 | 37 / 1 / 5 | 41 → 40 | 450 → 285 | 0 → 0 |
| Seguridad | 34 | 0,46 → 0,87 | 27 / 0 / 7 | 24 → 30 | 1.791 → 1.639 | 9 → 3 |
| Narrativa | 43 | 0,33 → 0,53 | 25 / 4 / 14 | 37 → 38 | 1.049 → 789 | 1 → 0 |
| Docencia | 43 | 0,83 → 0,98 | 21 / 2 / 20 | 19 → 29 | 936 → 297 | 0 → 0 |
| Total | 286 | — | 218 / 9 / 59 | 206 → 227 | — | 27 → 5 |

El autor advierte que parte de la mejora en las guardas (206 → 227 de 286) procede del límite de longitud de las respuestas y no de una mejor calidad intrínseca. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,3 GB; el archivo GGUF único puede cargarse en GPUs con 6-8 GB de VRAM en cuantizaciones de 4-5 bits, aunque el nivel exacto de cuantización del archivo no se especifica.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para cuantizaciones bajas; A100 o H100 no son necesarias por el tamaño del modelo, pero permiten mayor throughput en lote.
- Cabe en GPU consumer: sí, al ser un modelo de 4.046 millones de parámetros en GGUF.
- Opciones de despliegue: llama.cpp (formato nativo del archivo); otros motores como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. Los datos de "tokens medios" de la tabla reflejan longitud de respuesta, no velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B | 4.046 M | no disponible | Qwen3-4B congelado + 7 expertos de direccionamiento | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.046 M | no disponible | Transformer denso instruct | Apache 2.0 | Hugging Face |
| Otros modelos de la colección MoSV | no disponible | no disponible | Variantes con la misma técnica sobre otras bases | no disponible | Colección MoSV en Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de 4B con control de estilo) no está disponible en la información proporcionada. El propio autor advierte que el archivo `MoSV-Qwen3-4B-F16.gguf` del repositorio `mhndayesh/mosv` es una versión anterior (v4) y no debe confundirse con este modelo.

## Limitaciones y advertencias

- El modelo enseña "cómo responder", no hechos nuevos; no debe usarse como fuente de conocimiento factual actualizado.
- Varios hábitos no se aprendieron: en narrativa, 14 de 43 prompts quedaron igual y 4 empeoraron; en docencia, 20 de 43 igual y 2 peores. La mejora es desigual por tema.
- Parte de la mejora en las guardas (206 → 227) procede del límite de longitud de las respuestas, según reconoce el autor, no de una calidad intrínseca superior.
- Los prompts de evaluación son retenidos pero no nuevos: ya se usaron para probar una ejecución anterior y otros dos checkpoints, lo que puede introducir sesgo de selección.
- El juicio de calidad lo realiza un único modelo (Claude Haiku) con comprobaciones binarias, sin evaluación humana ni inter-anotador.
- Idioma limitado al inglés (tag `en`); no se documenta soporte multilingüe.
- Es una publicación de investigación (research release); no se documentan garantías de robustez en producción ni pruebas de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene verificar las condiciones de la licencia del modelo base.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no es adecuado para pipelines que dependan de ellas.
- Riesgo de alucinación inherente al modelo base de 4B; los expertos de depuración y seguridad están diseñados para reducir afirmaciones no sustentadas, pero no las eliminan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- Repositorio de código y pipeline MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Resultados de evaluación: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/results/mosv_qwen3_4b.json
- Colección MoSV en Hugging Face: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- Repositorio anterior (versión v4, distinta): https://huggingface.co/mhndayesh/mosv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
