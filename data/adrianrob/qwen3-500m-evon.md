# adrianrob/qwen3-500m-evon

## Resumen

Qwen3-500M (EVON — Unwhitened Prior) es un modelo de lenguaje de 522,3 millones de parámetros desarrollado por el usuario adrianrob, consistente en un checkpoint de la arquitectura Qwen3 preentrenado con el método EVON en su variante de prior sin blanqueo. El entrenamiento se realizó sobre el corpus FineWeb-Edu 350BT durante 80 tokens por parámetro, con una longitud de secuencia de 512 y un schedule WSD con un 30 % de fracción de decaimiento.

El modelo se distribuye como checkpoint crudo de Megatron-LM/EVON e incluye el estado posterior completo de EVON en `optimizer.pt`, lo que permite aplicar muestreo posterior mediante Bayesian Model Averaging (BMA). Es relevante en el contexto de investigación sobre entrenamiento bayesiano de modelos de lenguaje, ya que compara el efecto de aplicar la tracción del prior fuera del blanqueo de Newton-Schulz frente a la variante base con el prior dentro.

El tokenizador incluido es `HuggingFaceTB/cosmo2-tokenizer`. El repositorio ocupa 23,7 GB, lo que refleja la inclusión del estado del optimizador además de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parametros totales | 522.260.992 (522,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con sequence_length=512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM/EVON; incluye `optimizer.pt`, `training_state.json`, `rng_state_rank*.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración de 522,3M de parámetros, implementada en Megatron-LM. El preentrenamiento emplea EVON en la variante de prior sin blanqueo (`--evon_split_prior_whiten`), que aplica la tracción del prior BLR fuera del blanqueo de Newton-Schulz. Los hiperparámetros registrados son `evon_adam`, `total_batch_size=4096`, `evon_split_prior_whiten`, `samebatch4+declrcov`, `wd=1.5e-8`, `ess=4.0e10`, `lr_cov=7.2e-4` y `hess_init=2.5e-6`.

El entrenamiento se llevó a cabo sobre FineWeb-Edu 350BT con 80 tokens por parámetro, longitud de secuencia de 512 y un schedule WSD con un 30 % de fracción de decaimiento. El checkpoint incluye el estado posterior completo de EVON en `optimizer.pt`, que contiene la covarianza posterior aprendida y el estado del precondicionador, habilitando el muestreo posterior para BMA.

## Capacidades

- Generación de texto en inglés (corpus FineWeb-Edu, orientado a contenido educativo).
- Razonamiento y respuesta a preguntas evaluados mediante tareas MARS-M (two-shot y normalizado).
- Capacidad de muestreo posterior mediante Bayesian Model Averaging (BMA) usando el estado en `optimizer.pt`.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre entrenamiento bayesiano de LLM: el checkpoint permite reproducir y analizar el efecto de aplicar el prior fuera del blanqueo de Newton-Schulz comparándolo con la variante base (`adrianrob/qwen3-500m-evon-base`).
- Evaluación de BMA en modelos pequeños: el estado posterior en `optimizer.pt` permite realizar muestreo posterior y medir ganancias de calibración (por ejemplo, la mejora de `-0.000781` nats en validación de FineWeb-Edu con BMA@128 y `T* = 1.1229`).
- Experimentos de escalado de tokens por parámetro: al estar entrenado a 80 TPP con schedule WSD, sirve como punto de referencia para estudiar curvas de aprendizaje y decaimiento.
- Fine-tuning sobre dominios educativos: al partir de FineWeb-Edu, es adecuado como base para tareas de generación de contenido didáctico o respuesta a preguntas educativas.
- Benchmarking de métodos de optimización: permite comparar AdamW frente a EVON en métricas como MARS-M two-shot macro accuracy (`52,46 %` con pesos medios y `52,44 %` con BMA@128).
- Docencia y divulgación: el tamaño de 522,3M y la licencia Apache 2.0 facilitan su uso en entornos académicos para ilustrar inferencia bayesiana en redes neuronales.

## Benchmarks y rendimiento

| Metrica | Pesos medios | EVON BMA@128 calibrado (`T* = 1.1229`) |
|---|---:|---:|
| FineWeb-Edu Validation Loss (T80, eval BMA 1-GPU; 16-GPU registrado `2.5383`) | `2.5388` | `2.5380` (`-0.000781` nats) |
| MARS-M 8-Task Two-Shot Macro Accuracy | `52.46%` | `52.44%` (`+0.50%` vs 500M AdamW) |
| MARS-M 6-Task Normalized Accuracy | `59.67%` | `59.61%` (`+0.06%` vs 500M AdamW) |
| MARS-M 8-Task Mean Choice NLL | `4.0370` | `4.0348` (`-0.0023` ganancia BMA; `-0.1018` vs 500M AdamW) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 522,3M de parámetros, en fp16 serían aproximadamente 1,05 GB de pesos, y en cuantización de 8 bits unos 0,52 GB, sin contar el estado del optimizador.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3090 o RTX 4090) podría alojar los pesos en fp16.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 522,3M; no se especifica en la información disponible.
- Opciones de despliegue: el checkpoint es crudo de Megatron-LM/EVON, por lo que requiere conversión para usarse con vLLM, llama.cpp, Ollama o TGI; no se documentan scripts de conversión en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| adrianrob/qwen3-500m-evon (este) | 522,3M | no disponible (seq. entrenamiento 512) | FineWeb-Edu val loss 2.5388 (pesos medios) / 2.5380 (BMA@128); MARS-M 8-task macro 52,46 % | apache-2.0 | Hugging Face |
| adrianrob/qwen3-500m-evon-base | 522,3M (misma arquitectura) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen3 500M AdamW (referencia citada en la model card) | 500M | no disponible | MARS-M 8-task macro `+0.50 %` inferior; NLL `-0.1018` inferior | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el corpus FineWeb-Edu puede heredar sesgos de contenido web filtrado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 522,3M entrenado a 80 TPP, es previsible un riesgo elevado en tareas abiertas.
- Limitaciones de contexto o idioma: entrenado con `sequence_length=512`; no se documentan capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint crudo requiere conversión para despliegue estándar.
- Caveats para producción: el repositorio incluye `optimizer.pt` y estados de entrenamiento (23,7 GB), lo que incrementa el tamaño de descarga; no se documentan scripts de conversión a formatos de inferencia; el modelo está orientado a investigación en métodos bayesianos más que a despliegue directo.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-evon
- Checkpoint base EVON: https://huggingface.co/adrianrob/qwen3-500m-evon-base
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
