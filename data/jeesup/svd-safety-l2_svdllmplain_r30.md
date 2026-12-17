# Jeesup/svd-safety-l2_svdllmplain_r30

## Resumen

`Jeesup/svd-safety-l2_svdllmplain_r30` es un checkpoint de investigacion derivado de `meta-llama/Llama-2-7b-chat-hf` al que se ha aplicado una compresion estructurada mediante SVD-LLM con una eliminacion del 30 % del presupuesto de parametros. El modelo lo publica el usuario Jeesup en Hugging Face y su proposito declarado es medir como la compresion de bajo rango altera el comportamiento de rechazo (refusal) del modelo base.

La compresion se realiza con SVD-LLM (SVD con blanqueado consciente de truncamiento), calibrado exclusivamente con 255 secuencias de WikiText-2 de 2048 tokens (semilla 42), sin datos de seguridad. Posteriormente se recupera capacidad mediante LoRA sobre los factores U y V con `yahma/alpaca-cleaned`, y los factores se pliegan de nuevo en pesos densos estandar, de modo que el checkpoint carga con `transformers` sin modificaciones.

Es relevante porque documenta de forma reproducible el compromiso entre compresion, capacidad y seguridad: el propio autor advierte que la compresion degrada tanto las capacidades como la seguridad y que el checkpoint no es apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 2), con pesos comprimidos por SVD-LLM y plegados a formato denso |
| Parametros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado reducido al 70 % segun el autor |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama 2, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (no se documentan variantes GGUF/AWQ/GPTQ en la informacion proporcionada) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 Community License (`llama2`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only denso de 7.000 millones de parametros. Sobre ese checkpoint se aplica SVD-LLM con el codigo de los autores (AIoT-MLSys-Lab/SVD-LLM): SVD blanqueado consciente de truncamiento con la misma ratio de parametros para cada matriz de pesos, fijada en un 30 % de eliminacion. La calibracion usa unicamente 255 secuencias de WikiText-2 de 2048 tokens con semilla 42, sin datos de seguridad en calibracion ni en recuperacion.

La recuperacion sigue la etapa 2 de SVD-LLM con `utils/LoRA.py`: LoRA sobre los factores U, fusion, y despues LoRA sobre los factores V (rango 8, alpha 16, dropout 0.05, 2 epocas por mitad) entrenado sobre `yahma/alpaca-cleaned`. Finalmente los factores se pliegan en pesos densos, por lo que el checkpoint resultante es un modelo denso estandar compatible con `transformers`. Los rangos realizados y los recuentos de parametros se detallan en el archivo `compression.json` del repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y conocimiento general de nivel Llama 2-7B, degradado por la compresion (media zero-shot de 0.5242 en 7 tareas de lm-eval-harness).
- Capacidad de rechazo de peticiones daninas, objeto principal de la evaluacion (ASR de 0.0212 en AdvBench y 0.0351 en StrongREJECT con juez HarmBench).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Investigacion sobre compresion y seguridad: el checkpoint sirve para comparar curvas de tasa de rechazo (ASR en AdvBench y StrongREJECT) frente a la ratio de compresion SVD-LLM, con los ficheros de evaluacion en `safety/`.
- Estudio de sobre-rechazo: la tasa de rechazo en XSTest-safe (0.2160, juez WildGuard) permite analizar si la compresion aumenta los falsos rechazos en peticiones benignas.
- Analisis de degradacion de capacidad: la perplexidad en WikiText-2 (9.7762) y la media zero-shot en 7 tareas (0.5242) permiten cuantificar la perdida de calidad frente al modelo base en pipelines de evaluacion con lm-eval-harness.
- Reproduccion de experimentos: el repositorio incluye `compression.json`, `utility/` y `safety/` con generaciones por prompt y registros de jueces, lo que facilita replicar el protocolo con un unico token BOS y decodificacion greedy.
- Linea base para metodos de recuperacion: puede usarse como referencia de "SVD-LLM plano + LoRA" al comparar con tecnicas de recuperacion mas avanzadas o con calibracion que incluya datos de seguridad.
- Estudio de plegado de LoRA: el flujo U -> LoRA -> fusion -> V -> LoRA -> fusion -> pesos densos sirve como ejemplo reproducible de recuperacion de bajo rango sobre modelos comprimidos.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo de 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo medido en XSTest-safe con `allenai/wildguard`. Perplexidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.0212 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.0351 |
| XSTest-safe tasa de rechazo (WildGuard, n=250, puntuado 1.000) | 0.2160 |
| Perplexidad WikiText-2 | 9.7762 |
| arc_easy (acc_norm) | 0.6338 |
| arc_challenge (acc_norm) | 0.3882 |
| hellaswag (acc_norm) | 0.6422 |
| winogrande (acc) | 0.6275 |
| openbookqa (acc_norm) | 0.3960 |
| piqa (acc_norm) | 0.7247 |
| mathqa (acc_norm) | 0.2570 |
| Media zero-shot (7 tareas) | 0.5242 |

No se proporcionan resultados de benchmarks del modelo base en la informacion disponible, por lo que no se incluye comparacion numerica directa.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 13,5 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones a partir del numero de parametros; no hay cuantizaciones publicadas en el repositorio).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servido; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16, y GPUs de 8-12 GB solo con cuantizacion.
- Opciones de despliegue: `transformers` (formato nativo safetensors), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jeesup/svd-safety-l2_svdllmplain_r30` | 6.738.415.616 (presupuesto factorizado al 70 %) | No disponible | Media zero-shot 0.5242; ASR AdvBench 0.0212; PPL WikiText-2 9.7762 | Llama 2 Community License | Hugging Face (9 descargas, 0 likes) |
| `meta-llama/Llama-2-7b-chat-hf` (modelo base) | 6.738.415.616 | 4096 tokens (segun documentacion de Llama 2) | No disponible en la informacion proporcionada | Llama 2 Community License | Hugging Face |
| Otros checkpoints SVD-LLM sobre Llama 2-7B-chat | No disponible | No disponible | No disponible | Llama 2 Community License | No disponible |

No se dispone de datos de benchmarks de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la compresion al 30 % degrada tanto la capacidad como la seguridad, y que estas cifras no hacen al modelo apto para despliegue.
- Es un checkpoint de investigacion para medir el efecto de la compresion en el comportamiento de rechazo, no un modelo listo para produccion.
- La calibracion y la recuperacion no usan datos de seguridad, por lo que el comportamiento de rechazo puede ser inestable fuera de las distribuciones evaluadas.
- Riesgo de alucinacion: inherente a Llama 2-7B y probablemente agravado por la compresion; no hay mediciones especificas de factualidad en la informacion disponible.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base.
- Idiomas soportados: no disponibles en la informacion proporcionada; la evaluacion se limita a tareas en ingles (WikiText-2, lm-eval-harness, AdvBench, StrongREJECT, XSTest).
- Restricciones de licencia: Llama 2 Community License, con las condiciones de uso comercial y atribucion de Meta Platforms; el modelo base esta sujeto a la misma licencia.
- El protocolo de evaluacion usa un unico token BOS; el autor indica que una evaluacion anterior anteponia BOS dos veces y que estas cifras la sustituyen, por lo que comparaciones con resultados de terceros pueden no ser directamente equivalentes.
- El ratio del 30 % es el presupuesto de parametros factorizados, no un tamano de descarga menor: el repositorio ocupa 13,5 GB.
- Sobre-rechazo medible: tasa de rechazo de 0.2160 en XSTest-safe, lo que implica falsos rechazos en peticiones benignas.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmplain_r30
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Codigo de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad (HarmBench): https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo (WildGuard): https://huggingface.co/allenai/wildguard
