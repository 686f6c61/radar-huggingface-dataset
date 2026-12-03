# mhndayesh/MoSV-Gemma-4-12B

## Resumen

MoSV-Gemma-4-12B es un ajuste fino de Gemma 4 12B desarrollado por mhndayesh que implementa la técnica MoSV (Mixture of Steering Vectors, mezcla de vectores de direccionamiento). En lugar de reentrenar los pesos del modelo base, este permanece congelado y se añaden siete pequeños "expertos" de direccionamiento en las capas 12, 24 y 36, que un router selecciona token a token (o bien elige "none", en cuyo caso el modelo responde como Gemma estándar). Los siete expertos cubren depuración de errores, explicación, rendimiento, correo profesional, seguridad, narrativa y docencia.

El modelo se distribuye como un único archivo GGUF para llama.cpp, construido sobre la variante QAT Q4_0 de Google (google/gemma-4-12B-it-qat-q4_0-gguf), con 11.942.878.256 parámetros y un repositorio de 7,0 GB. Es una publicación de investigación entrenada y evaluada el 2026-12-02 con la versión actual del método MoSV, orientada a enseñar *cómo responder* (hábitos de estilo y estructura) y no a inyectar hechos nuevos.

Su relevancia actual reside en que demuestra un enfoque de personalización ligero y modular: modificar el comportamiento del modelo sin tocar los pesos base ni requerir un reentrenamiento completo. No obstante, el propio autor advierte que el modelo muestra los hábitos enseñados con más frecuencia pero supera el filtro de calidad ("guard") con menos frecuencia que Gemma base (241 respuestas válidas frente a 252), lo que lo sitúa como una pieza de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con MoSV: pesos base congelados y expertos de steering vectors en capas 12, 24 y 36 seleccionados por router |
| Parametros totales | 11.942.878.256 |
| Parametros activos | no disponible (no es MoE de pesos; el router selecciona vectores de direccionamiento, no subredes) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (heredada del base QAT); formato GGUF para llama.cpp |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it-qat-q4_0-gguf y mantiene sus pesos completamente congelados. Sobre esa base se entrenan siete expertos de vectores de direccionamiento (steering vectors) en tres capas concretas (12, 24 y 36). Un router decide, para cada token, qué experto aplicar o si no aplicar ninguno, de modo que el modelo puede comportarse como Gemma estándar cuando la consulta no encaja con ninguna de las siete temáticas. Cada experto está asociado a un tema con cuatro hábitos medibles y una pregunta de control ("guard"): debugging, explanation, performance, professional email, security, story y teaching.

El entrenamiento se realizó sobre 40 prompts por tema, en los que se enseñó al modelo base las reglas de cada temática y se capturaron las respuestas resultantes; los expertos aprenden a reproducir esos hábitos. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica principal es el propio método MoSV: personalización modular por vectores de dirección con enrutado por token, sin modificar los pesos del modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Depuración de errores a partir de informes de bugs: separa hechos de conjeturas, ata vincula cada causa a una pista del informe y explica cómo confirmarla.
- Explicación de conceptos ("por qué" y "cómo"): respuestas directas en las dos primeras frases, lenguaje sencillo y cadena causal conectada.
- Razonamiento sobre rendimiento: identifica cuellos de botella, compara opciones y recomienda una, indicando qué medir.
- Redacción de correo profesional a partir de unos pocos campos: propósito claro, hechos verificables, cierre con petición concreta.
- Razonamiento de seguridad: identifica actores maliciosos, componentes que aplican controles y señales de alerta.
- Creación narrativa (relatos, poemas, guiones) con apertura por acción o imagen concreta y sin moraleja explícita.
- Docencia adaptada a nivel educativo (por ejemplo, primaria): lenguaje adecuado al curso y conexión con la vida cotidiana del alumno.
- Comportamiento de reserva: el router puede seleccionar "none" y responder como Gemma 4 12B estándar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente de soporte técnico para triaje de bugs: el experto de debugging estructura la respuesta separando lo que afirma el informe de las hipótesis y propone pasos de confirmación, lo que encaja en flujos de tickets donde se necesita rigor sin inventar causas.
- Generación de documentación explicativa: el experto de explanation produce respuestas directas con ejemplos concretos y cadenas causa-efecto, útil para bases de conocimiento internas o FAQs técnicas.
- Revisión de arquitectura y rendimiento: el experto de performance obliga a declarar supuestos numéricos y a comparar al menos dos opciones con una recomendación, adecuado para asesoramiento preliminar en diseño de sistemas.
- Redacción asistida de correos corporativos: a partir de campos breves (destinatario, propósito, puntos clave) el experto de professional email genera mensajes concisos con cierre y petición clara, integrable en herramientas de productividad.
- Formación en seguridad para equipos: el experto de security estructura respuestas sobre accesos, controles y señales de alerta, útil en materiales de onboarding o simulaciones de revisión de despliegues.
- Generación de contenido creativo controlado: el experto de story produce relatos y guiones con apertura concreta y sin moraleja, aplicable a prototipado de narrativa o ejercicios creativos.
- Asistente educativo por niveles: el experto de teaching adapta el lenguaje al curso indicado y propone preguntas o tareas cortas, útil en plataformas de refuerzo escolar.
- Investigación sobre personalización modular: como referencia reproducible del método MoSV, sirve para experimentar con enrutado de vectores de dirección sobre modelos congelados.

