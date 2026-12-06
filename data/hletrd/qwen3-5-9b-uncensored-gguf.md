# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. Se trata de un fine-tune de tipo "abliterated" en el que se ha eliminado una direccion de rechazo por capa de los pesos del modelo base, con el objetivo de reducir drasticamente la tasa de respuestas negativas ante peticiones que el modelo original rechazaria. El resultado es un modelo conversacional de aproximadamente 8.950 millones de parametros con licencia Apache 2.0.

El modelo conserva la arquitectura, el tokenizador y la cabeza de lenguaje del Qwen3.5-9B original; la intervencion se limita a los pesos que escriben en el flujo residual (capas 6 a 27, 44 tensores afectados, escala 0.9). Esto significa que las capacidades subyacentes de razonamiento, codigo y comprension multilingue del modelo base deberian mantenerse practicamente intactas, mientras que el comportamiento de rechazo se reduce del 98,5% al 0,5% sobre HarmBench segun los datos del autor.

La relevancia actual del modelo radica en su empaquetado practico: ofrece siete niveles de cuantizacion (desde Q8_0 de 9,53 GB hasta Q2_K de 3,92 GB) con metricas de divergencia KL y acuerdo top-1 frente al BF16 original, lo que permite desplegarlo en hardware de consumo mediante llama.cpp. Es un modelo pensado para escenarios donde se requiere un asistente sin filtros de rechazo y con control total sobre el despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix incluida |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision `c20223623576`) y aplica una modificacion de tipo abliteration: se elimina una direccion de rechazo proyectada sobre la media inofensiva por capa, con 65 canales de alta norma puestos a cero en las capas 6 a 27 (escala 0.9, 44 tensores en total). Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios. No se realizo un reentrenamiento completo ni un ajuste supervisado adicional segun la informacion disponible; la intervencion es puramente sobre pesos del flujo residual.

La cuantizacion se genero con llama.cpp e incluye una importance matrix (`.imatrix`, 8,72 MB) para mejorar la fidelidad de los formatos de baja precision. El autor publica metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 originales sobre fragmentos de 512 tokens, lo que permite evaluar la perdida de calidad por nivel de cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3.5-9B, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), aunque la model card no detalla el alcance.
- Razonamiento y codigo: presumiblemente conservados del modelo base, aunque la model card no aporta evaluaciones de capacidad.
- Reduccion drastica del rechazo: 0,5% en HarmBench-200 y 0,0% en Alpaca-100, frente al 98,5% y 0,0% del original.
- Soporte de etiquetas think del modelo base (modo thinking), segun la referencia del autor a "thinking off" en las mediciones.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con llama.cpp via `--jinja`.
- Idiomas: ingles declarado; el resto de idiomas del base no estan confirmados en esta ficha.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener dialogos multi-turno en llama.cpp con `-c 8192`, adecuado para prototipos donde el rechazo del modelo base resulta un obstaculo para la investigacion.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo y calidad con las metricas KL publicadas.
- Generacion creativa de ficcion y guiones: la eliminacion de la direccion de rechazo permite abordar tematicas que el modelo base evitaba, manteniendo el estilo del Qwen3.5-9B.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (5,68 GB) o IQ4_XS (5,26 GB) cabe en GPUs con 8 GB de VRAM, lo que facilita su uso en estaciones de trabajo modestas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye siete niveles con metricas KL y top-1, util para seleccionar el equilibrio tamano/calidad en pipelines de inferencia.
- Analisis de contenido multimodal: al declararse pipeline `image-text-to-text`, puede emplearse en tareas de descripcion o analisis de imagenes, aunque la model card no detalla el soporte real.
- Fine-tuning posterior sobre el modelo abliterated: al estar bajo Apache 2.0, puede servir como base para ajustes especificos sin restricciones de licencia.

## Benchmarks y rendimiento

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-9B) | 98,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Fidelidad de cuantizacion frente al BF16 original (fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0027 | 98,16% | 0,0014 | 98,19% |
| Q6_K | 7,36 GB | 0,0056 | 97,20% | 0,0033 | 97,22% |
| Q5_K_M | 6,49 GB | 0,0079 | 96,30% | 0,0057 | 96,58% |
| Q4_K_M | 5,68 GB | 0,0191 | 94,10% | 0,0172 | 94,21% |
| IQ4_XS | 5,26 GB | 0,0246 | 92,91% | 0,0238 | 93,25% |
| Q3_K_M | 4,68 GB | 0,0737 | 88,10% | 0,0752 | 87,94% |
| Q2_K | 3,92 GB | 0,1815 | 80,89% | 0,1973 | 80,75% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead de contexto. Q8_0 requiere ~10-11 GB; Q4_K_M ~6-7 GB; Q2_K ~4-5 GB.
- GPU recomendadas: A100 o H100 para Q8_0 con contextos largos; RTX 4090 (24 GB) para Q8_0 y Q6_K; RTX 3090/4080 (16 GB) para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, desde Q4_K_M o IQ4_XS en GPUs de 8 GB (RTX 3060 Ti, 4060 Ti), y Q2_K en GPUs de 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, y cualquier runtime compatible con GGUF. El ejemplo oficial usa `llama-cli -m ... --jinja -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-GGUF | 8,95 mil M | no disponible | Apache 2.0 | GGUF | Abliterated, 7 cuantizaciones, metricas KL publicadas |
| Qwen/Qwen3.5-9B (base) | 8,95 mil M | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de rechazo (98,5% HarmBench) |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion |

No se dispone de informacion sobre modelos comparables adicionales de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es apto para despliegues publicos sin moderacion externa.
- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La perdida de calidad por cuantizacion es notable en Q3_K_M (top-1 88,10%) y Q2_K (top-1 80,89%); para produccion se recomienda Q5_K_M o superior.
- No hay benchmarks de capacidad (razonamiento, codigo, matematicas) que confirmen que la abliteration no degrada el rendimiento del modelo base.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso es responsabilidad del desplegador.
- El pipeline declarado es `image-text-to-text`, pero no se detalla el soporte multimodal real ni la calidad en tareas de vision.
- Las mediciones de rechazo se realizaron en BF16 antes de la cuantizacion; el comportamiento de las versiones GGUF puede diferir ligeramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
