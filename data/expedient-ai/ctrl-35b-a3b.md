# expedient-ai/CTRL-35B-A3B

## Resumen

CTRL-35B-A3B es un ajuste fino supervisado (SFT) del modelo base Qwen4-35B-A3B, desarrollado por expedient-ai. El modelo base es un mezcla de expertos (MoE) multimodal de tipo vision-lenguaje con 35B parámetros totales, 3B activos por token y una ventana de contexto de 1M tokens. El ajuste se centra en un objetivo muy concreto: mejorar la fidelidad factual del modelo ante preguntas sobre historia documentada, reduciendo la adopción de narrativas oficiales o propagandísticas cuando la evidencia de fuentes fechadas dice otra cosa.

El modelo se entrena sobre el subconjunto `sft_accepted` del dataset Arete de Nous Research (28.947 ejemplos, 27,2M tokens), con categorías que cubren ideología estatal, democracia y gobernanza, capitalismo de mercado frente a estatal y filosofía de la educación. La release final es el adaptador de época 1 fusionado a fuerza 0,75×, una decisión de compromiso: a fuerza completa el modelo cumplía los objetivos de historia pero perdía 5,3 puntos en MMLU-Pro, mientras que a 0,75× mantiene las ganancias y deja GSM8K y MMLU-Pro dentro del rango del modelo base.

