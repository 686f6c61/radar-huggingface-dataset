# ambitionmagician/drbrentallenjensen-radio-astronomy

## Resumen

Modelo especializado en astronomía de radio publicado por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se trata de un ajuste (adapter fusionado) del modelo base HuggingFaceTB/SmolLM3-3B-Base, cuantizado a GGUF Q4_K_M, orientado a responder preguntas en inglés sobre radiotelescopios, interferómetros, espectro radioeléctrico, púlsares, cuásares, fondo cósmico de microondas y SETI.

El modelo se presenta como una demo gratuita de un producto comercial más amplio ("Pro kits" con biblioteca de referencia consultable). Su propuesta diferencial es el funcionamiento completamente offline en hardware modesto (el fichero GGUF ocupa unos 1,9 GB), sin dependencia de la nube ni de cuentas de usuario. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

La relevancia actual es limitada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte que es un modelo pequeño que "puede ser fluido y estar equivocado". Los datos de evaluación se limitan a un examen sintético interno de 160 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base) |
| Parametros totales | 3.075.098.624 (≈3,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors en el Hub) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B-Base, un transformer decoder-only de 3.075.098.624 parámetros. Sobre esa base, el autor fusiona un adapter especializado en astronomía de radio y publica el resultado cuantizado en GGUF Q4_K_M (aproximadamente 1,9 GB). No se detalla en la información disponible la arquitectura interna (número de capas, cabezas de atención, tipo de atención, posición de embeddings) ni la longitud de contexto nativa de SmolLM3-3B-Base.

El entrenamiento del adapter se realizó, según el autor, con un conjunto variado de preguntas y respuestas sintéticas (no drills con plantilla). El autor declara que el pre-entrenamiento permaneció congelado y que midió fugas de datos: 0/0 de coincidencia literal y un Jaccard máximo de 4-gramas de prompt de 0,12. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés sobre temas de astronomía de radio: radiotelescopios, interferómetros, antenas, receptores, espectro radioeléctrico y líneas espectrales, púlsares, cuásares, fondo cósmico de microondas y SETI.
- Explicación de conceptos a distintos niveles de profundidad (explicación sencilla, comparación de opciones, ejemplos resueltos).
- Resolución de cálculos conceptuales de frecuencia, longitud de onda, resolución y sensibilidad (según declara el autor, sin garantía de exactitud).
- Generación de preguntas tipo examen y modo de repaso ("quiz") para estudio.
- Funcionamiento offline: no requiere conexión a internet ni cuenta de usuario.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Estudio y repaso de asignaturas de radioastronomía: el modelo puede generar preguntas tipo examen y explicar conceptos como la síntesis de apertura o la relación entre frecuencia y resolución angular, útil para estudiantes que preparan exámenes sin conexión.
- Consulta de campo en observatorios o zonas remotas: al ejecutarse offline con Ollama o llama.cpp, permite resolver dudas sobre configuración de antenas o interpretación de espectros donde no hay cobertura de red.
- Preparación de preguntas para un astrónomo profesional: el modelo ayuda a formular preguntas mejor planteadas antes de contactar con expertos, tal como sugiere el autor.
- Comparación de técnicas de observación: peticiones del tipo "compara observaciones con antena única frente a interferómetro" para obtener una síntesis inicial de ventajas e inconvenientes.
- Apoyo a la docencia y divulgación: generación de explicaciones introductorias sobre púlsares, cuásares o el fondo cósmico de microondas para materiales didácticos, siempre con verificación posterior frente a fuentes primarias.
- Prototipado de asistentes de nicho en local: como demo de cómo fusionar un adapter especializado sobre SmolLM3-3B-Base y servir el resultado en GGUF, sirve de plantilla para experimentos similares de especialización de dominio.
- Primer borrador de guiones o notas técnicas: redacción de resúmenes divulgativos sobre SETI o líneas espectrales que luego se revisan con documentación de observatorios.

## Benchmarks y rendimiento

El único dato de evaluación publicado por el autor es un examen interno de 160 preguntas sobre astronomía de radio, con métrica de F1 media sobre conjuntos de tokens (mean token-set F1):

| Evaluacion | Base | Tuned | Delta |
|---|---|---|---|
| Examen interno de radioastronomía (160 preguntas, F1 token-set) | 0,2056 | 0,3340 | +0,1284 |

El autor indica que el umbral exigido era un delta mayor o igual a +0,05. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El propio autor advierte que este delta demuestra aprendizaje sobre la distribución sintética empleada, no dominio real de la materia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB con la cuantización GGUF Q4_K_M publicada (fichero de 1,9 GB), más el overhead del runtime (contexto KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090 o superiores; incluso en equipos sin GPU dedicada mediante inferencia en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-radio-astronomy`), llama.cpp y cualquier runner compatible con GGUF. El tag `endpoints_compatible` del Hub sugiere compatibilidad con la API de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-radio-astronomy | 3,08 B | no disponible | Especialista en radioastronomía (adapter sobre SmolLM3-3B-Base) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B-Base | 3,08 B | no disponible en esta ficha | Modelo base generalista en inglés | Apache-2.0 | Hugging Face |
| Modelos generalistas de ~3 B (p. ej. Qwen o Llama de tamaño similar) | ~3 B | variable | Uso general, multilingüe | variable | Hugging Face, Ollama |

La comparativa directa con alternativas especializadas en astronomía de radio no está disponible en la información proporcionada. Frente al modelo base, la única diferencia documentada es el ajuste de dominio y la cuantización GGUF, con la mejora de F1 descrita en la sección de benchmarks.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo pequeño que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato crítico contra fuentes primarias y documentación de observatorios.
- Riesgo de alucinación relevante en cifras, fórmulas y normativa de seguridad de radiofrecuencia (RF safety rules).
- La evaluación se realizó sobre un examen sintético interno de 160 preguntas; el delta de F1 mide aprendizaje sobre esa distribución sintética, no dominio real de la materia.
- Idioma limitado a inglés; no hay soporte multilingüe declarado.
- Longitud de contexto no documentada en la información disponible.
- Uso previsto como ayuda de investigación y educación; no apto como fuente autoritativa en producción sin verificación humana.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base SmolLM3-3B-Base.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni mantenimiento documentado más allá de la fecha de actualización (22 de diciembre de 2026).
- El modelo se presenta como demo gratuita de un producto comercial ("Pro kits"); no se documenta qué incluye la versión de pago ni sus métricas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-radio-astronomy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-radio-astronomy
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Página del autor (producto comercial): https://drbrentallenjensen.gumroad.com
