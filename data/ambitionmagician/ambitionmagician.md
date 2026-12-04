# ambitionmagician/ambitionmagician

## Resumen

El repositorio `ambitionmagician/ambitionmagician` es la página de perfil del autor en Hugging Face, no una ficha técnica de un modelo concreto. El autor es Brent Allen Jensen, investigador independiente que se presenta como fundador de Radical Blueprinting Research y que publica una colección de modelos especializados obtenidos mediante ajuste fino sobre literatura de dominio público. La model card describe el catálogo de modelos derivados (chocolate, repostería, cocina histórica, carpintería, metalurgia, costura, cuero, mecanizado, homesteading, ficción detectivesca e interiores), pero no documenta la arquitectura, el tamaño ni el entrenamiento del checkpoint alojado bajo este identificador.

El checkpoint principal no declara pipeline, licencia, idiomas ni parámetros, y no incluye datos de entrenamiento ni benchmarks propios. La información disponible se limita a la descripción del programa de trabajo del autor y a las métricas de examen sellado de los modelos hermanos, que se miden contra su modelo base con preguntas reservadas del 15% final de cada libro fuente. Por tanto, esta ficha debe leerse como una descripción del ecosistema de modelos del autor y de sus prácticas de evaluación, no como una especificación verificable del modelo `ambitionmagician`.

La relevancia actual del repositorio es metodológica: propone un protocolo de evaluación pre-registrado y con examen sellado para ajustes finos sobre corpus históricos pequeños, y publica los resultados incluso cuando son modestos (F1 entre 0,20 y 0,36 en los modelos hermanos). No obstante, la ausencia de detalles técnicos del checkpoint principal limita su uso directo en producción sin una inspección adicional de los archivos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del checkpoint `ambitionmagician`. La model card no menciona transformer, MoE, SSM ni ninguna otra familia, ni indica el número de parámetros, la longitud de contexto o el tokenizador. Tampoco se detalla el corpus de entrenamiento del checkpoint principal.

El autor describe un método general aplicado a sus modelos especializados: ajuste fino sobre literatura de dominio público (recetarios históricos, manuales de oficios, ficción detectivesca clásica) y evaluación mediante un examen sellado construido con el 15% final de cada libro fuente, reservado antes del entrenamiento. Las métricas publicadas para los modelos hermanos son de F1 o accuracy sobre ese examen, comparando el modelo base con el modelo ajustado. No se especifica si se empleó RLHF, DPO, SFT u otra técnica, ni el número de tokens de entrenamiento, ni la composición exacta del dataset.

## Capacidades

- Generación de texto especializado en dominios históricos y artesanales, según la descripción del catálogo del autor.
- Recuperación y aplicación de conocimiento procedimental extraído de manuales antiguos (chocolate, repostería, cocina, carpintería, metalurgia, costura, cuero, mecanizado, homesteading, interiores).
- Especialización en ficción detectivesca clásica mediante el modelo `drbrentallenjensen-detective`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento para el checkpoint principal.
- No se documentan capacidades multilingües; la totalidad de la información disponible está en inglés.
- No se documenta el uso de etiquetas think ni de modos de razonamiento explícito.

## Casos de uso

- Consulta de recetas históricas de chocolate: el modelo `drbrentallenjensen-chocolate` puede responder preguntas sobre técnicas y proporciones documentadas en literatura histórica, con la advertencia de que su F1 en examen sellado es 0,310 y requiere verificación humana.
- Asistencia en repostería histórica: el modelo `drbrentallenjensen-candy` sirve como apoyo para recuperar terminología y procedimientos de confitería antigua, siempre con revisión de un experto dado su F1 de 0,243.
- Recuperación de técnicas de carpintería olvidadas: `drbrentallenjensen-woodwork` puede emplearse para localizar descripciones de ensambles y herramientas en manuales históricos, con accuracy de 0,271 en el examen sellado.
- Apoyo a la investigación en historia de la tecnología: los modelos de metalurgia y mecanizado permiten explorar prácticas de forja y taller descritas en fuentes de dominio público, útiles para historiadores y divulgadores.
- Reconstrucción de recetas y menús de época: `drbrentallenjensen-old-recipes` puede ayudar a interpretar recetarios antiguos, con accuracy de 0,229, lo que exige contraste con fuentes primarias.
- Generación de material para talleres de oficios: los modelos de costura, cuero e interiores pueden servir como borrador de fichas técnicas para formación artesanal, siempre con validación humana.
- Experimentación metodológica: el protocolo de examen sellado del autor puede replicarse para evaluar ajustes finos sobre corpus pequeños, independientemente del dominio.

## Benchmarks y rendimiento

La model card publica métricas de examen sellado para los modelos hermanos, no para el checkpoint `ambitionmagician`. Se reproducen a continuación tal como aparecen en la información disponible.

