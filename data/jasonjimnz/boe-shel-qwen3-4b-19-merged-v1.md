# jasonjimnz/BOE-SHEL-qwen3-4b-19-merged-v1

## Resumen
BOE-SHEL-qwen3-4b-19-merged-v1 es un modelo de generación de texto en castellano obtenido mediante fine-tuning con LoRA sobre Qwen/Qwen3-4B y posterior fusión de los pesos (merged completo en safetensors). Lo publica el usuario jasonjimnz dentro de la línea BOE-SHEL, un bucle de entrenamiento automatizado orientado a temáticas legales y a datos del BOE, según las etiquetas del repositorio (legal, es, instruct).

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4.000 millones) en precisión completa y ocupa 8,1 GB en el repositorio del Hub. Es la iteración 2 de la cadena qwen3-4b, tema 19, entrenada sobre el checkpoint acumulado de la iteración anterior y fusionada con PEFT usando `merge_and_unload` en CPU.

Su relevancia es limitada y experimental: no hay evaluaciones registradas, el dataset de entrenamiento es privado y el repositorio no tiene descargas ni valoraciones. Resulta útil como ejemplo de pipeline reproducible de fine-tuning legal en castellano, pero no está validado para producción.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (Qwen/Qwen3-4B), fine-tune LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos completos en safetensors; el repo pesa 8,1 GB) |
| Idiomas soportados | No disponibles declarados en metadatos; etiqueta `es` en la model card |
| Licencia | MIT |
| Formato de pesos | Safetensors (fuentes PEFT `merge_and_unload`) |

## Arquitectura y entrenamiento
Se parte de Qwen/Qwen3-4B, un transformer causal denso de 4.000 millones de parámetros. Sobre ese checkpoint se entrena un adaptador LoRA con datos en formato JSONL de tipo `messages`, en un entorno denominado Nan dedicated GPUs, y después se fusiona con `merge_and_unload` en CPU para publicar un checkpoint de pesos completos. La model card indica que el checkpoint LoRA es `ckpt-qwen3-4b-19-it1` y que esta es la iteración 2 de la cadena, entrenada sobre el merged de la iteración anterior.

No se publica información sobre el número de tokens de entrenamiento, la composición del dataset, la tasa de aprendizaje ni si hubo fases de RLHF o DPO. El dataset es privado (sub-dataset generado del tema, almacenado en RustFS) y no se ha liberado ningún registro de evaluación. La publicación la realiza automáticamente el script `train/chain.py` del bucle BOE-SHEL.

## Capacidades
- Generación de texto en castellano mencionado en las etiquetas del modelo (instruct, es, legal).
- Fine-tuning orientado al dominio legal y a contenidos relacionados con el BOE, según las etiquetas del repositorio.
- Conversación y formato instruct declarado por las etiquetas `conversational` e `instruct`.
- Compatible con transformers y con text-generation-inference / endpoints del Hub, según las etiquetas.
- No hay evidencia en la model card de soporte verificado de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think de Qwen3) en esta versión.
- Capacidades multilingües: no documentadas; el idioma declarado en etiquetas es únicamente castellano.

## Casos de uso
- Asistente de consulta normativa interna: el modelo puede responder preguntas en castellano sobre normativa española y terminología del BOE en entornos controlados, siempre con revisión humana, ya que no hay evaluación que garantice la precisión jurídica.
- Prototipo de búsqueda conversacional sobre textos legales: como punto de partida para experimentar con pipelines de preguntas y respuestas sobre documentos regulatorios en castellano.
- Generación de borradores de texto administrativo: redacción inicial de comunicaciones con vocabulario jurídico-administrativo en castellano, apta para edición posterior por un responsable.
- Clasificación y resumen de disposiciones: uso como modelo base en tareas de resumen y extracción de puntos clave de artículos o resoluciones, integrándolo en un pipeline de preprocesado.
- Investigación sobre fine-tuning LoRA: sirve como referencia metodológica para reproducir un entrenamiento legal en castellano con fusión PEFT y publicación en el Hub.
- Evaluación comparativa de modelos locales de 4.000 millones de parámetros: utilizable en pruebas internas de latencia y calidad en hardware modesto frente a Qwen3-4B original.
- Como modelo base para una siguiente iteración de la cadena BOE-SHEL, continuando el entrenamiento acumulado sobre este checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso en precisión completa (bf16/fp16): alrededor de 8,1 GB, coincidiendo con el tamaño del repositorio.
- Cuantización en 8 bits: estimación aproximada de 4-5 GB de VRAM.
- Cuantización en 4 bits (GGUF q4_k_m o AWQ/GPTQ): estimación aproximada de 2,5-3 GB de VRAM.
- GPU recomendadas: A100/H100 para servido en precisión completa con mayor throughput; en tarjetas consumer, RTX 4090 (24 GB) permite bf16 con margen amplio, y RTX 3080/4070 (10-12 GB) es viable en 8 bits o 4 bits.
- Cabe en GPU consumer: sí, en modelos de 16 GB o más en bf16, y en tarjetas de 8-12 GB con cuantización.
- Despliegue: transformers, text-generation-inference (el repositorio está etiquetado para TGI y endpoints compatibles), vLLM (documentado en la model card como herramienta usada en el entrenamiento), llama.cpp/Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-19-merged-v1 | 4.022 M | No disponible | No disponible | MIT | Hub (0 descargas) |
| Qwen/Qwen3-4B | 4.000 M aprox. | Según ficha de Qwen3-4B | Documentado por Qwen | Según ficha de Qwen (Apache 2.0 en la serie Qwen3) | Hub oficial |
| Línea BOE-SHEL otras iteraciones (jasonjimnz) | 4.000 M aprox. | No disponible | No disponible | MIT | Hub (repos del mismo autor) |
| Otros fine-tunes legales en castellano sobre modelos de 4B | Variable | Variable | No disponible en esta búsqueda | Variable | Hub |

No se dispone de datos de rendimiento propios ni de comparaciones verificadas con alternativas legales específicas en castellano.

## Limitaciones y advertencias
- No hay eval registrado: se desconoce si el fine-tuning mejora o degrada las capacidades del Qwen3-4B original, incluido el razonamiento y la generación de código.
- Dataset de entrenamiento privado: no se puede verificar la composición, la calidad de las etiquetas ni la ausencia de sesgos o datos sensibles.
- Riesgo de alucinación alto en materias jurídicas: el modelo puede citar normativa inexistente o desactualizada; se requiere verificación contra fuentes oficiales.
- Idiomas: solo hay indicios de castellano; no está documentado el comportamiento en otros idiomas ni en catalán, gallego o euskera.
- Contexto: la longitud de ventana no figura en la model card de esta ficha; debe consultarse la del Qwen3-4B base antes de planificar tareas de contexto largo.
- Licencia MIT declarada en el repositorio; el uso comercial está permitido según esa licencia, pero conviene verificar también las condiciones del modelo base Qwen3-4B.
- Modelo experimental con 0 descargas y 0 valoraciones: no tiene validación de terceros ni mantenimiento documentado; no se recomienda en producción sin evaluación propia.
- Publicado por un bucle automático (`train/chain.py`): las etiquetas y la model card son generadas, por lo que las afirmaciones sobre temática legal no están respaldadas por documentación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-19-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor: https://huggingface.co/jasonjimnz
