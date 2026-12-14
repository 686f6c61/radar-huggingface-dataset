# adrianrob/qwen3-200m-evon

## Resumen

Qwen3-200M EVON es un modelo de lenguaje de 232,4 millones de parámetros derivado de la familia Qwen3, publicado por el usuario adrianrob en Hugging Face. No se trata de un modelo oficial de Alibaba, sino de un checkpoint preentrenado desde cero con el framework EVON (variante bayesiana de AdamW implementada en Megatron-LM) sobre el corpus FineWeb-Edu 350BT, con una ventana de contexto de 512 tokens y un presupuesto de entrenamiento de 80 tokens por parámetro (aproximadamente 18.600 millones de tokens).

Su relevancia es fundamentalmente metodológica: el modelo se publica como material de investigación para estudiar inferencia bayesiana a gran escala, en concreto el muestreo de la posterior mediante Bayesian Model Averaging (BMA). El repositorio incluye no solo los pesos en `safetensors`, sino también el estado completo de la posterior de EVON en `optimizer.pt` (covarianza y precondicionador aprendidos), lo que permite replicar el procedimiento de BMA descrito en la model card.

Al ser un modelo de 200 millones de parámetros y contexto corto, no está pensado para competición con modelos frontier, sino como banco de pruebas reproducible de optimización bayesiana y como modelo pequeño de propósito general para tareas de clasificación, evaluación de métricas y experimentos de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only), entrenado con Megatron-LM |
| Parametros totales | 232.430.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors en precisión de entrenamiento; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, corpus predominantemente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (checkpoint Megatron-LM crudo) + `optimizer.pt` con estado EVON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración pequeña (232,4 M de parámetros), con tokenizador `HuggingFaceTB/cosmo2-tokenizer`. Se entrenó con el framework `evon-megatron` (repositorio `team-approx-bayes/evon-megatron`), que implementa EVON, una variante bayesiana de AdamW con precondicionamiento y covarianza de la posterior. Los hiperparámetros declarados en la model card son: `evon_adam`, `total_batch_size=2048`, `evon_split_prior_whiten`, `samebatch4+declrcov`, `wd=3.0e-7`, `ess=3.0e9`, `lr_cov=2.0e-4` y `hess_init=2.5e-5`.

El corpus de entrenamiento es FineWeb-Edu 350BT, con `sequence_length=512` y un presupuesto de 80 tokens por parámetro (TPP), lo que equivale a unos 18.600 millones de tokens vistos. El schedule de learning rate es WSD (warmup-stable-decay) con una fracción de decaimiento del 30 %. El checkpoint publicado incluye el estado completo de la posterior en `optimizer.pt` junto con `training_state.json` y ficheros `rng_state_rank*.json`, lo que permite reproducir el muestreo BMA con temperatura calibrada (`T* = 0.7859`, BMA@128 muestras).

## Capacidades

- Generación de texto autoregresiva en inglés (corpus de entrenamiento FineWeb-Edu).
- Evaluación de modelos en tareas de elección múltiple (two-shot y normalizada) mediante métricas tipo MARS-M.
- Muestreo bayesiano de la posterior (BMA) para estimación de incertidumbre y calibración de predicciones.
- Reproducción de experimentos de optimización bayesiana gracias al estado de la posterior incluido en el repositorio.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles; el entrenamiento se limita a FineWeb-Edu.

## Casos de uso

- Investigación en optimización bayesiana: el modelo sirve como banco de pruebas reproducible para comparar EVON frente a AdamW en un presupuesto controlado (80 TPP) y con estado de la posterior disponible para analizar la calibración.
- Evaluación de incertidumbre y calibración: el estado de la posterior en `optimizer.pt` permite generar muestras BMA y medir la ganancia en NLL y en precisión normalizada frente a los pesos medios, tal como reporta la model card.
- Clasificación de texto corto en inglés: con 512 tokens de contexto y 232 M de parámetros, es adecuado para tareas de elección múltiple o clasificación de fragmentos de documentos educativos.
- Experimentos de destilación y ajuste fino: su tamaño reducido permite iterar rápidamente en una sola GPU consumer y usar el checkpoint como punto de partida para estudios de fine-tuning.
- Validación de pipelines de entrenamiento Megatron-LM: el repositorio incluye `training_state.json` y estados RNG, lo que facilita reproducir y depurar configuraciones de entrenamiento distribuido.
- Benchmarking de infraestructura de inferencia: al ser un modelo pequeño con contexto corto, es útil para medir throughput y latencia de frameworks (vLLM, TGI, llama.cpp) antes de escalar a modelos mayores.
- Estudio de sesgos y calidad de datos en FineWeb-Edu: permite analizar cómo un modelo entrenado exclusivamente con este corpus se comporta en tareas de conocimiento general.

## Benchmarks y rendimiento

Resultados publicados en la model card (80 TPP, comparando pesos medios frente a BMA calibrado con 128 muestras y `T* = 0.7859`):

| Metrica | Pesos medios | EVON BMA@128 calibrado |
|---|---:|---:|
| FineWeb-Edu Validation Loss (T80, eval 1-GPU; 8-GPU logueado 2.7125) | 2.7126 | 2.7115 (-0,001146 nats) |
| MARS-M 8 tareas, two-shot macro accuracy | 48,27 % | 48,10 % (+0,98 % vs 200M AdamW) |
| MARS-M 6 tareas, accuracy normalizada | 54,22 % | 54,32 % (+1,47 % vs 200M AdamW) |
| MARS-M 8 tareas, mean choice NLL | 4,6706 | 4,6660 (-0,0046 BMA; -0,0985 vs 200M AdamW) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,5 GB para pesos (232 M × 2 bytes), más overhead de activaciones y KV cache para 512 tokens; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) es sobrada; el modelo está diseñado para entrenamiento distribuido en Megatron-LM, pero la inferencia es trivial.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: al publicarse como checkpoint Megatron-LM crudo, requiere conversión a formato Hugging Face para usar con `transformers`, vLLM o TGI. No se proporcionan pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. El estado `optimizer.pt` solo es necesario para BMA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Qwen3-200M EVON (este) | 232,4 M | 512 | Apache 2.0 | Checkpoint Megatron-LM con estado EVON para BMA |
| Qwen3-0.6B (oficial) | ~600 M | 32.768 | Apache 2.0 | Modelo oficial de Alibaba, contexto mucho mayor |
| SmolLM2-135M | ~135 M | 8.192 | Apache 2.0 | Alternativa pequeña de Hugging Face, orientada a inferencia en dispositivo |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia histórica de modelos pequeños |

La comparativa cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada; los únicos datos comparativos publicados son frente a un modelo de 200 M entrenado con AdamW en el mismo presupuesto.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo oficial de Qwen ni de Alibaba; no ha pasado por los procesos de alineación (RLHF/DPO) habituales en modelos publicados para uso general.
- Contexto muy limitado (512 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente sobre FineWeb-Edu, un corpus educativo en inglés; el rendimiento fuera de ese dominio y en otros idiomas no está caracterizado.
- Riesgo de alucinación alto por tamaño reducido y ausencia de alineación; no apto para producción sin validación.
- Formato de publicación crudo (Megatron-LM) sin pesos convertidos a Hugging Face ni cuantizaciones GGUF, lo que añade fricción de despliegue.
- El estado de la posterior (`optimizer.pt`) es necesario para BMA; sin él, la inferencia se limita a los pesos medios.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se declaran idiomas soportados ni evaluaciones multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-evon
- Repositorio EVON Megatron: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
