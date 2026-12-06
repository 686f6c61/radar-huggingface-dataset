# MLXBits/Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx

## Resumen

Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx es una cuantizacion de 2 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por MLXBits para Apple Silicon. El modelo base es una variante del Qwen4-35B-A3B de Qwen con los rechazos eliminados mediante ablacion direccional (abliterated), de modo que responde a peticiones que el modelo original rechaza. Esta version reduce el peso de 113,7 GB en BF16 a 27,8 GB manteniendo el codificador de vision y la cabeza MTP.

Se trata de un modelo de arquitectura MoE (mixture of experts) con vision-lenguaje, etiquetado como qwen4_moe, con 56.823.261.843 parametros totales segun los safetensors, de los cuales solo una fraccion se activa por token (A3B sugiere del orden de 3.000 millones de parametros activos). La cuantizacion se realizo con oMLX 0.8.5 en modo oQe (matriz de importancia), pensada para ejecucion local en Macs con memoria limitada.

Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo Apple Silicon, con opciones experimentales de offload a SSD para equipos con menos de 28 GB de memoria unificada. La licencia es Apache 2.0, aunque el caracter "uncensored" del modelo base implica responsabilidad plena del usuario sobre el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e (2 bits, group size 64; down projection a 3 bits en 16 de 40 capas), tabla n-gram a 4 bits, atencion/routers/norms mixtos, embeddings/head mixtos 8 bits, vision encoder BF16, MTP head 4 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, mas expertos compartidos, routers y normas. Incluye un codificador de vision (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) que habilita la funcion Lightning MTP en oMLX. La cuantizacion preserva explicitamente la cabeza MTP y el codificador de vision, que se mantiene en BF16 sin cuantizar.

El proceso de cuantizacion uso oMLX 0.8.5 en nivel oQ2.5 y modo oQe. La calibracion se ejecuto sobre los pesos BF16 capa a capa, sin sustitutos de menor precision, y la sensibilidad por capa se midio de la misma forma. La matriz de importancia se recogio de 1.024 secuencias de 512 tokens y se aplico a 744 tensores; 3 tensores sin datos de importancia (`lm_head`, `input_mix_weight_down`, `input_mix_weight_up`) se redondearon con el metodo oQ estandar. El paso de refinamiento de error de salida se aplico a 722 tensores y redujo su error de salida ponderado un 9,5% adicional (medida interna de oMLX, no un benchmark de calidad). El tokenizador usa los ficheros `tokenizer-compat/` de Qwen (BPE estandar y plantilla Jinja), por lo que no requiere `trust_remote_code`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking (etiquetas think), con ajustes de muestreo distintos segun este activado o no.
- Comprension de imagenes (image-text-to-text) gracias al codificador de vision en BF16.
- Generacion de codigo (evaluado con prompts de Python en los benchmarks del autor).
- Prediccion multi-token (MTP) para decodificacion especulativa via Lightning MTP.
- Respuestas a peticiones que el modelo original rechaza (comportamiento uncensored por ablacion direccional).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener dialogos multi-turno en ingles ejecutandose integramente en memoria unificada (unos 28 GB de pico), sin depender de la nube.
- Analisis de imagenes con descripcion textual: al conservar el codificador de vision en BF16, permite tareas de image-text-to-text como captioning o respuesta a preguntas sobre imagenes en local.
- Generacion de codigo en entornos de desarrollo Apple Silicon: los benchmarks del autor muestran 90,9 t/s de generacion con prompts de Python a 1K, adecuado para autocompletado y generacion asistida en el IDE.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con la version original.
- Prototipado rapido en portatiles: con 27,8 GB y opciones de offload a SSD, permite probar un MoE multimodal de gran tamano en equipos de gama alta de consumo.
- Generacion creativa de ficcion: los benchmarks incluyen prompts de novela en ingles con 81,1 t/s a 1K, util para escritura asistida de textos largos.
- Evaluacion de tecnicas de cuantizacion: el repo incluye `oq_imatrix_report.json` y compara tres builds (oQ2.5e, oQ3e, oQ3.5e), lo que lo hace util para estudiar el impacto de la cuantizacion agresiva en calidad y velocidad.

