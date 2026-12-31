# ambitionmagician/drbrentallenjensen-geothermal-energy-technician

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-geothermal-energy-technician` es una versión especializada y cuantizada en GGUF del modelo base SmolLM3-3B de Hugging Face, adaptada por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) para asistencia en tareas de técnico en energía geotérmica. Se distribuye como una "demo" gratuita de una familia de especialistas de pago (los kits "Pro" del autor) y cubre dominios como reservorios geotérmicos, diseño de pozos, ciclos de bombas de calor, generación de potencia, aplicaciones de uso directo, fundamentos de perforación y cálculos de seguridad asociados.

La especialización se obtiene mediante un adaptador (adapter) fusionado sobre SmolLM3-3B y posteriormente cuantizado a GGUF Q4_K_M, con un tamaño de repositorio de 1,9 GB. Los pesos completos declarados en los metadatos del Hub son 3.075.098.624 parámetros (~3,1 B). El modelo está orientado exclusivamente a inglés y funciona sin backend en la nube, por lo que es adecuado para entornos offline como el campo o aviones.

Su relevancia es limitada pero clara: es un ejemplo de especialización por adaptador sobre un modelo compacto y de distribución sencilla vía Ollama o llama.cpp, con un "recibo" de evaluación declarado (F1 de 0,3310 en base a 0,9484 tras el ajuste). El propio autor advierte que el delta demuestra aprendizaje de plantillas y simulacros sintéticos, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); detalles de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 3.075.098.624 (~3,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de aproximadamente 3,1 mil millones de parámetros. Sobre esa base se incorporó un adaptador específico ("Geothermal Energy Technician specialist adapter") que fue fusionado en los pesos del modelo base y, a continuación, cuantizado a GGUF Q4_K_M para su distribución. No se proporcionan en la información disponible la composición exacta del dataset de ajuste, el número de tokens de entrenamiento, si se empleó RLHF/DPO ni detalles de la arquitectura interna del modelo base (número de capas, dimensión de atención, mecanismos lineales, etc.).

El autor declara un "recibo" de evaluación: el modelo pasa de F1 0,3310 (base) a F1 0,9484 (ajustado), un delta de +0,6174 de F1 medio por conjuntos de tokens sobre un examen retenido de 160 preguntas de técnico en energía geotérmica, con un umbral de éxito de delta >= +0,05. No obstante, el propio autor advierte que los simulacros son sintéticos y con plantilla, y que 58 de las 160 preguntas selladas aparecen literalmente en el conjunto de entrenamiento (ciclo de conceptos) y las plantillas de respuesta también se repiten. Por tanto, el delta evidencia aprendizaje de plantillas y simulacros, no dominio real de la materia. No se menciona el uso de decodificación especulativa ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en inglés, con estilo conversacional.
- Explicación de conceptos de energía geotérmica: reservorios, diseño de pozos, ciclos de bombas de calor, generación de potencia, aplicaciones de uso directo y fundamentos de perforación.
- Resolución de problemas aritméticos sencillos del dominio: energía, porcentajes y tasas.
- Comparación de opciones (uso directo frente a generación de potencia).
- Elaboración de ejemplos trabajados paso a paso y formulación de preguntas para un profesional cualificado.
- Simulación de examen y repaso mediante preguntas (quiz) de tipo académico.
- Ejecución offline en hardware estándar mediante GGUF/llama.cpp/Ollama, compatible con endpoints.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (no disponible fuera de ese idioma).
- Capacidades especiales como modo de razonamiento, visión o audio: no disponible (las etiquetas think, si existen en el modelo base, no se documentan en esta ficha).

## Casos de uso

- Repaso de exámenes y cursos: el modelo puede generar preguntas y respuestas sobre reservorios, bombas de calor y perforación, sirviendo como simulador de examen para estudiantes de formación técnica en geotermia.
- Explicaciones conceptuales en campo: al ejecutarse offline con Q4_K_M (1,9 GB), puede desplegarse en un portátil o dispositivo sin conexión para consultar definiciones y procedimientos básicos en una instalación geotérmica.
- Práctica de cálculos energéticos: resolución guiada de problemas de energía, porcentajes y tasas propias de un curso introductorio, con pasos explicados.
- Comparación de alternativas de uso directo y generación eléctrica: útil para preparar discusiones o preguntas antes de consultar a un especialista cualificado.
- Generación de preguntas para expertos: el modelo puede ayudar a redactar una lista estructurada de preguntas técnicas antes de una reunión con un ingeniero o geólogo.
- Estudio autónomo en entornos sin internet: uso en aviones, zonas rurales o emplazamientos remotos donde no hay acceso a servicios en la nube.
- Prototipado de asistentes conversacionales de dominio: como base para desarrolladores que quieran integrar un chatbot especializado en un pipeline local mediante llama.cpp u Ollama y evaluar el enfoque de adaptadores sobre SmolLM3-3B.

## Benchmarks y rendimiento

| Evaluacion | Base (SmolLM3-3B) | Especializado | Delta |
|---|---|---|---|
| Examen retenido de 160 preguntas (F1 medio por conjuntos de tokens) | 0,3310 | 0,9484 | +0,6174 |

Nota: el autor advierte que el conjunto de evaluación es sintético, con plantillas, y que 58 de las 160 preguntas selladas aparecen literalmente en el entrenamiento; el delta mide aprendizaje de plantillas y simulacros, no dominio real.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con GGUF Q4_K_M (archivo de ~1,9 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente (no hay datos específicos de rendimiento por GPU).
- Cabe en GPU de consumo: sí, en GPUs de gama media y alta con 4 GB o más de VRAM; también en CPU vía llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geothermal-energy-technician`), llama.cpp y cualquier runner compatible con GGUF; etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-geothermal-energy-technician | ~3,1 B | no disponible | F1 0,9484 en examen sintético propio | Apache-2.0 | Hugging Face, Ollama (GGUF Q4_K_M) |
| HuggingFaceTB/SmolLM3-3B (base) | ~3,1 B | no disponible | F1 0,3310 en el mismo examen | Apache-2.0 | Hugging Face |
| Otros especialistas de dominio basados en SmolLM3-3B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos generalistas de ~3 B (p. ej. variantes Llama/Qwen de 3 B) | ~3 B | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño de demostración: el propio autor advierte que "puede ser fluido y estar equivocado" y que no debe usarse como instrucción de diseño de ingeniería ni de perforación.
- Riesgo de alucinación: elevado, dado el tamaño reducido y la falta de verificación contra fuentes primarias.
- Evaluación sesgada: el examen retenido es sintético y con plantillas; 58 de 160 preguntas reaparecen literalmente en entrenamiento y las plantillas de respuesta se repiten. El alto F1 no implica dominio real del dominio.
- Idiomas: solo inglés.
- Contexto: no disponible, lo que impide planificar usos con ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre la calidad del contenido especializado recae en el usuario.
- Uso seguro: debe respetarse la normativa de seguridad del emplazamiento, los permisos y la supervisión de personal cualificado.
- Modelo libre de cuantización estándar: solo se publica Q4_K_M, lo que limita la precisión máxima achievable con este repo.
- Los kits "Pro" del autor son de pago en Gumroad; el modelo aquí descrito es la demo gratuita, por lo que no incluye la biblioteca de referencia ni los ejemplos resueltos mencionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geothermal-energy-technician
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kits "Pro" del autor: https://drbrentallenjensen.gumroad.com
- Demas enlaces (paper, blog, repos adicionales, demos): no disponibles en la informacion proporcionada.
