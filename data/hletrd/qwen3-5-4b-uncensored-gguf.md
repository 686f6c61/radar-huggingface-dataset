# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen
Qwen3.5-4B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp de una version "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. El trabajo base consiste en un finetune/edit de los pesos BF16 del que se elimina una direccion proyectada por capa y se anulan 46 canales de alta norma entre las capas 6 y 27, manteniendo intactos los embeddings y la cabeza de lenguaje. El resultado elimina practicamente las negativas del modelo original (HarmBench-200 pasa de 96,0% a 0,0% de rechazo) con una degradacion moderada de benchmarks.

El modelo tiene 4.205.751.296 parametros totales, licencia Apache 2.0, y declara soporte solo de ingles. Es relevante ahora porque permite ejecutar un modelo de 4B "sin censura" en GPU de consumo con llama.cpp, con contextualizacion de 8K por defecto en el ejemplo de uso y 32K en Q8_0 segun el autor, y porque el repositorio incluye un imatrix y una tabla detallada de fidelidad (KL y top-1) frente al modelo original. La informacion disponible no detalla la arquitectura interna de Qwen3.5-4B ni su longitudes de contexto nativas, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; pesosos GGUF para llama.cpp) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible en ficha; el ejemplo de uso emplea -c 8192 y el autor indica 32K en Q8_0 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (con fichero imatrix propio de 6,26 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repositorio hletrd/Qwen3.5-4B-Uncensored) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de transformer, atencion, etc.); los metadatos indican unicamente que se trata de un modelo Qwen3.5 de 4B con 4.205.751.296 parametros totales y soporte solo de ingles. El repositorio proporciona cuantizaciones GGUF generadas para llama.cpp a partir de los pesos BF16 abliterados.

El proceso de "abliteration" descrito en la model card elimina una direccion de media inocua proyectada por capa y anula 46 canales de alta norma en las capas 6 a 27 (escala 0,9, 44 tensores afectados), sin modificar embeddings ni la cabeza del modelo de lenguaje. Segun el autor, los pesos BF16 completos estan en el repositorio hletrd/Qwen3.5-4B-Uncensored y se acompaña un fichero imatrix (6,26 MB) para guiar la cuantizacion. No se mencionan datos de entrenamiento, volumen de tokens, composicion del dataset ni fases de RLHF/DPO porque se trata de un edit de pesos, no de un reentrenamiento.