| Modelo | Especialidad | Métrica | Base → ajustado |
|---|---|---|---|
| drbrentallenjensen-chocolate | Chocolate histórico | F1 | 0,133 → 0,310 |
| drbrentallenjensen-candy | Repostería histórica | F1 | 0,126 → 0,243 |
| drbrentallenjensen-old-recipes | Recetarios históricos | Accuracy | 0,121 → 0,229 |
| drbrentallenjensen-woodwork | Carpintería histórica | Accuracy | 0,176 → 0,271 |
| drbrentallenjensen-chocolate-granite | Chocolate, variante Granite | F1 | 0,176 → 0,283 |
| drbrentallenjensen-metalwork | Metalurgia y forja | F1 | 0,137 → 0,264 |
| drbrentallenjensen-sewing | Costura y moda histórica | F1 | 0,129 → 0,270 |
| drbrentallenjensen-leather | Cuero y encuadernación | F1 | 0,149 → 0,251 |
| drbrentallenjensen-machineshop | Taller mecánico histórico | F1 | 0,165 → 0,340 |
| drbrentallenjensen-homesteading | Agricultura y vida rural | F1 | 0,181 → 0,256 |
| drbrentallenjensen-detective | Ficción detectivesca clásica | F1 | 0,153 → 0,205 |
| drbrentallenjensen-interiors | Decoración e interiores | F1 | 0,247 → 0,359 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el tamaño del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor distribuye parte de sus modelos a través de Ollama (`ollama run ambitionmagician/drbrentallenjensen-chocolate` y modelos similares), lo que sugiere que existen versiones cuantizadas para ejecución local, aunque no se detallan los formatos ni las cuantizaciones.
- Latencia y throughput estimados: no disponible.
- Se menciona una variante "Granite" entrenada en Jetson, lo que indica soporte para hardware embebido en al menos uno de los modelos hermanos, sin más detalles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría, tamaño o tarea, ni datos de rendimiento del checkpoint principal que permitan establecer una comparación rigurosa. Los modelos hermanos del mismo autor comparten metodología, pero no se ofrecen sus especificaciones técnicas.

## Limitaciones y advertencias

- El repositorio corresponde a una página de perfil de autor, no a una ficha técnica de un modelo concreto; faltan arquitectura, parámetros, contexto, licencia e idiomas.
- Las métricas publicadas corresponden a los modelos hermanos, no al checkpoint `ambitionmagician`, y no deben extrapolarse.
- Los valores de F1 y accuracy de los modelos especializados son bajos en términos absolutos (entre 0,20 y 0,36), lo que implica una tasa elevada de respuestas incorrectas y exige verificación humana en cualquier uso real.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; en dominios históricos, la generación de procedimientos plausibles pero inexactos es un riesgo relevante.
- Sesgos conocidos: no documentados. El corpus de dominio público histórico puede contener sesgos culturales y de época no analizados por el autor.
- Restricciones de licencia: no disponible, lo que impide confirmar si el uso comercial está permitido.
- Idiomas: no se declara soporte multilingüe; la documentación y los corpus descritos están en inglés.
- Advertencia sobre afirmaciones externas: la model card incluye una sección sobre el "Universal Pressure Wave Principle" y enlaces a un artículo de Medium; se trata de material del autor no relacionado con las capacidades del modelo y no verificado de forma independiente en la información disponible.
- Para producción, es imprescindible inspeccionar los archivos del repositorio y contactar con el autor para obtener licencia, arquitectura y condiciones de uso antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/ambitionmagician
- Modelo de chocolate: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate
- Modelo de repostería: https://huggingface.co/ambitionmagician/drbrentallenjensen-candy
- Modelo de recetas históricas: https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes
- Modelo de carpintería: https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- Modelo de chocolate, variante Granite: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate-granite
- Modelo de metalurgia: https://huggingface.co/ambitionmagician/drbrentallenjensen-metalwork
- Modelo de costura: https://huggingface.co/ambitionmagician/drbrentallenjensen-sewing
- Modelo de cuero: https://huggingface.co/ambitionmagician/drbrentallenjensen-leather
- Modelo de taller mecánico: https://huggingface.co/ambitionmagician/drbrentallenjensen-machineshop
- Modelo de homesteading: https://huggingface.co/ambitionmagician/drbrentallenjensen-homesteading
- Modelo de ficción detectivesca: https://huggingface.co/ambitionmagician/drbrentallenjensen-detective
- Modelo de interiores: https://huggingface.co/ambitionmagician/drbrentallenjensen-interiors
- Perfil en Ollama: https://ollama.com/ambitionmagician
- Sitio del autor: https://radicalblueprintingresearch.org
- Artículo en Medium sobre el "Universal Pressure Wave Principle": https://medium.com/@ambitionmagician/the-spacing-of-sediment-patterns-everythingwe-know-a-complete-record-of-the-universal-pressure-9f14422dafc3
- Bluesky: https://bsky.app/profile/drbrentallenjensen.bsky.social
- LinkedIn: https://www.linkedin.com/in/dr-brent-allen-jensen-2b181925b/
