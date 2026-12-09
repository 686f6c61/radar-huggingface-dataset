# ambitionmagician/drbrentallenjensen-investment-expert

## Resumen

Investment Expert es un ajuste fino de tipo LoRA sobre SmolLM2-1.7B, desarrollado por el autor independiente "ambitionmagician" bajo la marca de investigación Radical Blueprinting Research (atribuida a Dr. Brent Allen Jensen). El modelo está especializado en responder preguntas sobre documentos regulatorios de la SEC de Estados Unidos, concretamente sobre las secciones de negocio y factores de riesgo de los formularios 10-K, 10-Q y 8-K: qué declara un documento, qué cifras reporta, qué partes menciona y qué condiciones establece.

Se trata de un modelo pequeño (1.700 millones de parámetros) pensado para un dominio muy estrecho y no como asistente generalista. Su interés radica en que demuestra un flujo de trabajo de ajuste fino de bajo coste con validación rigurosa: el autor publica un "recibo de examen sellado" con 50 preguntas retenidas de documentos no vistos, midiendo la mejora respecto al modelo base con una métrica de solapamiento de tokens (F1). La mejora reportada es modesta pero estadísticamente declarada como significativa por el autor frente a un umbral predefinido.

El modelo no dispone de datos publicados sobre arquitectura propia más allá del modelo base, ni sobre licencia, idiomas o pipeline. La información disponible es escasa y proviene exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la del modelo base SmolLM2-1.7B; el autor no la especifica) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); otras no disponibles |
| Idiomas soportados | No disponible (presumiblemente ingles para el dominio SEC; no confirmado) |
| Licencia | No disponible |
| Formato de pesos | GGUF (Q4_K_M); pesos completos/LoRA no disponibles |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only SmolLM2-1.7B de HuggingFaceTB. El autor aplica LoRA con rango 8 y fusiona los adaptadores en los pesos base. El conjunto de entrenamiento consta de 1.362 filas de pares pregunta/respuesta extraídas de 120 secciones de documentos SEC, con exclusión por construcción de las empresas reservadas para el examen de evaluación (exam-holdout). El formato de entrenamiento es explícito: `Instruction: <question>` seguido de `Response: <answer>`.

No se especifican el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable no está en la arquitectura, sino en la metodología de evaluación: el autor publica un examen sellado con 50 preguntas de documentos retenidos, evalúa los 12 checkpoints de entrenamiento y reporta que todos superan al modelo base. La decodificación usada en la evaluación es greedy.

## Capacidades

- Respuesta a preguntas sobre secciones de negocio y factores de riesgo de formularios SEC 10-K, 10-Q y 8-K.
- Extracción de cifras reportadas en documentos financieros regulatorios.
- Identificación de partes nombradas y condiciones establecidas en los documentos.
- Generación de texto en formato instrucción/respuesta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Consulta de factores de riesgo: un analista puede preguntar qué riesgos declara una empresa en su 10-K y obtener un resumen anclado a las secciones vistas en entrenamiento, útil para triaje inicial antes de leer el documento completo.
- Extracción de cifras de un 10-Q: el modelo puede responder qué ingresos o magnitudes reporta un documento concreto, siempre que la empresa y el periodo estén dentro del conjunto de entrenamiento.
- Identificación de partes y condiciones en un 8-K: útil para localizar rápidamente qué contrapartes o términos se mencionan en un evento corporativo reportado.
- Prototipado de asistentes de investigación financiera: al ser un modelo de 1.700 millones con build GGUF Q4_K_M, puede desplegarse en hardware modesto para experimentar con flujos de pregunta/respuesta sobre documentos SEC antes de escalar a modelos mayores.
- Educación y formación: sirve como ejemplo didáctico de ajuste fino LoRA con evaluación held-out rigurosa, replicable por investigadores que quieran validar su propio pipeline.
- Filtrado y enrutamiento previo: en un pipeline documental, puede clasificar o responder consultas simples sobre documentos ya ingeridos, reservando modelos mayores para casos que requieran contexto más amplio o documentos fuera del conjunto de entrenamiento.

## Benchmarks y rendimiento

El autor publica un único resultado en su "recibo de examen sellado": 50 preguntas retenidas de documentos SEC, con decodificación greedy y métrica F1 sobre conjuntos de tokens.

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,2038 |
| Investment Expert v2 (checkpoint-125) | 0,2737 |

La ganancia es de +0,0699 frente a un umbral de aprobado predefinido de +0,05, declarado como PASS por el autor. Los 12 checkpoints de entrenamiento superaron al modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el build Q4_K_M publicado, aproximadamente 1,1-1,3 GB de pesos, lo que permite ejecución en GPU consumer con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU consumer: sí, holgadamente, incluso en iGPU y en dispositivos de gama baja.
- Opciones de despliegue: llama.cpp y Ollama (el autor publica el modelo en Ollama como `ambitionmagician/drbrentallenjensen-investment-expert`); vLLM y TGI no están documentados para este build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Investment Expert | 1,7 B | No disponible | F1 0,2737 en examen propio de 50 preguntas SEC | No disponible | HF + Ollama |
| SmolLM2-1.7B (base) | 1,7 B | No disponible en esta ficha | F1 0,2038 en el mismo examen | No disponible en esta ficha | HF |
| Alternativas especializadas en finanzas SEC | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros modelos especializados en documentos SEC en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo conoce los documentos con los que fue entrenado; no tiene datos en vivo ni conocimiento de documentos posteriores a las fechas de su conjunto de entrenamiento.
- Riesgo de alucinación: puede generar cifras o afirmaciones no presentes en el documento fuente; el autor recomienda verificar cualquier dato contra el documento original en EDGAR antes de actuar.
- No es asesoramiento financiero; el autor lo declara explícitamente.
- Licencia no disponible: no se puede confirmar el uso comercial permitido, lo que supone un riesgo para producción.
- Idiomas soportados no documentados; probablemente limitado al inglés del dominio SEC.
- Contexto no especificado por el autor; la ventana efectiva es la del modelo base SmolLM2-1.7B, no confirmada en esta ficha.
- Métrica de evaluación limitada: F1 sobre conjuntos de tokens con 50 preguntas y decodificación greedy; no sustituye a una evaluación exhaustiva de robustez o fidelidad factual.
- Modelo de autor único con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-investment-expert
- Ollama: `ambitionmagician/drbrentallenjensen-investment-expert` (referenciado en la model card; no se proporciona URL directa)
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- EDGAR (verificación de documentos SEC): https://www.sec.gov/edgar
