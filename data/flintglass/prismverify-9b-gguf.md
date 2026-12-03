# flintglass/PrismVerify-9B-GGUF

## Resumen

PrismVerify-9B es un modelo de verificación de groundedness y detección de alucinaciones disenado para actuar como juez (llm-as-a-judge) en pipelines de generación aumentada por recuperación (RAG). Lo desarrolla flintglass y se construye sobre Qwen3.5-9B, con un entrenamiento de refuerzo GRPO on-policy ("Pure On-Policy GRPO", según el autor) orientado específicamente a tareas de verificación factual. El repositorio que nos ocupa contiene únicamente los pesos cuantizados en formato GGUF del modelo original `flintglass/PrismVerify-9B`.

El modelo resuelve un problema concreto: dado un contexto recuperado y una respuesta generada, determinar si la respuesta está respaldada por el contexto, devolviendo una salida estructurada en JSON. Según la model card, mejora en +9,83 puntos el F1 en RAGTruth (de 0,7027 a 0,8010) y en +8,98 puntos el macro F1 medio sobre cinco benchmarks (de 0,6802 a 0,7700), con una validez de esquema JSON estricta del 99,97% sobre 8.857 tareas de evaluación retenidas.

Con 9.197.093.888 parámetros totales y una ventana de contexto heredada de Qwen3.5 de 262K tokens, el modelo está pensado para ejecutarse localmente con latencias inferiores al segundo y un coste de salida bajo (~53 tokens por tarea). Las cuantizaciones GGUF permiten desplegarlo desde 8 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens (heredada de Qwen3.5-9B) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de 9.197 millones de parámetros con 262K tokens de contexto y licencia Apache-2.0. Sobre él, flintglass aplica un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization) en modalidad "pure on-policy", según la model card, orientado a la tarea de verificación de groundedness. El dataset de entrenamiento es `flintglass/PrismVerify-Corpus`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo fases adicionales de SFT o DPO.

La innovación principal es la especialización: en lugar de un modelo generalista, se optimiza la política mediante recompensas para producir juicios de verificación con salida JSON estricta y alta fidelidad en tareas RAG. El resultado reportado incluye 99,97% de validez de esquema JSON sobre 8.857 tareas retenidas, con una media de ~53 tokens de salida por tarea.

## Capacidades

- Verificación de groundedness: evalúa si una respuesta está respaldada por un contexto dado.
- Detección de alucinaciones en salidas de LLM dentro de pipelines RAG.
- Salida estructurada en JSON con alta validez de esquema (99,97% reportado).
- Actúa como juez (llm-as-a-judge) para evaluación automática de respuestas.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad multilingüe (etiquetas en y multilingual).
- Contexto largo de hasta 262K tokens para verificar sobre documentos extensos.
- Compatible con endpoints OpenAI a través de `llama-server --jinja`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Verificación de respuestas en producción RAG: tras generar una respuesta, se pasa el contexto recuperado y la respuesta al modelo para obtener un veredicto JSON de groundedness; su latencia inferior a 1 s y sus ~53 tokens de salida lo hacen viable en línea.
- Filtro de alucinaciones en atención al cliente: el modelo actúa como segunda pasada que descarta o marca respuestas no respaldadas por la base de conocimiento antes de mostrarlas al usuario.
- Evaluación automática de pipelines RAG: se usa como juez para medir la tasa de groundedness de un sistema de recuperación+generación sobre conjuntos de validación, sustituyendo revisiones manuales.
- Control de calidad en generación de documentación técnica: verifica que las respuestas generadas sobre manuales largos (hasta 262K tokens de contexto) citen información presente en la fuente.
- Moderación de contenido factual en asistentes internos: marca respuestas que contradicen el corpus recuperado en herramientas empresariales de consulta documental.
- Benchmarking de modelos generadores: se integra en pipelines de CI/CD de evaluación para comparar la fidelidad de distintos LLM sobre un mismo corpus, aprovechando su formato JSON estricto.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (5,5 GB) corre en GPUs de 8 GB de VRAM o Apple Silicon de 16 GB, permitiendo verificación sin enviar datos a la nube.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (modelo base frente a PrismVerify-9B):

| Benchmark | Base | PrismVerify-9B | Delta |
|---|---:|---:|---:|
| RAGTruth F1 | 0,7027 | 0,8010 | +9,83 pts |
| Macro F1 (5 benchmarks) | 0,6802 | 0,7700 | +8,98 pts |
| LongRAG-8K F1 | no disponible | 0,9376 | no disponible |
| Validez estricta de esquema JSON | no disponible | 99,97% | no disponible |

Los resultados se miden sobre 8.857 tareas retenidas, con una media de ~53 tokens de salida y latencia inferior a 1 s en inferencia local. No se proporcionan resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q4_K_M 5,5 GB (recomendado 8 GB VRAM), Q5_K_M 6,3 GB (12 GB VRAM), Q6_K 7,1 GB, Q8_0 9,2 GB.
- Cabe en GPU de consumo: sí, desde una GPU de 8 GB para Q4_K_M; también en Apple Silicon de 16 GB.
- GPUs recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); la model card solo indica umbrales de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/flintglass/PrismVerify-9B-GGUF:Q4_K_M`), y endpoints compatibles con OpenAI mediante `--jinja`.
- Contexto de despliegue sugerido: `--ctx-size 32768` en el ejemplo de la model card (el modelo soporta hasta 262K, pero el ejemplo usa 32K).
- Latencia y throughput: latencia inferior a 1 s por tarea reportada por el autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de verificación o jueces RAG (por ejemplo, variantes de Qwen, Llama Guard o jueces genéricos). Se indica a continuación lo que sí se conoce del propio modelo frente a su base:

| Modelo | Parámetros | Contexto | RAGTruth F1 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| PrismVerify-9B (GGUF) | 9,2B | 262K | 0,8010 | Apache-2.0 | GGUF |
| Qwen3.5-9B (base) | 9,2B | 262K | 0,7027 | Apache-2.0 | safetensors |
| Alternativas de verificación | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo especializado en verificación: no está pensado como generador generalista y su rendimiento en tareas abiertas de texto, código o matemáticas no está documentado.
- Los benchmarks reportados provienen del propio autor; no se han verificado de forma independiente en la información disponible.
- Riesgo de alucinación en el propio juicio: aunque se reporta 99,97% de validez de esquema JSON, la corrección semántica del veredicto puede fallar en dominios fuera de distribución.
- Idiomas: la etiqueta indica inglés y multilingüe, pero no se especifica el nivel de calidad por idioma; el castellano no está validado explícitamente.
- Contexto: aunque soporta 262K tokens, el ejemplo de despliegue usa 32K; el rendimiento más allá de ese umbral no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del corpus de entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- El repositorio solo contiene pesos GGUF; para safetensors hay que acudir al modelo base `flintglass/PrismVerify-9B`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismVerify-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
