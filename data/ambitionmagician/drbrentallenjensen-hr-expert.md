# ambitionmagician/drbrentallenjensen-hr-expert

## Resumen

`drbrentallenjensen-hr-expert` es un modelo especializado en consultas de recursos humanos del ámbito federal estadounidense, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en Hugging Face bajo el identificador `ambitionmagician/drbrentallenjensen-hr-expert`. Se construye mediante un ajuste fino con LoRA sobre HuggingFaceTB/SmolLM2-1.7B y se distribuye en formato GGUF Q4_K_M de 1,1 GB, con 1.711.376.384 parámetros totales.

El modelo responde preguntas sobre normativa laboral federal: pago y horas extra bajo FLSA, permisos FMLA, discriminación según Title VII, ADA y ADEA, administración de retribuciones federales y derechos de seguridad en el trabajo, tomando como base fuentes públicas del gobierno de EE. UU. (OPM, DOL, EEOC y OSHA). Su relevancia radica en que demuestra un patrón de especialización de bajo coste: un modelo base pequeño adaptado con 384 filas de entrenamiento supera al base en una prueba retenida de 96 preguntas (F1 medio de 0,4187 frente a 0,3222).

Es un caso de uso de nicho, orientado a despliegue local o sin conexión con Ollama, y no sustituye asesoramiento legal ni a un departamento de RR. HH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B); arquitectura interna no detallada en la ficha |
| Parametros totales | 1.711.376.384 (~1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros, y aplica un ajuste fino con LoRA de rango 8 que se fusiona en el modelo base. El entrenamiento usó 384 pares pregunta/respuesta extraídos de fuentes federales de dominio público (OPM, DOL, EEOC, OSHA), con exclusión por construcción de los temas que componen el conjunto de evaluación retenida.

No se detalla la composición exacta del dataset, el número de tokens, la longitud de las secuencias ni si hubo fases de RLHF o DPO. La innovación destacable no es arquitectónica, sino metodológica: la publicación de un "recibo de examen sellado" con 96 preguntas retenidas, evaluación mediante token-set F1 y decodificación voraz (greedy), con una mejora preestablecida de +0,05 como umbral de aprobado.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas sobre normativa laboral federal de EE. UU.
- Cobertura temática: FLSA (salario y horas extra), FMLA (permisos), Title VII, ADA, ADEA (discriminación), administración de retribuciones federales y derechos de seguridad laboral.
- Formato de prompt específico: `Instruction: <pregunta>` / `Response:`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento ("thinking mode") ni capacidades multimodales.
- No se documenta soporte multilingüe más allá del inglés.
- No se documenta uso como agente ni razonamiento multi-paso.

## Casos de uso

- Consulta rápida de normativa FLSA para cálculo de horas extra: un responsable de nómina puede formular preguntas concretas sobre exenciones y umbrales salariales y contrastar la respuesta con la guía del DOL.
- Apoyo a la redacción de políticas internas: el modelo sirve como primer borrador sobre requisitos de FMLA o ADA antes de revisión legal, gracias a que está entrenado sobre textos de OPM, DOL, EEOC y OSHA.
- Formación y divulgación de RR. HH.: uso como asistente de consulta para empleados que necesitan una orientación inicial sobre permisos o derechos de seguridad laboral.
- Despliegue sin conexión en entornos restringidos: al ser GGUF Q4_K_M de 1,1 GB y ejecutarse con Ollama, cabe en portátiles sin GPU dedicada y no requiere enviar datos a servicios externos.
- Prototipado de asistentes verticales especializados: sirve de plantilla reproducible para construir dominios similares con una base SmolLM2-1.7B y LoRA de rango bajo sobre corpus públicos.
- Evaluación de metodologías de ajuste fino: el recibo de examen sellado y la métrica F1 sobre preguntas retenidas lo convierten en un caso didáctico para medir ganancias reales de un LoRA pequeño frente al base.
- Verificación de conformidad previa a la revisión legal: como filtro inicial para detectar si una cuestión cae dentro de la normativa federal conocida y debe escalarse a asesoría.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 96 preguntas federales de RR. HH. retenidas, métrica token-set F1 con decodificación voraz (greedy):

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,3222 |
| HR Expert (checkpoint-125) | 0,4187 |

Mejora de +0,0964 sobre el base, frente a un umbral de aprobado preestablecido de +0,05 (resultado: PASS).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB para el archivo GGUF Q4_K_M, más overhead de contexto. La longitud de contexto no está documentada, por lo que la VRAM adicional depende del tamaño de ventana configurado.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Con GPU, cualquier unidad con 2 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (RTX 3060, RTX 4060, RTX 4090, etc.) y en equipos sin GPU mediante ejecución en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hr-expert`), llama.cpp / llama-cpp-python por el formato GGUF y la librería `gguf`; compatible con endpoints (tag `endpoints_compatible`). No se indica compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HR Expert (este modelo) | ~1,7 B | No disponible | Token-set F1 0,4187 (96 preguntas retenidas) | Apache-2.0 | Hugging Face, GGUF, Ollama |
| SmolLM2-1.7B (base) | ~1,7 B | No disponible | Token-set F1 0,3222 (mismo examen) | Apache-2.0 | Hugging Face |
| Otros especialistas de RR. HH. federal en inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada con datos es frente al modelo base; no se han identificado en la información disponible alternativas de la misma categoría.

## Limitaciones y advertencias

- No es asesoramiento legal ni sustituye al departamento de RR. HH. o a un abogado; el propio autor lo etiqueta como herramienta de orientación.
- Solo cubre fuentes federales de EE. UU. (OPM, DOL, EEOC, OSHA): quedan fuera políticas específicas de agencia, legislación estatal, convenios colectivos y cambios regulatorios posteriores.
- Riesgo de alucinación inherente a un modelo de 1,7 B ajustado con solo 384 filas de entrenamiento; conviene verificar cualquier dato operativo contra la guía vigente de DOL, EEOC u OPM.
- El ajuste fino con pocos ejemplos puede producir sobreajuste al estilo de las respuestas del corpus y escasa generalización fuera de los temas cubiertos.
- Riesgo de sesgos heredados del corpus de entrenamiento y del modelo base, no evaluados en la información disponible.
- Idioma limitado al inglés (tag `en`); no hay evidencia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos con documentos largos.
- No hay soporte documentado de tool calling ni de razonamiento multi-paso, lo que limita su uso en agentes.
- Ausencia de datos de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan situar su calidad fuera del examen propio.
- Métrica de evaluación interna (token-set F1 sobre 96 preguntas) puede no reflejar fidelidad factual en producción.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda donaciones y ofrece un kit completo de pago en Gumroad; conviene revisar la atribución requerida.
- Los enlaces Bitcoin y Ethereum en la model card no deben tratarse como requisito de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hr-expert
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kit completo en Gumroad: https://drbrentallenjensen.gumroad.com/l/srksvu
- Ejecución con Ollama: `ollama run ambitionmagician/drbrentallenjensen-hr-expert`
- Fuentes citadas en la model card: OPM, DOL, EEOC, OSHA (no se proporcionan enlaces concretos)
