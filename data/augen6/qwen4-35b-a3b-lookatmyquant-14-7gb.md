# augen6/Qwen4-35B-A3B-LookAtMyQuant-14.7GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB es una compresión post-entrenamiento del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La compresión la firma el usuario augen6 mediante la herramienta LookAtMyQuant, un compilador de cuantización que reduce los pesos de 69 GB (111 GB incluyendo la tabla n-gram y el embedding de entrada) a 14,7 GB en memoria, sin reentrenamiento ni ajuste fino. El resultado ocupa 21,69 GB en disco.

El objetivo es hacer viable un modelo de 35 mil millones de parámetros con 256 expertos enrutados por capa en equipos de consumo: Macs con 24 GB de memoria unificada y GPUs NVIDIA de 16 a 24 GB. La compresión combina trellis cuantizado con asignación de bits Lloyd-Max guiada por sensibilidad, aplicada de forma independiente a proyecciones densas, expertos enrutados y buckets de embedding y n-gram.

La relevancia de esta ficha radica en que demuestra que una cuantización agresiva (de 69 GB a 14,7 GB, aproximadamente 4,7 veces) puede mantener una precisión agregada del 88,59% en un suite de razonamiento largo de 263 ítems, superando al original de 16 bits (87,07%) y a la cuantización GGUF UD-Q2_K_XL de Unsloth (87,45%), que además requiere más memoria y disco. El modelo conserva modo de pensamiento con presupuesto de 14 336 tokens y decodificación especulativa opcional mediante un drafter de 51,9 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas de atención dispersa (40 capas totales) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | No disponible (el benchmark evalúa trazas de pensamiento de 0 a 16K tokens) |
| Tipos de cuantizacion | Trellis mixto con asignación de bits Lloyd-Max (rtr1–rtr4, lm4–lm8); niveles de 19,1 GB, 14,7 GB, 11,4 GB y splits de 5,3–13,5 GB y 3,5–10,6 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Formato propio de LookAtMyQuant (librería trellis); no es safetensors ni GGUF estándar |
| Memoria en inferencia | 14,7 GB |
| Tamaño en disco | 21,69 GB (incluye tabla n-gram e input embedding de 7,07 GB) |
| Expertos enrutados | 256 por capa |
| Tabla n-gram | 160 millones de filas, 7,07 GB en disco (v2, 100M tokens contados) |
| Runtime | LookAtMyQuant (Apple Silicon MLX y NVIDIA CUDA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas: 30 capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 capas de atención dispersa, con 256 expertos enrutados por capa. Esta combinación busca reducir el coste computacional de la atención en contextos largos manteniendo la capacidad de recuperación de información. El modelo incluye además una tabla n-gram de 160 millones de filas y un embedding de entrada que, en el original, suman 42 GB adicionales sobre los 69 GB de pesos del transformer.

El proceso de cuantización de LookAtMyQuant no reentrena el modelo. Aplica un planificador de precisión mixta guiado por sensibilidad que asigna tasas de bits individuales a cada componente: proyecciones densas, expertos enrutados y buckets de embedding y n-gram agrupados por frecuencia. La tabla n-gram v2 se almacena en disco con dos presupuestos (0 MB de RAM adicional) y reduce la divergencia KL factual un 29,3% respecto a la v1. La divergencia KL de siguiente token frente al original en trazas de pensamiento de 0 a 16K tokens es de 0,0495 nats por token. El autor publica además un drafter especulativo de 4 bits de 51,9 MB que acelera la decodificación sin pérdida (1,87 tokens por paso de verificación).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto configurable de hasta 14 336 tokens.
- Razonamiento matemático simbólico: resuelve problemas de competición tipo AIME y MATH-500 con pasos intermedios.
- Razonamiento científico de nivel experto (GPQA Diamond).
- Auditoría y seguimiento multi-hop en contextos largos (8K–32K tokens).
- Recuperación factual de entidades raras (PopQA, SimpleQA) mediante la tabla n-gram en disco.
- Decodificación especulativa con drafter de 51,9 MB, con salida greedy idéntica y ganancia de velocidad de 1,21 veces en Apple Silicon.
- Soporte de streaming de tokens vía API Python (runtime_mlx y runtime_cuda).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling y function calling: no documentado en la información disponible.

## Casos de uso

- Razonamiento matemático en local: el modelo resuelve problemas de competición (80% en AIME 2024+2025) con pasos explícitos, adecuado para entornos educativos o de investigación sin conexión a la nube que necesiten trazabilidad del razonamiento.
- Asistente de razonamiento científico en estaciones de trabajo con GPU de 24 GB: con 75% en GPQA Diamond, puede emplearse para revisión de hipótesis y preguntas de nivel posgrado en dominios como física o biología.
- Auditoría de documentos largos: la ventana de pensamiento de hasta 14 336 tokens y el 98,61% en tareas multi-hop de 8K–32K permiten rastrear referencias cruzadas en contratos, informes o código.
- Despliegue en Mac de 24 GB: con 14,7 GB en memoria y 64,7 tokens/s en M5 Max (78,4 con drafter), es viable como asistente de desarrollo local con modo de pensamiento activado.
- Recuperación factual sobre entidades raras: la tabla n-gram v2 en disco (0 MB de RAM extra) permite responder consultas sobre entidades poco frecuentes con un 26,7% en PopQA, igualando al modelo de 16 bits.
- Servicio de inferencia en GPU NVIDIA de 16–24 GB: con 162,7 tokens/s en H100 en decodificación plana, puede atender cargas de un solo flujo con latencia baja para prototipos y demos.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de la asignación de bits guiada por sensibilidad en modelos MoE, comparando las distintas variantes de la lineup del autor.

## Benchmarks y rendimiento

Evaluación sobre el suite de razonamiento largo de 263 ítems, con esfuerzo de razonamiento alto y presupuesto de pensamiento de 14 336 tokens, mismos IDs de prompt y calificación simbólica en todos los modelos:

| Benchmark | Este build (14,7 GB) | Unsloth UD-Q2_K_XL (16,16 GB) | Original 16 bits (69 GB) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas, % correcto) | 80,00% | 78,33% | 78,33% |
| MATH-500 nivel 5 (67 problemas, % correcto) | 98,51% | 100,00% | 97,01% |
| GPQA Diamond (64 problemas, % correcto) | 75,00% | 70,31% | 71,88% |
| Auditoría multi-hop 8K–32K (72 ítems, % correcto) | 98,61% | 98,61% | 98,61% |
| Puntuación combinada 263 ítems | 88,59% | 87,45% | 87,07% |

