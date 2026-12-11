# mawbbot/mawbt-qwen05b-spam

## Resumen

mawbt-qwen05b-spam es un adaptador LoRA de rango 8 sobre el modelo base Qwen2.5-0.5B, desarrollado por el autor mawbbot dentro de su serie de micro-adaptadores MawbT (concretamente la entrega número 15 de la escalera LADDER-14). Resuelve una tarea muy concreta: clasificar un mensaje corto de tipo SMS como ham (mensaje personal legítimo) o spam (mensaje comercial, promocional o de solicitación no deseado). El adaptador no genera texto libre, sino un único dígito como respuesta: 1 para ham y 2 para spam.

El modelo es relevante por su planteamiento de eficiencia extrema: entrena apenas 1,08 millones de parámetros (un 0,2 % de los 0,5 mil millones del modelo base) sobre una GPU de consumo antiguo (Quadro P2200 con 2,5 GB de VRAM), en 500 pasos y unos 862 segundos de tiempo de pared. Pese a ello, en el conjunto de validación de 50 filas pasa de una precisión del 2 % en el modelo base a un 92 % con el adaptador, con una perplejidad que baja de 142,20 a 1,075.

Se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors y empaquetado para la librería PEFT. Su ámbito es deliberadamente estrecho: mensajes SMS en inglés, clasificación binaria y sin subtipado de spam. No está pensado como un detector de phishing ni como un clasificador multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=8) sobre transformer decoder-only Qwen2.5-0.5B |
| Parametros totales | ~0,5 mil millones (base) + ~1,08 M entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en fp16; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | no disponible (entrenado solo con SMS en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5, que permanece congelado durante el entrenamiento. La LoRA tiene rango 8 y se inserta en las proyecciones de atención y de MLP. El número de parámetros entrenables es de aproximadamente 1,08 millones, un 0,2 % del total del modelo base.

El conjunto de datos es `mawbbot/sms_spam_coarse`, derivado del corpus público `codesignal/sms-spam-collection` mediante una partición determinista por hash de contenido, disjunta entre entrenamiento y validación: 1000 filas de entrenamiento (500 ham / 500 spam) y 50 de validación (25 / 25). El entrenamiento se realizó en fp16, con batch de tamaño máximo 2, checkpointing de gradientes, 500 pasos y unas 862 segundos de tiempo de pared sobre una Quadro P2200 de 2,5 GB. No se menciona uso de RLHF ni DPO; es un ajuste supervisado directo para clasificación.

La innovación destacable no es arquitectónica sino metodológica: el uso de un modelo generativo pequeño con un prompt fijo y una respuesta de un solo dígito, evaluada comparando el primer token generado de forma sensible a mayúsculas, lo que evita ambigüedades de formato en la puntuación automática.

## Capacidades

- Clasificación binaria de mensajes SMS cortos en inglés: ham (1) frente a spam (2).
- Respuesta en un único dígito, lo que simplifica el parseo y la integración en pipelines.
- Ajuste fino eficiente en parámetros (PEFT/LoRA), con un adaptador de ~1,08 M de parámetros que se puede cargar sobre el base sin duplicar pesos.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no disponibles; el entrenamiento es solo en inglés.
- No incluye modo de pensamiento (etiquetas think), visión ni audio.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajería: el adaptador se puede invocar por cada mensaje entrante y descartar o marcar los que devuelvan 2, con un coste de inferencia mínimo al ejecutarse sobre un modelo de 0,5 B.
- Moderación en aplicaciones de mensajería personal: integrado como primer filtro antes de un clasificador más costoso, reduce el volumen de mensajes que llegan a etapas posteriores.
- Etiquetado automático de corpus para entrenamiento: usar el adaptador para pre-anotar grandes volúmenes de SMS y luego revisar solo los casos dudosos, aprovechando su bajo coste por inferencia.
- Prototipado rápido de clasificadores de texto corto: sirve como plantilla para adaptar el mismo esquema (prompt fijo + dígito de salida) a otras taxonomías binarias.
- Despliegue en entornos con recursos limitados: al necesitar solo el base de 0,5 B más un adaptador de unos pocos MB, cabe en GPUs de gama baja o incluso en CPU con cuantización del base.
- Investigación sobre micro-adaptadores: útil como referencia reproducible de la metodología MawbT para comparar coste, datos y rendimiento en tareas estrechas.

## Benchmarks y rendimiento

Resultados medidos sobre las 50 filas de validación al final del entrenamiento, según la model card:

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| Accuracy | 0,020 (1/50) | 0,920 (46/50) |
| Perplejidad | 142,20 | 1,075 |
| Baseline clase mayoritaria | 0,500 (todo ham) | — |

Distribución de predicciones en validación: 29 spam y 21 ham, sin colapso hacia la clase mayoritaria. Las tres puertas de calidad definidas por el autor se superaron: precisión superior al baseline mayoritario y ≥ 0,60, cobertura completa de clases y base estrictamente por debajo del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en fp16 ocupa aproximadamente 1 GB; en cuantizaciones de 8 o 4 bits baja a unos 0,5-0,3 GB. El adaptador añade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó sobre una Quadro P2200 de 2,5 GB.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers + PEFT (el flujo documentado), y previsiblemente llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-spam | 0,5 B + 1,08 M (LoRA) | no disponible | Clasificación binaria SMS (ham/spam) | Apache-2.0 | Hugging Face (PEFT) |
| Qwen2.5-0.5B (base) | 0,5 B | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| Clasificadores clásicos (p. ej. Naive Bayes / SVM sobre TF-IDF) | no aplica | no aplica | Clasificación de spam | variable | Ampliamente disponibles |

No se dispone de datos de benchmarks comparativos con otros adaptadores o clasificadores en la información proporcionada, por lo que la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Entrenado solo con mensajes SMS en inglés de longitud corta; la entrada en otros idiomas o de formato largo queda fuera de distribución.
- La categoría spam se refiere únicamente a mensajes comerciales o de solicitación no deseados; no cubre phishing, abuso ni otras amenazas.
- El conjunto de validación de 50 filas es pequeño: el 0,920 es una estimación puntual, no un intervalo de confianza estrecho.
- Clasificación binaria únicamente; no ordena ni subtipa el spam.
- Riesgo de alucinación en la salida: al ser un modelo generativo, podría emitir tokens distintos de 1 o 2 si el prompt se desvía del formato fijo; conviene validar la salida.
- Sesgos potenciales derivados del corpus de origen (codesignal/sms-spam-collection), no analizados en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del SMS en inglés.
- El adaptador depende del modelo base Qwen2.5-0.5B; su uso requiere cargar ambos, no es autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-spam
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/mawbbot/sms_spam_coarse
- Corpus de origen: https://huggingface.co/datasets/codesignal/sms-spam-collection
- Librería PEFT: https://github.com/huggingface/peft
