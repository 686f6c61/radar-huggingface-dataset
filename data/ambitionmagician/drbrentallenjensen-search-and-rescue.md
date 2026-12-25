# ambitionmagician/drbrentallenjensen-search-and-rescue

## Resumen

Search and Rescue Specialist es un modelo especializado en planificación de búsqueda y rescate, derivado del modelo base HuggingFaceTB/SmolLM3-3B-Base mediante la fusión de un adaptador específico de dominio y su posterior cuantización a GGUF Q4_K_M. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo licencia Apache-2.0. El modelo cubre áreas como la planificación de búsqueda desde el último punto conocido, la estimación de la probabilidad de detección (POD) en búsqueda por rejilla, la lectura de rastros e indicios y los sistemas de rescate.

El modelo tiene 3.075.098.624 parámetros (aproximadamente 3B) y se distribuye en formato GGUF cuantizado Q4_K_M con un tamaño de repositorio de 1,9 GB. Su orientación es el uso totalmente offline en hardware convencional, sin dependencia de servicios en la nube ni cuentas, lo que resulta relevante para escenarios de campo, entornos aislados o despliegues locales donde la conectividad no está garantizada.

Se trata de un modelo muy reciente (publicado el 25 de diciembre de 2026) con una adopción mínima (1 descarga, 0 likes), por lo que debe considerarse una propuesta experimental de nicho. El propio autor advierte de que es un modelo compacto que puede ser fluido y equivocado, y que su evaluación se basa en un examen sintético sellado, no en dominio del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B-Base; detalles finos no disponibles) |
| Parametros totales | 3.075.098.624 (~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM3-3B-Base, un transformer de aproximadamente 3B parámetros. Sobre ese modelo base se ha fusionado un adaptador especializado en búsqueda y rescate (search and rescue specialist adapter merged in) y el resultado se ha cuantizado a GGUF Q4_K_M. No se dispone de información adicional sobre la configuración exacta de la arquitectura del modelo base ni sobre el número de capas, dimensiones ocultas o mecanismos de atención específicos en la información proporcionada.

El entrenamiento del adaptador se realizó con datos sintéticos variados de preguntas y respuestas (varied synthetic Q&A) sobre el dominio de búsqueda y rescate. El autor reporta una evaluación sobre un examen sellado y congelado antes del entrenamiento: la F1 (media de token-set F1) pasó de 0,1713 en el modelo base a 0,2867 en el modelo ajustado, una delta de +0,1154, superando el umbral de +0,05 establecido. El propio autor advierte de que esta delta demuestra aprendizaje sobre esa distribución sintética, no dominio real del dominio. No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés sobre temáticas de búsqueda y rescate.
- Planificación de búsqueda a partir del último punto conocido (last known point outward).
- Estimación de probabilidad de detección (POD) para búsquedas por rejilla (grid search).
- Orientación sobre lectura de rastros e indicios sin destruirlos, incluyendo el trabajo con perros de búsqueda en función del viento.
- Respuesta a preguntas de campo como distancias típicas recorridas por excursionistas perdidos o diferencias entre búsqueda rápida (hasty search) y búsqueda por rejilla.
- Ejecución totalmente offline en hardware convencional mediante GGUF/llama.cpp.
- Compatibilidad con endpoints (tag "endpoints_compatible") y ejecución con Ollama.
- Soporte de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Formación y estudio de protocolos de búsqueda y rescate: el modelo responde preguntas conceptuales sobre planificación de búsqueda, POD y procedimientos, útil como material de repaso para voluntarios o estudiantes.
- Asistencia en la planificación de búsquedas: genera borradores de planes de búsqueda desde el último punto conocido hacia el exterior, que el equipo de incidente puede revisar y ajustar antes de ejecutarlos.
- Apoyo a la lectura de rastros e indicios: ofrece orientación sobre cómo aproximarse a indicios sin destruirlos, útil como recordatorio en campo para personal poco experimentado.
- Estimación orientativa de POD en búsquedas por rejilla: ayuda a razonar sobre cobertura y probabilidad de detección como apoyo educativo, siempre con verificación humana.
- Operación en entornos sin conectividad: al ejecutarse offline en GGUF/llama.cpp u Ollama, puede desplegarse en portátiles o equipos de campo sin acceso a la nube ni cuentas externas.
- Base para investigadores que quieran estudiar adaptadores de dominio sobre SmolLM3: el ejemplo ofrece un caso reproducible de fusión de adaptador especializado y cuantización Q4_K_M con evaluación sellada.
- Integración en asistentes locales de nicho: al ser compatible con endpoints y runners llama.cpp, puede embeberse en aplicaciones de escritorio o internas para consultas sobre búsqueda y rescate.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| Search and Rescue Specialist (tuned) | F1 (token-set medio) en examen sellado | 0,2867 |
| SmolLM3-3B-Base (base) | F1 (token-set medio) en examen sellado | 0,1713 |
| Delta (tuned - base) | F1 en examen sellado | +0,1154 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la F1 sobre el examen sintético sellado de búsqueda y rescate, que el autor advierte que no equivale a dominio del mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa unas 1,9 GB, por lo que se estima un requisito de VRAM/ memoria en torno a 2-3 GB con overhead de contexto (estimación basada en el tamaño del archivo; no confirmada por el autor).
- Cabe en GPUs de consumo: por el tamaño de 1,9 GB, debería ejecutarse en GPUs de consumo con 4 GB o más (por ejemplo, GTX 1650, RTX 3050 o superiores); no se dispone de confirmación oficial.
- GPU recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp (cualquier runner compatible), Ollama (`ollama run ambitionmagician/drbrentallenjensen-search-and-rescue`), y compatibilidad con endpoints. No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Search and Rescue Specialist | ~3B (3.075.098.624) | No disponible | F1 0,2867 en examen sintetico propio | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B-Base | ~3B | No disponible | F1 0,1713 en el mismo examen | Apache-2.0 | Hugging Face |
| Otros especialistas de nicho sobre SmolLM3 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más informativa es con su propio modelo base, SmolLM3-3B-Base, sobre el que se observa la mejora en la métrica sellada. No se dispone de datos sobre otros modelos especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte explícitamente de que el modelo puede ser fluido y equivocado; cualquier dato crítico debe verificarse contra fuentes primarias.
- Evaluación limitada: la delta de F1 se mide sobre un examen sintético sellado; el propio autor indica que no demuestra dominio real del tema.
- Uso previsto: educación y estudio únicamente; no debe usarse para operaciones de búsqueda y rescate reales, que requieren equipos entrenados y mando de incidente. En emergencias debe contactarse con los servicios de emergencia locales.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no está disponible, lo que limita planificar usos con conversaciones extensas.
- Cuantización única: solo se ofrece Q4_K_M, con la posible pérdida de calidad asociada frente a pesos sin cuantizar.
- Licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso; no obstante, el uso operativo en salvamento real queda fuera del ámbito previsto por el autor.
- Adopción mínima: 1 descarga y 0 likes en el momento de la consulta; es un modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-search-and-rescue
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-search-and-rescue
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
