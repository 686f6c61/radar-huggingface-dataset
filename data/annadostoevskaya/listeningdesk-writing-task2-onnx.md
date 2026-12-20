# annadostoevskaya/listeningdesk-writing-task2-onnx

## Resumen

ListeningDesk Writing Task 2 (ONNX) es una exportación a formato ONNX con cuantización INT8 del modelo `star092304/ielts-writing-task2-debertav3base`, un encoder basado en DeBERTa-v3-base ajustado para evaluar ensayos de la tarea 2 del examen IELTS. Lo publica la usuaria `annadostoevskaya` como componente de inferencia offline para la aplicación ListeningDesk, orientada a dispositivos Android. El modelo recibe un enunciado (prompt) y un ensayo en inglés y estima cuatro puntuaciones en escala 0–9: Task Response, Coherence and Cohesion, Lexical Resource y Grammatical Range and Accuracy.

La relevancia práctica reside en su despliegue: al ser un grafo ONNX cuantizado a INT8 y con un tamaño de repositorio de 0,2 GB, puede ejecutarse en el dispositivo mediante ONNX Runtime sin conexión a red, lo que permite corrección automática de ensayos en un móvil. La arquitectura subyacente es un transformer encoder (DeBERTa-v3-base) con una ventana máxima de 512 tokens, suficiente para ensayos IELTS típicos (mínimo 250 palabras). La licencia MIT del modelo original se mantiene en la exportación.

