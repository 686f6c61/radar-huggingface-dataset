# Ainvest-World/Ainvest-Decision-31b-v3.0

## Resumen

Ainvest-Decision-31b-v3.0 es un modelo de decisión tipada derivado de google/gemma-4-31B-it mediante ajuste fino de todos los parámetros del backbone de lenguaje (con embeddings y cabeza de salida congelados). Lo desarrolla Ainvest-World y su singularidad es que no genera respuestas en lenguaje natural: puntúa las opciones suministradas mediante una lectura nativa de tokens de etiqueta tras el marcador `Answer:`, aplicando el soft-cap de logits original del checkpoint. Esto lo convierte en un componente de clasificación y decisión estructurada más que en un chat generalista.

El checkpoint publicado corresponde a la primera época de entrenamiento, en el paso 5.769, y se distribuye en bfloat16 sin cuantización ni reconversión de pesos. Incorpora un modo "read twice" (lectura doble) para entradas de una sola pregunta de hasta 3.000 tokens contados antes de la repetición, y admite dos tipos de tarea: `choice` (entre 2 y 255 opciones) y `noul` (probabilidad de verdadero). El límite de entrada renderizada es de 262.144 tokens por pregunta.

Es relevante ahora porque propone un protocolo alternativo al prompting generativo para tareas de decisión: en lugar de pedir al modelo que escriba la respuesta, se lee directamente la distribución sobre tokens de etiqueta, lo que reduce la varianza de formato y permite devolver probabilidades calibradas por opción. La licencia Apache 2.0 y el tamaño de 31B lo sitúan en el rango de modelos que caben en una GPU de 80 GB en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal nativo `Gemma4ForConditionalGeneration`; atención global bidireccional y atención causal de ventana deslizante |
| Parámetros totales | 31.273.086.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (entrada renderizada completa, incluyendo repeticiones, estado, pregunta, opciones y plantilla) |
| Tipos de cuantización | no disponible (publicado solo en bfloat16; sin cuantización ni conversión de pesos para esta release) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 shards, ~62,55 GB en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B IT y conserva su arquitectura nativa `Gemma4ForConditionalGeneration`, con atención global bidireccional combinada con atención causal de ventana deslizante. El ajuste fino fue de parámetros completos sobre el backbone de lenguaje, manteniendo congelados los embeddings de tokens y la cabeza de salida, lo que preserva el espacio de tokens de etiqueta original y permite la lectura nativa de logits tras `Answer:` con el soft-cap de logits del checkpoint. No se aplicó cuantización ni se convirtieron pesos para la publicación.

El entrenamiento se centró exclusivamente en capacidades de decisión sobre texto; no hubo entrenamiento ni evaluación de visión o vídeo, pese a que la arquitectura base sea multimodal. El protocolo de inferencia usa renderizado de chat estilo KnowLine con el modo de pensamiento desactivado y, opcionalmente, repite estado, instrucciones, pregunta y opciones cuando el prompt completo de lectura única no supera los 3.000 tokens (la segunda copia comienza con `Read the same input again before answering:`). El empaquetado nativo aísla preguntas, reinicia sus posiciones y lee solo etiquetas de opción válidas, manteniendo el softmax en FP64 sobre los logits de lectura nativa. No se emplea caché KV, fusión de pesos en serving ni repetición de capas intermedias.

## Capacidades

- Decisión tipada sobre opciones: tarea `choice` con entre 2 y 255 opciones, devolviendo la clave original seleccionada y la probabilidad de cada opción.
- Estimación de probabilidad binaria: tarea `noul` que devuelve P(verdadero) para una afirmación dada.
- Procesamiento por lotes de preguntas independientes, devueltas juntas bajo sus claves originales.
- Lectura doble ("read twice") para preguntas de hasta 3.000 tokens, con repetición controlada del contexto.
- Manejo de contexto largo: hasta 262.144 tokens renderizados por pregunta.
- Soporte de múltiples preguntas en una misma petición, con aislamiento de posiciones y sin truncamiento (si una pregunta no es soportada, la petición completa se rechaza).
- Interfaz programática mediante `AinvestDecisionEngine` y CLI `ainvest-decision`.
- Integración con el kit Decision Index mediante adaptador.
- No soporta generación de texto libre, tool calling, agentes ni visión en esta release.

## Casos de uso

