# ai-forever/Viridian-1-8B-Preview-SFT-Flash

## Resumen

Viridian-1-8B-Preview-SFT-Flash es un modelo de lenguaje híbrido decoder-only de 8.351 millones de parámetros desarrollado por ai-forever (Sber). Combina 24 capas KDA (atención lineal) con 8 capas MLA conectadas mediante Attention Residuals, y prescinde por completo de codificación posicional explícita (NoPE). La variante Flash adapta los bloques MLA para usar Qwen Sparse Attention (QSA) junto con sliding-window attention y attention sinks, logrando aceleraciones superiores a 4× en cargas de contexto largo.

El modelo fue entrenado con 5,3 billones de tokens en preentrenamiento, 400.000 millones en midtraining y 21.600 millones en SFT, con énfasis en matemáticas y tareas agénticas. Incorpora una cabeza MTP (multi-token prediction) de 250 millones de parámetros para decodificación especulativa. Esta versión SFT Flash ofrece una ventana efectiva de 262.144 tokens (extensible a 1M según el autor), con soporte para inglés y ruso, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida decoder-only (24 capas KDA + 8 capas MLA con Attention Residuals, NoPE) |
| Parametros totales | 8.351.287.882 (modelo principal) + 250M (cabeza MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens efectivos (extensible a 1M según el autor) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se organiza en ocho grupos intercalados que combinan 24 capas KDA (atención lineal) con 8 capas MLA, unidas mediante Attention Residuals. El modelo emplea NoPE (sin codificación posicional explícita) y una cabeza MTP de 250 millones de parámetros para decodificación especulativa. En la variante Flash, los bloques MLA incorporan Qwen Sparse Attention (QSA), sliding-window attention y attention sinks, lo que según el autor proporciona más de 4× de aceleración en contexto largo.

El entrenamiento se estructuró en tres fases: preentrenamiento con 5,26 billones de tokens a 4K de contexto; midtraining en tres etapas (151.030 millones a 4K, 150.860 millones a 64K y 100.120 millones a 256K); y SFT con 21.600 millones de tokens a 64K. La etapa Flash de midtraining y SFT añadió 33.000 millones y 4.000 millones de tokens respectivamente a 256K. Se aplicó model souping con pesos EMA tras cada etapa para mejorar la estabilidad de los checkpoints. Todos los datos de entrenamiento son públicos bajo licencias permisivas.

## Capacidades

- Generación de texto en inglés y ruso con plantilla ChatML v5.
- Razonamiento matemático y resolución de problemas (foco principal del entrenamiento).
- Tareas agénticas y razonamiento multi-paso (el autor indica énfasis en agentic tasks).
- Modo de razonamiento activable mediante el parámetro `reasoning=True` en la plantilla de chat.
- Procesamiento de contexto largo: ventana efectiva de 262.144 tokens con 100% de recall en tareas NIAH según el autor.
- Decodificación especulativa mediante la cabeza MTP de 250M de parámetros.
- Soporte de serving acelerado con vLLM mediante plugin incluido.
- Parámetros de muestreo recomendados: temperature=0.7, top_p=0.95, repetition_penalty=1.05.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o artículos de más de 200.000 tokens en una sola pasada gracias a su ventana efectiva de 262.144 tokens, manteniendo el recall en tareas de aguja en pajar según el autor.
- Asistentes conversacionales en ruso e inglés: la plantilla ChatML v5 y el modo de razonamiento activable permiten construir chatbots multi-turno con trazas de razonamiento explícitas para dominios técnicos en ambos idiomas.
- Automatización de tareas matemáticas y de cálculo: el entrenamiento centrado en matemáticas y el modo reasoning lo hacen adecuado para pipelines de resolución de problemas numéricos con verificación paso a paso.
- Flujos agénticos multi-paso: el énfasis en agentic tasks durante el entrenamiento permite integrarlo en orquestadores que requieran planificación y ejecución de subtareas encadenadas.
- Serving de alta concurrencia con contexto largo: la variante Flash, con QSA, SWA y attention sinks, está diseñada para despliegues vLLM donde la latencia en ventanas de 256K es crítica (más de 4× de aceleración según el autor).
- Investigación en arquitecturas híbridas: al publicarse recetas completas de entrenamiento, configuraciones y código de evaluación, sirve como base reproducible para estudiar KDA, MLA y Attention Residuals sin codificación posicional.
- Generación con decodificación especulativa: la cabeza MTP de 250M permite acelerar la inferencia en producción cuando se integra con frameworks que soporten speculative decoding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,7 GB solo para los pesos del modelo principal (8.351 millones de parámetros), más overhead de activaciones y KV cache; con contexto de 262K la memoria de activaciones crece de forma significativa.
- La cabeza MTP añade 250 millones de parámetros adicionales (unos 0,5 GB en bfloat16).
- GPU recomendadas: no disponible en la información proporcionada; el autor indica usar GPU NVIDIA y servir con vLLM para contexto largo acelerado.
- Cabe en GPU consumer: no disponible de forma explícita; en bfloat16 los pesos rondan los 16,7 GB, lo que excede GPUs de 16 GB y requiere al menos 24 GB (por ejemplo, RTX 3090/4090) para pesos sin cuantizar, sin contar activaciones.
- Opciones de despliegue: Transformers (ruta PyTorch KDA portable, solo referencia), vLLM 0.34.0 con plugin incluido (recomendado para serving acelerado).
- Latencia y throughput estimados: no disponible; el autor indica más de 4× de speedup en cargas de contexto largo para la variante Flash frente a la versión estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viridian-1-8B-Preview-SFT-Flash | 8,35B (+250M MTP) | 262.144 (extensible a 1M) | Híbrida KDA+MLA, NoPE, Flash con QSA | Apache 2.0 | Hugging Face (preview) |
| Viridian-1-8B-Preview-SFT (estándar) | 8,35B | 64K de entrenamiento (contexto efectivo no especificado) | Híbrida KDA+MLA, NoPE | Apache 2.0 | Hugging Face (preview) |
| Viridian-1-8B-Midtrain-256K-Flash-Preview | 8,35B | 256K | Híbrida KDA+MLA, Flash | Apache 2.0 | Hugging Face (preview) |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión preview: el autor advierte de que la versión completa, con mayor presupuesto de preentrenamiento, alineamiento RL agéntico y cuantizaciones, llegará más adelante.
- Idiomas limitados a inglés y ruso; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks en la información disponible.
- La ruta PyTorch KDA portable está pensada solo para inferencia de referencia; para producción se recomienda vLLM con el plugin incluido.
- Requiere `trust_remote_code=True` en Transformers, con el riesgo de ejecución de código personalizado que ello implica.
- La ventana efectiva de 262.144 tokens incluye prompt y salida; el contexto de entrenamiento de 64K está registrado en `max_position_embeddings`.
- No se especifican sesgos conocidos ni restricciones adicionales más allá de la licencia Apache 2.0.
- El repositorio ocupa 33,4 GB, lo que implica requisitos de almacenamiento considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Checkpoint Pretrain: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Checkpoint Midtrain 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Checkpoint Midtrain 64K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Checkpoint Midtrain 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Checkpoint Midtrain 256K Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- Checkpoint SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
