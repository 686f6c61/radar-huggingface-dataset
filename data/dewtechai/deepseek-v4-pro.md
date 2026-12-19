# DewTechAI/DeepSeek-V4-Pro

## Resumen

DeepSeek-V4-Pro es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de la serie DeepSeek-V4, publicado como vista previa en el repositorio de Hugging Face `DewTechAI/DeepSeek-V4-Pro`. Según la model card, cuenta con 1,6 billones de parámetros totales y 49.000 millones activados por token, y soporta una longitud de contexto de un millón de tokens. El modelo está orientado a razonamiento complejo, generación de código, matemáticas y tareas agénticas de múltiples pasos.

La arquitectura introduce dos innovaciones principales: un mecanismo de atención híbrido que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), que según el autor reduce el coste de inferencia en contexto de 1M tokens al 27 % de los FLOPs por token y al 10 % de la caché KV respecto a DeepSeek-V3.2; y Manifold-Constrained Hyper-Connections (mHC) para mejorar la estabilidad de las conexiones residuales. El entrenamiento se realizó sobre más de 32 billones de tokens, con un pipeline de post-entrenamiento en dos fases que combina SFT, RL con GRPO y destilación on-policy.

Su relevancia radica en que, según la model card, la variante de máximo esfuerzo de razonamiento (DeepSeek-V4-Pro-Max) se posiciona como el mejor modelo open source disponible en el momento de la publicación, con resultados de referencia en código y una brecha reducida frente a modelos cerrados en razonamiento y tareas agénticas. No obstante, el repositorio consultado no incluye licencia, idiomas ni pipeline declarados, y el recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida CSA + HCA y Manifold-Constrained Hyper-Connections (mHC) |
| Parametros totales | 1,6 T (según model card; recuento no verificado) |
| Parametros activos | 49 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); etiqueta `8-bit` en el repositorio |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 864,7 GB |
| Modos de razonamiento | Non-think, Think High y Think Max (este último con prompt de sistema especial) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 1,6 T de parámetros totales y 49 B activados por token. La atención híbrida combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA) para mejorar la eficiencia en contextos largos; en el ajuste de 1M tokens, el autor reporta un 27 % de los FLOPs de inferencia por token y un 10 % de la caché KV en comparación con DeepSeek-V3.2. Las Manifold-Constrained Hyper-Connections (mHC) refuerzan las conexiones residuales convencionales para estabilizar la propagación de señal entre capas sin perder expresividad. El optimizador empleado es Muon, que según la model card acelera la convergencia y mejora la estabilidad del entrenamiento.

El preentrenamiento se realizó sobre más de 32 billones de tokens diversos y de alta calidad. El post-entrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y después se consolida un único modelo mediante destilación on-policy, integrando las capacidades de los distintos dominios. La model card menciona etiquetas think para los modos de razonamiento Think High y Think Max, con un formato de respuesta que incluye un bloque de razonamiento y un resumen final.

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo: Non-think (respuestas rápidas), Think High (análisis lógico consciente) y Think Max (máximo esfuerzo de razonamiento con prompt de sistema específico).
- Generación de código: la model card reporta resultados destacados en HumanEval (76,8 Pass@1 en la versión base) y BigCodeBench (59,2 Pass@1).
- Matemáticas: GSM8K (92,6 EM), MATH (64,5 EM), MGSM (84,4 EM) y CMath (90,9 EM) en la versión base.
- Conocimiento del mundo: MMLU (90,1 EM), MMLU-Pro (73,5 EM), C-Eval (93,1 EM) y SuperGPQA (53,9 EM) en la versión base.
- Contexto largo: LongBench-V2 con 51,5 EM en la versión base, gracias a la ventana de 1M tokens.
- Capacidades multilingües: la model card incluye MMMLU (90,3 EM) y MGSM, pero no detalla la lista de idiomas soportados.
- Tareas agénticas y de múltiples pasos: la model card indica que DeepSeek-V4-Pro-Max reduce la brecha con modelos cerrados en razonamiento y tareas agénticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios de código completos: con una ventana de 1M tokens, el modelo puede ingerir bases de código extensas y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin truncar el contexto.
- Generación de código en producción: los resultados en HumanEval y BigCodeBench indican que puede integrarse en pipelines de generación y revisión de código, aunque el soporte de tool calling no está confirmado en la información disponible.
- Razonamiento matemático y resolución de problemas: los modos Think High y Think Max permiten ajustar el esfuerzo de razonamiento según la complejidad, útil en plataformas educativas o de análisis financiero.
- Atención al cliente con historial largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con contexto extenso de cliente, aunque no se ha confirmado el soporte multilingüe ni de function calling.
- Procesamiento de documentos largos: análisis de contratos, informes o expedientes que superan los cientos de miles de tokens, con la reducción de caché KV reportada por el autor.
- Agentes autónomos de múltiples pasos: la model card destaca el rendimiento en tareas agénticas de DeepSeek-V4-Pro-Max, adecuado para planificación y ejecución de flujos complejos.
- Evaluación comparativa de modelos: como referencia open source de 1,6 T de parámetros para benchmarking en investigación.

## Benchmarks y rendimiento

Resultados de la versión base (model card):

