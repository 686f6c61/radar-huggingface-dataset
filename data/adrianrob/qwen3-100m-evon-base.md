# adrianrob/qwen3-100m-evon-base

## Resumen

Qwen3-100M (EVON Base) es un modelo de lenguaje de 107,8 millones de parámetros basado en la arquitectura Qwen3 y entrenado con EVON Base, un método de optimización bayesiana que incorpora una prior de BLR (Bayesian Linear Regression) dentro de un blanqueamiento Newton-Schulz de 5 pasos. Lo publica el usuario adrianrob en Hugging Face bajo licencia Apache 2.0.

El modelo se ha preentrenado durante 80 tokens por parámetro (aproximadamente 8,6 mil millones de tokens) sobre el conjunto FineWeb-Edu 350BT, con una longitud de secuencia de 512 y un schedule WSD con un 30 % de fracción de decaimiento. Su interés principal es experimental: sirve como referencia para estudiar optimizadores bayesianos y muestreo de la posterior mediante Bayesian Model Averaging (BMA), ya que el checkpoint incluye el estado completo de la posterior de EVON en `optimizer.pt`.

Es un modelo de escala reducida (100M) orientado a investigación y experimentación, no a producción de alta capacidad. La model card no detalla el pipeline ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen3), entrenado con Megatron-LM |
| Parametros totales | 107.768.576 (107,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento; contexto máximo no disponible) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors de precisión completa; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el dataset FineWeb-Edu es mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) + checkpoint Megatron-LM/EVON (`optimizer.pt`, `training_state.json`, `rng_state_rank*.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante de 100M de parámetros, entrenada con Megatron-LM. El detalle técnico destacable es el optimizador: EVON Base, que integra una prior de regresión lineal bayesiana (BLR) dentro de un blanqueamiento Newton-Schulz de 5 pasos. Los hiperparámetros documentados son `evon_adam`, `total_batch_size=1024`, `lr=0.03`, `wd=3.0e-7`, `ess=1.5e9`, `lr_cov=4.0e-5` y `hess_init=5.0e-5`.

El preentrenamiento se realizó durante 80 tokens por parámetro (80 TPP) sobre FineWeb-Edu 350BT, con `sequence_length=512` y un schedule WSD con un 30 % de fracción de decaimiento. El checkpoint incluye el estado completo de la posterior de EVON (covarianza/precondicionador aprendidos) en `optimizer.pt`, lo que permite realizar muestreo de la posterior mediante Bayesian Model Averaging (BMA) en lugar de usar únicamente los pesos medios. El tokenizador incluido es `HuggingFaceTB/cosmo2-tokenizer`.

## Capacidades

- Generación de texto autoregresiva en inglés (según el corpus de entrenamiento FineWeb-Edu; los idiomas no están documentados oficialmente).
- Razonamiento básico y respuesta a preguntas de conocimiento general a escala de 100M de parámetros.
- Capacidad de muestreo bayesiano de la posterior (BMA) gracias al estado EVON incluido en `optimizer.pt`, útil para estimar incertidumbre.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe ni modo de pensamiento (etiquetas think).

## Casos de uso

- Investigación sobre optimizadores bayesianos: el modelo permite reproducir experimentos de EVON Base y comparar el rendimiento de los pesos medios frente al muestreo de la posterior (BMA) en tareas de evaluación como MARS-M.
- Estudio de incertidumbre y calibración: al incluir la covarianza de la posterior en `optimizer.pt`, se pueden generar múltiples muestras de pesos para analizar la varianza de las predicciones en tareas de clasificación o generación.
- Prototipado rápido en entornos con recursos limitados: con 107,8M de parámetros, cabe en GPUs de consumo y permite iterar sobre pipelines de entrenamiento o evaluación sin grandes inversiones de cómputo.
- Evaluación de técnicas de entrenamiento a pequeña escala: sirve como banco de pruebas para estudiar schedules WSD, longitudes de secuencia de 512 y el efecto de 80 TPP en modelos de 100M.
- Generación de texto de bajo coste en tareas acotadas: completado de texto o resúmenes cortos en inglés dentro de ventanas de 512 tokens, siempre que la calidad exigida sea moderada.
- Docencia y formación: ejemplo reproducible de un checkpoint Megatron-LM con estado de optimizador bayesiano para explicar BMA y precondicionamiento Newton-Schulz en cursos de aprendizaje profundo.

## Benchmarks y rendimiento

Resultados publicados en la model card (80 TPP):

| Metrica | Pesos medios |
|---|---|
| FineWeb-Edu Validation Loss (T80) | 2,9150 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 44,47 % |
| MARS-M 6-Task Normalized Accuracy | 48,06 % |
| MARS-M 8-Task Mean Choice NLL | 5,3837 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 430 MB solo para pesos (107,8M × 4 bytes), más overhead de activaciones y KV cache; en fp16/bf16 rondaría los 215 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo sin problemas, incluso en equipos modestos.
- Opciones de despliegue: al ser un checkpoint Megatron-LM/EVON en safetensors, se puede cargar con bibliotecas compatibles con Qwen3 (por ejemplo, transformers) si la arquitectura es compatible; no se documentan conversiones a GGUF, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-100M (EVON Base) | 107,8M | 512 (entrenamiento) | Apache 2.0 | Hugging Face (31 descargas) |
| Qwen3-0.6B | 0,6B | No disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) |
| SmolLM2-135M | 135M | No disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; la comparativa se limita a escala, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de 100M de parámetros: capacidad limitada de razonamiento, conocimiento factual y generación de código; no apto para tareas que requieran alta precisión.
- Contexto de entrenamiento de 512 tokens: las ventanas largas pueden degradar la calidad; el contexto máximo real no está documentado.
- Idiomas no documentados: el corpus FineWeb-Edu es mayoritariamente inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación elevado por escala y por el corpus de entrenamiento (contenido educativo filtrado, no verificado factualmente).
- Sesgos: no se documentan análisis de sesgos; hereda los del corpus FineWeb-Edu.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es experimental y no se recomienda en producción sin evaluación previa.
- El checkpoint incluye estado de optimizador (`optimizer.pt`) de gran tamaño (repo de 4,4 GB); para inferencia solo es necesario `model.safetensors`, pero el muestreo BMA requiere el estado completo.
- No se documenta compatibilidad directa con frameworks de inferencia estándar; puede requerir conversión desde el formato Megatron-LM.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-100m-evon-base
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