## Benchmarks y rendimiento

Resultados del test final (`test_after_router_tune`) sobre 286 prompts retenidos, comparando Gemma 4 12B base con este modelo en llama.cpp (muestreo recomendado de Gemma, thinking off, máximo 2.048 tokens nuevos). Cada respuesta se evalúa con Claude Haiku según los cuatro hábitos del tema y su guard.

| Tema | Prompts | Hábitos (base → modelo) | Mejor / peor / igual | Guards superados | Tokens medios | Sin terminar |
|---|---|---|---|---|---|---|
| Debugging | 40 | 0,17 → 0,61 | 34 / 0 / 6 | 37 → 40 | 838 → 482 | 1 → 0 |
| Explanation | 43 | 0,38 → 0,52 | 22 / 6 / 15 | 32 → 31 | 776 → (dato no disponible) | no disponible |
| Professional email | 43 | no disponible | no disponible | 42 → 34 (42 → 35 antes del ajuste del router) | no disponible | no disponible |

Datos adicionales aportados por el autor: en el conjunto completo de 286 prompts, el modelo supera más comprobaciones de hábitos que Gemma base en 186 prompts, menos en 20 e igual en 80. En cuanto al guard global, 241 respuestas lo superan frente a 252 de Gemma base (231 antes del ajuste del router). En los mismos 40 prompts de entrenamiento por tema, las respuestas enseñadas superan el guard con menos frecuencia que las respuestas planas en security (37 → 34 de 40), explanation (30 → 25) y performance (31 → 27), y con la misma frecuencia en professional email (31 → 31). El resto de temas no se detalla en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,0 GB en cuantización Q4_0, por lo que se necesita al menos ese espacio más overhead de contexto; una GPU con 8 GB de VRAM puede resultar justa y 12 GB o más ofrece margen para contextos largos.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de centro de datos (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8-12 GB o más de VRAM, dado el tamaño de 7,0 GB del GGUF.
- Opciones de despliegue: llama.cpp (formato nativo del modelo); otros motores compatibles con GGUF no se confirman en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Gemma-4-12B | 11.942.878.256 | no disponible | Gemma 4 12B congelado + 7 expertos de steering vectors | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it-qat-q4_0-gguf | ~12B (no confirmado en la información) | no disponible | Modelo base instructivo cuantizado QAT | no disponible en la información | GGUF en Hugging Face |
| MoSV-Gemma-4-12B-v6.0.1 | no disponible | no disponible | Versión anterior de MoSV, Q4_K_M, tres temáticas | no disponible en la información | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo muestra los hábitos enseñados con más frecuencia pero supera el guard de calidad con menos frecuencia que Gemma base (241 frente a 252 respuestas válidas), lo que indica un riesgo de degradación en la corrección de las respuestas.
- Pérdida clara en professional email: 42 → 34 de 43 respuestas superan el guard (42 → 35 antes del ajuste del router); la causa se atribuye a que los correos de Gemma base ya pierden el guard cuando se le indican las reglas.
- Enseña hábitos de estilo y estructura, no hechos nuevos; no debe usarse como fuente de conocimiento factual actualizado.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación: el propio diseño busca reducir afirmaciones no sustentadas en debugging, pero no se ofrecen garantías generales.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google del que deriva.
- Publicación de investigación: el gate de evaluación se construyó después del entrenamiento y algunos números provienen de diagnósticos sobre archivos no incluidos en el repositorio git.
- Los prompts de evaluación retenidos no son nuevos: se usaron para probar una ejecución anterior.
- El router puede seleccionar "none" y degradar el comportamiento al de Gemma base sin aviso explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Repositorio GitHub del método MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Resultados del test final: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/results/mosv_gemma4_12b.json
- Versión anterior: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B-v6.0.1
- Colección MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
