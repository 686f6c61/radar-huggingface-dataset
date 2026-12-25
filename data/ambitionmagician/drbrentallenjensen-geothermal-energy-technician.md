# ambitionmagician/drbrentallenjensen-geothermal-energy-technician

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-geothermal-energy-technician` es un especialista de generación de texto en inglés basado en SmolLM3-3B, afinado por Dr. Brent Allen Jensen (Radical Blueprinting Research) para responder preguntas sobre energía geotérmica: calor terrestre, pozos y reservorios, bombas de calor, generación eléctrica, uso directo, conceptos de perforación, matemáticas de porcentajes y tasas, mantenimiento y seguridad. Se distribuye como cuantización GGUF Q4_K_M de aproximadamente 1,9 GB y está pensado para ejecutarse en hardware de consumo, sin nube ni cuentas.

Tiene 3.075.098.624 parámetros en pesos completos, una ventana de contexto derivada de SmolLM3-3B (no indicada explícitamente en la información disponible) y licencia Apache-2.0. Su relevancia actual es de nicho: demuestra el patrón de especialización mediante adaptador fusionado sobre un modelo pequeño y cuantizado, con despliegue sencillo vía Ollama o llama.cpp.

Es importante contextualizar su rendimiento: el autor declara una mejora de F1 de 0,3310 a 0,9484 en un examen interno de 160 preguntas, pero advierte que el conjunto de evaluación comparte 58 prompts literales con el entrenamiento y que las respuestas siguen plantillas, por lo que la métrica refleja aprendizaje de plantillas y ejercicios sintéticos, no dominio real de la materia.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B); detalles internos no disponibles |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; modelo base en safetensors (no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B y añade un adaptador especializado del autor que se fusiona en el modelo base antes de cuantizar a GGUF Q4_K_M. No se proporcionan detalles sobre composición del dataset, número de tokens de entrenamiento, técnicas de alineamiento (RLHF, DPO) ni innovaciones durante el ajuste.

La única información de entrenamiento disponible es la declarada en la model card: se usaron ejercicios sintéticos con plantillas ("templated synthetic drills") y un ciclo de conceptos. El autor reporta que 58 de las 160 preguntas selladas del examen reaparecen literalmente en el entrenamiento, y que las plantillas de respuesta también se repiten, lo cual limita la interpretación de la métrica reportada.

## Capacidades

- Generación de texto en inglés orientada a temas de energía geotérmica: explicaciones de conceptos, comparaciones entre opciones de uso directo y generación eléctrica.
- Resolución de problemas aritméticos básicos de energía, porcentajes y tasas.
- Soporte como material de estudio: cuestionarios previos a exámenes, repaso de conceptos y redacción de preguntas para consultar a un profesional cualificado.
- Conversación multi-turno (etiqueta `conversational`, pipeline `text-generation`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con runners compatibles con llama.cpp u Ollama.
- Capacidad de ejecución offline en hardware modesto.
- No hay evidencia de tool calling, function calling, capacidades multimodales, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Apoyo de estudio para cursos técnicos de geotermia: el modelo sirve para repasar conceptos de pozos, reservorios y bombas de calor, generar cuestionarios y explicar el temario; su tamaño de 3B y cuantización Q4 lo hacen asequible en portátiles para sesiones de repaso.
- Cálculos rápidos de energía y tasas: útil para practicar problemas de porcentajes y conversiones en contexto formativo, siempre como ayuda de estudio y no como válvula de decisión técnica.
- Consulta offline en campo o en entornos sin conectividad: al ejecutarse con Ollama o llama.cpp sin nube, se puede usar en zonas remotas o durante desplazamientos.
- Comparación de opciones de aplicación geotérmica (uso directo frente a generación eléctrica) a nivel introductorio, para orientar lectura y generar preguntas.
- Borrador de preguntas para un profesional: el modelo puede ayudar a estructurar dudas antes de una consulta con un ingeniero o técnico cualificado.
- Material de formación introductoria en charlas o talleres: puede generar explicaciones simples de conceptos como bomba de calor geotérmica o reservorio para públicos no expertos.
- Prototipo de asistente especializado: desarrolladores pueden usarlo como punto de partida para demostrar el patrón de adaptador fusionado + GGUF cuantizado en un dominio vertical.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen interno de Geothermal Energy Technician (160 preguntas, F1 por conjuntos de tokens) | 0,3310 | 0,9484 | +0,6174 |

Advertencia del autor: el resultado se obtuvo sobre ejercicios sintéticos basados en plantillas, con 58 de 160 prompts presentes literalmente en el entrenamiento y con plantillas de respuesta recurrentes. La mejora refleja aprendizaje de plantillas y ejercicios, no dominio real demostrado de la materia. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la inferencia completa con contexto moderado cabe en torno a 2,5-4 GB de memoria en función de la ventana de contexto y el runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; por ejemplo RTX 3050, RTX 4060 o superiores. GPUs de clase A100, H100 o RTX 4090 no son necesarias.
- Cabe en GPU de consumo y también en CPU mediante llama.cpp, con rendimiento aceptable por el tamaño reducido.
- Opciones de despliegue: Ollama (comando directo `ollama run ambitionmagician/drbrentallenjensen-geothermal-energy-technician`), llama.cpp y cualquier runner compatible con GGUF; también disponible vía endpoints compatibles en el Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-geothermal-energy-technician | 3,07B | No disponible | Apache-2.0 | Geotermia (ajuste sintético) | HF + Ollama |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en esta ficha | Apache-2.0 | Generalista | HF |
| Modelos generalistas de 3B (varios proveedores) | ~3B | Variable | Variable | Generalista | Amplia |

La comparativa indica que el valor diferencial frente al modelo base no está en capacidades nuevas sino en un ajuste de dominio muy acotado con advertencias metodológicas explícitas sobre el conjunto de evaluación. No se dispone de benchmarks comparativos externos frente a otros especialistas de geotermia.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al ser un ajuste sintético en un dominio técnico, puede reflejar atajos de plantilla y no una comprensión profunda.
- Alucinaciones: el propio autor advierte que "puede ser fluido y equivocado"; no debe usarse para decisiones de diseño ingenieril, cálculos críticos ni instrucciones de perforación.
- La métrica del examen interno está sesgada por contaminación (58 de 160 prompts literales en entrenamiento) y por plantillas reutilizadas en las respuestas.
- Idioma: solo inglés; no se ofrece cobertura multilingüe.
- Uso profesional: el autor lo describe explícitamente como "study aid only" y recomienda seguir normas de seguridad, permisos y supervisión cualificada.
- Licencia Apache-2.0 permite uso comercial en los términos de la licencia, pero la utilidad comercial está acotada por la fiabilidad real no demostrada.
- No hay datos sobre contexto máximo efectivo ni sobre estabilidad en conversaciones largas.
- El repo es un demo gratuito; el autor comercializa kits "Pro" separados en Gumroad, lo que no afecta a la licencia del modelo publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Modelo base: HuggingFaceTB/SmolLM3-3B
- Kits Pro del autor: https://drbrentallenjensen.gumroad.com
