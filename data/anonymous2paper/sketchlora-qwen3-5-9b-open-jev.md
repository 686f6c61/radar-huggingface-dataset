# anonymous2paper/SketchLoRA-Qwen3.5-9B-Open-Jev

## Resumen

SketchLoRA-Qwen3.5-9B-Open-Jev es una posterior bayesiana de adaptadores LoRA de rango 40 publicada por el autor anonimo `anonymous2paper` como envio a ICML 2027 (revision doble ciega). No es un modelo base nuevo: se construye sobre Qwen/Qwen3.5-9B y ajusta dicho modelo sobre la tarea de decision Open-Jev mediante SketchLoRA, un metodo de ajuste fino bayesiano con incertidumbre y calibracion explicitas.

El interes practico del artefacto reside en que cada muestra de la posterior se exporta como un adaptador LoRA estandar, de modo que un motor de inferencia sin modificaciones (por ejemplo, vLLM con su interfaz LoRA) puede servir el resultado. Esto permite hacer ensembles sobre pesos y estimar incertidumbre por muestreo de la posterior, algo relevante en tareas de decision donde importa la calibracion y no solo la exactitud puntual.

El repositorio ocupa 0,1 GB e incluye tres posters (uno por semilla de entrenamiento, 21,5 MB cada uno) en formato safetensors. No hay licencia, idiomas ni datos de parametros del modelo base declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA bayesiano (SketchLoRA) sobre el modelo base Qwen/Qwen3.5-9B; rango de adaptador 40 |
| Parametros totales | No disponible para el modelo base; adaptadores de 21,5 MB por semilla (5 tensores por capa adaptada) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (posterior); exportable a adaptadores LoRA |

Detalles de los ficheros incluidos:

| Seed | Fichero | Paso | Tamano |
|---|---|---|---|
| 1 | `seed1/posterior.safetensors` | 9000 | 21,5 MB |
| 2 | `seed2/posterior.safetensors` | 9000 | 21,5 MB |
| 3 | `seed3/posterior.safetensors` | 9533 | 21,5 MB |

## Arquitectura y entrenamiento

SketchLoRA implementa una posterior bayesiana sobre adaptadores LoRA de rango 40. Cada fichero de posterior contiene cinco tensores por capa adaptada: los puntos inductores (`z_col`), sus escalas (`_d_col`), la media y la desviacion tipica de las variables inductoras (`inducing_mean`, `_inducing_sd`) y la escala de ruido (`_lambda`). Esta estructura es coherente con una aproximacion variacional/inducing-point de tipo kernel sketch sobre la actualizacion de pesos.

Los pesos se entrenaron sobre la tarea Open-Jev (tareas de decision) con el hiperparametro `--max_lambda 0.004`, que debe pasarse al cargar el fichero. El autor indica que se selecciono el checkpoint con menor NLL de validacion por semilla (paso 9000 en semillas 1 y 2, paso 9533 en semilla 3). No se detalla el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF o DPO, ni detalles de la arquitectura interna del modelo base Qwen/Qwen3.5-9B en la informacion proporcionada.

## Capacidades