- Clasificación de intenciones en pipelines de atención al cliente: se define un conjunto de intenciones como opciones `choice` y el modelo devuelve la probabilidad de cada una, lo que permite umbralizar y derivar a un humano cuando la confianza es baja.
- Enrutamiento de tickets o correos: con opciones como "facturación", "soporte técnico" o "ventas", el modelo puntúa cada categoría y el sistema enruta según la mayor probabilidad; el contexto largo de 262.144 tokens permite incluir historiales completos.
- Evaluación automática de respuestas en pipelines de RLHF o QA: usar `noul` para estimar la probabilidad de que una respuesta sea correcta o aceptable, con calibración FP64 sobre los logits.
- Moderación de contenido con criterios múltiples: cada criterio se formula como una pregunta `choice` o `noul` independiente y se ejecuta en lote, obteniendo probabilidades por política.
- Selección entre variantes en generación aumentada: dado un contexto y varias respuestas candidatas, el modelo puntúa cada una como opción y permite elegir la más probable sin generación adicional.
- Verificación de consistencia en pipelines de datos: comprobar si una afirmación se sigue de un contexto mediante `noul`, útil para filtrado de datasets sintéticos.
- Sistemas de decisión con contexto documental extenso: gracias al límite de 262.144 tokens, se puede incluir documentación regulatoria o contractual completa y preguntar por cumplimiento de cláusulas concretas.

## Benchmarks y rendimiento

| Índice | Puntuación | Suite |
|---|---:|---|
| Public Decision Index | 72,91 | Decision Index public 0.3 |
| Public Raw Index | 79,26 | Decision Index public 0.3 |

Los resultados provienen de la ejecución pública completa del Decision Index; la puntuación 0.4 Full la calculan los mantenedores sobre tests privados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,55 GB solo de pesos, más memoria para activaciones y contexto; se recomienda al menos 80 GB para contextos moderados.
- GPU recomendadas: NVIDIA H200 (entorno validado), A100 80 GB, H100 80 GB; RTX PRO 6000 requiere compilar FlashAttention con CUDA 12.8 o superior.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; no se ofrece versión cuantizada en esta release.
- Despliegue: paquete de inferencia propio (`ainvest_decision`), Transformers 5.17.0, PyTorch 2.14.0+cu126, FlashAttention 2.8.3.post2, Triton 3.8.0, accelerate 1.15.0; también CLI y adaptador para Decision Index.
- Lotes configurables (`batch_size=16`, `batch_tokens=16384`, `sort_window=128`) para mejorar throughput.
- Latencia y throughput concretos: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ainvest-Decision-31b-v3.0 | 31B | 262.144 tokens | Decisión tipada (choice/noul) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | ~31B | no disponible en la información | Chat multimodal generativo | Términos de Gemma | Hugging Face |
| KnowLine-31B-Gen1.5 | ~31B | no disponible en la información | Decisión con lectura doble | no disponible en la información | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión tipada) es limitada: no se dispone de datos de benchmarks cruzados ni de especificaciones completas de los modelos citados en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en `en`, sin garantías en otros idiomas.
- Sin visión: aunque la arquitectura base es multimodal, esta release no entrena ni evalúa imagen o vídeo; la pipeline declarada `image-text-to-text` no debe interpretarse como soporte real de visión.
- No genera texto libre: no es un modelo de chat ni de generación; su uso está restringido a tareas de decisión tipada.
- Sin cuantización publicada: el despliegue requiere BF16 y hardware de gama alta; no hay GGUF ni versiones ligeras.
- Riesgo de calibración: las probabilidades dependen del softmax FP64 sobre logits nativos y del soft-cap del checkpoint; no se han publicado estudios de calibración fuera del Decision Index.
- Sesgos heredados de Gemma 4 31B IT: no se documentan evaluaciones de sesgo específicas para este ajuste.
- Restricción de capacidad: si una pregunta excede el límite o es inválida, la petición completa se rechaza sin truncamiento, lo que exige validación previa en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene sus propios términos que conviene verificar para despliegues derivados.
- Checkpoint de primera época (paso 5.769): puede no representar el estado final óptimo del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ainvest-World/Ainvest-Decision-31b-v3.0
- Resultados del Decision Index: https://huggingface.co/datasets/Ainvest-World/Ainvest-Decision-31b-v3.0-decision-index-results/tree/main/runs/gemma-5769
- KnowLine (referencia de renderizado): https://huggingface.co/PelaAI/KnowLine-31B-Gen1.5
- Kit Decision Index: https://github.com/apolinario/decision-index