## Benchmarks y rendimiento

Benchmark interno de oMLX en un MacBook Pro con M5 Pro y 64 GB, oMLX 0.8.5, motor "Auto" con Lightning MTP activado, una ejecucion por fila. "1K" es un prompt de 1.024 tokens y "4K" de 4.096 tokens, generando 128 tokens en cada caso.

| Build | Prompt | TTFT 1K (ms) | Prompt t/s 1K | Generacion t/s 1K | Generacion t/s 4K |
|---|---|---|---|---|---|
| oQ2.5e | Code (Python) | 449 | 2283 | 90,9 | 84,6 |
| oQ2.5e | Novel (English) | 429 | 2385 | 81,1 | 76,0 |
| oQ3e | Code (Python) | 476 | 2150 | 92,3 | 96,2 |
| oQ3e | Novel (English) | 447 | 2290 | 90,8 | 86,3 |
| oQ3.5e | Code (Python) | 495 | 2067 | 95,9 | 86,2 |
| oQ3.5e | Novel (English) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria pico en inferencia completa en memoria: aproximadamente 27,5-28 GB con prompt de 4K y 128 tokens generados.
- Hardware objetivo: Apple Silicon (MLX). Probado en MacBook Pro con M5 Pro y 64 GB.
- Cabe en Macs con 32 GB o mas de memoria unificada; en equipos con menos, requiere las opciones experimentales de offload.
- MoE Expert Offload: mantiene parte de los expertos de cada capa en memoria y lee el resto desde los safetensors en SSD.
- PLE SSD offload: deja la tabla n-gram de 12,8 GB en SSD; oMLX estima una ralentizacion de decodificacion de aproximadamente 2,5x. Ambas opciones no han sido probadas con estos builds.
- Despliegue: oMLX 0.8.5 (recomendado, incluye implementacion propia de Qwen4). Otras aplicaciones MLX necesitan soporte propio de qwen4_moe y no han sido probadas.
- vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato MLX segun la informacion disponible.
- Throughput medido: 81-91 t/s de generacion y 2.067-2.385 t/s de procesamiento de prompt en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx (este) | 56,8B totales | no disponible | 2 bits (oQ2.5e) | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B-Uncensored-oQ3e-mlx | 56,8B totales (mismo base) | no disponible | 3,5 bits efectivos | Apache 2.0 | MLX / Apple Silicon |
| Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx | 56,8B totales (mismo base) | no disponible | 3,8 bits efectivos | Apache 2.0 | MLX / Apple Silicon |

Las tres builds comparten modelo base y solo difieren en la cuantizacion: oQ2.5e ocupa 27,8 GB y es la mas agresiva (expertos enrutados a 2,6 bits por peso), con mayor deriva respecto a BF16; oQ3e (30,9 GB) y oQ3.5e (31,7 GB) ofrecen mayor fidelidad a costa de memoria. No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: la ablacion direccional elimina los rechazos, por lo que puede generar contenido que el modelo original bloquearia. La responsabilidad de uso recae en el usuario.
- Cuantizacion muy agresiva (2,6 bits en expertos enrutados): el propio autor advierte que es la build que mas se aleja del modelo BF16; esperar degradacion de calidad frente a oQ3e y oQ3.5e.
- Solo ingles segun la model card; sin soporte multilingue declarado.
- Longitud de contexto no documentada en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sesgos del modelo base no documentados en la informacion disponible.
- Requiere oMLX 0.8.5 o aplicaciones MLX con soporte qwen4_moe; no es portable a otros runtimes sin conversion.
- Las opciones de offload a SSD (expertos y tabla n-gram) son experimentales y no han sido probadas con estos builds; el offload de la tabla n-gram puede ralentizar la decodificacion unas 2,5x.
- El tokenizador incluido usa los ficheros de compatibilidad de Qwen; la codificacion nativa de chat requiere el codigo remoto original.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar obligaciones legales o de politica de contenido en despliegues publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build oQ3e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3e-mlx
- Build oQ3.5e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx
- Repositorio oMLX: https://github.com/jundot/omlx
