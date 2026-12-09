# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-1.00ep es un modelo de recompensa (reward model) de tipo Bradley-Terry obtenido mediante ajuste fino supervisado del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B, que a su vez deriva de la arquitectura Llama 3.1 de 8B parametros. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas generadas por otros modelos de lenguaje, asignando una puntuacion escalar que refleja su calidad segun criterios de escritura, de modo que pueda emplearse como senal de recompensa en pipelines de RLHF, DPO o filtrado de datos sinteticos.

El modelo se ha entrenado sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup, lo que lo especializa en la evaluacion de textos narrativos, ensayos y contenido redactado en general, y no tanto en codigo o matematicas. Al estar construido sobre un backbone de 7.504.928.768 parametros con ventana de contexto de hasta 16.384 tokens durante el entrenamiento, puede puntuar pares o respuestas largas manteniendo la coherencia interna.

Su relevancia actual reside en la creciente demanda de reward models especializados y abiertos para alinear modelos generativos y para construir sistemas de evaluacion automatica (LLM-as-a-judge). Frente a los reward models genericos, este checkpoint ofrece una senal afinada en un dominio concreto (writing) y una implementacion de precision mixta (backbone BF16 con cabeza de puntuacion FP32) pensada para preservar la estabilidad numerica de la loss Bradley-Terry.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (num_labels=1) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento); contexto nativo del backbone Llama 3.1 no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (torch.float32, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone Llama 3.1 de 8B parametros (transformer decoder-only con atencion de tipo causal) y anade una cabeza de recompensa lineal (`score`) que proyecta el estado final a un escalar. La formulacion es la clasica de Bradley-Terry: el modelo aprende a ordenar pares (respuesta preferida, respuesta rechazada) mediante una loss logistica sobre la diferencia de puntuaciones. Durante el entrenamiento se empleo PyTorch FSDP2 con `max_length=16384` y truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una unica epoca sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup (ya deduplicado).

La innovacion tecnica destacable es el esquema de precision mixta: el backbone computa en BF16 mientras que los pesos maestros y la cabeza `score` junto con la loss Bradley-Terry se mantienen en FP32 estricto, y los pesos guardados se publican en FP32 completo. En inferencia se recomienda cargar el modelo en FP32 y convertir despues solo el backbone a BF16, dejando la cabeza en FP32 para preservar la fidelidad de la puntuacion. Se sugiere `flash_attention_2` como implementacion de atencion. No se documentan fases de RLHF, DPO ni datos de preferencia humana adicionales mas alla del ajuste supervisado sobre el dataset de destilacion.

## Capacidades

- Puntuacion escalar de respuestas: genera un score continuo por cada respuesta, util para ranking y seleccion.
- Evaluacion especializada en escritura: entrenado sobre el subconjunto `writing`, orientado a calidad narrativa, estilo y coherencia textual.
- Comparacion de pares: la formulacion Bradley-Terry permite ordenar dos respuestas comparando sus puntuaciones.
- Manejo de entradas largas: soporta hasta 16.384 tokens durante el entrenamiento, adecuado para ensayos y textos extensos.
- Integracion con transformers: se carga via `AutoModelForSequenceClassification` con `num_labels=1`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (segun tags del repositorio).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; al ser un reward model, su salida es una puntuacion, no texto generado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Filtrado de datos sinteticos: puntuar grandes lotes de respuestas generadas por un LLM y conservar solo las de mayor score para entrenar modelos posteriores, aprovechando la senal especializada en escritura.
- RLHF y DPO: usar el score como recompensa en pipelines de optimizacion de politicas orientadas a calidad de redaccion, con la cabeza FP32 para mayor estabilidad.
- Evaluacion automatica de contenido editorial: clasificar borradores de articulos, ensayos o copy segun su calidad estimada y priorizar revision humana sobre los peores.
- Benchmarking de modelos generativos en escritura: comparar las salidas de varios LLM sobre el mismo prompt usando el score como metrica relativa de calidad.
- Seleccion best-of-N en produccion: generar N candidatos con un modelo generador y elegir el de mayor puntuacion antes de devolverlo al usuario, reduciendo respuestas de baja calidad.
- Construccion de datasets de preferencia: dado un par de respuestas, derivar la etiqueta de preferencia a partir de la diferencia de scores para alimentar entrenamientos posteriores.
- Control de calidad en pipelines de contenido: integrar el modelo como etapa de scoring en un sistema de publicacion automatica, con umbrales configurables por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos (7.504.928.768 parametros x 4 bytes), mas activaciones y cache KV; en la practica requiere GPUs de 40 GB o mas (A100 40/80 GB, H100).
- Configuracion recomendada por el autor: backbone en BF16 (unos 15 GB de pesos) y cabeza `score` en FP32; aun asi la carga inicial en FP32 exige memoria suficiente para el checkpoint completo.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) en FP32 sin cuantizacion u offloading; no se documentan variantes cuantizadas oficiales.
- Opciones de despliegue: transformers con `flash_attention_2`, Text Embeddings Inference (segun tags) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-1.00ep | 7,5 B | 16.384 (entrenamiento) | Writing (subconjunto RubricHub) | no disponible | Hugging Face |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | 7,5 B | no disponible | Reward model generalista | no disponible | Hugging Face |
| Otros reward models de ~8B de la familia Llama 3.1 | ~8 B | variable | Generalista o por dominio | variable | Hugging Face |

La comparativa con alternativas externas no puede completarse con datos verificados en la informacion disponible; los datos de rendimiento frente al modelo base no se han publicado.

## Limitaciones y advertencias

- Especializacion estrecha: entrenado unicamente sobre el subconjunto `writing`, por lo que su senal puede ser poco fiable en codigo, matematicas, razonamiento cientifico o tareas factuales.
- Riesgo de sesgo hacia el estilo presente en el dataset de destilacion (ChuGyouk/RubricHub-RM-Distill-v1-dedup), que puede no representar la diversidad de estilos o idiomas deseados.
- Al ser un reward model, puede sufrir reward hacking si se usa como objetivo de optimizacion agresiva; se recomienda combinarlo con verificaciones humanas.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor; tratar como restringido hasta verificacion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Pesos en FP32 con repositorio de 30 GB: coste elevado de almacenamiento y de memoria en inferencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.
- La fecha de creacion del repositorio (2026-12-09) y la ausencia de descargas o likes sugieren un checkpoint reciente y sin validacion comunitaria amplia.
- No se documentan tecnicas de calibracion del score; los valores absolutos pueden no ser comparables entre dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- Repositorio del autor: https://huggingface.co/gyouk
