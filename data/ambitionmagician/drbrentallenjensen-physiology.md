# ambitionmagician/drbrentallenjensen-physiology

## Resumen
Physiology Specialist (Demo) es un modelo de generación de texto en inglés, especializado en fisiología humana, publicado por el investigador independiente Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se construye a partir del modelo base HuggingFaceTB/SmolLM3-3B de Hugging Face, al que se le ha incorporado un adaptador de especialidad en fisiología (adapter merged) y que después se ha cuantizado en formato GGUF Q4_K_M para su ejecución en local.

El problema que aborda es el acceso a un asistente de estudio y consulta de fisiología sin conexión, sin cuentas ni dependencia de la nube, ejecutable en hardware convencional. El modelo está orientado a preguntas sobre sistemas cardiovascular, respiratorio y nervioso, y a tareas de estudio como explicar conceptos, comparar opciones o generar preguntas de repaso.

Con 3.075.098.624 parámetros en los pesos completos, licencia Apache-2.0, un tamaño de repositorio de 1,9 GB (GGUF Q4_K_M) y disponibilidad tanto en Hugging Face como en Ollama, es relevante como ejemplo de especialización ligera de un modelo pequeño de 3B mediante adaptadores y cuantización de bajo rango para despliegue offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM3-3B) con adaptador de especialidad fusionado; no se especifica más detalle en la información disponible |
| Parámetros totales | 3.075.098.624 (pesos completos, metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única indicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,9 GB) |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer de 3B parámetros. Sobre esa base se ha fusionado un adaptador de especialidad orientado a fisiología, y el resultado se ha cuantizado a GGUF Q4_K_M. No se detalla en la información disponible la naturaleza exacta del adaptador (por ejemplo, LoRA), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO.

La única métrica de entrenamiento proporcionada es una "sealed exam receipt": un delta de +0,7105 de F1 medio sobre conjuntos de tokens (mean token-set F1) frente al modelo base en un examen de fisiología propio con datos de retención (templated in-distribution drills). El propio autor advierte que una puntuación en ejercicios de práctica no constituye una garantía de rendimiento en campo.

## Capacidades
- Generación de texto en inglés sobre fisiología humana: sistema cardiovascular, respiratorio, nervioso y otros procesos fisiológicos básicos.
- Explicación de conceptos a distintos niveles de detalle (explicar de forma sencilla, comparar opciones).
- Resolución guiada de ejemplos trabajados ("worked example").
- Generación de preguntas de repaso y cuestionarios de estudio.
- Soporte conversacional multi-turno (tag `conversational`).
- Ejecución offline en hardware convencional, sin dependencias de nube ni cuentas.
- No se indica soporte de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Estudio de exámenes de fisiología: el modelo genera preguntas de repaso, cuestionarios y explicaciones de conceptos (cardiovascular, respiratorio, nervioso) sobre el material de práctica, útil para estudiantes que preparan asignaturas de fisiología.
- Consulta offline en contextos sin conectividad: al ejecutarse mediante GGUF en llama.cpp u Ollama, puede usarse en aviones, zonas rurales o entornos de campo donde no hay internet.
- Apoyo a la lectura crítica de información de salud: el modelo puede ayudar a comparar dos conceptos o explicar terminología, como punto de partida para consultar después fuentes primarias.
- Generación de preguntas para un experto real: el usuario puede pedirle que formule preguntas concretas que hacer a un profesional o profesor, aprovechando su conocimiento del dominio.
- Demostración de especialización de modelos pequeños: sirve como ejemplo práctico de fusión de adaptadores y cuantización Q4_K_M sobre un transformer de 3B para despliegue local.
- Prototipado de asistentes educativos en local: base para integrar un asistente de fisiología en aplicaciones de estudio sin coste de API ni envío de datos a la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una métrica interna:

| Métrica | Valor | Conjunto |
|---|---|---|
| Delta mean token-set F1 sobre SmolLM3-3B | +0,7105 | Examen de fisiología próprio con datos retenidos (drills en distribución, con plantillas) |

No se dispone de resultados en MMLU, HumanEval, GSM8K ni comparativas públicas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB; con overhead de contexto se sitúa en torno a 2–3 GB de memoria, aunque la información no lo detalla explícitamente.
- GPU recomendadas: no se especifican; por tamaño, debería funcionar en GPU de consumo con ≥ 4 GB de VRAM, así como en CPU vía llama.cpp. No hay datos oficiales de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo (la información solo indica "typical hardware" sin concretar modelos).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-physiology`) y cualquier runner compatible con llama.cpp; el tag `endpoints_compatible` está presente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Physiology Specialist (este modelo) | 3,075B | No disponible | Fisiología (en) | Apache-2.0 | GGUF Q4_K_M | Hugging Face, Ollama |
| SmolLM3-3B (base) | 3B | No disponible en la información | Generalista | Apache-2.0 | Safetensors / GGUF (transformers, llama.cpp) | Hugging Face |
| Alternativas de 3B afinadas a dominio | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la información proporcionada para comparar rendimiento frente a otros modelos especializados en medicina o fisiología.

## Limitaciones y advertencias
- Modelo pequeño: el autor advierte explícitamente que "puede ser fluido y estar equivocado" (fluent and wrong); riesgo elevado de alucinación en datos médicos concretos.
- No sustituye el juicio de un profesional sanitario ni procedimientos, normativa o protocolos actualizados; es una ayuda de estudio y referencia.
- La métrica de +0,7105 F1 procede de drills en distribución con plantillas; no garantiza rendimiento en preguntas reales o fuera de distribución.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Longitud de contexto no documentada, lo que limita planificar usos con documentos largos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0, permisiva para uso comercial; verificar siempre la licencia del modelo base SmolLM3-3B (también Apache-2.0 según los metadatos).
- El modelo se distribuye con descargas limitadas (344) y sin likes, por lo que la validación comunitaria es escasa.
- La model card incluye direcciones de donación y enlaces a una tienda de pago; no afecta a la licencia, pero conviene distinguir la demo gratuita del kit Pro.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-physiology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-physiology
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
