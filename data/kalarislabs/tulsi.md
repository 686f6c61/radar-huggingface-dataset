# Kalarislabs/Tulsi

## Resumen
Tulsi es un modelo de razonamiento médico multimodal desarrollado por Kalaris Labs, obtenido a partir de Qwen/Qwen3.5-9B y ajustado mediante aprendizaje por refuerzo con recompensa verificable (GRPO) sobre 3.000 preguntas médicas de opción múltiple. El resultado es un adaptador LoRA (r=32) fusionado en los pesos base, orientado a tareas de razonamiento clínico en texto e imagen. Su relevancia actual radica en que logra mejoras medibles sobre el modelo base y sobre MedGemma 2 4B en casi todos los benchmarks médicos evaluados (por ejemplo, +5,6 puntos en MedQA y +2,0 en MedMCQA respecto a Qwen3.5-9B; +11,4 en PathVQA cerrado). El entrenamiento completo costó unos 51 USD en una única H200 durante aproximadamente 5,5 horas.

Se distribuye con licencia Apache-2.0 heredada de Qwen3.5-9B y está pensado exclusivamente para investigación, no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B con adaptador LoRA r=32 fusionado |
| Parámetros totales | 9B (heredado de Qwen/Qwen3.5-9B; el recuento del repositorio no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens configurados en el ejemplo de uso (max_model_len); la ventana nativa del modelo base no se detalla |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento
Tulsi parte de Qwen3.5-9B, un transformer multimodal capaz de procesar texto e imágenes (pipeline image-text-to-text). Sobre los pesos base se entrenó un LoRA con r=32 y alpha=64 aplicado a todas las capas lineales, que después se fusionó en el modelo final. El entrenamiento consistió únicamente en GRPO (sin etapa SFT previa) con 8 muestras por pregunta, 68 pasos, tasa de aprendizaje 1e-5, pérdida DAPO, KL beta 0.04 y clip 0,2/0,28. La recompensa combinaba la corrección de la respuesta final (solo cuando el bloque de razonamiento se cerraba), una penalización de formato y una penalización de longitud, con un máximo de 6.144 tokens de respuesta y penalización suave por exceso en los últimos 1.536 tokens.

Los datos de entrenamiento fueron 3.000 preguntas de opción múltiple en texto extraídas de m23k, MedReason y ReasonMed, seleccionadas de modo que el modelo base resolviera algunas pero no todas tras 8 intentos. Todo el conjunto se descontaminó mediante 13-gramas frente a cada uno de los benchmarks de evaluación.

## Capacidades
- Razonamiento clínico en texto: responde preguntas de opción múltiple de tipo USMLE, PubMedQA y subconjuntos médicos de MMLU.
- Comprensión de imágenes médicas: evalúa imágenes en tareas de VQA (VQA-RAD, PathVQA, OpenMedReason).
- Modo de razonamiento extendido: utiliza etiquetas think y permite cadenas de razonamiento largas (recomendado hasta 8.192 nuevos tokens o más).
- Conversación multi-turno con la misma plantilla de chat que Qwen3.5-9B.
- No se documenta soporte explícito de tool calling, agentes o capacidades de audio en la información disponible.
- Multilingüismo: no disponible.

## Casos de uso
- Evaluación académica de preguntas clínicas: formular preguntas de opción múltiple (USMLE, MedQA) y obtener respuestas con razonamiento intermedio para investigación en educación médica.
- Benchmarking reproducible de modelos médicos: usar el script y protocolo de evaluación del autor (6.113 preguntas, parser común, límite de 8.192 tokens) para comparar modelos con criterios homogéneos.
- Revisión asistida de razonamiento clínico en textos: PubMedQA o resúmenes de casos donde se quiere una respuesta estructurada con justificación.
- Investigación en aprendizaje por refuerzo: servir de referencia metodológica para aplicar GRPO con recompensa verificable a dominios específicos con LoRA.
- Análisis de imágenes médicas de bajo riesgo en investigación: clasificación cerrada de hallazgos en VQA-RAD y PathVQA para prototipos académicos.
- Generación de datos sintéticos de razonamiento médico: usar cadenas de razonamiento del modelo como semilla para construir datasets de entrenamiento, siempre con revisión humana.

## Benchmarks y rendimiento

Evaluación homogénea del autor sobre 6.113 preguntas, con 8.192 tokens máximos y muestreo configurado por modelo (Qwen/Tulsi: temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5, thinking activado; MedGemma 2: temperatura 1.0, top_p 0.95, top_k 64, thinking activado).

| Benchmark | n | Qwen3.5-9B base | MedGemma 2 4B | Tulsi | Tulsi vs MedGemma 2 |
|---|---|---|---|---|---|
| MedQA (USMLE, 4 opciones) | 1.273 | 76,8 | 80,2 | 82,4 | +2,2 |
| MedMCQA (muestra validación) | 1.000 | 69,9 | 64,5 | 71,9 | +7,4 |
| PubMedQA (etiquetado experto) | 1.000 | 78,1 | 78,3 | 79,6 | +1,3 |
| MMLU subconjuntos médicos | 1.089 | 86,8 | 88,1 | 89,3 | +1,2 |
| MedXpertQA Text (muestra) | 500 | 22,6 | 29,8 | 25,2 | -4,6 |
| Promedio texto | | 66,8 | 68,2 | 69,7 | +1,5 |
| VQA-RAD cerrado (imágenes) | 251 | 80,5 | 70,9 | 80,9 | +10,0 |
| PathVQA cerrado (imágenes, muestra) | 500 | 71,4 | 61,2 | 72,6 | +11,4 |
| OpenMedReason test (imágenes, muestra) | 500 | 68,0 | 57,6 | 69,2 | +11,6 |

Debilidad conocida: en MedXpertQA (preguntas muy difíciles y largas) Tulsi queda por detrás de MedGemma 2. 351 de 500 respuestas se cortaron por exceder el límite de 8.192 tokens (frente a 421 del modelo base) y las cortadas se puntúan como incorrectas.

## Requisitos de hardware
- VRAM estimada de inferencia: no disponible en la ficha; basado en el tamaño de 9B, la carga en bf16 rondaría los ~18 GB, aunque el autor no publica cifras verificadas.
- GPU recomendada en entrenamiento: 1× H200, aproximadamente 5,5 horas.
- GPU recomendadas en inferencia: no especificadas; el ejemplo de uso emplea vLLM con max_model_len=16384.
- Compatibilidad con GPU de consumo: no disponible oficialmente; depende de cuantización y no se documenta.
- Opciones de despliegue: vLLM (ejemplo incluido por el autor), transformers. Otros motores (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Promedio texto | MedQA | MedMCQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tulsi (Kalarislabs) | 9B | Multimodal transformer + LoRA fusionado | 69,7 | 82,4 | 71,9 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | Multimodal transformer | 66,8 | 76,8 | 69,9 | Apache-2.0 | Hugging Face |
| MedGemma 2 4B | 4B | Modelo médico (Google) | 68,2 | 80,2 | 64,5 | No especificada en la información | No disponible en la información |

La principal ventaja de Tulsi frente a MedGemma 2 4B se da en tareas con imágenes (entre +10 y +11,6 puntos), mientras que MedGemma 2 mantiene ventaja en MedXpertQA Text (+4,6) por el corte de respuestas largas.

## Limitaciones y advertencias
- Uso exclusivamente para investigación: Tulsi no es un dispositivo médico y no debe emplearse en decisiones clínicas ni sin supervisión médica cualificada.
- Los resultados en exámenes de opción múltiple no demuestran seguridad en entornos clínicos reales.
- Riesgo de alucinación: el autor advierte que el modelo puede equivocarse con confianza.
- Riesgo de cadenas de razonamiento excesivamente largas: en MedXpertQA la mayoría de respuestas superan el límite de 8.192 tokens y se puntúan como fallos; ampliar el presupuesto de tokens puede mitigarlo.
- Sin evaluación de sesgos, consejos perjudiciales ni tareas clínicas en texto libre.
- Idiomas soportados no documentados.
- Licencia Apache-2.0: permite uso comercial, pero las advertencias clínicas del autor prevalecen para cualquier aplicación sanitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Tulsi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/UCSC-VLAA/m23k-tokenized
  - https://huggingface.co/datasets/UCSC-VLAA/MedReason
  - https://huggingface.co/datasets/lingshu-medical-mllm/ReasonMed