Recuperación factual (300 ítems retenidos de PopQA + SimpleQA): 29,0% global, 26,7% en PopQA de entidades raras, frente a 29,7% y 26,7% del BF16 original.

Velocidad de decodificación de un solo flujo (bs=1, suma de kernels por capa, no throughput de servidor):

| Hardware | Decodificación plana (tokens/s) | Con drafter de 51,9 MB (tokens/s) |
|---|---:|---:|
| NVIDIA H100 80 GB (CUDA) | 162,7 | 145,1 |
| Apple M5 Max (Metal / MLX) | 64,7 | 78,4 |

Divergencia KL de siguiente token frente al original en trazas de 0 a 16K: 0,0495 nats por token.

## Requisitos de hardware

- VRAM/RAM en inferencia: 14,7 GB para esta variante; 19,1 GB para la de mayor calidad; 11,4 GB para la más agresiva; 5,3 GB de pico para el split móvil.
- Almacenamiento: 21,69 GB en disco para esta variante (incluye tabla n-gram de 7,07 GB).
- GPU recomendadas: NVIDIA H100 80 GB (162,7 tokens/s), GPUs de 16–24 GB como RTX 4090 o RTX 4080; Apple Silicon con 24 GB de memoria unificada (M5 Max medido a 64,7 tokens/s).
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más; en Macs de 24 GB es el tier recomendado por el autor.
- Opciones de despliegue: runtime propio LookAtMyQuant vía `pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`, con soporte de Apple Silicon (MLX) y NVIDIA CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propietario.
- Latencia y throughput: 162,7 tokens/s en H100 y 64,7 tokens/s en M5 Max en decodificación plana de un solo flujo; el drafter mejora un 1,21 veces en Apple Silicon pero reduce el rendimiento en H100 (145,1 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria | Contexto | Precisión combinada (263 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este build (14,7 GB) | 35B totales / ~3B activos | 14,7 GB | No disponible | 88,59% | No disponible | Hugging Face, runtime propio |
| LookAtMyQuant 19,1 GB | 35B / ~3B activos | 19,1 GB | No disponible | 90,11% | No disponible | Hugging Face, runtime propio |
| Unsloth UD-Q2_K_XL | 35B / ~3B activos | 16,16 GB | No disponible | 87,45% | No disponible | GGUF estándar |
| Original 16 bits | 35B / ~3B activos | 69,0 GB | No disponible | 87,07% | No disponible | Hugging Face |

La comparación se limita a las variantes del mismo modelo base documentadas por el autor. No se dispone de datos de benchmarks de otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegarlo en producción.
- Idiomas: solo inglés documentado; el rendimiento en castellano u otros idiomas no está evaluado y podría degradarse respecto al original.
- Formato propietario: los pesos no son safetensors ni GGUF, por lo que no funcionan con vLLM, llama.cpp, Ollama o TGI; el despliegue queda atado al runtime LookAtMyQuant.
- Divergencia respecto al original: 0,0495 nats por token de KL en trazas largas; en tareas sensibles a la precisión (por ejemplo, MATH-500 nivel 5 baja de 97,01% a 98,51% pero no supera el 100% de Unsloth) conviene validar con evaluaciones propias.
- Riesgo de alucinación: la recuperación factual en entidades raras es del 26,7%, lejos de un sistema con recuperación externa; no debe usarse como fuente de verdad sin verificación.
- Contexto: la longitud máxima de contexto no está documentada; los benchmarks cubren hasta 32K tokens en tareas de auditoría, pero no se garantiza más allá.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria independiente de los resultados del autor.
- El drafter especulativo reduce el rendimiento en H100 (145,1 frente a 162,7 tokens/s); solo aporta en Apple Silicon.
- Fecha de creación del repositorio: 2026-12-12, según los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Variante 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Variante 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Split 5,3–13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Split móvil 3,5–10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
