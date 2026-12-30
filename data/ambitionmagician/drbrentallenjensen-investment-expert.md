# ambitionmagician/drbrentallenjensen-investment-expert

## Resumen

Investment Expert es un modelo especializado de generación de texto derivado de SmolLM2-1.7B y ajustado mediante LoRA para responder preguntas sobre documentos de la SEC (Form 10-K, 10-Q y 8-K), en particular sobre secciones de negocio, factores de riesgo, cifras reportadas, partes implicadas y condiciones contractuales. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador ambitionmagician/drbrentallenjensen-investment-expert en Hugging Face.

El modelo parte de SmolLM2-1.7B, un transformer de 1.711.376.384 parámetros, y se distribuye como GGUF cuantizado en Q4_K_M (tamaño del repositorio: 1,1 GB), compatible con Ollama y con endpoints de inferencia. Su relevancia es acotada: demuestra un flujo de especialización económica sobre un modelo pequeño con licencia Apache-2.0 y publicación de recibos de evaluación, aunque con mejoras modestas frente a la base.

La evaluación declarada por el autor sobre 50 preguntas retenidas de filings, con F1 de conjuntos de tokens y decodificación greedy, otorga 0,2737 al checkpoint-125 frente a 0,2038 del modelo base, una ganancia de +0,0699. El repositorio registra 154 descargas y 0 likes en el momento de los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B, base del ajuste) |
| Parámetros totales | 1.711.376.384 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`drbrentallenjensen-investment-expert-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-1.7B, con 1.711.376.384 parámetros. Sobre esa base se aplicó un ajuste LoRA con rango 8, posteriormente fusionado en los pesos del modelo base. El conjunto de entrenamiento consta de 1.362 filas de pares pregunta/respuesta extraídas de 120 secciones de filings, con exclusión de las empresas reservadas para el examen por construcción, de modo que la evaluación no solapa con el entrenamiento.

El formato de instrucción es fijo: `Instruction: <question>` seguido de `Response: <answer>`. El autor declara que los 12 checkpoints de entrenamiento puntuaron por encima del modelo base en el examen retenido, y que el checkpoint-125 es el que se publica. No se detallan hiperparámetros adicionales, composición exacta del corpus (más allá de las 120 secciones de 10-K, 10-Q y 8-K) ni uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas sobre filings de la SEC (Form 10-K, 10-Q y 8-K).
- Extracción de hechos concretos: cifras reportadas, partes nombradas, condiciones y cláusulas descritas en las secciones de negocio y factores de riesgo.
- Seguimiento de un formato de instrucción estricto (`Instruction:` / `Response:`).
- Especialización por dominio: el ajuste se centra en el vocabulario y la estructura de documentos regulatorios financieros.
- No se documentan capacidades de razonamiento matemático avanzado, generación de código, visión, audio, tool calling ni uso de agentes.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Consulta rápida sobre factores de riesgo: un analista introduce la pregunta en formato `Instruction:` y obtiene un resumen de los riesgos declarados en la sección correspondiente de un 10-K entrenado, útil como primer cribado antes de leer el documento completo.
- Extracción de cifras de un 10-Q: el modelo responde a preguntas sobre importes reportados en secciones incluidas en su conjunto de entrenamiento, lo que permite generar borradores de fichas de seguimiento que después se validan contra EDGAR.
- Identificación de partes y condiciones en un 8-K: para eventos corporativos ya presentes en los datos de entrenamiento, el modelo puede listar las partes nombradas y los términos descritos, agilizando la clasificación de comunicados.
- Prototipado de asistentes documentales: al ser un GGUF de 1,1 GB ejecutable en local, sirve para validar pipelines RAG o de Q&A sobre corpus financieros antes de escalar a modelos mayores.
- Evaluación de técnicas de especialización: el recibo de examen (F1 medio, checkpoint seleccionado) lo convierte en un caso de referencia para comparar metodologías de ajuste LoRA sobre modelos de 1-2 mil millones de parámetros.
- Despliegue en entornos con recursos muy limitados: al caber en memoria de una CPU o de una GPU de gama baja, puede integrarse en herramientas internas de consulta documental sin infraestructura dedicada.
- Filtrado y etiquetado previo de secciones de filings: uso como clasificador generativo de preguntas frecuentes sobre un documento concreto, siempre con verificación humana posterior.

## Benchmarks y rendimiento

El único dato de evaluación disponible es el examen retenido declarado por el autor: 50 preguntas de filings, métrica F1 sobre conjuntos de tokens, decodificación greedy.

| Modelo | F1 medio |
|---|---|
| SmolLM2-1.7B (base) | 0,2038 |
| Investment Expert v2 (checkpoint-125) | 0,2737 |

La ganancia declarada es de +0,0699 frente a un umbral preestablecido de +0,05. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo Q4_K_M en disco; la memoria en ejecución depende del backend y de la longitud de contexto configurada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre permite cargar la cuantización Q4_K_M; no se requieren aceleradores de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y media (por ejemplo, series GTX 16xx, RTX 20xx en adelante) y también en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-investment-expert`), llama.cpp y otros runners compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Investment Expert (este modelo) | 1.711.376.384 | No disponible | F1 0,2737 en examen propio de 50 preguntas | Apache-2.0 | Hugging Face (GGUF) y Ollama |
| SmolLM2-1.7B (base) | 1.711.376.384 | No disponible | F1 0,2038 en el mismo examen | Apache-2.0 | Hugging Face |
| Otros especialistas financieros de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa solo es posible frente al modelo base, ya que el autor no publica comparativas con otros especialistas financieros y no se dispone de datos de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento cerrado: el modelo solo conoce los filings incluidos en su conjunto de entrenamiento; no tiene datos en vivo ni cobertura de documentos posteriores a las fechas de entrenamiento.
- Riesgo de alucinación: al tratarse de un modelo de 1,7 mil millones de parámetros ajustado sobre 1.362 pares de pregunta/respuesta, puede generar cifras o partes plausibles pero incorrectas; el propio autor recomienda verificar cualquier dato contra el filing original en EDGAR.
- No es asesoramiento financiero: el autor lo declara explícitamente; no debe usarse para decisiones de inversión sin validación humana.
- Idioma: únicamente inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar usos con documentos largos.
- Licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de la información financiera recae en el usuario.
- Distribución única en Q4_K_M: no se publican otras cuantizaciones ni pesos en safetensors, lo que limita el ajuste fino posterior a partir del repositorio.
- Métrica de evaluación limitada: el examen consta de 50 preguntas con F1 de tokens, una señal poco robusta para estimar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-investment-expert
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Ollama: `ambitionmagician/drbrentallenjensen-investment-expert`
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- EDGAR (verificación de filings): https://www.sec.gov/edgar/search/
