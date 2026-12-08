# adrianrob/qwen3-300m-adamw

## Resumen

Qwen3-300M (AdamW, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 321 millones de parámetros perteneciente a la familia Qwen3, publicado por el usuario adrianrob en Hugging Face. No se trata de un modelo oficial de Alibaba, sino de un checkpoint de investigación preentrenado desde cero con el framework Megatron-LM (a través del fork `evon-megatron`) empleando el optimizador AdamW y el dataset FineWeb-Edu 350BT. El objetivo del autor es aparentemente experimental: comparar el efecto de AdamW frente a otros optimizadores en el preentrenamiento de modelos pequeños de la familia Qwen3.

El modelo se ha entrenado durante 80 tokens por parámetro (TPP), es decir, aproximadamente 25.700 millones de tokens, con una longitud de secuencia de 512 y un scheduler WSD con un 30% de fracción de decaimiento. El repositorio contiene el checkpoint en formato nativo de Megatron-LM (`model.safetensors`, `optimizer.pt`, estados de entrenamiento y RNG) junto con el tokenizer de `HuggingFaceTB/cosmo2-tokenizer`, por lo que no es directamente cargable con `transformers` sin una conversión previa.

Su relevancia es limitada fuera del ámbito de la investigación: es un modelo de escala muy reducida, sin ajuste fino por instrucciones ni preferencias, y con una ventana de contexto efectiva de 512 tokens. Resulta útil como referencia para estudios de escalado, ablaciones de optimizadores y reproducibilidad de recetas de preentrenamiento, pero no está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), implementado en Megatron-LM |
| Parametros totales | 321.059.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo checkpoint nativo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM, no compatible directamente con `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración pequeña (decoder-only, atención causal estándar), pero el checkpoint se ha generado con Megatron-LM mediante el fork `evon-megatron`, no con el código oficial de Qwen. El entrenamiento emplea el optimizador AdamW (`mcore_adam`) con un `total_batch_size` de 2048 secuencias, longitud de secuencia 512 y una planificación de learning rate WSD (warmup-stable-decay) con fracción de decaimiento del 30%. El presupuesto total es de 80 tokens por parámetro, lo que equivale a unos 25.700 millones de tokens procesados.

Los datos de entrenamiento provienen exclusivamente de FineWeb-Edu 350BT, un corpus educativo filtrado de alta calidad, sin constancia de etapas posteriores de ajuste supervisado, RLHF o DPO. El tokenizer es `HuggingFaceTB/cosmo2-tokenizer`, no el tokenizer oficial de Qwen3, lo que condiciona la compatibilidad con herramientas y plantillas de chat del ecosistema Qwen. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa ni modos de razonamiento).

## Capacidades

- Generación de texto autoregresiva básica a partir de un prompt, con calidad limitada por el tamaño (321 M) y por la ausencia de ajuste por instrucciones.
- Capacidad de modelado de lenguaje medida en validación de FineWeb-Edu (loss 2,6603), útil como referencia de preentrenamiento.
- Razonamiento de sentido común y elección múltiple evaluados en el benchmark MARS-M (8 tareas en modo two-shot y 6 tareas en modo normalizado).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el corpus FineWeb-Edu es predominantemente inglés.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- No hay plantilla de chat ni formato de instrucciones definido.

## Casos de uso

- Ablaciones de optimizadores en investigación: sirve como punto de comparación reproducible (AdamW, 80 TPP) frente a otros checkpoints del mismo autor o de la comunidad para estudiar el impacto del optimizador en la pérdida de validación.
- Estudios de escalado de modelos pequeños: con 321 M de parámetros y una receta documentada (FineWeb-Edu 350BT, WSD), permite replicar curvas de escalado en entornos con pocos recursos.
- Evaluación de recetas de tokenización: al usar el tokenizer cosmo2 en lugar del oficial de Qwen3, facilita experimentos sobre el efecto del vocabulario en modelos de la misma familia.
- Generación de texto de bajo coste en prototipos: puede ejecutarse en CPU o en GPU de gama baja para pruebas de pipelines de inferencia sin requisitos de calidad altos.
- Base para ajuste fino supervisado: al ser un checkpoint de preentrenamiento con licencia Apache-2.0, puede servir de inicialización para tareas downstream específicas de dominio tras la conversión a `transformers`.
- Docencia y reproducibilidad: el repositorio incluye `optimizer.pt`, `training_state.json` y estados RNG, lo que permite reanudar o auditar el entrenamiento en cursos y talleres de Megatron-LM.
- Investigación sobre filtrado de datos: al entrenar solo con FineWeb-Edu, es útil para medir el efecto de corpus educativos filtrados frente a corpus web sin filtrar en modelos pequeños.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 2,6603 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 48,67% |
| MARS-M 6-Task Normalized Accuracy | 55,86% |
| MARS-M 8-Task Mean Choice NLL | 4,5318 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Tampoco se ofrecen comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,7 GB solo para pesos (321 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en fp32: aproximadamente 1,3 GB para pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp tras conversión a GGUF.
- GPU de datacenter (A100, H100) innecesarias para inferencia; solo tendrían sentido para reentrenar o hacer ajuste fino a mayor escala.
- Opciones de despliegue: el checkpoint es nativo de Megatron-LM y requiere conversión a formato Hugging Face antes de usarse con `transformers`, vLLM, TGI o llama.cpp. No se publican pesos GGUF ni scripts de conversión en el repositorio.
- Latencia y throughput: no disponibles; al no haber pesos en formatos estándar de inferencia, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adrianrob/qwen3-300m-adamw | 321 M | 512 | Apache-2.0 | Checkpoint Megatron-LM, sin formato `transformers` |
| Qwen3-0.6B (oficial) | 0,6 B | 32.768 (extensible) | Apache-2.0 | Pesos `transformers`, GGUF, vLLM, Ollama |
| SmolLM2-360M | 362 M | 8.192 | Apache-2.0 | Pesos `transformers`, GGUF, amplio soporte |
| Pythia-410M | 410 M | 2.048 | Apache-2.0 | Pesos `transformers`, usado en investigación |

La comparación con los modelos oficiales es desfavorable en contexto y en facilidad de despliegue: tanto Qwen3-0.6B como SmolLM2-360M ofrecen ventanas de contexto muy superiores y checkpoints listos para `transformers`. El valor diferencial de este modelo reside en su receta de entrenamiento documentada y en los estados de entrenamiento incluidos, no en su rendimiento bruto.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes.
- Ventana de contexto de solo 512 tokens, muy inferior a la de los modelos Qwen3 oficiales.
- Sesgos desconocidos: no se documenta análisis de sesgo; el corpus FineWeb-Edu está filtrado por calidad educativa, lo que puede introducir sesgos de dominio y de estilo.
- Riesgo elevado de alucinación y de texto incoherente por el tamaño reducido y la ausencia de RLHF/DPO.
- Idiomas: no se declaran; el entrenamiento en FineWeb-Edu sugiere un dominio casi exclusivo del inglés.
- Tokenizer distinto del oficial de Qwen3 (cosmo2), lo que rompe la compatibilidad con plantillas y herramientas del ecosistema Qwen.
- Formato de pesos no estándar: requiere conversión desde Megatron-LM antes de cualquier uso con `transformers`, vLLM o llama.cpp; no se proporcionan scripts de conversión.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y de evaluación de seguridad hace desaconsejable su uso en producción sin auditoría previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- El repositorio incluye `optimizer.pt` (4,5 GB en total), lo que infla el tamaño de descarga respecto al peso real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-adamw
- Framework de entrenamiento `evon-megatron`: https://github.com/team-approx-bayes/evon-megatron
- Tokenizer utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio Megatron-LM: https://github.com/NVIDIA/Megatron-LM
