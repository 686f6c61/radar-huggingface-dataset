# Cat427/prismatic-beam

## Resumen
Prismatic Beam (v0.3.1) es un pequeno modelo de lenguaje de 110,1 millones de parametros desarrollado por el usuario Cat427 dentro de la familia "Prismatic". Se trata de un transformer pre-norm entrenado desde cero (from scratch) sobre texto web educativo (FineWeb-Edu), y posteriormente ajustado mediante fine-tuning supervisado en un unico turno conversacional con smol-smoltalk y pares generados localmente. Su relevancia radica en que demuestra el ciclo completo de entrenamiento de un SLM (small language model) en una sola GPU de consumo (NVIDIA RTX 5070 Ti de 16 GB), con codigo abierto y licencia Apache 2.0.

El modelo usa una arquitectura transformer estandar con RMSNorm, embeddings posicionales rotatorios (RoPE), MLP SwiGLU y embeddings atados (tied embeddings). Cuenta con 12 capas, anchura 768, 12 cabezas de atencion y una ventana de contexto de 1024 tokens. El vocabulario es de 32.768 tokens con BPE a nivel de byte entrenado sobre los datos de preentrenamiento. El autor advierte explicitamente de que el modelo produce respuestas con forma correcta y fluidez en ingles, pero con muchas imprecisiones factuales, sin capacidad aritmetica ni de razonamiento y sin soporte real multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm, RMSNorm, RoPE, MLP SwiGLU, tied embeddings |
| Parametros totales | 110,1 M (135.285.504 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | safetensors (bf16), GGUF (tag declarado en el Hub) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 12 capas con anchura 768, 12 cabezas de atencion, normalizacion pre-norm con RMSNorm, embeddings posicionales rotatorios (RoPE), MLP SwiGLU y embeddings atados entre entrada y salida. El vocabulario es de 32.768 tokens, construido con BPE a nivel de byte sobre el corpus de preentrenamiento.

El preentrenamiento se hizo en dos rondas sobre FineWeb-Edu (sample-10BT): la ronda 1 (v0.2) uso los ficheros 000 a 003 (~3,0B tokens, 48.000 pasos, LR pico 6e-4); la ronda 2 (v0.3) uso los ficheros 004 a 009 (~4,5B tokens nuevos, 68.000 pasos adicionales partiendo de los pesos de la ronda 1 con optimizador nuevo, LR re-warmed a 3e-4 durante 1.000 pasos y luego cosine decay hasta 3e-5). En total, aproximadamente 7,6B tokens y unas 26 horas de GPU. Se uso AdamW (beta 0,9/0,95, weight decay 0,1), grad clip 1,0, bf16 autocast, torch.compile y batches de 64 x 1.024 tokens por paso.

El fine-tuning conversacional consistio en una epoca (3.049 pasos, ~40 minutos) sobre smol-smoltalk (~450k conversaciones) mas 4.076 pares cortos de pregunta-respuesta generados localmente con Qwen4-35B-A3B y repetidos 10 veces (~41k), mezclados y barajados. La perdida se calcula solo sobre los tokens de respuesta del asistente, con AdamW, LR 1e-4 y sin weight decay. Todo el entrenamiento se realizo en una unica NVIDIA RTX 5070 Ti de 16 GB.

## Capacidades
- Generacion de texto en ingles con fluidez superficial y forma conversacional correcta en un unico turno.
- Respuesta a preguntas factuales simples (algunas correctas, muchas inventadas).
- Generacion creativa basica (poemas, historias cortas), con tendencia a repetir y divagar.
- No soporta tool calling ni function calling de forma fiable.
- No soporta agentes ni razonamiento multi-paso.
- No soporta conversaciones multi-turno con coherencia.
- No tiene capacidad aritmetica ni de razonamiento simbolico.
- No dispone de modo "thinking" ni etiquetas think.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso
- Docencia y aprendizaje sobre entrenamiento de SLMs: el repositorio incluye `prismatic.py` y `prismatic_chat.py`, lo que permite reproducir el pipeline completo (tokenizacion, preentrenamiento, fine-tuning y chat) en una GPU de consumo; util para cursos o talleres de formacion en IA.
- Experimentos de investigacion sobre scaling laws en regimen muy pequeno (100M) y sobre el efecto de rondas de preentrenamiento con datos nuevos, comparando curvas de val loss entre versiones (v0.2.0, v0.2.1, v0.3.0, v0.3.1).
- Base para ablaciones de arquitectura: al ser un transformer minimo con RMSNorm, RoPE, SwiGLU y tied embeddings, sirve como punto de partida para comparar variantes (por ejemplo, sustituir RoPE por ALiBi o cambiar el vocabulario) sin requerir recursos de datacenter.
- Generacion de texto corto en entornos con restricciones fuertes de memoria (edge, Raspberry Pi, portatiles sin GPU): con cuantizacion GGUF de 4 bits el modelo cabe en menos de 100 MB, lo que permite incrustarlo en aplicaciones de demostracion.
- Prototipado rapido de interfaces conversacionales de un solo turno: para validar pipelines de inferencia (FastAPI, llama.cpp, vLLM) antes de migrar a un modelo mayor, el modelo responde con forma de chat correcta en ingles.
- Generacion de historias infantiles simples: las versiones v0.1.x (105M, entrenadas solo con TinyStories) siguen disponibles como tags de git y producen cuentos sencillos para ninos, utiles en demos educativas.
- Benchmark interno de pipelines de evaluacion: por su bajo coste de inferencia, sirve para validar harnesses de evaluacion (perplejidad en FineWeb-Edu, evaluacion conversacional) antes de ejecutarlos con modelos grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta perdidas de validacion internas:

| Version | Etapa | Tokens de preentrenamiento | Val loss base (FineWeb-Edu) | Val loss chat (smol-smoltalk) | Fecha |
|---|---|---|---|---|---|
| v0.2.0 | base | 1,57B | 3,351 | 2,812 | 2026-12-09 |
| v0.2.1 | chat | 3,15B | 3,599 | 1,353 | 2026-12-09 |
| v0.3.0 | base | 7,60B | 3,084 | 2,563 | 2026-12-11 |
| v0.3.1 | chat | 7,60B | 3,653 | 1,298 | 2026-12-16 |

Las versiones v0.1.x (modelo de historias sobre TinyStories, 105M, vocabulario 8.192, contexto 512) reportan val loss sobre TinyStories (1,181 / 1,070 / 1,029 para 10k / 21,25k / 30k pasos), no comparable con la tabla anterior.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: ~220 MB de pesos mas cache KV; con contexto de 1024 tokens y 12 capas el cache KV es minimo (del orden de decenas de MB).
- VRAM estimada en cuantizacion GGUF Q4: por debajo de 100 MB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo se entreno en una NVIDIA RTX 5070 Ti de 16 GB, pero la inferencia cabe en GPUs mucho menores (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer y tambien en CPU (inferencia en CPU viable con llama.cpp).
- Opciones de despliegue: llama.cpp y Ollama (por la presencia de GGUF), vLLM y TGI (compatibles con safetensors y arquitectura transformer estandar), inferencia directa con PyTorch usando `prismatic.py`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (110M), en una RTX 4090 se espera un throughput de miles de tokens por segundo, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prismatic Beam v0.3.1 | 110,1M | 1024 | Apache 2.0 | Hugging Face (safetensors, GGUF) | Entrenado from scratch en una GPU consumer; solo ingles |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT (pesos) | Hugging Face | Referencia clasica; sin fine-tuning conversacional oficial |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Apache 2.0 | Hugging Face | Entrenado con corpus mayor y contexto doble; mejor calidad general |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | 10x mas parametros; calidad muy superior pero mas coste de inferencia |

## Limitaciones y advertencias
- El propio autor advierte de que muchas respuestas factuales son incorrectas o inventadas (por ejemplo, describe el Sol como un agujero negro supermasivo en una de las muestras).
- No tiene capacidad aritmetica ni de razonamiento: falla en operaciones como 12 x 12.
- No mantiene conversaciones multi-turno; el fine-tuning fue de un solo turno.
- Las respuestas tienden a extenderse y a repetirse (visible en las muestras de poesia y de consejos para dormir).
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Riesgo alto de alucinacion: no debe usarse en produccion para tareas factuales sin verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre FineWeb-Edu es esperable el sesgo tipico de corpus web, pero no hay analisis publicado.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con atribucion y sin garantia.
- Caveat de produccion: el modelo no es apto para atencion al cliente, agentes, tool calling ni tareas que requieran fiabilidad factual; su uso razonable es educativo, de investigacion o como componente de demostracion.

## Enlaces
- Hugging Face: https://huggingface.co/Cat427/prismatic-beam
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de fine-tuning conversacional: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de las versiones v0.1.x (historias): https://huggingface.co/datasets/roneneldan/TinyStories
- Codigo del modelo y del pipeline: `prismatic.py` y `prismatic_chat.py` incluidos en el repositorio de Hugging Face del modelo.
