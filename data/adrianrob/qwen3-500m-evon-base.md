# adrianrob/qwen3-500m-evon-base

## Resumen

Qwen3-500M EVON Base es un modelo de lenguaje de tipo transformer denso de aproximadamente 522 millones de parámetros, publicado por el usuario adrianrob en Hugging Face. Se trata de un checkpoint de preentrenamiento (base, sin ajuste por instrucciones) derivado de la arquitectura Qwen3 y entrenado con Megatron-LM, empleando el optimizador experimental EVON (una variante de Adam con priors bayesianos y blanqueamiento Newton-Schulz de 5 pasos). El entrenamiento se realizó sobre FineWeb-Edu 350BT durante 80 tokens por parámetro, con longitud de secuencia de 512 y un schedule WSD con un 30 % de fracción de decaimiento.

Su relevancia no reside en el rendimiento bruto, sino en su carácter de artefacto de investigación: incluye el estado posterior completo de EVON en `optimizer.pt`, lo que permite realizar Bayesian Model Averaging (BMA) mediante muestreo de la posterior. El autor reporta mejoras marginales pero consistentes frente a referencias de 500M entrenadas con AdamW y Muon Polar en tareas de evaluación MARS-M y en pérdida de validación de FineWeb-Edu. Es, por tanto, un modelo pensado para estudiar métodos de optimización y cuantificación de incertidumbre, no para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, entrenado con Megatron-LM) |
| Parámetros totales | 522.260.992 (~522,3 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenamiento con `sequence_length=512`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (metadatos del Hub sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), checkpoint Megatron-LM/EVON con `optimizer.pt`, `training_state.json` y `rng_state_rank*.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración densa de ~522M parámetros, sin mezcla de expertos. El entrenamiento se llevó a cabo con Megatron-LM usando el optimizador EVON en su variante Base, que incorpora un prior BLR (regresión lineal bayesiana) dentro de un blanqueamiento Newton-Schulz de 5 pasos. Los hiperparámetros reportados por el autor son: `evon_adam`, `total_batch_size=4096`, configuración `samebatch4+declrcov`, `lr=0.03`, `wd=3.0e-7`, `ess=1.0e10` y `lr_cov=1.8e-4` (run `456866`).

El preentrenamiento consumió 80 tokens por parámetro sobre el corpus FineWeb-Edu 350BT, con secuencias de 512 tokens y un schedule de learning rate WSD con fracción de decaimiento del 30 %. El checkpoint incluye el estado posterior completo de EVON en `optimizer.pt` (covarianza y precondicionador aprendidos), lo que habilita el muestreo de la posterior para BMA. Existe una variante hermana, `adrianrob/qwen3-500m-evon`, con el prior sin blanquear (`--evon_split_prior_whiten`). El tokenizador incluido en `tokenizer/` corresponde a `HuggingFaceTB/cosmo2-tokenizer`.

## Capacidades

- Generación de texto en modo base (continuación de secuencia), sin ajuste por instrucciones ni formato de chat.
- Razonamiento y conocimiento general limitados por el tamaño (522M) y por el corpus de preentrenamiento (FineWeb-Edu, orientado a contenido educativo).
- Capacidad multilingüe no documentada; los metadatos del Hub no declaran idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- Capacidades multimodales (visión, audio): no disponibles.
- Habilidad diferencial: muestreo de la posterior EVON para BMA y evaluación de incertidumbre, gracias al estado incluido en `optimizer.pt`.

## Casos de uso

- Investigación en optimizadores bayesianos: usar el checkpoint y su estado posterior para reproducir BMA@128 con temperatura calibrada (`T* = 1.92`) y comparar la pérdida de validación frente al peso medio.
- Estudio de incertidumbre en modelos pequeños: muestrear múltiples pesos de la posterior EVON y medir la dispersión de predicciones en tareas de elección múltiple (MARS-M), útil para calibrar métodos de cuantificación de incertidumbre.
- Reproducción de experimentos de escalado de tokens por parámetro: el modelo está entrenado a 80 TPP sobre FineWeb-Edu 350BT, lo que permite comparar curvas de pérdida frente a checkpoints con otros TPP.
- Fine-tuning posterior como base educativa: al ser un modelo base de 522M con licencia Apache 2.0, puede ajustarse para tareas específicas de dominio con recursos modestos (una sola GPU consumer).
- Benchmark de métodos de entrenamiento: comparar directamente contra las referencias de 500M con AdamW y Muon Polar citadas por el autor en las métricas MARS-M.
- Prototipado de pipelines de evaluación de modelos base: servir como sujeto de pruebas para arneses de evaluación de NLL y accuracy en tareas de dos-shot, dado su tamaño manejable.
- Extracción de características o perplejidad de referencia en corpus educativos en inglés: el modelo está especializado en FineWeb-Edu, por lo que su pérdida de validación (2.5407 con pesos medios) sirve como línea base para detectar derivas de dominio.

## Benchmarks y rendimiento

| Métrica | Pesos medios | EVON BMA@128 calibrado (`T* = 1.92`) |
|---|---:|---:|
| Pérdida de validación FineWeb-Edu (T80) | 2,5407 | 2,5399 (−0,0008 nats) |
| MARS-M 8 tareas, accuracy macro two-shot | 52,54 % | 52,59 % (+0,65 % vs 500M AdamW) |
| MARS-M 6 tareas, accuracy normalizada | 60,87 % | 60,59 % (+1,32 % vs 500M AdamW; +1,21 % vs 500M Muon Polar) |
| MARS-M 8 tareas, NLL medio de elección | 4,0083 | 4,0081 (−0,1285 vs 500M AdamW) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,1 GB solo para pesos, más overhead de activaciones y KV cache (el contexto máximo no está documentado; con secuencias de 512 el overhead es reducido).
- VRAM estimada en cuantización de 8 bits: ~0,6 GB; en 4 bits: ~0,35 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090 24 GB) es sobrada para inferencia; para entrenamiento o fine-tuning completo se recomienda A100 40/80 GB o H100 por el estado del optimizador (`optimizer.pt` añade varios GB al repo, que ocupa 23,7 GB en total).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM en cuantización.
- Opciones de despliegue: el checkpoint es Megatron-LM/EVON crudo; para inferencia con `transformers` puede requerir conversión a formato Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Qwen3-500M EVON Base (este) | 522,3 M | no disponible (entrenado a 512) | Apache 2.0 | Base, con estado posterior EVON para BMA |
| Qwen3-500M EVON (variante sin blanquear) | ~500 M | no disponible | Apache 2.0 | Mismo entrenamiento con `--evon_split_prior_whiten` |
| Referencia 500M AdamW (citada por el autor) | ~500 M | no disponible | no disponible | Baseline de comparación en MARS-M y FineWeb-Edu |
| Referencia 500M Muon Polar (citada por el autor) | ~500 M | no disponible | no disponible | Baseline de comparación en MARS-M |

No se dispone de datos suficientes para comparar con modelos públicos de tamaño similar (por ejemplo, Qwen3 oficial de 0,6B o SmolLM2-360M) más allá de la categoría.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a prompts conversacionales ni sigue instrucciones de forma fiable.
- Riesgo elevado de alucinación y de errores factuales por su tamaño (522M) y por el corpus de preentrenamiento (FineWeb-Edu, centrado en contenido educativo en inglés).
- Idiomas soportados no declarados; el entrenamiento con FineWeb-Edu sugiere predominio del inglés, con rendimiento degradado en castellano y otros idiomas.
- Longitud de contexto máxima no documentada; el entrenamiento usó secuencias de 512, por lo que el rendimiento más allá de esa longitud no está garantizado.
- El checkpoint está en formato Megatron-LM/EVON crudo; puede requerir conversión para usarse con `transformers` u otros motores de inferencia estándar.
- El repo incluye `optimizer.pt` con el estado posterior (23,7 GB en total), lo que complica el despliegue si solo se necesitan los pesos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base no está pensado para producción sin fine-tuning y evaluación adicionales.
- Las mejoras reportadas frente a las referencias son marginales (décimas de punto porcentual o milésimas de nat); no deben interpretarse como una ventaja robusta sin replicación independiente.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-evon-base
- Variante sin blanquear del prior: https://huggingface.co/adrianrob/qwen3-500m-evon
- Tokenizador utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
