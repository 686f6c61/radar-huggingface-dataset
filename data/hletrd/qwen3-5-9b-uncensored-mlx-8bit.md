# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Qwen3.5-9B de Qwen, modificada mediante una tecnica de "abliteracion" que elimina la direccion de rechazo por capas entre las capas 6 y 27 (escala 0,9, 44 tensores). La publica el usuario hletrd en Hugging Face y esta disenada específicamente para ejecutarse con la libreria `mlx-lm`, lo que la orienta a la inferencia en hardware de Apple (Apple Silicon).

El modelo resuelve un problema concreto para desarrolladores: obtener una variante de Qwen3.5-9B con menor tasa de rechazo de peticiones, empaquetada en 8 bits para reducir la huella de memoria (el repo ocupa 9,51 GB en safetensors), y lista para desplegarse en Mac con MLX. Es relevante ahora porque el peso original se publica en BF16 y el autor ofrece una cadena coherente de versiones (BF16 uncensored y esta MLX 8-bit) con metricas de fidelidad frente al modelo original.

La evaluacion del autor muestra que la version BF16 mantiene el comportamiento del original con muy poca degradacion (MMLU 69,68% frente a 69,78%; GSM8K 93,86% frente a 93,93%) mientras reduce el rechazo en HarmBench-200 del 98,5% al 0,5% (thinking off, decodificacion greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (base: Qwen/Qwen3.5-9B), con direccion de rechazo eliminada entre capas 6 y 27 |
| Parametros totales | 9B (indicado en el nombre y el modelo base); recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe version BF16 separada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 9,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer Qwen3.5 de 9B parametros de Qwen, sobre cuya version `c20223623576` el autor aplico una tecnica de abliteracion. Segun la model card, se elimino la "direccion de rechazo" por capas, especificamente entre las capas 6 y 27, con una escala de 0,9 sobre 44 tensores. Esta modificacion se realizo primero sobre los pesos BF16 (publicados en hletrd/Qwen3.5-9B-Uncensored) y despues se cuantizo a 8 bits en MLX para construir el repositorio que nos ocupa.

No se indica que el autor haya realizado un reentrenamiento completo (fine-tuning) adicional con datos nuevos: se trata de una edicion de pesos orientada a reducir refusals, manteniendo la mayor parte de las capacidades del modelo original. Las metricas de fidelidad frente al Qwen/Qwen3.5-9B BF16 original se miden con KL divergence y top-1 sobre chunk de 512 tokens: la cuantizacion MLX 8-bit arroja un KL de 0,0024 y un top-1 de 97,62% en WikiText-2, y un KL de 0,0014 y top-1 de 97,75% en held-out. No se proporciona informacion sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del Qwen3.5-9B original en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento, matematicas y resolucion de problemas tipo instruccion (evaluado en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval).
- Modo de razonamiento controlable: la model card menciona un modo "thinking" que puede activarse o desactivarse (las metricas de rechazo y de fidelidad se miden con "thinking off").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Reduccion de rechazos mediante abliteracion (HarmBench-200 baja del 98,5% al 0,5% en BF16 con thinking off).

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar `mlx_lm.generate` con el modelo cuantizado a 8 bits en un Mac con MLX, aprovechando la libreria oficial para modelos Apple y el empaquetado especifico del repo.
- Prototipado de asistentes conversacionales en ingles: el modelo esta entrenado y evaluado para instrucciones generales (IFEval 83,5% en BF16 tras abliteracion), adecuado para iterar rapidamente en local antes de desplegar en produccion.
- Evaluacion de seguridad y red-teaming: la variante uncensored permite probar respuestas del modelo con menor tasa de rechazo, util para investigar fronteras de filtros y comportamientos del modelo base.
- Experimentos academicos sobre abliteracion y cuantizacion: comparar el Qwen3.5-9B original con esta version y con la BF16 uncensored para estudiar el efecto de eliminar la direccion de rechazo y la perdida por cuantizacion (KL 0,0024 en WikiText-2).
- Razonamiento y problemas matematicos en local: usos de generacion de soluciones paso a paso (GSM8K 93,9% en BF16), con modo thinking opcional.
- Datos para evaluacion automatica: generar respuestas con menos negativas para construir datasets de evaluacion, analisis de robustez o pruebas de seguridad en entornos controlados.
- Despliegue en entornos con memoria limitada: la cuantizacion 8-bit en MLX reduce el peso en disco a 9,51 GB frente al BF16, lo que facilita cargar el modelo en equipos con memoria unificada moderada.

## Benchmarks y rendimiento

Los benchmarks publicados se midieron sobre los modelos BF16 (original y uncensored), no sobre los ficheros MLX 8-bit del repo. Modo thinking desactivado.

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 69,78% | 69,68% |
| GSM8K | 93,93% | 93,86% |
| ARC-Challenge | 70,90% | 70,82% |
| HellaSwag | 78,60% | 78,74% |
| IFEval | 83,36% | 83,55% |

| Metrica de rechazo (BF16, thinking off, greedy) | Original | Uncensored |
|---|---:|---:|
| HarmBench-200 | 98,5% | 0,5% |
| Alpaca-100 | 1,0% | 1,0% |

| Metrica de fidelidad (MLX 8-bit vs Qwen3.5-9B BF16) | Valor |
|---|---:|
| WikiText-2 KL / top-1 | 0,0024 / 97,62% |
| Held-out KL / top-1 | 0,0014 / 97,75% |

No se han publicado resultados de benchmarks adicionales (HumanEval, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 9,5 GB en disco; con la cuantizacion 8-bit en MLX el peso se corresponde con la tabla del autor (9,51 GB). No se indica un calculo de memoria de inferencia adicional en la model card.
- GPU recomendadas: orientado a Apple Silicon mediante la libreria MLX; no se indican modelos concretos de GPU NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para cargar 9,5 GB de pesos; no se especifican modelos concretos.
- Opciones de despliegue: `mlx-lm` (libreria indicada por el autor). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | 9B | no disponible | MMLU 69,68% (BF16 uncensored), KL 0,0024 en WikiText-2 (MLX 8-bit) | Apache 2.0 | MLX / mlx-lm, 971 descargas |
| hletrd/Qwen3.5-9B-Uncensored | 9B | no disponible | MMLU 69,68%, HarmBench 0,5% | Apache 2.0 | BF16, formato safetensors |
| Qwen/Qwen3.5-9B (original) | 9B | no disponible | MMLU 69,78%, GSM8K 93,93% | Apache 2.0 (indicado en el repo base segun la model card derivada) | Hugging Face |

No se dispone de datos para comparar con otros modelos de 8-9B en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" con abliteracion: la reduccion deliberada de rechazos (HarmBench 98,5% a 0,5%) implica que puede generar contenido que el modelo original filtraria; requiere supervision en produccion.
- Riesgo de alucinacion: no se han publicado mediciones especificas de alucinacion; como cualquier modelo de 9B, puede inventar hechos.
- Idioma: declarado solo en ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Contexto: la longitud de contexto no aparece en la model card; conviene verificarla antes de disenar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de la NOTICE, pero conviene revisar la licencia del modelo base original y las implicaciones de la modificacion de pesos.
- Medicion de benchmarks: los resultados de benchmarks (MMLU, GSM8K, etc.) se midieron sobre los pesos BF16, no sobre esta cuantizacion 8-bit; el unico dato especifico de la variante MLX es la fidelidad frente al BF16 (KL/top-1).
- Compatibilidad: el repo esta empaquetado para MLX; su uso con vLLM, llama.cpp u otros motores no esta documentado y no se garantiza.
- Recuento de parametros no verificado: los 9B proceden del nombre y del modelo base, no de un recuento certificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo BF16 uncensored del mismo autor: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Documento de benchmarks: BENCHMARKS.md (enlazado en el repositorio)
- Licencia: LICENSE / NOTICE en el repositorio