| Benchmark (métrica) | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---:|---:|---:|
| Parámetros activos | 37 B | 13 B | 49 B |
| Parámetros totales | 671 B | 284 B | 1,6 T |
| AGIEval (EM, 0-shot) | 80,1 | 82,6 | 83,1 |
| MMLU (EM, 5-shot) | 87,8 | 88,7 | 90,1 |
| MMLU-Redux (EM, 5-shot) | 87,5 | 89,4 | 90,8 |
| MMLU-Pro (EM, 5-shot) | 65,5 | 68,3 | 73,5 |
| MMMLU (EM, 5-shot) | 87,9 | 88,8 | 90,3 |
| C-Eval (EM, 5-shot) | 90,4 | 92,1 | 93,1 |
| CMMLU (EM, 5-shot) | 88,9 | 90,4 | 90,8 |
| MultiLoKo (EM, 5-shot) | 38,7 | 42,2 | 51,1 |
| Simple-QA verified (EM, 25-shot) | 28,3 | 30,1 | 55,2 |
| SuperGPQA (EM, 5-shot) | 45,0 | 46,5 | 53,9 |
| FACTS Parametric (EM, 25-shot) | 27,1 | 33,9 | 62,6 |
| TriviaQA (EM, 5-shot) | 83,3 | 82,8 | 85,6 |
| BBH (EM, 3-shot) | 87,6 | 86,9 | 87,5 |
| DROP (F1, 1-shot) | 88,2 | 88,6 | 88,7 |
| HellaSwag (EM, 0-shot) | 86,4 | 85,7 | 88,0 |
| WinoGrande (EM, 0-shot) | 78,9 | 79,5 | 81,5 |
| CLUEWSC (EM, 5-shot) | 83,5 | 82,2 | 85,2 |
| BigCodeBench (Pass@1, 3-shot) | 63,9 | 56,8 | 59,2 |
| HumanEval (Pass@1, 0-shot) | 62,8 | 69,5 | 76,8 |
| GSM8K (EM, 8-shot) | 91,1 | 90,8 | 92,6 |
| MATH (EM, 4-shot) | 60,5 | 57,4 | 64,5 |
| MGSM (EM, 8-shot) | 81,3 | 85,7 | 84,4 |
| CMath (EM, 3-shot) | 92,6 | 93,6 | 90,9 |
| LongBench-V2 (EM, 1-shot) | 40,2 | 44,7 | 51,5 |

La model card anuncia una comparativa de DeepSeek-V4-Pro-Max frente a modelos frontera (Opus-4.6 Max, GPT-5.4 xHigh, Gemini-3.1-Pro High, K2.6 Thinking y GLM-5.1 Thinking), pero la tabla aparece truncada en la información proporcionada, por lo que no se incluyen cifras de esa comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 864,7 GB en pesos FP4 + FP8 mixto; el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio, es improbable que quepa en una GPU de consumo individual, pero no hay datos confirmados.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible. La model card indica que en contexto de 1M tokens el modelo requiere el 27 % de los FLOPs de inferencia por token y el 10 % de la caché KV respecto a DeepSeek-V3.2.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| DeepSeek-V4-Pro | 1,6 T | 49 B | 1M | No disponible | Hugging Face (repo `DewTechAI/DeepSeek-V4-Pro`); la model card enlaza `deepseek-ai/DeepSeek-V4-Pro` |
| DeepSeek-V4-Flash | 284 B | 13 B | 1M | No disponible | Hugging Face y ModelScope |
| DeepSeek-V3.2-Base | 671 B | 37 B | No disponible | No disponible | Referenciado en la model card |
| DeepSeek-V4-Pro-Base | 1,6 T | 49 B | 1M | No disponible | Hugging Face y ModelScope |

En los benchmarks de la versión base, DeepSeek-V4-Pro-Base supera a DeepSeek-V4-Flash-Base y a DeepSeek-V3.2-Base en la mayoría de tareas de conocimiento, código y contexto largo, con excepciones como BigCodeBench (63,9 de V3.2 frente a 59,2 de V4-Pro) y CMath (93,6 de V4-Flash frente a 90,9 de V4-Pro). La comparativa frente a modelos frontera cerrados aparece truncada en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio consultado: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de los benchmarks reportados.
- El recuento de parámetros no está verificado y el tamaño del repositorio (864,7 GB) no debe usarse para inferir requisitos de VRAM.
- La model card corresponde a una vista previa de la serie DeepSeek-V4; el comportamiento en producción puede cambiar en versiones posteriores.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; como en cualquier modelo de lenguaje, existe riesgo en tareas de conocimiento factual.
- La comparativa de DeepSeek-V4-Pro-Max frente a modelos frontera está truncada, por lo que las afirmaciones de liderazgo open source no se pueden verificar con los datos disponibles.
- El repositorio consultado (`DewTechAI/DeepSeek-V4-Pro`) tiene 0 descargas y 1 like, y no declara pipeline; la model card enlaza al repositorio oficial `deepseek-ai/DeepSeek-V4-Pro`, por lo que conviene verificar la procedencia antes de usarlo.
- No se ha confirmado soporte de tool calling, visión ni audio.

## Enlaces

- Repositorio consultado: https://huggingface.co/DewTechAI/DeepSeek-V4-Pro
- DeepSeek-V4-Pro (oficial, enlazado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- DeepSeek-V4-Pro en ModelScope: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro
- DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- DeepSeek-V4-Pro-Base en ModelScope: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro-Base
- DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- DeepSeek-V4-Flash en ModelScope: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- DeepSeek-V4-Flash-Base en ModelScope: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-Base