- Inferencia estandar de Qwen/Qwen3.5-9B con adaptadores LoRA de rango 40 sirvibles en vLLM.
- Muestreo de la posterior: exportacion de N adaptadores LoRA (por ejemplo, 16 muestras) con `export_adapters.py`, habilitando ensembles sobre pesos.
- Estimacion de incertidumbre y calibracion mediante el muestreo de la posterior sobre la tarea Open-Jev.
- Evaluacion en la tarea Open-Jev y su split out-of-distribution (OOD) con multiples muestras de pesos por pregunta.
- Capacidades de generacion de texto, razonamiento y codigo heredadas del modelo base, sin detalles adicionales verificables en la informacion disponible.
- Soporte de tool calling/function calling: no disponible en la informacion proporcionada.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de calibracion en modelos de decision: sirviendo las 16 muestras de la posterior como adaptadores LoRA distintos en vLLM y midiendo la dispersion de predicciones por pregunta para cuantificar incertidumbre.
- Investigacion en aprendizaje profundo bayesiano: reproduccion de los resultados de ICML 2027 comparando las tres semillas publicadas (`seed1`, `seed2`, `seed3`) y analizando la variabilidad entre ellas.
- Ensembles por muestreo de pesos: combinar las predicciones de varias muestras de la misma posterior sobre un mismo prompt para reducir varianza en tareas de clasificacion de decisiones.
- Deteccion de distribucion fuera de dominio: uso del split OOD de Open-Jev para medir el comportamiento de la posterior y su capacidad de señalar entradas inciertas.
- Servicio de inferencia con adaptadores conmutables: cargar los distintos adaptadores en vLLM y comparar el modelo base sin adaptador frente a las muestras bayesianas sobre el mismo conjunto de prompts.
- Investigacion comparativa entre tareas: reutilizar el mismo pipeline (SketchLoRA) y comparar los adaptadores de Open-Jev con los publicados en MMLU-Pro y MATH para Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base en la informacion proporcionada; los adaptadores suman 21,5 MB por fichero y el repo completo 0,1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM con interfaz LoRA (mencionado explicitamente por el autor); exportacion de adaptadores mediante `export_adapters.py`; el modelo base Qwen/Qwen3.5-9B se sirve con un motor sin modificaciones.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Metodo | Ficheros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchLoRA-Qwen3.5-9B-Open-Jev | Qwen/Qwen3.5-9B | SketchLoRA (LoRA bayesiano, rango 40) | 3 posters (21,5 MB cada uno) | No disponible | Hugging Face (anonymous2paper) |
| SketchLoRA-Qwen3.5-9B-MMLU-Pro | Qwen/Qwen3.5-9B | SketchLoRA | No disponible | No disponible | Hugging Face (anonymous2paper) |
| SketchLoRA-Qwen3.5-9B-MATH | Qwen/Qwen3.5-9B | SketchLoRA | No disponible | No disponible | Hugging Face (anonymous2paper) |
| SketchLoRA-Qwen3.6-27B-MMLU-Pro | Qwen/Qwen3.6-27B | SketchLoRA | No disponible | No disponible | Hugging Face (anonymous2paper) |
| SketchLoRA-Gemma-4-31B-MMLU-Pro | Gemma-4-31B | SketchLoRA | No disponible | No disponible | Hugging Face (anonymous2paper) |

No se dispone de comparativas frente a metodos alternativos de estimacion de incertidumbre (deep ensembles, MC dropout, last-layer Laplace) en la informacion proporcionada.

## Limitaciones y advertencias

- Peso anonimo de revision doble ciega: no se identifica al autor, y la publicacion puede cambiar al finalizar el proceso de revision; el repositorio podria retirarse o actualizarse.
- Licencia no declarada: sin licencia explicita no se puede asumir uso comercial, redistribucion ni modificacion; hay que verificar la licencia del modelo base Qwen/Qwen3.5-9B por separado.
- Requiere cargar con `--max_lambda 0.004`: omitir este parametro al cargar los ficheros de posterior produce resultados incorrectos.
- Los adaptadores no son un modelo autonomo: necesitan el modelo base Qwen/Qwen3.5-9B y un motor que soporte LoRA (como vLLM) o la exportacion previa a adaptadores.
- No hay datos publicados de benchmarks (MMLU, HumanEval, GSM8K, Open-Jev) en la informacion disponible, por lo que no es posible validar el rendimiento sin reproducir los scripts del repositorio.
- La tarea objetivo es Open-Jev (decisiones); el comportamiento en otros dominios no esta documentado.
- La captacion de incertidumbre depende del muestreo de la posterior; el numero de muestras y la calibracion efectiva no estan verificados en la informacion disponible.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-Open-Jev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo de SketchLoRA: https://github.com/anonymouspaper987/SketchLoRA
- SketchLoRA-Qwen3.5-9B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MMLU-Pro
- SketchLoRA-Qwen3.6-27B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.6-27B-MMLU-Pro
- SketchLoRA-Gemma-4-31B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Gemma-4-31B-MMLU-Pro
- SketchLoRA-Qwen3.5-9B-MATH: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MATH
