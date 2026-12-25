# ambitionmagician/drbrentallenjensen-physiology

## Resumen
drbrentallenjensen-physiology es un modelo especializado en fisiología construido sobre HuggingFaceTB/SmolLM3-3B mediante la fusión de un adaptador específico de dominio y su posterior cuantización a GGUF Q4_K_M. Lo publica el usuario ambitionmagician bajo el nombre de Dr. Brent Allen Jensen (Radical Blueprinting Research) como demostración gratuita de un modelo offline capaz de responder preguntas sobre el funcionamiento de sistemas corporales (corazón, pulmón, sistema nervioso) en hardware convencional, sin nube ni cuenta.

El modelo tiene 3.075.098.624 parámetros y un repositorio de 1,9 GB, lo que permite ejecutarlo en portátiles o equipos de escritorio modestos con llama.cpp u Ollama. Su propuesta es doble: por un lado, un asistente de estudio y referencia en fisiología para estudiantes y profesionales; por otro, una prueba de concepto de especialización barata sobre un modelo base pequeño mediante adaptadores fusionados.

Es relevante ahora porque demuestra el patrón actual de especialización vertical en modelos pequeños: partir de un base compacto (SmolLM3-3B), añadir un adaptador de dominio y distribuir una cuantización Q4_K_M ligera con licencia Apache-2.0. Su autor reporta una mejora de +0.7105 de F1 medio sobre el modelo base en un examen de fisiología propio (drills templados en distribución), dato que debe interpretarse con cautela y no como garantía de comportamiento en producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de HuggingFaceTB/SmolLM3-3B) con adaptador de dominio fusionado; no se detalla en la model card la arquitectura interna del adaptador |
| Parametros totales | 3.075.098.624 (3,07 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del base SmolLM3-3B; no confirmado por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada, ~1,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base HuggingFaceTB.SmolLM3-3B, un transformer decoder-only de 3.075.098.624 parámetros. Sobre ese base se ha entrenado un adaptador especializado en fisiología que el autor ha fusionado posteriormente en los pesos del modelo y ha cuantizado a GGUF Q4_K_M. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset del adaptador, ni si se emplearon técnicas como RLHF, DPO o SFT con datos sintéticos o libros de texto.

El autor documenta como única métrica de entrenamiento una "sealed exam receipt": un delta de +0.7105 de F1 medio sobre conjuntos de tokens respecto al modelo base en un examen de fisiología propio, compuesto por drills templados en distribución. El propio autor advierte que esta puntuación en drills no constituye una garantía de campo. No se menciona ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de la fusión de adaptador y la cuantización.

## Capacidades
- Generación de texto conversacional en inglés orientada a preguntas de fisiología.
- Explicación de conceptos de sistemas corporales (cardíaco, pulmonar, nervioso) a distintos niveles de dificultad.
- Elaboración de ejemplos trabajados ("walk through a worked example").
- Comparación de opciones o conceptos fisiológicos.
- Generación de preguntas de repaso para exámenes ("quiz you before an exam").
- Redacción de preguntas para consultar a un especialista humano.
- Modo offline completo, sin dependencia de nube ni cuenta.
- No se reporta soporte de tool calling, function calling, agentes, multiturno estructurado avanzado, visión ni audio.
- Capacidad multilingüe limitada al inglés según los metadatos del Hub.

## Casos de uso
- Estudio para exámenes de fisiología: el modelo puede explicar un concepto, generar preguntas de repaso y corregir respuestas gracias a su enfoque de drill templado, siendo útil para estudiantes de medicina o biología que necesiten repasar en movilidad.
- Asistente offline en campo o en zonas sin conectividad: al ejecutarse con Ollama o llama.cpp en un portátil, permite consultar conceptos fisiológicos básicos durante trabajo de campo, viajes o prácticas sin depender de internet.
- Lectura crítica de información sanitaria: el modelo sirve para contrastar y explicar de forma comprensible conceptos que aparecen en artículos divulgativos o material de pacientes, ayudando a un profesional a preparar una explicación pedagógica.
- Generación de material didáctico: docentes pueden pedirle comparaciones entre mecanismos fisiológicos o ejemplos trabajados que luego revisan manualmente antes de incorporar a guiones de clase o prácticas.
- Preparación de preguntas para consulta con especialista: el modelo ayuda a un estudiante o investigador novel a estructurar y afinar las preguntas que llevará a un profesional o a un tutor clínico.
- Integración como asistente embebido en aplicaciones de estudio: al ser GGUF Q4_K_M de ~1,9 GB, una aplicación de escritorio o móvil puede incorporarlo localmente mediante llama.cpp para ofrecer un chatbot de fisiología sin costes de API ni fuga de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada por el autor es:

| Metrica | Valor | Metodologia |
|---|---|---|
| Delta medio token-set F1 sobre base SmolLM3-3B | +0.7105 | Examen de fisiología propio; drills templados en distribución (no es garantía de campo, según el autor) |

No existen datos comparativos con modelos similares ni resultados en benchmarks públicos.

## Requisitos de hardware
- Inferencia con la cuantización publicada (Q4_K_M, ~1,9 GB en disco): aproximadamente 2–3 GB de RAM/VRAM sin contar sobrecarga del runner; suele ejecutarse con holgura en 4 GB de memoria.
- Cabe con holgura en GPUs de consumo como RTX 4090, RTX 4080, RTX 4070, RTX 4060, además de Apple Silicon (M1 y superiores con suficiente RAM unificada). Incluso GPUs más modestas o CPU con al menos 4 GB de RAM libre pueden ejecutarlo a velocidades reducidas.
- GPUs de datacenter (A100, H100) no son necesarias para este tamaño de modelo; su uso quedaría sobredimensionado salvo para servir muchas instancias en paralelo.
- Opciones de despliegue documentadas o compatibles: Ollama (`ollama run ambitionmagician/drbrentallenjensen-physiology`) y cualquier runner compatible con llama.cpp. Compatible con la etiqueta endpoints_compatible del Hub para inferencia gestionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-physiology | 3,07 B | No disponible | Fisiología (en) | Apache-2.0 | GGUF Q4_K_M | Especialista sobre SmolLM3-3B con adaptador fusionado |
| HuggingFaceTB/SmolLM3-3B (base) | ~3 B | No disponible | Generalista | Apache-2.0 | Safetensors (original) | Modelo base; sin especialización de dominio |
| Otros GGUF Q4 pequeños de 3 B orientados a estudio | No disponible | No disponible | Variable | Variable | GGUF | No se dispone de datos comparables verificados |

No se dispone de comparativas publicadas con benchmarks frente a otros especialistas ligeros, por lo que la comparación principal disponible es frente a su propio base, el SmolLM3-3B.

## Limitaciones y advertencias
- El propio autor advierte de que es un modelo pequeño y que "puede ser fluido y estar equivocado"; recomienda verificar cualquier afirmación crítica contra fuentes primarias.
- No es un sustituto del juicio de un profesional sanitario licenciado, de la normativa vigente ni de procedimientos de centro; debe tratarse como ayuda de estudio y referencia.
- Riesgo elevado de alucinación en detalles clínicos o fisiológicos finos, dado el tamaño del modelo base y la ausencia de datos sobre el dataset de entrenamiento.
- Soporte de idioma limitado al inglés; el uso en castellano o para terminología hispana específica no está garantizado.
- Longitud de contexto no documentada en la model card; debe asumirse el contexto del base y validarse antes de integrarlo en flujos que requieran ventanas largas.
- No se reporta soporte de tool calling ni comportamiento de agente; integraciones complejas deberán añadir capas externas.
- Distribución exclusivamente en GGUF Q4_K_M; no se han publicado variantes en safetensors ni cuantizaciones alternativas, lo que limita opciones de fine-tuning posterior.
- Métrica única de rendimiento (+0.7105 delta F1) procedente de drills en distribución de un examen propio; no constituye evidencia de calidad en producción.
- Descargas bajas (137) y sin likes en la fecha de la ficha; comunidad mínima, por lo que hay poca validación externa independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-physiology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-physiology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
