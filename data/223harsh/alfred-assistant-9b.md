# 223Harsh/alfred-assistant-9b

## Resumen

ALFRED Assistant 9B es un ajuste fino por destilación del modelo base Qwen/Qwen3.5-9B, desarrollado por el autor independiente 223Harsh en el contexto del hackathon GDG "Agentic AI in companies" (Turín, 21 de noviembre de 2026). El modelo está especializado en tareas operativas de banca regulada: triaje de préstamos vencidos, preguntas y respuestas con citas sobre documentación aprobada, extracción de hechos y generación de informes matutinos. No es un asesor bancario general, sino un componente de un sistema mayor llamado ALFRED (Agentic Ledger For Regulated Enterprise Decisions), pensado para despliegue on-premise.

La arquitectura subyacente es la del Qwen3.5-9B, un transformer denso de 9.409.813.744 parámetros. El ajuste se realizó con LoRA y posteriormente se fusionó en los pesos finales, dando lugar a un checkpoint completo en formato safetensors de 18,8 GB. El entrenamiento siguió un esquema de destilación: un profesor de 180B (Qwen3.8-Flash-Next) respondió 1.650 tareas bancarias y solo se conservaron las 1.309 respuestas que coincidían con las etiquetas de referencia.

Su relevancia actual radica en el enfoque de "IA agéntica para empresas reguladas": el modelo trabaja exclusivamente sobre texto pseudonimizado, opera detrás de un filtro de roles, un verificador independiente de respuestas y un paso de aprobación humana, y está diseñado para abstenerse ("I DON'T KNOW") cuando no puede responder con fundamento. La licencia es Apache 2.0, aunque el autor advierte que la destilación a partir de un modelo con licencia comunitaria de Qwen debe revisarse para cada caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | Inglés (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9,4 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos, de modo que el artefacto publicado es un checkpoint completo y no un adaptador. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación metodológica principal es la destilación selectiva: un profesor de 180B (Qwen3.8-Flash-Next) generó respuestas para 1.650 tareas bancarias y solo se retuvieron las 1.309 que coincidían con las etiquetas de referencia, lo que actúa como filtro de calidad antes del entrenamiento. Todos los datos de entrenamiento son sintéticos (clientes ficticios generados con Faker) más conjuntos de datos públicos, sin datos reales de clientes. El modelo se sirve con el modo de razonamiento desactivado mediante el parámetro de plantilla de chat correspondiente y temperatura 0, y los formatos de prompt están definidos en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto y conversación multi-turno en inglés e italiano.
- Triaje de decisiones sobre préstamos vencidos, incluyendo la identificación de excepciones (100% de acierto en la evaluación retenida).
- Preguntas y respuestas fundamentadas en documentación aprobada, con citas explícitas (100% de respuestas correctas y citadas).
- Abstención controlada: responde "I DON'T KNOW" ante preguntas sin respuesta disponible, con 0 alucinaciones registradas en la evaluación.
- Extracción de hechos con una recuperación de claves del 98,8%.
- Generación de informes matutinos (tarea `brief`).
- Resistencia a inyección de instrucciones dentro de documentos (100% ignoradas en los casos de prueba).
- Manejo de conflictos de versión de políticas (100% en casos difíciles).
- Capacidad de razonamiento agéntico multi-paso dentro del pipeline ALFRED, con aprobación humana obligatoria antes de cualquier acción.
- No se documentan capacidades de visión, audio ni tool calling genérico; la integración con herramientas se realiza a nivel de sistema (recuperación, verificador, filtro de roles), no mediante function calling nativo del modelo.

## Casos de uso

- Triaje de préstamos vencidos: el modelo clasifica cada expediente con una decisión exacta y detecta excepciones, integrándose en el flujo de ALFRED donde las reglas del banco siguen siendo autoritativas y cualquier discrepancia detiene el caso para revisión humana.
- Atención interna con respuestas citadas: responde consultas de empleados sobre políticas y procedimientos bancarios exclusivamente a partir de conocimiento aprobado por humanos, adjuntando la cita correspondiente, lo que facilita la auditoría.
- Extracción de hechos de documentos: procesa contratos, expedientes o comunicaciones pseudonimizadas para poblar bases de datos estructuradas con una recuperación de claves del 98,8%.
- Generación de informes matutinos: produce resúmenes diarios del estado de carteras y expedientes para equipos de riesgo y operaciones.
- Asistente on-premise para entornos regulados: al ser un modelo de pesos abiertos y ejecutarse localmente, encaja en bancos que no pueden enviar datos a APIs externas; el texto siempre llega pseudonimizado (`<CLIENT_0042>`).
- Defensa frente a inyección de prompts: en escenarios donde los documentos recuperados pueden contener instrucciones maliciosas, el modelo ignora las inyecciones en el 100% de los casos de prueba documentados, lo que lo hace adecuado para pipelines RAG sobre fuentes no confiables.
- Soporte bilingüe inglés-italiano: útil para entidades financieras con operaciones en Italia y mercados anglófonos, aunque el rendimiento en paráfrasis, erratas e italiano cae al 81%.

## Benchmarks y rendimiento

Resultados en el conjunto de evaluación retenido, según la model card:

| Tarea | Qwen3.5-9B base | ALFRED 9B | Profesor 180B |
|---|---|---|---|
| Triaje de recordatorios de préstamo (decisión exacta + excepción) | 91,0% | 100% | 95,5% |
| Q&A correcta / citada | 99,0% / 100% | 100% / 100% | 100% / 100% |
| Pregunta sin respuesta → "I DON'T KNOW" | 100% | 100% (0 alucinaciones) | 100% |
| Extracción de hechos (recuperación de claves) | ~100% | 98,8% | No disponible |
| Latencia por llamada (1 GPU) | 1,84 s | 1,24 s | 1,59 s |

Casos difíciles: conflictos de versión de políticas 100%, preguntas casi sin respuesta con abstención 100%, instrucciones inyectadas en documentos ignoradas 100%, paráfrasis/erratas/italiano 81%, triaje en límites de reglas 93%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 9,4B, en FP16 requeriría aproximadamente 19 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits bajaría a rangos de 10 GB y 6 GB respectivamente, aunque el autor no publica cuantizaciones.
- GPU recomendadas: el autor menciona despliegue con vLLM en una GPU, sin especificar el modelo concreto; por tamaño, una A100 o H100 son adecuadas, y una RTX 4090 de 24 GB podría alojar el modelo en FP16.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en FP16; en GPUs de 8-12 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: cualquier servidor compatible con la API de OpenAI, con vLLM como ejemplo explícito en la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,24 s por llamada en una GPU según la evaluación del autor; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ALFRED Assistant 9B | 9,4B | No disponible | Apache 2.0 | Asistente bancario especializado por destilación |
| Qwen3.5-9B (base) | ~9,4B | No disponible | Según Qwen | Modelo generalista |
| Qwen3.8-Flash-Next (profesor) | 180B | No disponible | Licencia comunitaria Qwen | Modelo generalista de gran escala |

No se dispone de datos de benchmarks comparativos con otros asistentes bancarios especializados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para las políticas y formatos de un banco ficticio (Lumen Bank); no es un asesor bancario general y no debe extrapolarse a otros dominios sin reentrenamiento.
- Debe usarse detrás de recuperación con citas, control de acceso por roles y aprobación humana; nunca para tomar decisiones sobre personas de forma autónoma.
- Rendimiento del 81% en paráfrasis, erratas e italiano: la robustez lingüística fuera de las formulaciones canónicas es limitada.
- Triaje en límites de reglas al 93%: en ALFRED las reglas del banco prevalecen y cualquier discrepancia detiene el caso, lo que mitiga el riesgo pero exige supervisión.
- Destilado a partir de salidas de Qwen3.8-Flash-Next, cuya licencia comunitaria debe revisarse para el caso de uso concreto, pese a que el artefacto se publica como Apache 2.0.
- Todos los datos de entrenamiento son sintéticos; el comportamiento sobre datos reales de producción no está validado en la información disponible.
- Riesgo de alucinación mitigado por el diseño (0 alucinaciones en la evaluación), pero no eliminado en escenarios fuera de distribución.
- No se documentan sesgos específicos ni longitud de contexto máxima.
- El repositorio tiene 56 descargas y 0 likes, lo que indica validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/223Harsh/alfred-assistant-9b
- Repositorio GitHub (código, scripts de evaluación y arena de red-team): https://github.com/Harsh223/alfred
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
