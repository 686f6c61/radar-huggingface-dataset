# alalgoat/llm-course-hw3-dora

## Resumen

DoRA — классификация тональности твитов es un ajuste fino (fine-tuning) del modelo base `OuteAI/Lite-Oute-1-300M-Instruct`, desarrollado por el usuario alalgoat en el contexto de una tarea académica sobre PEFT (Parameter-Efficient Fine-Tuning). El modelo resuelve una tarea concreta: clasificar tweets en inglés en tres clases de sentimiento (`negative`, `neutral`, `positive`). No es un modelo de propósito general, sino un adaptador especializado que se apoya en un modelo base de 300 millones de parámetros.

La relevancia de esta ficha es limitada: se trata de un artefacto educativo que demuestra la implementación manual de DoRA (Weight-Decomposed Low-Rank Adaptation) en PyTorch, una técnica que descompone la actualización de pesos en dirección (matrices LoRA de bajo rango) y magnitud (vector entrenable independiente). El resultado es un modelo que supera el umbral de Macro F1 = 0.5 en el conjunto de test de `cardiffnlp/tweet_eval` (configuración `sentiment`), partiendo de un F1 de 0.16 en el modelo base.

El modelo tiene 300.049.792 parámetros totales (según safetensors) y un tamaño de repositorio de 1.2 GB. Está publicado bajo la librería `transformers` y la licencia no está especificada. Su uso previsto es la clasificación de sentimiento en tweets en inglés, no la generación de texto abierta, a pesar de que el pipeline declarado sea `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Lite-Oute-1-300M-Instruct) con adaptadores DoRA en capas `k_proj` y `v_proj` |
| Parametros totales | 300.049.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | inglés (tweets en inglés según la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `OuteAI/Lite-Oute-1-300M-Instruct`, un transformer decoder-only de 300M de parámetros. Sobre él se aplican adaptadores DoRA (Weight-Decomposed Low-Rank Adaptation) implementados manualmente en PyTorch. DoRA descompone la actualización de pesos en dos componentes: dirección, mediante matrices LoRA de bajo rango, y magnitud, mediante un vector entrenable separado. Los adaptadores se aplican únicamente a las capas `k_proj` y `v_proj` de la atención, manteniendo congelados los pesos originales del modelo base.

El entrenamiento se realizó sobre el dataset `cardiffnlp/tweet_eval` (configuración `sentiment`), con 10.000 ejemplos de entrenamiento, 3 épocas, batch size 16, learning rate 5e-4, optimizador AdamW con weight decay 0.01, rank 8 y alpha 16. La métrica objetivo fue Macro F1 en test. No se documenta el número total de tokens vistos, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación de sentimiento en tweets en inglés en tres clases: `negative`, `neutral`, `positive`.
- Ajuste eficiente de parámetros mediante DoRA sobre un modelo base instruct.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (la model card solo menciona tweets en inglés).
- No se documenta modo thinking, visión ni audio.
- El pipeline declarado es `text-generation`, pero el uso real documentado es clasificación.

## Casos de uso

- Análisis de sentimiento en redes sociales: el modelo puede clasificar tweets en inglés en las tres clases documentadas, útil para monitorización de marca o estudios de opinión sobre `tweet_eval`.
- Investigación académica sobre PEFT: sirve como referencia reproducible de una implementación manual de DoRA sobre un modelo de 300M, útil para comparar con LoRA en condiciones controladas.
- Prototipado educativo: adecuado para demostrar el flujo completo de fine-tuning con adaptadores en PyTorch y `transformers`.
- Filtrado de comentarios en inglés: puede emplearse para preclasificar reseñas o comentarios cortos antes de un análisis más profundo.
- Baseline en experimentos de clasificación: su Macro F1 de 0.51 sobre `tweet_eval` permite usarlo como punto de partida en comparaciones con modelos mayores.
- Docencia en cursos de LLM: el repositorio y el notebook asociado permiten ilustrar la diferencia entre LoRA y DoRA y el efecto del rank y alpha en el rendimiento.

## Benchmarks y rendimiento

| Modelo | Macro F1 (tweet_eval sentiment) |
|---|---|
| Modelo base (OuteAI/Lite-Oute-1-300M-Instruct) | 0.16 |
| DoRA (este modelo) | 0.51 |
| LoRA (referencia en la model card) | 0.52 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparación con LoRA está limitada por diferencias en volumen y duración del entrenamiento, según la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.2 GB en fp32 para los pesos completos (300M parámetros); en fp16 o bf16, alrededor de 0.6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas (GTX 1650 en adelante).
- Opciones de despliegue: `transformers` (librería declarada), `vLLM`, `llama.cpp` (previa conversión a GGUF), `Ollama` (previa conversión), `TGI`.
- Latencia y throughput estimados: no disponibles. Por el tamaño (300M) se espera una latencia de milisegundos por petición en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (tweet_eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoRA (este modelo) | 300M | no disponible | 0.51 | no disponible | Hugging Face |
| LoRA sobre el mismo base | 300M | no disponible | 0.52 | no disponible | no disponible |
| Modelo base Lite-Oute-1-300M-Instruct | 300M | no disponible | 0.16 | no disponible | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125M | 512 | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de benchmarks de alternativas en la información proporcionada; la comparación con LoRA y con el modelo base procede de la propia model card.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para tweets en inglés; su rendimiento fuera de ese dominio o idioma no está documentado.
- Puede fallar en casos de sarcasmo, sentimiento mixto y formulaciones ambiguas, según reconoce la model card.
- Riesgo de alucinación: aunque la tarea es de clasificación, el pipeline declarado es `text-generation`, lo que puede inducir a un uso incorrecto del modelo como generador.
- La licencia no está especificada, por lo que no se puede garantizar el uso comercial sin consultar al autor.
- El modelo es un artefacto académico con 55 descargas y 0 likes; no hay evidencia de validación en producción.
- El umbral Macro F1 = 0.5 se supera por un margen estrecho (0.51), lo que limita su fiabilidad en aplicaciones críticas.
- No se documenta la longitud de contexto del modelo base ni la composición exacta del dataset de entrenamiento.
- La comparación con LoRA (0.52) sugiere que DoRA no supera a LoRA en este experimento concreto, aunque las condiciones no son directamente comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alalgoat/llm-course-hw3-dora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
