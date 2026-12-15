# adrianrob/qwen3-200m-adamw

## Resumen

Qwen3-200M (AdamW, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 232 millones de parámetros de la familia Qwen3, publicado por el usuario adrianrob. Se trata de un checkpoint de preentrenamiento a escala de investigación, entrenado con el optimizador AdamW (`mcore_adam`) durante 80 tokens por parámetro sobre el corpus FineWeb-Edu 350BT, con una longitud de secuencia de 512 y un schedule WSD con un 30 % de fracción de decaimiento.

El modelo no es una versión instruct ni un lanzamiento oficial de Alibaba; es un experimento reproducible de entrenamiento publicado como checkpoint crudo de Megatron-LM / `llama-train`. Su interés radica en servir como referencia de bajo coste para estudiar dinámicas de entrenamiento (AdamW frente a otros optimizadores), validar pipelines de Megatron-LM y disponer de una línea base pequeña de la arquitectura Qwen3 para ablaciones.

Al estar en fase de preentrenamiento y no haber sido ajustado por instrucciones, su uso en producción es limitado: funciona como modelo de continuación de texto y como base para fine-tuning, no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (checkpoint Megatron-LM / `llama-train`) |
| Parametros totales | 232.430.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM; incluye `optimizer.pt`, `training_state.json`, `rng_state_rank*.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante densa de ~200 M de parámetros. El checkpoint se generó con Megatron-LM (vía `llama-train`) y se distribuye en formato crudo, con pesos en `model.safetensors`, estado del optimizador (`optimizer.pt`), estado de entrenamiento y estados RNG por rango. El tokenizador incluido es `HuggingFaceTB/cosmo2-tokenizer`.

El entrenamiento emplea el optimizador AdamW (`mcore_adam`) durante 80 tokens por parámetro sobre FineWeb-Edu 350BT, con `sequence_length=512` y un schedule de learning rate WSD (warmup-stable-decay) con un 30 % de fracción de decaimiento. No se indica en la información disponible el número exacto de tokens totales, la composición detallada del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint de preentrenamiento, no se documenta ningún ajuste posterior.

## Capacidades

- Generación de texto por continuación de secuencia (modelo de lenguaje causal).
- Razonamiento básico y modelado de lenguaje a pequeña escala (200 M de parámetros).
- Capacidad multilingüe: no disponible (no se documenta; el corpus FineWeb-Edu es predominantemente en inglés).
- Tool calling / function calling: no disponible (no es un modelo instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso como base para fine-tuning supervisado o experimentos de investigación.

## Casos de uso

- Investigación de optimizadores: comparar AdamW frente a otros optimizadores (por ejemplo, Muon o Lion) en un presupuesto de 80 TPP sobre FineWeb-Edu, usando este checkpoint como referencia reproducible.
- Validación de pipelines de Megatron-LM: servir como prueba de humo para verificar la carga de checkpoints crudos, la conversión a formato Hugging Face y la reproducibilidad de estados RNG.
- Ablaciones de schedule de learning rate: estudiar el efecto de la fracción de decaimiento WSD (30 % en este caso) en la pérdida de validación de FineWeb-Edu.
- Fine-tuning ligero en dominios concretos: al ser un modelo de 232 M de parámetros, cabe en una GPU de consumo y permite ajustes supervisados rápidos para tareas de clasificación o generación acotada.
- Línea base para destilación: usar el modelo como estudiante o profesor en experimentos de destilación de conocimiento a escalas pequeñas.
- Evaluación de benchmarks de razonamiento: reproducir las métricas MARS-M (two-shot macro accuracy, normalized accuracy, mean choice NLL) como referencia en estudios comparativos de modelos pequeños.
- Generación de texto de bajo coste en entornos con recursos limitados: continuación de texto o prototipado de pipelines de generación con una ventana de 512 tokens.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 2.7351 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 47.12 % |
| MARS-M 6-Task Normalized Accuracy | 52.85 % |
| MARS-M 8-Task Mean Choice NLL | 4.7646 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,5 GB para los pesos (232 M de parámetros), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB en una GPU de consumo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,25 GB para los pesos; en 4 bits, aproximadamente 0,12 GB (no se documentan cuantizaciones publicadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4090, A100, H100 y similares. En CPU también es viable para inferencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: el checkpoint está en formato crudo Megatron-LM, por lo que requiere conversión previa a formato Hugging Face (safetensors estándar) antes de usar con vLLM, llama.cpp, Ollama o TGI. La información disponible no documenta scripts de conversión ni configuraciones de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adrianrob/qwen3-200m-adamw | 232 M | 512 | Apache 2.0 | Hugging Face (checkpoint crudo Megatron-LM) |
| Qwen3-0.6B (oficial) | ~600 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoría (modelos de lenguaje densos de menos de 1.000 M de parámetros con licencia permisiva). No se dispone de datos de rendimiento comparables en la información proporcionada, por lo que no se incluyen métricas cruzadas.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo instruct: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Ventana de contexto de 512 tokens, insuficiente para la mayoría de aplicaciones conversacionales o de análisis de documentos largos.
- Riesgo elevado de alucinación y de generación incoherente por su tamaño reducido (232 M de parámetros).
- Sesgos conocidos: no documentados; el corpus FineWeb-Edu es predominantemente en inglés y de temática educativa, lo que sesga el dominio y el idioma.
- Idiomas soportados: no disponible; no se garantiza un rendimiento aceptable fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y como checkpoint crudo.
- El repositorio incluye `optimizer.pt`, `training_state.json` y `rng_state_rank*.json`, lo que aumenta el tamaño del repo a 3,3 GB; para inferencia solo es necesario `model.safetensors` y la configuración.
- Requiere conversión desde el formato crudo Megatron-LM antes de integrarse en frameworks estándar; no se documentan scripts de conversión en la información disponible.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta la comparación con modelos similares.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-adamw
- Tokenizador referenciado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
