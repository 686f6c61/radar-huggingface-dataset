# AdelZakirov/tiny-decision-1.1b

## Resumen

tiny-decision-1.1b es un modelo de clasificación de texto y toma de decisiones desarrollado por AdelZakirov, derivado por poda y destilación de GyrTech/saif-2b-r3. No genera texto: recibe un texto y una pregunta con un conjunto fijo de respuestas posibles, y devuelve en un único forward pass una distribución de probabilidad sobre cada opción. Está pensado para tareas de enrutamiento, clasificación y preguntas de sí/no con umbrales de confianza calibrados.

Arquitectura transformer de 1.102.162.304 parámetros (1,10B), obtenida eliminando 7 de las 24 capas de Saif 2B r3 (capas 12 y 16 a 21) y recortando el vocabulario a 65.536 tokens. El modelo conserva la mayor parte de la calidad del profesor y responde aproximadamente 1,4 a 1,5 veces más rápido, a costa de perder capacidad en aritmética, razonamiento multi-paso y conocimiento factual. Soporta hasta 588 respuestas por pregunta y prompts de hasta 32.768 tokens (no probados por encima).

Es relevante porque propone un patrón distinto al de los LLM generativos: sustituir la generación por una lectura de probabilidades en una sola pasada, con un coste de inferencia mucho menor y una interfaz determinista, adecuada para pipelines de decisión donde la latencia y el coste por petición son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), 17 capas tras poda de las 24 originales |
| Parametros totales | 1.102.162.304 (1,10B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (no probados por encima; el motor rechaza prompts mayores) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés únicamente (otros idiomas no probados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Saif 2B r3 y aplica poda estructurada de capas: se eliminan las capas 12 y 16 a 21, quedando 17 capas, y se reduce el vocabulario a 65.536 tokens. Las capas de atención completa se entrenaron para leer el prompt completo en ambas direcciones, por lo que las llamadas causales estándar (model.generate) producen respuestas peores que la lectura específica implementada en decide.py. El checkpoint publicado corresponde al paso 4.000 de un entrenamiento de 20.000 pasos, con 65.536 tokens por paso sobre 4 GPU H200, optimizador AdamW con tasa 5e-6 (embeddings y capas 0 a 10 a una décima de esa tasa, las dos últimas al doble). Los pesos publicados son una media móvil con factor 0,999.

La función de pérdida combina 0,7 de peso sobre las respuestas del profesor y 0,3 sobre las etiquetas, más una pérdida de coincidencia de estados ocultos con Saif 2B en cada capa conservada. Los profesores son Saif 2B r3 para preguntas generales y karpo-decision-31B para las preguntas que Saif 2B fallaba y para verificar el programa generado. El autor advierte que el checkpoint se seleccionó entre las copias guardadas del run en función de dos puntuaciones, por lo que parte de su ventaja sobre otras copias es suerte estadística.

## Capacidades

- Clasificación de texto con conjunto fijo de etiquetas: devuelve una probabilidad por cada respuesta candidata en un solo forward pass.
- Preguntas de sí/no (tipo "noul" en la API del modelo): devuelve probabilidades para true y false.
- Enrutamiento y asignación de categorías (por ejemplo, asignar tickets a equipos según criterios descritos en lenguaje natural).
- Lectura bidireccional del prompt en las capas de atención completa, lo que mejora la comprensión del contexto frente a una lectura causal.
- Procesamiento por lotes mediante decider.batch, con pequeñas variaciones de probabilidad por redondeo en bf16 (en 2.600 preguntas de DecisionPivot cambió una respuesta).
- Hasta 588 respuestas por pregunta; decide.py lanza un error por encima de ese límite.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso encadenado.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un diccionario de equipos con sus criterios, y devuelve la probabilidad de cada equipo. El ejemplo de la model card asigna un ticket de facturación con 0,951 de probabilidad al equipo de billing, lo que permite automatizar la triage con umbral de confianza configurable.
- Clasificación binaria de relevancia: preguntas del tipo "¿el cliente pide cerrar la cuenta?" se responden con probabilidades true/false (0,003 frente a 0,997 en el ejemplo), útil para filtrar colas de atención antes de escalar a un humano.
- Moderación y etiquetado de contenido: clasificación de documentos o mensajes en categorías predefinidas con una sola pasada, adecuada para volúmenes altos donde el coste por petición importa.
- Pipelines de decisión en producción: el modelo se integra en el kit Decision Index (index_engine.py) para evaluar preguntas de opción múltiple con probabilidades calibradas, con 140.620 peticiones completadas en la ejecución de referencia.
- Sistemas de recomendación de siguiente acción: dado un contexto y un conjunto de acciones candidatas, obtener la distribución de probabilidad sobre cada acción sin generar texto, lo que reduce la latencia frente a un LLM generativo.
- Filtrado previo en arquitecturas RAG: decidir si un documento recuperado es relevante para una consulta (tipo de pregunta sí/no) antes de pasarlo a un modelo generador, aprovechando el bajo coste de inferencia.
- Evaluación de confianza en clasificadores existentes: usar las probabilidades del modelo como señal de calibración para decidir cuándo escalar a revisión humana, con umbrales ajustados sobre ejemplos propios.

## Benchmarks y rendimiento

Resultados del Decision Index 0.3 (parte pública) y benchmarks asociados, comparados con Saif 2B r3 y Saif 4B r3. Todos los números son ejecuciones propias del autor con los mismos prompts y el mismo scorer:

| Metrica | tiny-decision-1.1b | Saif 2B r3 | Saif 4B r3 |
|---|---:|---:|---:|
| Parametros | 1,10B | 1,88B | 4,21B |
| Decision Index 0.3, parte publica | 64,10 | 65,35 | 72,94 |
| Knowledge and reasoning | 41,0 | 44,0 | 57,5 |
| Language understanding | 65,4 | 66,4 | 75,8 |
| Retrieval and classification | 74,1 | 74,6 | 77,7 |
| Tools and automation | 87,2 | 87,2 | 88,8 |
| Arts and human taste | 58,1 | 59,4 | 66,7 |
| DecisionPivot core, accuracy | 53,7 | 52,6 | 63,4 |
| DecisionPivot core, ambos de un par correctos | 19,7 | 16,9 | 33,4 |

Pérdidas frente a Saif 2B en benchmarks individuales por la poda de capas: GSM8K 34,2 frente a 43,6; BBH 69,8 frente a 76,7; GPQA Diamond 17,0 frente a 21,8; WinoGrande 59,9 frente a 64,3.

Calibración de probabilidades (diferencia entre probabilidad declarada y precisión real):

| Metrica | tiny-decision-1.1b | Saif 2B r3 | Saif 4B r3 |
|---|---:|---:|---:|
| Indice publico, 42 benchmarks | 5,6 puntos | 6,8 puntos | 6,6 puntos |
| DecisionPivot, 13 familias | 13,9 puntos | 20,4 puntos | 20,0 puntos |

Precisión real según probabilidad declarada:

| Probabilidad declarada | Indice publico | DecisionPivot |
|---|---:|---:|
| 50-60% | 47% | 48% |
| 70-80% | 71% | 58% |
| 80-90% | 82% | 64% |
| 90-95% | 90% | 76% |
| 95-99% | 96% | 85% |
| por encima del 99% | por encima del 99% | 95% |

Velocidad (imagen hopper-1.3.0, PyTorch 2.11, transformers 5.24.1, bf16, tokens aleatorios, media de 10 pasadas):

| Escenario | tiny-decision-1.1b | Saif 2B r3 |
|---|---:|---:|
| H100 NVL, un prompt de 1.024 tokens | 20 ms | 30 ms |
| H100 NVL, un prompt de 4.096 tokens | 43 ms | 61 ms |
| H100 NVL, 64 prompts de 512 tokens | 113.600 tokens/s | 80.400 tokens/s |
| H200 NVL, un prompt de 1.024 tokens | 13 ms | 19 ms |
| H200 NVL, 64 prompts de 512 tokens | 160.700 tokens/s | 113.100 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,2 GB de pesos (el tamaño del repo es de 2,2 GB), más memoria de activaciones y KV cache para contextos largos. No se documentan cuantizaciones.
- GPU recomendadas: H100 NVL y H200 NVL son las plataformas donde el autor midió rendimiento; cualquier GPU con al menos 4 GB de VRAM debería poder cargar los pesos en bf16 para contextos cortos.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (1,10B parámetros), aunque el autor no publica pruebas en tarjetas de consumo.
- Opciones de despliegue: transformers 5.24 (probado solo en CUDA) con decide.py; index_engine.py para el kit Decision Index. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el modelo no es causal estándar, por lo que model.generate da peores resultados.
- Latencia y throughput: en H100 NVL, 20 ms para un prompt de 1.024 tokens y 113.600 tokens/s con 64 prompts de 512 tokens; en H200 NVL, 13 ms y 160.700 tokens/s en los mismos escenarios.

## Comparativa con modelos similares

| | tiny-decision-1.1b | Saif 2B r3 | Saif 4B r3 |
|---|---|---|---|
| Parametros | 1,10B | 1,88B | 4,21B |
| Decision Index 0.3 (publico) | 64,10 | 65,35 | 72,94 |
| DecisionPivot core accuracy | 53,7 | 52,6 | 63,4 |
| Velocidad H100, 1.024 tokens | 20 ms | 30 ms | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face, transformers | Hugging Face | Hugging Face |

El modelo es un derivado destilado de Saif 2B r3: pierde 1,25 puntos en el Decision Index público pero gana 1,1 puntos en DecisionPivot core, y responde entre 1,4 y 1,5 veces más rápido. Frente a Saif 4B r3 queda por detrás en todas las métricas de calidad (8,84 puntos en el índice público) a cambio de un tamaño cuatro veces menor. No se dispone de comparación con otros modelos de decisión de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; otros idiomas no fueron probados.
- Débil en aritmética, razonamiento de varios pasos y conocimiento factual; las mayores pérdidas frente a Saif 2B están en GSM8K, BBH, GPQA Diamond y WinoGrande.
- El modelo sobreestima su confianza en preguntas de varios pasos: en DecisionPivot la brecha entre probabilidad declarada y precisión real es de 13,9 puntos (frente a 5,6 en el índice público). Las preguntas de relevancia sí/no de BRIGHT son el peor caso: 36% de acierto con una probabilidad declarada del 79%.
- No se aplica temperatura de calibración (la ajustada fue 1,05 y apenas cambiaba nada); si los errores son costosos, hay que fijar el umbral sobre ejemplos propios.
- Límite de 588 respuestas por pregunta y de 32.768 tokens de prompt (no probados por encima).
- Las capas de atención completa se entrenaron con lectura bidireccional; usar model.generate u otras llamadas causales empeora las respuestas.
- Hereda los errores y sesgos de Saif 2B r3, del que aprendió.
- El checkpoint es el paso 4.000 de 20.000 y se eligió entre las copias guardadas por dos puntuaciones, por lo que parte de su ventaja es ruido; diferencias de medio punto están dentro del ruido.
- No hay puntuación en la parte privada del Decision Index.
- El batching introduce pequeñas variaciones por redondeo en bf16.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los profesores tienen sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdelZakirov/tiny-decision-1.1b
- Modelo base (Saif 2B r3): https://huggingface.co/GyrTech/saif-2b-r3
- Profesor karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Kit Decision Index: https://github.com/apolinario/decision-index