Es un modelo especializado y de nicho: no es un modelo generativo de propósito general, sino un regresor de puntuaciones entrenado para una tarea concreta de evaluación lingüística. Su interés para desarrolladores radica en el patrón de despliegue (exportación ONNX + cuantización INT8 + runtime móvil) y en la validación de paridad numérica frente al modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de regresión para 4 puntuaciones IELTS |
| Parametros totales | No disponible en la información proporcionada (el modelo base DeBERTa-v3-base ronda los 184 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (secuencia de entrada `input_ids` + `attention_mask`) |
| Tipos de cuantizacion | INT8 (exportación ONNX cuantizada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo único con entradas `input_ids` y `attention_mask` en int64) |

## Arquitectura y entrenamiento

El modelo es un export ONNX de `star092304/ielts-writing-task2-debertav3base`. El backbone es DeBERTa-v3-base, un transformer encoder con atención desacoplada y mecanismo de embedding mejorado (eDeBERTa); sobre él se añade una cabeza de regresión que produce cuatro valores en escala 0–9 correspondientes a los criterios oficiales de evaluación de IELTS Writing Task 2. La entrada es la codificación emparejada del tokenizador original (prompt + ensayo) con `input_ids` y `attention_mask`, truncada a 512 tokens.

La información disponible no detalla el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó algún tipo de ajuste por preferencias (RLHF/DPO). Tampoco se documenta el proceso de cuantización (calibración, método estático o dinámico). Sí se reporta una validación de paridad: en tres comprobaciones de conversión con secuencias de 17, 69 y 512 tokens, la mayor diferencia frente a la salida PyTorch original fue de 0,102 puntos de banda. Ese dato es relevante porque cuantifica la degradación introducida por la exportación y la cuantización INT8 en la tarea concreta.

## Capacidades

- Evaluación automática de ensayos IELTS Writing Task 2 en inglés, devolviendo cuatro puntuaciones independientes en escala 0–9.
- Regresión multi-salida sobre texto emparejado (enunciado + respuesta del candidato).
- Inferencia offline en dispositivo mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Procesamiento de textos de hasta 512 tokens, adecuado para ensayos de 250 palabras o más.
- No es un modelo generativo: no produce texto, no razona en múltiples pasos y no soporta tool calling ni function calling.
- No dispone de modo de pensamiento (thinking), visión, audio ni capacidades multimodales.
- Soporte multilingüe limitado al inglés; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Corrección de ensayos en una app móvil de preparación de IELTS: el modelo se integra en ListeningDesk y, usando ONNX Runtime en el dispositivo, devuelve las cuatro bandas de un ensayo sin conexión, lo que permite al usuario practicar en cualquier lugar.
- Feedback inmediato en plataformas de autoaprendizaje: al estar cuantizado a INT8 y ocupar 0,2 GB, puede embeberse en clientes de escritorio o móviles para dar una estimación de banda al instante tras escribir el ensayo.
- Filtrado previo en pipelines de evaluación docente: un sistema puede usar el modelo para una primera pasada automática sobre cientos de ensayos y reservar la revisión humana para los casos con puntuaciones ambiguas o discrepantes.
- Seguimiento de progreso del estudiante: al ejecutarse localmente y sin coste por inferencia, la aplicación puede puntuar cada ensayo practicado y construir series temporales de mejora por criterio (Task Response, Coherence, Lexical Resource, Grammar).
- Evaluación de paridad en despliegues de borde: el patrón de exportación ONNX + INT8 con validación numérica (diferencia máxima de 0,102 puntos) sirve como referencia para portar otros modelos de scoring a Android.
- Análisis por lotes en investigación educativa: el modelo puede procesar corpus de ensayos etiquetados para estudiar la correlación entre las puntuaciones automáticas y las de evaluadores humanos, siempre que se respete la ventana de 512 tokens.
- Componente de un asistente de escritura: combinado con un modelo generativo que proponga mejoras, este regresor puede cuantificar el efecto de cada revisión sobre las cuatro bandas estimadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la validación de paridad de la conversión: diferencia máxima de 0,102 puntos de banda frente a la salida PyTorch en secuencias de 17, 69 y 512 tokens. No hay datos de MMLU, HumanEval, GSM8K ni de correlación con evaluadores humanos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en disco, lo que da una cota superior del orden de cientos de MB en memoria para el grafo INT8.
- GPU recomendadas: no se especifican; al tratarse de un modelo de 0,2 GB y ventana de 512 tokens, cualquier GPU consumer moderna es sobrada.
- Compatibilidad con GPU consumer: sí, cabe en cualquier GPU consumer (incluso integradas) y está pensado para ejecutarse en CPU móvil mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (incluida la variante para Android), con el tokenizador suministrado por la aplicación anfitriona; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ListeningDesk Writing Task 2 (ONNX) | No disponible (base DeBERTa-v3-base) | 512 tokens | Scoring IELTS Writing Task 2 (4 bandas) | MIT | Hugging Face, formato ONNX INT8 |
| star092304/ielts-writing-task2-debertav3base | No disponible (base DeBERTa-v3-base) | 512 tokens | Scoring IELTS Writing Task 2 (4 bandas) | MIT | Hugging Face, PyTorch |
| Modelos generativos de propósito general (p. ej. LLM instruct) | Muy superior | Mayor | Evaluación mediante prompt | Variable | Amplia |

La comparación relevante es con el modelo original en PyTorch: misma tarea, misma arquitectura y misma licencia, con la diferencia de que la versión ONNX INT8 está optimizada para inferencia en dispositivo a costa de una desviación máxima de 0,102 puntos de banda. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros regresores de evaluación de ensayos.

## Limitaciones y advertencias

- Las puntuaciones son estimaciones de práctica en escala 0–9; no sustituyen la evaluación de un examinador oficial de IELTS.
- Solo admite inglés; no se documenta comportamiento en otros idiomas.
- Ventana máxima de 512 tokens: los ensayos o enunciados más largos se truncan, lo que puede sesgar las puntuaciones.
- La cuantización INT8 introduce una desviación de hasta 0,102 puntos de banda frente al modelo original; en casos límite entre dos bandas, esa diferencia puede cambiar la puntuación asignada.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluación con evaluadores humanos; el riesgo de alucinación no aplica en el sentido generativo, pero sí el de puntuaciones mal calibradas.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia; conviene verificar las condiciones del modelo base.
- El modelo no genera texto ni explicaciones: solo devuelve números, por lo que cualquier feedback cualitativo debe producirlo otro componente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/annadostoevskaya/listeningdesk-writing-task2-onnx
- Modelo base: https://huggingface.co/star092304/ielts-writing-task2-debertav3base
