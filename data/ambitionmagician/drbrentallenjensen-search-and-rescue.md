# ambitionmagician/drbrentallenjensen-search-and-rescue

## Resumen

Search and Rescue Specialist es un modelo especializado en planificación de búsqueda y rescate, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en Hugging Face bajo el identificador `ambitionmagician/drbrentallenjensen-search-and-rescue`. Se trata de un ajuste fino del modelo base SmolLM3-3B-Base de Hugging Face TB, con un adaptador especializado fusionado y cuantizado a GGUF Q4_K_M, orientado a tareas de planificación de búsqueda, estimación de probabilidad de área y detección (POD), lectura de rastros y sistemas de rescate.

El modelo resuelve el problema de disponer de un asistente técnico de dominio específico que funcione íntegramente en local, sin conexión a la nube ni cuentas de terceros, sobre hardware convencional. Su relevancia radica en el enfoque de "un tema por modelo": especialistas compactos y cuantizados que pueden ejecutarse en equipos modestos con llama.cpp u Ollama, manteniendo un tamaño de repositorio de 1,9 GB y 3.075.098.624 parámetros totales.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B-Base; detalles internos no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B-Base`, un transformer de 3.075.098.624 parámetros, sobre el que se ha fusionado un adaptador especializado en búsqueda y rescate. El resultado se ha cuantizado a GGUF en formato Q4_K_M, con un tamaño de repositorio de 1,9 GB. No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensión de atención, tipo de atención o posición) más allá de su origen en SmolLM3-3B-Base.

El entrenamiento del adaptador se evaluó mediante un examen "sellado" (sealed exam) con datos sintéticos variados de preguntas y respuestas, no plantillas repetitivas. El autor reporta una mejora de F1 de 0,1713 en el modelo base a 0,2867 en el modelo ajustado, con un delta medio de +0,1154 en F1 de conjuntos de tokens sobre el examen sellado de búsqueda y rescate (umbral exigido: delta mayor o igual a +0,05). El propio autor advierte que este delta demuestra aprendizaje sobre la distribución sintética del examen, no dominio del tema en el mundo real. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a planificación de búsqueda y rescate.
- Construcción de planes de búsqueda desde el último punto conocido hacia el exterior.
- Estimación de probabilidad de área y detección (POD) para búsquedas en cuadrícula.
- Lectura e interpretación de rastros y pistas sin dañarlos.
- Conocimiento sobre técnicas de búsqueda (búsqueda apresurada frente a búsqueda en cuadrícula) y trabajo con perros de búsqueda en función del viento.
- Ejecución completamente offline en hardware convencional, sin nube ni cuentas.
- Compatible con endpoints y con runners de llama.cpp y Ollama.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Formación y estudio de técnicas de búsqueda y rescate: el modelo responde preguntas técnicas sobre desplazamiento de excursionistas perdidos, diferencias entre tipos de búsqueda y manejo de perros de búsqueda, sirviendo como apoyo educativo offline para equipos en formación.
- Planificación preliminar de búsquedas: genera esbozos de plan de búsqueda desde el último punto conocido, útil como borrador que un coordinador de incidente revisa y valida con fuentes primarias.
- Estimación de POD en búsquedas en cuadrícula: apoya el cálculo honesto de probabilidad de detección por sector, integrándose en hojas de cálculo o flujos de trabajo de planificación.
- Apoyo a la lectura de rastros y pistas: ofrece recordatorios y criterios sobre cómo interpretar rastros sin destruirlos, como material de consulta rápida en campo sin conectividad.
- Despliegue en entornos sin red: al ejecutarse con Ollama o llama.cpp en un portátil, puede usarse en bases de operaciones remotas donde no hay cobertura ni acceso a servicios en la nube.
- Prototipado de asistentes de dominio: sirve como base para desarrolladores que quieran construir asistentes especializados offline con el patrón de "un tema por modelo" sobre SmolLM3-3B.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es el resultado del examen sellado del autor:

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 (token-set medio, examen sellado de busqueda y rescate) | 0,1713 | 0,2867 | +0,1154 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB para el archivo GGUF Q4_K_M de 1,9 GB, más overhead de contexto y runtime (no se publica una cifra oficial).
- GPU recomendadas: no disponible; el autor indica que funciona en hardware convencional y de forma offline.
- Compatibilidad con GPU de consumo: por el tamaño de 1,9 GB en Q4_K_M, es esperable que quepa en la mayoría de GPU de consumo con 4 GB o más de VRAM, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-search-and-rescue`), cualquier runner compatible con llama.cpp, y carga directa del GGUF desde Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Search and Rescue Specialist (este modelo) | 3.075.098.624 | no disponible | F1 0,2867 en examen sellado propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B-Base (modelo base) | aproximadamente 3B | no disponible en esta ficha | F1 0,1713 en el mismo examen sellado | Apache-2.0 (modelo base) | Hugging Face |
| Otros especialistas del mismo autor | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card) | Hugging Face y Ollama |

No se dispone de información sobre otros modelos comparables de dominio específico en búsqueda y rescate.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es compacto y puede ser fluido pero incorrecto; cualquier dato crítico debe verificarse contra fuentes primarias.
- El delta de rendimiento se midió sobre un examen sintético; demuestra aprendizaje en esa distribución sintética, no dominio del tema en el mundo real.
- Uso previsto como apoyo educativo y de estudio; las operaciones de búsqueda y rescate requieren equipos entrenados y mando de incidente, y en una emergencia hay que llamar a los servicios de emergencia locales.
- Solo soporta inglés; no se documenta multilingüismo.
- La longitud de contexto no está publicada, lo que limita la planificación de conversaciones largas.
- Riesgo de alucinación en cifras, procedimientos y terminología técnica propia del dominio.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos correspondientes, según los términos estándar de esa licencia.
- No se documentan sesgos específicos conocidos más allá de los inherentes al modelo base.
- La model card incluye direcciones de donación en criptomonedas; no afectan al uso técnico del modelo, pero conviene tratarlas como contenido del autor y no como parte de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-search-and-rescue
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-search-and-rescue
- Kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
