# mkornreich/mobilebert-job-qa-ONNX

## Resumen

mkornreich/mobilebert-job-qa-ONNX es un modelo de question answering extractivo en inglés, especializado en responder preguntas sobre ofertas de empleo. Lo publica el usuario mkornreich como derivado de csarron/mobilebert-uncased-squad-v2, al que se le ha aplicado un ajuste fino adicional con unos 19.500 pares de pregunta y pasaje extraídos de 1.509 ofertas de empleo, y una cuantización dinámica de 8 bits (QUInt8) en formato ONNX.

El modelo no genera texto: localiza y devuelve el fragmento literal de la oferta que responde a la pregunta (por ejemplo, "What degree is required?") o puntúa la opción de "sin respuesta" como más alta cuando la oferta no contiene el dato. Con un peso de 26,5 MB está pensado para ejecutarse íntegramente en el navegador mediante transformers.js, lo que lo hace útil para interfaces de búsqueda y filtrado de ofertas en cliente.

Su relevancia radica en el publicitado salto de precisión frente al checkpoint original de SQuAD 2.0: en una evaluación de 2.674 preguntas sobre 250 ofertas de empresas no vistas en entrenamiento, pasa de un 59,5 % de acierto global a un 76,7 %, y reduce las respuestas erróneas del 8,9 % al 2,2 %. La arquitectura es MobileBERT (transformer compacto derivado de BERT) con ventana de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileBERT (transformer compacto entrenado por destilación de BERT, con bottleneck/linear projections) |
| Parametros totales | no disponible (el repo pesa 26,5 MB en cuantización de 8 bits; el checkpoint base de MobileBERT ronda los 25 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de la model card) |
| Tipos de cuantizacion | ONNX con cuantización dinámica de 8 bits (QUInt8) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (para transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de csarron/mobilebert-uncased-squad-v2, un MobileBERT fine-tuned para extractive question answering en SQuAD v2. MobileBERT es una versión comprimida de BERT con proyecciones lineales que reducen el ancho de las capas internas, pensada para reducir el coste computacional manteniendo capacidad de representación. La tarea es de tipo span extraction: la cabeza de QA produce logits de inicio y fin sobre el par (pregunta, contexto) y el modelo devuelve el span mas probable o la opción de "sin respuesta".

Sobre ese checkpoint se realizó un ajuste fino adicional con aproximadamente 19.500 pares de pregunta y pasaje procedentes de 1.509 ofertas de empleo. Los pasajes fueron seleccionados por un modelo de lenguaje más grande y solo se conservaron si estaban realmente presentes en la oferta. Posteriormente se aplicó cuantización dinámica de 8 bits (QUInt8) y se exportó a ONNX para su uso con transformers.js. La model card no detalla hiperparámetros de entrenamiento, composición exacta del dataset, ni si hubo refuerzo o preferencias (RLHF/DPO) en el proceso; no disponible.

## Capacidades

- Question answering extractivo en inglés sobre el texto de una oferta de empleo.
- Devuelve el fragmento literal que responde a la pregunta, no una respuesta generada.
- Detección de "sin respuesta": puntúa más alto la opción de no contestar cuando la oferta no contiene el dato.
- Manejo de contextos largos troceados: la model card indica que las ofertas se dividen en ventanas de 1.400 caracteres.
- Postprocesado recomendado: regla de que la cita debe mencionar el tema preguntado, y umbral de margen sobre "sin respuesta" (4,75 general; 7,0 para preguntas de habilidades).
- Sin capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- No cuenta, no compara y no concluye: solo recorta texto.

## Casos de uso

- Búsqueda semántica en un portal de empleo: el usuario lanza preguntas como "What degree is required?" o "What is the salary range?" y el modelo señala el fragmento exacto de la oferta, reduciendo la lectura manual.
- Filtrado automático de candidaturas por requisitos: se consulta por idioma, años de experiencia o certificaciones y se extrae el span que responde, para descartar ofertas que no cumplen.
- Asistente de chat de ofertas en el navegador: al ejecutarse con transformers.js y pesos de 26,5 MB, puede desplegarse íntegramente en cliente sin servidor ni CPU/GPU dedicada.
- Comparación de requisitos entre ofertas: aunque el modelo no compara por sí mismo, permite extraer los spans relevantes de cada oferta para que la capa de aplicación construya la tabla comparativa.
- Enriquecimiento de fichas estructuradas: se hacen preguntas campo a campo (título, ubicación, modalidad, salario) y se guarda el span devuelto como valor en un formulario o esquema JSON.
- Cumplimiento de expectativas del candidato: verificar si una oferta menciona teletrabajo, horario flexible o tipo de contrato sin revisar manualmente cientos de descripciones.
- Demo o prototipo interno: con licencia MIT y formato ONNX, se puede integrar en proyectos de front-end con @huggingface/transformers sin restricciones comerciales.

## Benchmarks y rendimiento

Evaluación publicada en la model card: 2.674 preguntas sobre 250 ofertas de empresas no incluidas en los datos de entrenamiento, corregidas por un modelo de lenguaje de otra familia que coincidió con las correcciones manuales en el 98,8 % de un conjunto de 163 respuestas.

| Métrica | SQuAD 2.0 checkpoint (8 bits) | Este modelo |
|---|---|---|
| Acierto global | 59,5 % | 76,7 % |
| Encuentra la respuesta | 39,1 % | 63,4 % |
| Respuesta errónea | 8,9 % | 2,2 % |
| Responde cuando la oferta no contiene el dato | 8,0 % | 1,9 % |

Ambos modelos se ejecutaron en el mismo pipeline de chat de ofertas: ventanas de 1.400 caracteres, regla de que la cita debe mencionar el tema preguntado y umbral de margen sobre "sin respuesta" (4,75; 7,0 para preguntas de habilidades). No hay más cifras (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: mínima; con 26,5 MB de pesos en cuantización de 8 bits cabe en cualquier entorno, incluido CPU y navegador.
- GPU recomendadas: no requeridas; funciona en CPU. Cualquier GPU consumer (por ejemplo RTX 4090, RTX 3060) es sobrada, pero no aporta una ventaja decisiva por el tamaño del modelo.
- Cabe en consumer GPU: sí, en todas las usadas habitualmente; también en móviles vía WebGPU/WebAssembly con transformers.js.
- Opciones de despliegue: transformers.js (@huggingface/transformers), ONNX Runtime; despliegue en servidor mediante ONNX Runtime o frameworks con soporte ONNX. No se listan otros formatos (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles de forma explícita. El tamaño y la cuantización de 8 bits apuntan a decenas de milisegundos por pregunta en CPU moderna, pero no hay dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mkornreich/mobilebert-job-qa-ONNX | no disponible (26,5 MB en q8) | 512 tokens | QA extractivo ajustado a ofertas de empleo, ONNX/transformers.js | MIT | Hugging Face |
| csarron/mobilebert-uncased-squad-v2 | MobileBERT base (≈25 M aprox., no confirmado aquí) | 512 tokens | QA extractivo general inglés (SQuAD v2), ONNX en 8 bits | MIT (según la model card base; no verificado aquí) | Hugging Face |
| Modelos de QA tipo BERT-base (por ejemplo, deepset/bert-base-cased-squad2) | ≈110 M | 512 tokens | QA extractivo general inglés | variada según modelo | Hugging Face |

La diferencia clave frente al checkpoint SQuAD 2.0 cuantizado está en el ajuste fino específico del dominio (quedan 76,7 % frente a 59,5 % de acierto global, y 2,2 % frente a 8,9 % de respuestas erróneas). Los modelos BERT-base de QA general han sido ampliamente usados, pero no hay datos comparativos en la información disponible para este modelo.

## Limitaciones y advertencias

- Solo inglés; no está entrenado ni validado para otros idiomas.
- Se pierde aproximadamente un tercio de las respuestas que sí aparecen en la oferta (63,4 % de las preguntas con respuesta la encuentran).
- Solo extrae spans: no cuantifica, compara ni razona; cualquier agregación o cálculo debe hacerla la capa de aplicación.
- Riesgo de alucinación indirecta: puede recortar un fragmento que no responde realmente a la pregunta; depende del postprocesado (regla del tema y umbrales) para mitigarlo. Los valores de umbral (4,75 y 7,0) están ajustados para el pipeline descrito y podrían no trasladarse a otros.
- La evaluación se realizó contra correcciones de un modelo de lenguaje de otra familia, no exclusivamente humanas; la validación humana solo cubrió 163 respuestas (98,8 % de coincidencia).
- Ventana de contexto de 512 tokens: las ofertas deben trocearse en ventanas (1.400 caracteres según la model card), lo que obliga a lógica adicional de agregación.
- Licencia MIT: uso comercial permitido, con atribución y sin garantías; conviene revisar las condiciones del checkpoint base csarron/mobilebert-uncased-squad-v2 antes de desplegar en producción.
- Tamaño del repo indicado como 0.0 GB y ausencia de descargas o likes en el momento de la consulta: el modelo es de publicación reciente (creado el 2026-12-28) y aún no tiene historial de uso que sirva como señal de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkornreich/mobilebert-job-qa-ONNX
- Modelo base: https://huggingface.co/csarron/mobilebert-uncased-squad-v2
- Librería transformers.js: https://huggingface.co/docs/transformers.js
- Referencia de MobileBERT (no enlazada en la model card): no disponible
- Paper o blog de la evaluación: no disponible
- Demo: no disponible
