# adrianrob/qwen3-100m-evon-base

## Resumen

Qwen3-100M (EVON Base) es un modelo de lenguaje de 107,8 millones de parámetros construido sobre la arquitectura Qwen3 y preentrenado por el desarrollador independiente adrianrob con el optimizador EVON Base, una variante bayesiana del optimizador Adam que incorpora un prior de razón señal-ruido (BLR) dentro de un blanqueamiento de Newton-Schulz de 5 pasos. El modelo se entrena sobre FineWeb-Edu 350BT durante 80 tokens por parámetro, lo que equivale a unos 8.600 millones de tokens vistos con una longitud de secuencia de 512.

Su interés no reside tanto en las capacidades del modelo en sí (es un modelo pequeño de 100M de parámetros) como en el hecho de que distribuye el estado posterior completo de EVON en el fichero `optimizer.pt`, lo que permite hacer muestreo de la posterior y promediado bayesiano de modelos (BMA). Es, por tanto, una pieza de investigación para estudiar optimización bayesiana a escala y no un modelo orientado a producción.

El checkpoint se distribuye en formato Megatron-LM crudo, con pesos en safetensors, tokenizador de `HuggingFaceTB/cosmo2-tokenizer` y licencia Apache 2.0. El repositorio ocupa 4,4 GB, en buena parte por el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 107.768.576 (107,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenado con `sequence_length=512`) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM crudo) + `optimizer.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración decoder-only de 107,8M de parámetros. El preentrenamiento se realizó con Megatron-LM a través del repositorio `team-approx-bayes/evon-megatron`, usando el optimizador EVON Base: un prior de razón señal-ruido (BLR) aplicado dentro de un blanqueamiento de Newton-Schulz de 5 pasos, con los hiperparámetros `evon_adam`, `total_batch_size=1024`, `lr=0.03`, `wd=3.0e-7`, `ess=1.5e9`, `lr_cov=4.0e-5` y `hess_init=5.0e-5`.

Los datos de entrenamiento son FineWeb-Edu 350BT, con longitud de secuencia de 512 y un total de 80 tokens por parámetro (aproximadamente 8.600 millones de tokens). El schedule de learning rate es WSD (warmup-stable-decay) con una fracción de decaimiento del 30%. La innovación técnica principal es la inclusión del estado posterior completo de EVON en `optimizer.pt`, que permite muestrear de la posterior y aplicar promediado bayesiano de modelos (BMA) en lugar de usar únicamente los pesos medios.

## Capacidades

- Generación de texto autoregresiva básica, propia de un modelo de 100M de parámetros entrenado sobre corpus educativo.
- Razonamiento de dos pasos y respuesta a formato de elección múltiple, evaluado con el benchmark MARS-M.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso complejo.
- Capacidades multilingües: no disponibles (idiomas no declarados en la model card).
- Capacidad especial: muestreo de la posterior bayesiana y BMA mediante el estado en `optimizer.pt`.

## Casos de uso

- Investigación en optimización bayesiana: el estado posterior en `optimizer.pt` permite reproducir experimentos de BMA y comparar los pesos medios frente a muestras de la posterior en tareas de evaluación.
- Estudio de dinámica de entrenamiento a pequeña escala: con 80 tokens por parámetro sobre FineWeb-Edu, sirve como banco de pruebas controlado para analizar el efecto del schedule WSD y del prior BLR.
- Evaluación de calibración y incertidumbre: el muestreo de la posterior facilita medir la incertidumbre predictiva en tareas de elección múltiple como MARS-M.
- Baseline para ablaciones de optimizadores: al usar `evon-megatron`, se puede comparar directamente con variantes de Adam y otros optimizadores bajo el mismo pipeline Megatron-LM.
- Generación de texto de bajo coste en dominios educativos: por su tamaño, puede desplegarse en CPU o GPU de gama baja para prototipos de generación sobre contenido de FineWeb-Edu.
- Reproducibilidad de checkpoints Megatron-LM: el repo incluye `training_state.json` y `rng_state_rank*.json`, lo que permite reanudar o auditar el entrenamiento en un entorno Megatron-LM.

## Benchmarks y rendimiento

| Métrica | Pesos medios |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 2,9150 |
| MARS-M 8 tareas, precisión macro two-shot | 44,47% |
| MARS-M 6 tareas, precisión normalizada | 48,06% |
| MARS-M 8 tareas, NLL media de elección | 5,3837 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,22 GB solo de pesos; con overhead de activaciones y KV cache, por debajo de 1 GB para secuencias de 512 tokens.
- VRAM estimada en fp32: aproximadamente 0,43 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: el checkpoint es Megatron-LM crudo, por lo que requiere conversión a formato Hugging Face (por ejemplo con las herramientas de `evon-megatron`) antes de usar vLLM, llama.cpp, Ollama o TGI. No se distribuye GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| adrianrob/qwen3-100m-evon-base | 107,8M | no disponible (entrenado a 512) | Apache 2.0 | safetensors Megatron-LM | Incluye estado posterior para BMA |
| Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo oficial de Qwen, mayor escala |
| Modelos de 100M tipo GPT-2 small | ~124M | 1024 | MIT | safetensors, GGUF | Referencia clásica de la misma escala |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo de 107,8M de parámetros: capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos.
- Entrenado solo con FineWeb-Edu 350BT, un corpus educativo en inglés; el sesgo de dominio y de idioma es previsible.
- Riesgo alto de alucinación en preguntas factuales por el tamaño reducido y el volumen de entrenamiento (80 tokens por parámetro).
- No se declaran idiomas soportados; el uso en castellano no está validado.
- El checkpoint está en formato Megatron-LM crudo, no directamente cargable con `transformers` sin conversión.
- El repositorio incluye `optimizer.pt` de gran tamaño (buena parte de los 4,4 GB), innecesario para inferencia pero requerido para BMA.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y carece de evaluaciones de seguridad.
- Sin descargas ni likes en el Hub en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-100m-evon-base
- Repositorio de entrenamiento: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset: FineWeb-Edu 350BT (no se proporciona URL directa en la información disponible)