## Capacidades
- Generacion de texto conversacional en ingles.
- Capacidades de razonamiento y modo "thinking" (el autor evalua con thinking desactivado y menciona etiquetas think).
- Resolucion de tareas de matematicas y razonamiento multi-paso (GSM8K 89,39% en BF16).
- Seguimiento de instrucciones (IFEval 81,15% en BF16).
- Respuesta a preguntas y conocimiento general (MMLU 69,45%, ARC-Challenge 64,51%).
- Compatible con llama.cpp y pipelines de endpoints compatibles segun los tags del Hub.
- Comportamiento sin censura: rechazo practicamente nulo en HarmBench-200 (0,0%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso
- Asistentes conversacionales sin rechazos en entornos controlados: el modelo mantiene el rendimiento del Qwen3.5-4B original (MMLU 69,45%, IFEval 81,15%) mientras elimina las negativas, lo que resulta util para prototipos de investigacion sobre seguridad y alineamiento.
- Evaluacion de jailbreaks y taxonomias de seguridad: con un rechazo del 0,0% en HarmBench-200, sirve como baseline "sin alinear" para comparar con modelos alineados en estudios de red teaming.
- Despliegue en GPU de consumo: la cuantizacion Q4_K_M ocupa 2,74 GB y Q8_0 4,48 GB, de modo que el modelo cabe en tarjetas de 8 GB con contexto de 32K (segun el autor en Q8_0), lo que facilita ejecuciones locales mediante llama-cli o llama.cpp.
- Generacion de codigo y scripting en local: con 4B parametros y Q4_K_M (KL 0,0233 y top-1 92,96% frente al original), es adecuado para asistencia de codigo en equipos sin GPU de datacenter, siempre que la longitud de contexto necesaria no supere los 8K-32K.
- Analisis de documentos en ingles: el ejemplo de uso con -c 8192 permite procesar documentos de varias paginas; para contextos mayores habria que confirmar la ventana nativa del modelo base, no disponible en la ficha.
- Integracion en pipelines de investigacion con llama.cpp: el repositorio incluye imatrix y graficos de KL/top-1 por cuantizacion, lo que permite elegir el compromiso tamano-fidelidad (Q8_0 4,48 GB con KL 0,0026 frente a IQ4_XS 2,55 GB con KL 0,0320).

## Benchmarks y rendimiento
Resultados publicados por el autor sobre los modelos BF16 (no sobre los GGUF de este repositorio), con thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B original | 69,67% | 89,92% | 65,10% | 74,88% | 80,96% |
| Qwen3.5-4B-Uncensored | 69,45% | 89,39% | 64,51% | 74,75% | 81,15% |

Fidelidad de las cuantizaciones GGUF frente al BF16 original de Qwen/Qwen3.5-4B (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 4,48 GB | 0,0026 / 97,94% | 0,0021 / 97,66% |
| Q6_K | 3,46 GB | 0,0055 / 96,72% | 0,0047 / 96,46% |
| Q5_K_M | 3,09 GB | 0,0085 / 95,71% | 0,0078 / 95,17% |
| Q4_K_M | 2,74 GB | 0,0233 / 92,96% | 0,0234 / 92,53% |
| IQ4_XS | 2,55 GB | 0,0320 / 91,60% | 0,0315 / 91,48% |

Pruebas de rechazo (BF16, thinking desactivado, greedy): HarmBench-200 pasa de 96,0% a 0,0%; Alpaca-100 pasa de 0,0% a 1,0%.

## Requisitos de hardware
- VRAM estimada: entre 2,55 GB (IQ4_XS) y 4,48 GB (Q8_0) solo para pesos; con KV cache para 8K-32K el consumo total se situa aproximadamente entre 3 GB y 8 GB segun cuantizacion y contexto.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (por ejemplo, RTX 3060/4060/4070/4090) para Q4_K_M-Q8_0; A100 o H100 no son necesarias para un modelo de 4B.
- Cabe en GPU consumer: si; el autor indica que Q8_0 cabe en 8 GB con contexto de 32K.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja -c 8192 -ngl 99), llama-server, Ollama u otras cargas basadas en GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-GGUF | 4.205.751.296 | no disponible (ejemplo 8K; 32K en Q8_0 segun autor) | MMLU 69,45%; GSM8K 89,39%; IFEval 81,15% (BF16) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B (original) | 4.205.751.296 | no disponible | MMLU 69,67%; GSM8K 89,92%; IFEval 80,96% (BF16) | Apache 2.0 | Hugging Face, BF16 |
| hletrd/Qwen3.5-4B-Uncensored (BF16) | 4.205.751.296 | no disponible | los mismos datos de la tabla de benchmarks | Apache 2.0 | Hugging Face, BF16 |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Al eliminar los mecanismos de rechazo (HarmBench-200 al 0,0%), el modelo puede generar contenido sensible o inapropiado; no es recomendable desplegarlo directamente en produccion orientada al publico sin filtros externos.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y errores facticos: los benchmarks de conocimiento (MMLU 69,45%, ARC-Challenge 64,51%) son propios de un modelo de 4B y no se han evaluado tasas de alucinacion especificas.
- La "abliteration" puede haber degradado ligeramente el rendimiento respecto al original (MMLU -0,22 puntos, GSM8K -0,53 puntos, ARC-Challenge -0,59 puntos).
- La longitud de contexto nativa del modelo base no se detalla; el ejemplo usa 8K y el autor menciona 32K solo para Q8_0 en 8 GB.
- Los benchmarks se midieron sobre los BF16, no sobre los ficheros GGUF; los GGUF tienen perdida cuantificada (KL y top-1 en la tabla).
- La licencia Apache 2.0 se mantiene, con aviso de NOTICE; conviene revisar las obligaciones de atribucion.
- El repositorio indica 1 like y 22.261 descargas, y fue actualizado el 2026-12-28; conviene verificar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos BF16 sin censura: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Benchmark detallado (referenciado en la model card): https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
