# AustinPERCEVAL/queryproof-qwen3.5-2b-gguf

## Resumen
QueryProof sft-plan Q5_K_M es un ajuste fino con QLoRA del modelo Qwen3.5-2B, desarrollado por AustinPERCEVAL, especializado en generar consultas SQLite a partir de preguntas formuladas en inglés. El modelo se distribuye como un único archivo GGUF de 1,4 GB, pensado para ejecutarse con llama.cpp y para integrarse en el agente QueryProof, un sistema que solicita nueve consultas candidatas y solo responde cuando al menos ocho producen el mismo resultado.

El entrenamiento parte del conjunto de datos filtrado de BIRD (5.972 preguntas sobre 54 bases de datos) y sigue un esquema de dos fases: primero aprende a emitir un plan basado en reglas (tablas, uniones y filtros) y después la consulta SQL de referencia. La arquitectura subyacente es la del transformer de Qwen3.5-2B, con parámetros totales de aproximadamente 2.000 millones, aunque la model card no detalla la longitud de contexto nativa de la variante base.

Es relevante ahora porque demuestra que un ajuste QLoRA de bajo coste (dos GPU T4 durante unas nueve horas) sobre un modelo de 2B puede casi duplicar la precisión de ejecución del modelo base en el conjunto de validación (37,6 % → 65,7 %) gracias a la votación por muestreo múltiple, sin alcanzar sin embargo el estado del arte en preguntas complejas. El modelo solo responde en inglés y sobre SQLite, y debe desplegarse siempre dentro de un entorno aislado de ejecución en modo de solo lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B), ajuste QLoRA |
| Parametros totales | El identificador indica 2B; tamaño de pesos no verificado en esta ficha |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (perdida de 3,8 puntos frente a la versión 4-bit, que fue descartada) |
| Idiomas soportados | Inglés (solo se menciona `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1,4 GB) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado (SFT) mediante QLoRA sobre Qwen3.5-2B: rango 16, alpha 32, base cuantizada a 4 bits, tasa de aprendizaje 1e-4, 2 épocas y 748 pasos. El entrenamiento se llevó a cabo en dos GPU T4 en Kaggle durante aproximadamente 9 horas. Los datos provienen de 5.972 preguntas sobre 54 bases de datos del conjunto de entrenamiento filtrado de BIRD, con las etiquetas reestructuradas en un plan basado en reglas (tablas, uniones y filtros) seguido de la consulta SQL de referencia.

No se comparte ninguna base de datos entre los conjuntos de entrenamiento, validación y prueba. La model card no aporta detalles adicionales sobre la arquitectura interna del modelo base (tipo de atención, técnicas de decodificación, presencia de sesgo o refuerzo) ni sobre el número exacto de tokens de entrenamiento, por lo que esa información queda como no disponible.

## Capacidades
- Generación de consultas SQLite a partir de preguntas en inglés sobre un esquema conocido, con un formato de salida que incluye un plan breve seguido de la consulta en un bloque de código SQL.
- Planificación estructurada de la consulta mediante tablas, uniones y filtros antes de escribir el SQL.
- Integración con el agente QueryProof, que solicita nueve consultas candidatas y responde solo si al menos ocho coinciden en resultado.
- Compatibilidad con llama.cpp y con el formato de prompt definido por `build_prompt` del repositorio QueryProof; requiere ejecutarse con `--reasoning off` para evitar tolerar anotaciones internas.
- Capacidades multilingües limitadas al inglés (el propio autor restringe el uso a preguntas en inglés y esquemas SQLite).
- No se documentan soporte de tool calling, function calling, agentes genéricos, visión, audio ni modos de razonamiento explícito distintos de la desactivación descrita.

## Casos de uso
- Borrador de consultas analytics en modo lectura: el modelo genera SQL sobre un esquema SQLite conocido y un operador humano revisa la consulta antes de ejecutarla, evitando escrituras accidentales.
- Asistente interno de exploración de datos: se integra en una herramienta de BI interna que pide al modelo materializar la consulta y la muestra al usuario antes de lanzar la ejecución.
- Preprocesado de informes en un pipeline de solo lectura: el modelo redacta la consulta sobre una base en modo lectura y la salida se valida con la muestra de nueve consultas del agente QueryProof antes de publicar resultados.
- Evaluación comparativa de ajustes QLoRA: sirve como caso de referencia de bajo coste (dos T4, 9 horas) para investigar el comportamiento de técnicas de votación y la diferencia entre precisión bruta y precisión en las respuestas efectivamente emitidas.
- Prototipado educativo sobre BIRD/SQLite: uso en entornos de investigación para estudiar el impacto de un plan basado en reglas en la generación de SQL, con foco en bases de 54 dominios.
- Filtro previo de preguntas no respondibles: combinado con el agente QueryProof, el sistema puede abstenerse cuando las nueve consultas no convergen, funcionando como mecanismo de detección de preguntas fuera de alcance.
- Integración en aplicaciones de chat (endpoints compatibles) que muestren la consulta sugerida y pidan confirmación explícita antes de ejecutarla.

## Benchmarks y rendimiento

| Conjunto | Base, una consulta | QueryProof con votación | Acierto cuando decide responder |
|---|---|---|---|
| Validación (604 preguntas, usadas para elegir) | 37,6 % | 65,7 % | 83,9 % de 41,1 % |
| BIRD dev (1.532 preguntas) | 29,8 % (IC95 %: 27,5–32,0) | 51,4 % (IC95 %: 49,0–53,9) | 85,4 % de 24,7 % |
| BIRD Mini-Dev 2026 (500 preguntas) | 4,0 % (IC95 %: 2,4–5,8) | 4,4 % (IC95 %: 2,6–6,2) | 20,0 % de 3,0 % |

Las métricas son exactitud de ejecución de BIRD con pistas incluidas. La versión en 4 bits perdió 3,8 puntos en validación y fue descartada; este GGUF se publica en Q5_K_M para minimizar esa pérdida. La model card no publica resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- Tamaño del repo: 1,4 GB en un único GGUF Q5_K_M; el modelo es ejecutable en llama.cpp.
- VRAM estimada: no hay cifra oficial; para un 2B en Q5_K_M cabe con holgura en cualquier GPU de consumo con 6–8 GB de VRAM (p. ej. RTX 3060/4060), incluyendo portátiles.
- GPU recomendadas: suficiente con una T4, RTX 3090, RTX 4090 o superiores para lotes mayores; el autor usó dos T4 únicamente para el entrenamiento, no para la inferencia.
- Despliegue: llama.cpp y la aplicación QueryProof del autor; como endpoints compatibles con el formato estándar (el modelo es `endpoints_compatible`). No se documentan soportes específicos de vLLM, TGI ni Ollama, aunque GGUF es compatible con Ollama en general.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QueryProof sft-plan Q5_K_M | ~2B (identificador) | No disponible | Text-to-SQLite con votación multi-generación | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2B | No disponible | Modelo general de chat | Apache 2.0 | Hugging Face |
| Ajustes QLoRA de la familia QueryProof | No disponible | No disponible | Variantes del mismo autor | Apache 2.0 (esperado) | No verificado |

No se han documentado comparativas directas con otros modelos de text-to-SQL en la información proporcionada; los únicos datos comparativos son frente a su modelo base, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias
- En preguntas largas que requieren SQL complejo (conjunto Mini-Dev) el ajuste no mejora al modelo base: 4,4 % frente a 4,0 % con amplia superposición de intervalos.
- Tiende a inventar nombres de columna en esquemas grandes o con nombres poco habituales; la base de evaluación más débil fue `financial`, con un 11,3 %.
- Solo está entrenado en inglés y SQLite, y la mayoría de las preguntas de entrenamiento incluyen pistas; la precisión sin pistas no se ha medido.
- Al pedírsele borrar datos genera consultas `DELETE` y `DROP`. La protección debe venir del sandbox de ejecución, no del modelo; debe usarse siempre en modo de solo lectura.
- No debe usarse una única respuesta sin revisión para decisiones reales; la recomendación del autor es la votación por nueve consultas con umbral de ocho coincidencias.
- Posible contaminación: Qwen3.5 puede haber visto BIRD en su entrenamiento previo, lo que inflaría tanto la línea base como el modelo ajustado.
- Se realizó una única ejecución de entrenamiento, por lo que no se conoce la variabilidad entre ejecuciones.
- Restricciones de licencia: pesos bajo Apache 2.0; los datos de entrenamiento provienen de BIRD bajo CC BY-SA 4.0, con obligaciones de atribución y compartición equivalente sobre el dataset.
- La cuantización 4-bit perdió 3,8 puntos en validación; utilice Q5_K_M como versión de referencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AustinPERCEVAL/queryproof-qwen3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio QueryProof: https://github.com/AustinPERCEVAL/queryproof
- Documentación de ejecución del agente: https://github.com/AustinPERCEVAL/queryproof#run-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BIRD benchmark: https://bird-bench.github.io
