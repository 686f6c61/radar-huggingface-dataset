# adrianrob/qwen3-300m-evon

## Resumen

Qwen3-300M EVON es un modelo de lenguaje de 325 millones de parámetros basado en la arquitectura Qwen3, desarrollado por el usuario adrianrob y entrenado con el método EVON (variante *unwhitened prior*) sobre el conjunto de datos FineWeb-Edu 350BT. Se trata de un modelo de investigación orientado a explorar el entrenamiento bayesiano de redes neuronales a escala, concretamente la aplicación de un *prior* BLR fuera del *whitening* de Newton-Schulz, con el objetivo de habilitar el promediado bayesiano de modelos (BMA) mediante muestreo de la posterior.

El modelo se entrenó durante 80 tokens por parámetro con una longitud de secuencia de 512 y un *schedule* WSD (Warmup-Stable-Decay) con un 30 % de fracción de decaimiento. Incluye el estado completo de la posterior EVON en el fichero `optimizer.pt`, lo que permite realizar muestreo de la posterior para BMA. Su relevancia radica en que demuestra que el método EVON produce mejoras medibles en pérdida de validación y en precisión en tareas de MARS-M frente a un modelo de 300M entrenado con AdamW.

Se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y un tamaño de repositorio de 28,3 GB, que incluye el estado del optimizador y del entrenamiento además de los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (Megatron-LM) |
| Parametros totales | 321.059.712 (325,0M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con sequence_length=512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM / EVON) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 implementada en Megatron-LM, con 321 millones de parámetros. El entrenamiento se realizó con el método EVON en su variante *unwhitened prior* (`--evon_split_prior_whiten`), que aplica el *pull* del *prior* BLR fuera del *whitening* de Newton-Schulz. Los hiperparámetros reportados incluyen `evon_adam`, `total_batch_size=2048`, `evon_split_prior_whiten`, `samebatch4+declrcov`, `wd=8.0e-8`, `ess=4.5e9`, `lr_cov=2.0e-4` y `hess_init=2.5e-5`.

El entrenamiento consumió 80 tokens por parámetro sobre FineWeb-Edu 350BT, con longitud de secuencia de 512 y un *schedule* WSD con un 30 % de fracción de decaimiento. El checkpoint incluye el estado completo de la posterior EVON en `optimizer.pt` (covarianza y precondicionador aprendidos), lo que permite el muestreo de la posterior para BMA. El tokenizador incluido es el de `HuggingFaceTB/cosmo2-tokenizer`.

## Capacidades

- Generación de texto en inglés (entrenado sobre FineWeb-Edu, corpus educativo en inglés).
- Razonamiento básico y respuesta a preguntas de opción múltiple (evaluado en MARS-M).
- Capacidad de BMA: al incluir el estado de la posterior, permite promediar predicciones sobre muestras de la posterior.
- No se documentan capacidades de *tool calling*, agentes, visión, audio ni modo *thinking*.
- Capacidades multilingües: no disponibles (el entrenamiento se limita a FineWeb-Edu en inglés).

## Casos de uso

- Investigación en entrenamiento bayesiano: el modelo sirve como banco de pruebas para estudiar el efecto del *prior* BLR y del promediado bayesiano de modelos (BMA) a escala de 300M de parámetros, comparando directamente contra una línea base AdamW.
- Evaluación de métodos de optimización: permite reproducir los resultados de EVON sobre FineWeb-Edu y MARS-M, incluyendo el muestreo de la posterior con `optimizer.pt`.
- Experimentos de calibración de temperatura: la model card reporta una temperatura calibrada (`T* = 1.5719`) para BMA@128, útil para estudiar calibración de incertidumbre en modelos pequeños.
- Prototipado de pipelines de inferencia en Megatron-LM: el checkpoint en formato Megatron-LM permite integrarse en flujos de entrenamiento y evaluación existentes sin conversión previa.
- Análisis de la relación entre pérdida de validación y precisión en tareas *few-shot*: los datos de MARS-M (8 tareas, *two-shot*) permiten estudiar cómo pequeñas mejoras en NLL se traducen en precisión.
- Docencia y divulgación sobre métodos bayesianos: el modelo es lo bastante pequeño (325M) para ejecutarse en hardware modesto y demostrar conceptos de posterior, *whitening* y BMA en entornos educativos.

## Benchmarks y rendimiento

| Metrica | Mean Weights | Calibrated EVON BMA@128 (T* = 1.5719) |
|---|---:|---:|
| FineWeb-Edu Validation Loss (T80, 1-GPU BMA eval; 8-GPU logged 2.6411) | 2.6412 | 2.6403 (-0.000928 nats) |
| MARS-M 8-Task Two-Shot Macro Accuracy | 49.34% | 49.42% (+0.74% vs 300M AdamW) |
| MARS-M 6-Task Normalized Accuracy | 56.59% | 56.55% (+0.69% vs 300M AdamW) |
| MARS-M 8-Task Mean Choice NLL | 4.4376 | 4.4322 (-0.0055 BMA gain; -0.0997 vs 300M AdamW) |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,3 GB para los pesos (321M × 4 bytes), más overhead de activaciones y contexto.
- VRAM estimada en bf16/fp16: aproximadamente 0,65 GB para los pesos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, etc.
- GPU recomendadas para entrenamiento o evaluación BMA: la model card menciona evaluación BMA en 1 GPU y registro en 8 GPU; no especifica modelos concretos.
- Opciones de despliegue: el checkpoint está en formato Megatron-LM / EVON, por lo que la ruta natural es Megatron-LM. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no garantiza compatibilidad directa con transformers sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-300M EVON (este) | 321M | no disponible (entrenado a 512) | MARS-M 8-task macro acc. 49,42 % (BMA) | Apache 2.0 | Hugging Face (53 descargas) |
| Qwen3-300M base (referencia AdamW citada en la model card) | ~300M | no disponible | MARS-M 8-task macro acc. ~48,7 % (inferido de +0,74 % vs AdamW) | Apache 2.0 | Disponible en la familia Qwen3 |
| Otros modelos de ~300M (p. ej. SmolLM2-360M, Pythia-410M) | 360M–410M | 2K–8K | no disponible en la informacion proporcionada | Apache 2.0 / MIT | Hugging Face |

La comparativa con modelos de la misma categoría fuera de la familia Qwen3 no está respaldada por datos en la información proporcionada; los valores de SmolLM2 y Pythia se incluyen solo como referencia de tamaño y no deben interpretarse como comparación de rendimiento.

## Limitaciones y advertencias

- Modelo de investigación: entrenado solo 80 tokens por parámetro y con secuencia de 512, por lo que su calidad general es limitada frente a modelos de producción.
- Entrenado exclusivamente sobre FineWeb-Edu (inglés); no hay evidencia de capacidades multilingües.
- Riesgo de alucinación alto por el tamaño reducido y el limitado presupuesto de entrenamiento.
- No se documentan sesgos específicos, pero el corpus FineWeb-Edu puede introducir sesgos propios de datos web filtrados.
- El checkpoint está en formato Megatron-LM / EVON con estado del optimizador incluido (28,3 GB de repositorio); no es directamente cargable en transformers sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Las etiquetas think de Qwen3 no se mencionan en la model card; no hay constancia de modo de razonamiento explícito.
- Los resultados de benchmarks son muy ajustados (diferencias de ~0,001 nats y ~0,1 puntos porcentuales); deben interpretarse con cautela estadística.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-evon
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
