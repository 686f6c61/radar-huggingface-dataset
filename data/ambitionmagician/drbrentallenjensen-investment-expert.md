# ambitionmagician/drbrentallenjensen-investment-expert

## Resumen

Investment Expert es un modelo especializado en responder preguntas sobre presentaciones ante la SEC (formularios 10-K, 10-Q y 8-K), concretamente sobre las secciones de negocio y factores de riesgo: qué declara un documento, qué cifras reporta, qué partes menciona y qué condiciones establece. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-investment-expert`.

El modelo parte de SmolLM2-1.7B de Hugging Face TB y se ha ajustado con LoRA (rango 8) fusionado en los pesos base, usando 1.362 pares pregunta/respuesta extraídos de 120 secciones de presentaciones. Se distribuye en formato GGUF cuantizado (Q4_K_M) y también está disponible en Ollama, con un tamaño de repositorio de 1,1 GB y 1.711.376.384 parámetros en los metadatos del Hub.

Su relevancia es acotada pero clara: demuestra que un modelo de 1,7B puede mejorar de forma medible en una tarea de dominio muy concreto (lectura de documentos regulatorios) sin necesidad de hardware de gama alta ni de ventanas de contexto grandes, lo que lo hace desplegable en portátiles y entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM2-1.7B); no se detallan capas ni dimensiones en la informacion disponible |
| Parametros totales | 1.711.376.384 (1,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se enumeran otras variantes |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `drbrentallenjensen-investment-expert-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA con rango 8 sobre HuggingFaceTB/SmolLM2-1.7B, con los adaptadores fusionados dentro de los pesos base. El conjunto de entrenamiento consta de 1.362 filas de pares pregunta/respuesta procedentes de 120 secciones de presentaciones SEC; las empresas retenidas para evaluación quedaron excluidas por construcción, de modo que el examen mide generalización dentro del dominio y no memorización directa de las compañías evaluadas.

El formato de prompt es `Instruction: <pregunta>` seguido de `Response: <respuesta>`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni fases de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés especializada en consultas sobre formularios SEC 10-K, 10-Q y 8-K.
- Extracción de contenido declarativo de una presentación: qué afirma una sección, qué cifras reporta, qué partes nombra y qué términos fija.
- Respuesta a preguntas de tipo factual sobre secciones de negocio y factores de riesgo.
- Funciona con el formato de instrucción específico `Instruction:` / `Response:`.
- Compatible con puntos de conexión tipo API (`endpoints_compatible` en los metadatos).
- Despliegue directo con Ollama recurriendo al modelo publicado.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Extracción rápida de cláusulas de riesgo: dado un fragmento de la sección de factores de riesgo de un 10-K, el modelo responde qué riesgos concretos enumera y con qué términos contractuales los describe, útil para revisiones preliminares antes de leer el documento completo.
- Preguntas factuales sobre cifras reportadas: interrogar al modelo por importes, periodos y magnitudes citados en una sección de negocio o de resultados, con verificación posterior en EDGAR.
- Triaje de presentaciones 8-K: comprobar rápidamente qué partes intervienen y qué operaciones se anuncian en un registro para decidir si requiere revisión manual.
- Análisis comparativo preliminar de secciones de negocio de distintos años para una misma empresa: consultar qué cambia en la descripción de líneas de negocio o en las condiciones de contratos.
- Punto de contacto de consulta documental en herramientas internas de bajo coste: al ejecutarse en Ollama sobre una GPU de consumo o CPU, se puede integrar como asistente de búsqueda en una base documental financiera con presupuesto reducido.
- Generación de borradores de fichas resumen de secciones 10-Q para apoyo a analistas junior, siempre con verificación obligatoria contra la fuente.
- Automatización de extracción de entidades (partes, filiales, términos) en flujos ligeros de procesamiento por lotes en equipos sin GPU dedicada, dados los requisitos de memoria bajos del GGUF Q4_K_M.

## Benchmarks y rendimiento

Examen retenido de 50 preguntas de presentaciones, métrica F1 por conjuntos de tokens con decodificación voraz (greedy):

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,2038 |
| Investment Expert v2 (checkpoint-125) | 0,2737 |

La mejora es de +0,0699 frente a un umbral de aprobación prefijado de +0,05, resultado declarado como PASS. Los doce checkpoints de entrenamiento puntuaron por encima del modelo base. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; el archivo Q4_K_M de un modelo de 1,7B ocupa del orden de 1 a 1,2 GB, por lo que la inferencia cabe en unos 2-3 GB de memoria considerando contexto y sobrecarga.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para el GGUF Q4_K_M; para GPUs de datacenter (A100, H100) el modelo queda muy sobredimensionado en capacidad.
- GPU de consumo: sí, cabe ampliamente en RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-investment-expert`), llama.cpp y cualquier runtime compatible con GGUF; la placa indica `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Investment Expert (este modelo) | 1,7B | no disponible | F1 0,2737 en el examen de 50 preguntas | Apache-2.0 | Hugging Face (GGUF) y Ollama |
| SmolLM2-1.7B (base) | 1,7B | no disponible | F1 0,2038 | Apache-2.0 | Hugging Face |
| Otros ajustes especializados en finanzas de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantificada disponible en la información proporcionada es frente al modelo base, con una mejora de 0,0699 en F1 en el conjunto de examen declarado por el autor.

## Limitaciones y advertencias

- Conocimiento cerrado: el modelo solo sabe lo que contiene su conjunto de entrenamiento; no tiene datos en vivo ni conocimiento de presentaciones posteriores a las fechas de su entrenamiento.
- Riesgo de alucinación en cifras y condiciones contractuales: el propio autor recomienda verificar cualquier dato contra la presentación original en EDGAR antes de tomar decisiones.
- No es asesoramiento financiero; la placa lo declara explícitamente.
- Idiomas: solo inglés; cualquier consulta en castellano u otro idioma queda fuera de la cobertura declarada.
- Contexto: no se documenta la longitud máxima de contexto, lo que impide garantizar el procesamiento de secciones completas de 10-K sin truncado.
- Rendimiento modesto en términos absolutos: un F1 de 0,2737 indica coincidencia parcial de tokens, adecuado para recuperación de información, no para transcripción fiel ni para uso sin revisión humana.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan avisos adicionales sobre los datos de entrenamiento ni sobre las presentaciones SEC utilizadas.
- Repositorio con escasa tracción: 90 descargas y 0 likes en el momento de la consulta, sin validación independiente del examen declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-investment-expert
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Ollama: `ollama run ambitionmagician/drbrentallenjensen-investment-expert`
- EDGAR (verificación de presentaciones): https://www.sec.gov/edgar/search/
