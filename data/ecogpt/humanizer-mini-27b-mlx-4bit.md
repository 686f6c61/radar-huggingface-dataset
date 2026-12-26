# ecogpt/humanizer-mini-27b-MLX-4bit

## Resumen

EcoHuman Mini 27B (MLX 4-bit) es un modelo de generacion de texto especializado en reescritura para hacer pasar borradores generados por IA como escrita humana de una sola pasada. Lo desarrolla EcoGPT (Karsten Palmer, @karsten-ml) mediante destilacion de EcoHuman-1, un modelo de 122.6B, sobre Qwen/Qwen3.5-27B. El resultado es un modelo denso de 27B, cuantizado en 4 bits para el backend MLX de Apple Silicon, distribuido con la libreria mlx y pesos safetensors de 15.2 GB.

La propuesta concreta es un "humanizer" de un solo disparo: la plantilla de chat incrustada aplica automaticamente la instruccion de reescritura, de modo que el usuario solo envia el texto original y recibe la version reescrita sin fases de razonamiento intermedias. Segun la model card, el modelo evita bloques de razonamiento (etiquetas think) para reducir la latencia y funcionar igual de bien en vLLM, llama.cpp, Ollama, LM Studio y MLX.

Su relevancia ahora es que desbloquea inferencia local en Macs de 24-32 GB de memoria unificada con un modelo de 27B, algo inusual en la categoria, y que en la evaluacion publicada por el autor supera en tasa de aprobacion del detector surrogate a su propio profesor de 122.6B. El repo tiene 128 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5 (no MoE segun la model card) |
| Parametros totales | 27B (según la nomenclatura del modelo; no confirmado en pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (pesos); KV cache opcional a 4 u 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL (license_name mrl, license other; ver LICENSE en el repo) |
| Formato de pesos | safetensors (MLX), 15.2 GB en repo |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5-27B denso destilado a partir de EcoHuman-1 (122.6B, segun la model card "EcoHuman-1-FP8"). El proceso de destilacion se uso para trasladar la capacidad de reescritura estilo humano desde el modelo profesor grande al estudiante de 27B. La model card indica explicitamente que es denso, no una arquitectura de mezcla de expertos.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La unica senal tecnica concreta es el uso de una plantilla chat (chat_template.jinja) que aplica la instruccion de reescritura de forma automatica, y la recomendacion de parametros de decodificacion fijados: temp 0.95, top-p 0.96, min-p 0.020, max-tokens 1600, ademas de cuantizacion de KV cache a 4 bits desde el token 0 mediante --kv-bits 4 --quantized-kv-start 0.

La integracion con MLX >= 0.33.0 y mlx-lm >= 0.32.2 aprovecha mejoras de kernels Metal, incluida una reduccion de memoria de atencion de ventana deslizante de hasta 21.3x (PR ml-explore/mlx#5214), lo que permite manejar documentos largos en memoria unificada limitada.

## Capacidades

- Generacion de texto orientada a reescritura (humanization) en una sola pasada.
- Reescritura que preserva voz, registro y persona del texto original, segun la instruccion del modelo.
- Cumplimiento de replicas mecanicas evaluadas: coherencia de longitudes, retencion de numeros y fechas, y control de bucles de degeneracion.
- Compatibilidad con plantillas de chat de estilo ChatML sin bloques de razonamiento (etiquetas think ausentes de forma deliberada).
- Uso con server OpenAI-compatible de mlx-lm (Open WebUI, Cursor y similares).
- Despliegue guiado en LM Studio con backend MLX en macOS.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Reescritura de memorandos y correos internos para que pasen un filtro de deteccion de IA: la evaluacion single-pass K=1 reporta 51/64 (79.7%) en el detector surrogate EcoSlop GZ5 y 57/64 (89.1%) en PG41, lo que lo hace adecuado para procesos donde el ruido de "estilo IA" es el problema principal.
- Redaccion academica con preservacion de numeros y citas: la evaluacion sobre 64 documentos disjuntos reporta retencion de numeros de 0.911, util para no romper datos dañar cifras al reescribir trabajos de estudiantes.
- Procesos editoriales en lote en empresas con Macs de escritorio: mediante python -m mlx_lm server expone API OpenAI-compatible en el puerto 8080 para integrarlo en pipelines internos sin GPU dedicada.
- Asistencia en escritura en local con Open WebUI o Cursor: el chat template aplica la instruccion automaticamente, por lo que el usuario solo pega el borrador.
- Investigacion sobre deteccion de IA: el autor publica el detector surrogate ecogpt/dualdet-v3-9b (y su variante MLX 4-bit de 7.5 GB) que sirve como banco de pruebas reproducible para estudiar evasion de detectores.
- Copia de seguridad offline en equipos portatiles Apple Silicon: 15.15 GB de pesos en 4-bit con KV cache a 4 bits permiten operar en Macs de 24-32 GB con documentacion larga (segun la guia del autor).
- Reescritura de articulos de blog y explicaciones tecnicas con un solo disparo de generacion (max-tokens 1600), evitando la latencia extra de los modelos con modo de razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una suite de 64 borradores generados por IA, fuera de entrenamiento, single-pass K=1, evaluados con el detector surrogate ecogpt/dualdet-v3-9b (descrito como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no resultados de API de terceros):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 27B MLX 4-bit | 51/64 (79.7%) | 57/64 (89.1%) | 51/64 (79.7%) | 60.9% | 42.2% | 0.823x | 0.911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 15.2 GB (safetensors 4-bit affine).
- VRAM/memoria unificada estimada: 24-32 GB en Apple Silicon para una ejecucion comoda.

| Memoria unificada del Mac | Modelo recomendado por el autor | Tamano de pesos | Detector surrogate recomendado |
|---|---|---:|---|
| 16 GB | humanizer-mini-9b-MLX-4bit (48.8 tok/s en M5 Pro, 5.5 GB pico) o 14b-MLX-4bit | 5.1-8.3 GB | dualdet-v3-9b-MLX-4bit (7.5 GB) |
| 24-32 GB | humanizer-mini-27b-MLX-4bit (con --kv-bits 4 --quantized-kv-start 0) o 14b-MLX-8bit | 15.2-15.7 GB | dualdet-v3-9b-MLX-8bit (10.5 GB) |
| 36-48 GB | humanizer-mini-27b-MLX-8bit | 28.6 GB | dualdet-v3-9b-MLX-8bit (10.5 GB) |
| 64 GB | humanizer-v195b-MLX-3bit (122.6B profesor) o 27b-MLX-8bit | 53.7 GB | dualdet-v3-9b-MLX-8bit (10.5 GB) |

- Cabe en GPU de consumo solo de forma indirecta: los pesos son MLX (Apple Silicon), no hay version GGUF o cuantizada para CUDA publicada en la informacion disponible. El autor menciona compatibilidad con llama.cpp, Ollama y vLLM, pero no se detallan los formatos ni los pesos correspondientes en esta ficha.
- Opciones de despliegue documentadas: mlx_lm generate, mlx_lm server (API OpenAI-compatible), LM Studio con backend MLX.
- Latencia y throughput: solo se reporta 48.8 tok/s para el modelo de 9B en M5 Pro; para el de 27B no se proporcionan cifras de velocidad.
- KV cache: se recomienda cuantizacion a 4 bits con --kv-bits 4 --quantized-kv-start 0 para reducir el uso de RAM en documentos largos (2-4x segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| EcoHuman Mini 27B MLX 4-bit | 27B denso | No disponible | Joint Pass 79.7%, Strict 42.2% | MRL | Hugging Face (mlx/safetensors) |
| EcoHuman-1 (profesor) | 122.6B | No disponible | Joint Pass 48.4%, Strict 20.3% | No disponible en la ficha | Hugging Face (variantes MLX 3-bit) |
| EcoHuman Mini 14B MLX 4-bit | 14B denso | No disponible | No disponible | No disponible en la ficha | Hugging Face (referenciado por el autor) |
| EcoHuman Mini 9B MLX 4-bit | 9B denso | No disponible | 48.8 tok/s en M5 Pro | No disponible en la ficha | Hugging Face (referenciado por el autor) |

No se dispone de una comparativa frente a humanizers de otros autores con metricas homogeneas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado solo en ingles (tags y model card indican en); no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: la model card explicita la necesidad de comprobaciones de fidelidad (retencion de numeros, control de bucles); en la evaluacion la fidelidad mecanica es del 60.9%, lo que implica que en aproximadamente 4 de cada 10 borradores se detecta algun fallo mecanico.
- La tasa de aprobacion se midio con un detector surrogate calibrado (ecogpt/dualdet-v3-9b), no contra las APIs en vivo de GPTZero ni Pangram; los resultados no son directamente extrapolables a esos servicios.
- Ratio de longitud mediano 0.823x: el modelo tiende a acortar el texto respecto al original, lo que puede requerir post-procesado si se exige paridad de longitudes.
- El uso de esta tecnica para evadir sistemas de deteccion de IA tiene implicaciones eticas y posiblemente regulatorias segun el contexto (academico, editorial, contractual); el usuario debe evaluar la conformidad normativa.
- Licencia MRL (license other): no se especifica en la informacion disponible si permite uso comercial; consultar el archivo LICENSE del repo antes de produccion.
- Artefacto ligado a Apple Silicon: fuera de macOS/MLX no hay pesos verificados en la informacion disponible para vLLM, llama.cpp u Ollama.
- No se documentan parametros de contexto maxima ni pruebas de estabilidad con prompts extremadamente largos.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector surrogate: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante MLX del detector: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Variantes Mini: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit y https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Perfil del desarrollador: https://huggingface.co/karsten-ml
- Sitio de EcoGPT: https://ecogpt.com/
- EcoGPT EN: https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- PR de MLX sobre sliding-window attention: https://github.com/ml-explore/mlx/pull/5214
