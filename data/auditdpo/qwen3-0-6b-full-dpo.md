# auditdpo/qwen3-0.6b-full-dpo

## Resumen

`auditdpo/qwen3-0.6b-full-dpo` es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) construido sobre el modelo Qwen3-0.6B de Alibaba, partiendo del checkpoint SFT `auditdpo/qwen3-0.6b-sft`. Lo desarrolla el usuario `auditdpo` en el contexto del repositorio `audit_dpo` de GitHub, un proyecto de investigacion orientado a auditar el comportamiento de modelos de lenguaje tras el ajuste por preferencias. El modelo resuelve un problema concreto: proporcionar un punto de comparacion reproducible (semilla 42, hiperparametros documentados) para estudiar como el DPO afecta a la longitud de las respuestas, la verbosidad y la precision de recompensa.

Se trata de un transformer decoder-only denso de 596.049.920 parametros, con licencia Apache 2.0 y pesos en formato safetensors. Su relevancia es fundamentalmente metodologica: no compite en capacidad bruta con modelos frontier, sino que sirve como artefacto de investigacion para analizar sesgos inducidos por DPO, como el aumento de verbosidad o el llamado "length bias". La model card reporta metricas de validacion detalladas (perdida DPO, precision de recompensa, perplexity de las respuestas elegidas) que lo hacen util para reproducir experimentos de alineamiento a pequena escala.

El modelo se publico a finales de noviembre de 2026 y cuenta con un volumen de descargas muy reducido (44), lo que refleja su naturaleza de artefacto de investigacion mas que de modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos. Sobre ese checkpoint base se aplico primero un ajuste supervisado (SFT) que produjo `auditdpo/qwen3-0.6b-sft` (commit `1107438...`), y posteriormente un entrenamiento DPO completo sobre el dataset `auditdpo/train` en su variante `full_dpo` (commit `170c3d0...`), con 60.679 pares de preferencia.

Los hiperparametros de entrenamiento estan documentados de forma explicita: beta 0.01, learning rate 8e-07, batch efectivo de 128 y semilla 42. Las metricas de validacion reportadas son: perdida DPO media de entrenamiento 0.623135, perdida DPO de validacion 0.600965, precision de recompensa de validacion 0.6775, precision normalizada por longitud 0.67, perplexity de las respuestas elegidas 4.117518, tasa de descarte de respuestas elegidas 0.8015 y una brecha de precision por verbosidad de 0.093717. Esta ultima metrica es especialmente relevante en el contexto de auditoria: cuantifica en que medida el modelo tiende a preferir respuestas mas largas independientemente de su calidad, un sesgo clasico del DPO. No se documenta en la informacion disponible el numero de tokens de entrenamiento del SFT previo ni la composicion del dataset de preferencias.

## Capacidades

- Generacion de texto autoregresiva en la linea de Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, heredado del SFT previo.
- Generacion de codigo y matematicas a nivel de modelo pequeno (no se aportan benchmarks que lo confirmen).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking (etiquetas think): no documentado en la model card de este checkpoint; depende de la configuracion heredada de Qwen3-0.6B.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Investigacion sobre sesgo de longitud en DPO: el checkpoint permite reproducir el experimento con semilla 42 y comparar la brecha de precision por verbosidad (0.093717) frente a otros checkpoints del mismo proyecto. Es su uso principal y el unico claramente respaldado por la documentacion.
- Auditoria de alineamiento a pequena escala: analizar como varian la precision de recompensa (0.6775) y la perplexity de las respuestas elegidas (4.117518) al cambiar beta, learning rate o composicion del dataset de preferencias.
- Baseline en experimentos de RLHF/DPO: servir como punto de partida controlado para comparar tecnicas alternativas (KTO, ORPO, IPO) sobre el mismo SFT, dado que los hiperparametros y commits estan fijados.
- Prototipado de bajo coste en local: con 596 millones de parametros, el modelo cabe en GPUs de consumo para pruebas de inferencia y validacion de pipelines antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: util para demos o pruebas de integracion donde no se requiere calidad de produccion pero si un modelo Apache 2.0 sin restricciones.
- Ensenanza y formacion: ilustrar el pipeline completo SFT + DPO con metricas de validacion publicadas y codigo de carga reproducible en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas del entrenamiento DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO media de entrenamiento | 0.623135 |
| Perdida DPO de validacion | 0.600965 |
| Precision de recompensa de validacion | 0.6775 |
| Precision normalizada por longitud | 0.67 |
| Perplexity de respuestas elegidas (validacion) | 4.117518 |
| Tasa de descarte de respuestas elegidas | 0.8015 |
| Brecha de precision por verbosidad | 0.093717 |
| Pares de entrenamiento | 60.679 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion tipica de 2-3 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4). Para entrenamiento DPO completo se requiere bastante mas, pero no se documenta en la informacion disponible.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con cuantizacion agresiva.
- Opciones de despliegue: transformers (documentado en la model card), llama.cpp y Ollama si se generan pesos GGUF (no publicados), vLLM y TGI compatibles con arquitectura Qwen3 (no verificados para este checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-0.6b-full-dpo | 596 M | no disponible | Apache 2.0 | Checkpoint DPO de investigacion con metricas de auditoria |
| Qwen/Qwen3-0.6B | 596 M | no disponible en esta ficha | Apache 2.0 | Modelo base oficial de Alibaba |
| auditdpo/qwen3-0.6b-sft | 596 M | no disponible | Apache 2.0 | Checkpoint SFT previo al DPO, mismo proyecto |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun su model card publica) | Apache 2.0 | Alternativa pequena de Hugging Face para comparacion de tamano |

La comparativa con modelos de la misma categoria (0,3-0,6 B) es limitada porque no hay benchmarks publicados para este checkpoint. La diferencia principal frente al Qwen3-0.6B original es el ajuste por preferencias y las metricas de auditoria documentadas.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion; su calidad de generacion no ha sido evaluada con benchmarks estandar.
- Sesgo de verbosidad: la brecha de precision por verbosidad de 0.093717 sugiere que el DPO puede haber reforzado respuestas mas largas independientemente de su calidad.
- Riesgo de alucinacion: inherente a un modelo de 0,6 B sin evaluacion externa; no se han publicado pruebas de fidelidad.
- Idiomas: no se documenta que idiomas cubre; no asumir multilingue sin validacion.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificar la configuracion del tokenizer y del modelo antes de usarlo con entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propios terminos (Apache 2.0 en la version 0.6B segun su publicacion); verificar la cadena de licencias.
- Sin garantias de soporte: autor unico, 44 descargas y sin likes; el mantenimiento no esta garantizado.
- La tasa de descarte de respuestas elegidas (0.8015) es alta y puede indicar problemas de calidad o de filtrado en el dataset de preferencias; conviene revisarlo antes de reutilizar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-full-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