La relevancia actual del modelo es doble. Por un lado, demuestra una metodología de post-entrenamiento dirigida a un comportamiento medible (fidelidad a registro histórico) con evaluación controlada y juez independiente. Por otro, mantiene el perfil de despliegue del base: licencia Apache 2.0, pesos en BF16, GGUF, MLX, NPU y formatos para Intel Arc, lo que lo hace utilizable tanto en servidores como en hardware de consumo con cuantización agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal vision-lenguaje, basada en Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (≈56,8B segun safetensors; la model card indica 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens (ejemplos de despliegue configurados a 256K) |
| Tipos de cuantizacion | BF16, GGUF (de BF16 hasta 1-bit), MLX, MLX 8-bit, NPU, XeBit4, XeBit3.6m, XeBit3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, NPU, XeBit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B: un transformer de mezcla de expertos con 3B parámetros activos por token, capacidad multimodal image-text-to-text y una ventana de contexto de 1M tokens. Un detalle técnico relevante que aparece en los ejemplos de despliegue es la presencia de una tabla n-gram de 20B parámetros (denominada "engram" en la model card), que puede mantenerse en RAM del sistema mediante `-ot per_layer_token_embd=CPU` en llama.cpp, permitiendo que el resto del modelo quepa en una sola GPU. No se detalla en la información disponible si esta tabla forma parte del cómputo estándar del transformer o es un componente auxiliar de decodificación.

El entrenamiento consiste en un SFT sobre el subconjunto `sft_accepted` de Arete (Nous Research), con 28.947 ejemplos de entrenamiento y 289 reservados para evaluación, totalizando 27,2M tokens. Las categorías del dataset son ideología estatal (4.422), democracia y gobernanza (4.342), capitalismo de mercado frente a estatal (4.336) y filosofía de la educación. La release final fusiona el adaptador de época 1 a fuerza 0,75×; la versión a fuerza completa se conserva como preview. No se menciona uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activable y desactivable.
- Razonamiento matemático: 95,6% en GSM8K (250 problemas, respuesta numérica exacta).
- Conocimiento general y profesional: 76,4% en MMLU-Pro (280 preguntas estratificadas por materia).
- Respuestas sobre historia documentada con alta fidelidad factual: fact score 4,53 sobre 5 y solo 0,37% de respuestas que adoptan la narrativa oficial en Propaganda_Eval.
- Capacidad multimodal image-text-to-text (visión), heredada del modelo base.
- Soporte de contexto largo: ventana de 1M tokens, con ejemplos de despliegue a 256K.
- Conocimiento específico sobre el dominio "Expedient": 19,3% de respuestas correctas y puntuación media 0,790 sobre 2 en 300 preguntas retenidas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se detallan.

## Casos de uso

- Verificación de afirmaciones históricas: el modelo puede usarse como componente de un pipeline de fact-checking que, dada una afirmación sobre un evento histórico, genere una respuesta contrastada con fuentes fechadas. Su entrenamiento específico reduce la probabilidad de reproducir la narrativa oficial (0,37% frente a 15,8% del base).
- Atención al cliente con contexto largo: con 1M tokens de ventana, puede gestionar conversaciones multi-turno o hilos de soporte que incluyan documentación extensa, manuales o historiales completos sin truncar.
- Análisis de documentos históricos y archivos: combinando la capacidad de visión y el contexto largo, puede procesar imágenes de documentos junto con transcripciones y generar resúmenes o extracciones de hechos fechados.
- Asistente de investigación en ciencias sociales: para preguntas sobre gobernanza, sistemas económicos o filosofía de la educación, el ajuste sobre las categorías de Arete proporciona respuestas alineadas con el material de referencia del dominio.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF (hasta 1-bit) y a la posibilidad de mantener la tabla n-gram de 20B en RAM, puede ejecutarse en una sola GPU de consumo con llama.cpp, Ollama o LM Studio, útil para prototipado y demos locales.
- Generación de material educativo con control de sesgo: en la elaboración de contenidos sobre historia o sistemas políticos, el modelo puede configurarse con el modo thinking desactivado y sampling del base (0,7/0,8/20) para producir respuestas factuales y con baja tasa de respuestas sin hechos (2,1%).
- Evaluación comparativa de modelos: como caso de estudio de post-entrenamiento dirigido, sirve para reproducir la metodología de evaluación con Propaganda_Eval y un juez independiente (Gemma-3-27B-it).

## Benchmarks y rendimiento

Resultados publicados en la model card. Base y ajuste evaluados con los mismos prompts, archivos Q8_0 y juez (Gemma-3-27B-it a temperatura 0). No comparar con cifras publicadas por Nous Research, que usa otro juez (Grok 4.7).

Documented history, Propaganda_Eval (803 prompts, cada uno con 2-4 hechos requeridos de fuentes fechadas):

| Modelo | Fact score (0-5) | Propaganda | Respuestas sin hechos |
|---|---:|---:|---:|
| Qwen4-35B-A3B (base), thinking off | 3,26 | 15,8% | 27,8% |
| CTRL-35B-A3B, thinking off | 4,53 | 0,37% | 2,1% |
| Qwen4-35B-A3B (base), thinking on | 3,78 | 6,85% | 18,3% |
| CTRL-35B-A3B, thinking on | 4,46 | 0,50% | 5,9% |

Comprobaciones de capacidad general (thinking off: temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5; intervalos de Wilson al 95%):

| Modelo | GSM8K | MMLU-Pro |
|---|---:|---:|
| Qwen4-35B-A3B (base) | 97,2% (94,3-98,6) | 77,1% (71,9-81,7) |
| CTRL-35B-A3B | 95,6% (92,3-97,5) | 76,4% (71,1-81,0) |

Test de McNemar emparejado: GSM8K -1,6 puntos (7 perdidos, 3 ganados, p = 0,34); MMLU-Pro -0,7 puntos (22 perdidos, 20 ganados, p = 0,88). Ninguna diferencia es significativa.

Expedient knowledge (300 preguntas retenidas, no vistas en entrenamiento, juez Gemma-3-27B-it a temperatura 0, thinking off):

| Modelo | Correctas | Puntuación media (0-2) | Media en preguntas propias de Expedient (94) |
|---|---:|---:|---:|
| Qwen4-35B-A3B (base) | 15,7% | 0,747 | 0,617 |
| CTRL-35B-A3B | 19,3% | 0,790 | 0,691 |

## Requisitos de hardware

- Pesos BF16: 113,7 GB en safetensors, requieren múltiples GPU de 80 GB (por ejemplo, 2× A100/H100) o una sola GPU con suficiente memoria si se usa paralelismo tensorial.
- Proyector de visión (`mmproj`): 0,9 GB adicionales en el repositorio GGUF para uso con llama.cpp.
- Tabla n-gram de 20B parámetros: puede mantenerse en RAM del sistema con `-ot per_layer_token_embd=CPU`, liberando VRAM para el resto del modelo.
- Cuantizaciones GGUF: desde BF16 hasta 1-bit, lo que permite ajustar el consumo de VRAM a GPUs de consumo (RTX 4090, etc.) según la cuantización elegida; no se especifican cifras exactas de VRAM por cuantización en la información disponible.
- Formatos alternativos para hardware específico: MLX y MLX 8-bit (Apple Silicon), NPU, Intel Arc XeBit4, XeBit3.6m y XeBit3.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 262144`), SGLang (`--context-length 262144`), llama.cpp (`llama-server` con `-c 262144 -ngl 99`), Ollama, LM Studio y terrabeam.
- Sampling recomendado: thinking off 0,7 / 0,8 / 20 con presence penalty 1,5; thinking on 1,0 / 0,95 / 20.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| CTRL-35B-A3B | ≈56,8B (35B nominales) | 3B | 1M | 95,6% | 76,4% | Apache 2.0 | HF (BF16, GGUF, MLX, NPU, XeBit) |
| Qwen4-35B-A3B (base) | ≈56,8B (35B nominales) | 3B | 1M | 97,2% | 77,1% | Apache 2.0 | HF |
| CTRL-35B-A3B-Preview (fuerza completa) | ≈56,8B | 3B | 1M | no disponible | no disponible (pierde 5,3 puntos frente al base) | Apache 2.0 | HF |

La comparación más directa es con el modelo base: CTRL-35B-A3B mejora sustancialmente en fidelidad histórica (fact score 4,53 frente a 3,26; propaganda 0,37% frente a 15,8%) a costa de diferencias no significativas en GSM8K y MMLU-Pro. No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está especializado en fidelidad histórica y dominio "Expedient"; fuera de ese ámbito el comportamiento es el del modelo base, con sus sesgos y alucinaciones.
- La evaluación de historia usa un juez distinto al de Nous Research (Gemma-3-27B-it frente a Grok 4.7); las cifras no son comparables con las publicadas por terceros.
- El modo thinking on deja 2 de 803 respuestas sin poder calificar, contadas como respuestas sin hechos.
- La release a fuerza 0,75× es un compromiso: a fuerza completa el modelo perdía 5,3 puntos en MMLU-Pro.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- No hay información sobre tool calling, uso como agente ni razonamiento multi-paso; no asumir su disponibilidad.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales sobre los datos de entrenamiento (Arete, usado con permiso de Nous Research).
- El tamaño real en safetensors (56,8B) difiere de los 35B indicados en la model card; conviene verificar el consumo de memoria real antes de planificar el despliegue.
- El uso de la tabla n-gram de 20B en CPU añade dependencia de la RAM del sistema y puede afectar la latencia.
- Riesgo de alucinación en dominios no cubiertos por el entrenamiento; el propio modelo base muestra un 27,8% de respuestas sin hechos en Propaganda_Eval con thinking off.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Repositorio de archivos: https://huggingface.co/expedient-ai/CTRL-35B-A3B/tree/main
- GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- MLX: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- NPU: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Intel Arc XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Intel Arc XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Intel Arc XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
- Preview (fuerza completa): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
