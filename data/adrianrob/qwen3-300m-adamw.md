# adrianrob/qwen3-300m-adamw

## Resumen

Qwen3-300M (AdamW, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 321 millones de parámetros de la familia Qwen3, publicado por el usuario adrianrob en Hugging Face. Se trata de un checkpoint de preentrenamiento a escala de investigación, entrenado con el optimizador AdamW (`mcore_adam`, `total_batch_size=2048`) durante 80 tokens por parámetro sobre el corpus FineWeb-Edu 350BT, con una longitud de secuencia de 512 tokens y un schedule WSD con un 30 % de fracción de decaimiento.

El modelo emplea la arquitectura transformer de Qwen3 y se distribuye como checkpoint crudo de Megatron-LM / `llama-train`, no como un modelo listo para inferencia conversacional: el repositorio contiene pesos en safetensors, estado del optimizador, estado de entrenamiento y estados RNG por rank. Su relevancia es fundamentalmente experimental: sirve como referencia reproducible para estudiar el efecto de AdamW frente a otros optimizadores en modelos pequeños de la familia Qwen3 y para validar pipelines de entrenamiento con Megatron-LM.

El repositorio tiene 31 descargas y 0 likes, ocupa 4,5 GB (incluyendo el estado del optimizador) y se publica bajo licencia Apache 2.0. No incluye pipeline declarado ni información sobre idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, checkpoint Megatron-LM / llama-train) |
| Parametros totales | 321.059.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM; incluye optimizer.pt, training_state.json y rng_state_rank*.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de Qwen3 con 321 millones de parámetros. El preentrenamiento se realizó con Megatron-LM usando el optimizador AdamW (`mcore_adam`) con `total_batch_size=2048` y una longitud de secuencia de 512 tokens. El presupuesto de entrenamiento fue de 80 tokens por parámetro (80 TPP) sobre el dataset FineWeb-Edu 350BT, con un schedule de learning rate WSD (warmup-stable-decay) y una fracción de decaimiento del 30 %.

El tokenizador incluido en el repositorio corresponde a `HuggingFaceTB/cosmo2-tokenizer`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación posteriores al preentrenamiento; se trata de un checkpoint base. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje (sin ajuste de instrucciones documentado).
- Razonamiento y conocimiento general evaluados mediante el benchmark MARS-M (8 tareas en configuración two-shot y 6 tareas normalizadas).
- Capacidad multilingüe: no documentada en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Investigación sobre optimizadores: el checkpoint permite reproducir y comparar el efecto de AdamW frente a otros optimizadores (por ejemplo, Muon o variantes de Adam) en modelos Qwen3 de ~300 M de parámetros entrenados con el mismo presupuesto de 80 TPP sobre FineWeb-Edu 350BT.
- Validación de pipelines de Megatron-LM: al incluir `training_state.json`, `optimizer.pt` y `rng_state_rank*.json`, el repositorio sirve para verificar la reanudación exacta de entrenamientos distribuidos y la consistencia de checkpoints entre nodos.
- Estudio de schedules de learning rate: el schedule WSD con 30 % de decaimiento permite analizar curvas de pérdida y estabilidad del entrenamiento en modelos pequeños con longitudes de secuencia de 512 tokens.
- Experimentos de scaling laws: con 321 M de parámetros y 80 TPP, el modelo es un punto de referencia útil para ajustar leyes de escalado en el régimen de modelos pequeños con datos de calidad educativa (FineWeb-Edu).
- Evaluación de benchmarks de razonamiento en modelos pequeños: los resultados MARS-M (48,67 % de precisión macro two-shot en 8 tareas) permiten situar el modelo como línea base en evaluaciones de razonamiento de baja escala.
- Fine-tuning posterior como punto de partida: al ser un checkpoint base con licencia Apache 2.0, puede servir como inicialización para tareas específicas de dominio o para experimentos de instrucción supervisada en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FineWeb-Edu Validation Loss (T80) | 2,6603 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 48,67 % |
| MARS-M 6-Task Normalized Accuracy | 55,86 % |
| MARS-M 8-Task Mean Choice NLL | 4,5318 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB en precisión completa (fp16/bf16, ~321 M de parámetros) y alrededor de 0,2-0,35 GB en cuantizaciones de 4-8 bits; los tipos de cuantización concretos no están documentados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp16; para entrenamiento o fine-tuning se recomienda una GPU con 8-16 GB (RTX 3060/4070 o superior) según el tamaño de batch y la longitud de secuencia (512 tokens).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: el repositorio contiene un checkpoint crudo de Megatron-LM, por lo que para usar vLLM, llama.cpp, Ollama o TGI sería necesario convertirlo primero a un formato compatible (por ejemplo, safetensors estándar de Hugging Face Transformers). No se documenta ninguna receta de conversión en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adrianrob/qwen3-300m-adamw | 321 M | 512 tokens (entrenamiento) | Apache 2.0 | Hugging Face (31 descargas) |
| Qwen3-0.6B (oficial) | ~600 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-360M | ~360 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoría (modelos base pequeños de ~300-600 M de parámetros). No se dispone de datos de rendimiento comparables en la información proporcionada para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Es un checkpoint base de preentrenamiento, no un modelo ajustado para instrucciones: no debe esperarse un comportamiento conversacional ni seguimiento de instrucciones sin fine-tuning posterior.
- La longitud de contexto de entrenamiento es de 512 tokens; no se documenta soporte para contextos más largos.
- No se documenta el uso de RLHF, DPO ni filtros de alineación, por lo que el riesgo de generar contenido sesgado o inapropiado es el propio de un modelo base entrenado sobre datos web filtrados (FineWeb-Edu).
- Riesgo de alucinación inherente a un modelo de 321 M de parámetros con 80 TPP: su capacidad de razonamiento y conocimiento factual es limitada, como reflejan los resultados MARS-M (48,67 % de precisión macro).
- El repositorio incluye el estado del optimizador (`optimizer.pt`) y estados RNG, lo que incrementa el tamaño del repo a 4,5 GB; no es necesario para inferencia y puede eliminarse tras la conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido evaluado para aplicaciones de producción ni se documentan garantías de robustez.
- No se documentan los idiomas soportados; el tokenizador `cosmo2-tokenizer` sugiere cobertura multilingüe, pero no hay confirmación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-adamw
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
