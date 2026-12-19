# ambitionmagician/drbrentallenjensen-petrology

## Resumen

Petrology Specialist (Demo) es un modelo de lenguaje especializado en petrología desarrollado por Brent Allen Jensen (Radical Blueprinting Research) a partir de SmolLM3-3B de Hugging Face. El modelo se distribuye como un adaptador afinado y fusionado sobre la base, cuantizado en formato GGUF Q4_K_M de aproximadamente 1,9 GB, con el objetivo de ofrecer respuestas claras y centradas sobre rocas ígneas, metamórficas y sedimentarias en hardware convencional y sin conexión a la nube.

El modelo está pensado como un asistente de estudio y referencia de campo: permite explicar la formación de una roca, interpretar la descripción de una lámina delgada, comparar familias de rocas o generar preguntas de repaso. Su relevancia radica en que demuestra un flujo de especialización de bajo coste sobre un modelo pequeño, ejecutable en local con Ollama o llama.cpp, lo que lo hace útil en contextos sin conectividad o con requisitos de privacidad.

Se trata de una versión demo gratuita; el autor comercializa por separado un kit Pro con un especialista de mayor tamaño, una biblioteca de referencia consultable y ejemplos resueltos. La licencia es Apache-2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles de capas y atención no disponibles) |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros, sobre el que se ha fusionado un adaptador especializado en petrología. El resultado se ha cuantizado a GGUF Q4_K_M, lo que reduce el peso a unos 1,9 GB y permite la inferencia en CPU o GPU de gama media.

No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas más allá del propio proceso de ajuste y fusión del adaptador. El autor reporta una mejora de +0,7335 en F1 medio por conjunto de tokens sobre el modelo base en un examen de petrología propio con preguntas de entrenamiento templadas y en distribución; el propio autor advierte que esta métrica de simulacro no garantiza el rendimiento en campo.

## Capacidades

- Generación de texto en inglés centrada en petrología: rocas ígneas, metamórficas y sedimentarias.
- Explicación de procesos de formación de rocas y comparación entre familias.
- Interpretación de descripciones de láminas delgadas.
- Resolución guiada de ejemplos paso a paso.
- Generación de preguntas de repaso y simulacros de examen.
- Redacción de preguntas para consultar a un experto humano.
- Ejecución completamente offline, sin cuenta ni servicios en la nube.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de petrología en campo: el modelo se ejecuta en local con Ollama o llama.cpp sobre un portátil, de modo que el estudiante puede consultar la clasificación de una roca o su posible origen sin conexión a internet.
- Apoyo en laboratorio de láminas delgadas: sirve para contrastar la terminología de una descripción textual de una sección fina y detectar posibles inconsistencias antes de consultar bibliografía primaria.
- Preparación de exámenes: genera preguntas de repaso y simulacros sobre familias de rocas, con explicaciones paso a paso adaptadas al nivel del usuario.
- Docencia y material didáctico: ayuda a redactar explicaciones introductorias o comparativas entre rocas ígneas, metamórficas y sedimentarias para clases de geología.
- Formulación de preguntas para especialistas: el modelo puede ayudar a estructurar dudas concretas que el usuario llevará después a un petrólogo o a un docente.
- Consulta rápida en entornos con restricciones de privacidad: al no requerir nube ni cuenta, es adecuado para instalaciones donde no se permite enviar datos a servicios externos.
- Prototipado de asistentes verticales: sirve como ejemplo reproducible de especialización de un modelo de 3B mediante adaptador fusionado y cuantización GGUF para dominios técnicos acotados.

## Benchmarks y rendimiento

El autor solo publica una métrica propia: una mejora de +0,7335 en F1 medio por conjunto de tokens sobre el modelo base en un examen de petrología de su propiedad, con preguntas de simulacro templadas y en distribución. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Evaluación | Resultado | Notas |
|---|---|---|
| Examen de petrología del autor (F1 medio por conjunto de tokens) | +0,7335 sobre SmolLM3-3B | Simulacro templado en distribución; el autor advierte que no garantiza rendimiento en campo |
| MMLU, HumanEval, GSM8K y similares | No disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 a 3 GB con la cuantización GGUF Q4_K_M de 1,9 GB, dependiendo de la longitud de contexto y del runner.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; incluso en equipos sin GPU dedicada mediante llama.cpp en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-petrology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Petrology Specialist (Demo) | 3B | No disponible | +0,7335 F1 sobre base en examen propio de petrología | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | 3B | No disponible en esta ficha | Referencia base del ajuste | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio de ~3B | No disponible | No disponible | No disponible | Variable | Variable |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de otros especialistas de petrología de tamaño comparable.

## Limitaciones y advertencias

- El propio autor indica que es un modelo pequeño de demostración y que puede ser fluido pero incorrecto; recomienda verificar cualquier dato crítico con fuentes primarias.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de campo.
- La métrica publicada corresponde a un simulacro en distribución y no garantiza el rendimiento en situaciones reales.
- Solo soporta inglés; no se documenta multilingüismo.
- No se dispone de información sobre sesgos, riesgo de alucinación medido ni longitud de contexto efectiva.
- La licencia Apache-2.0 permite uso comercial, pero el autor comercializa por separado un kit Pro; conviene revisar los términos del producto Pro si se pretende usar esa versión.
- Al ser una cuantización Q4_K_M, puede haber pérdida de precisión respecto al modelo sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-petrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-petrology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
