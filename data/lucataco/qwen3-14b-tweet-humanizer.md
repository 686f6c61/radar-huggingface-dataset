# lucataco/Qwen3-14B-Tweet-Humanizer

## Resumen

Qwen3-14B-Tweet-Humanizer es un ajuste fino supervisado (SFT) seguido de DPO con regularización KL y RPO sobre el modelo base Qwen/Qwen3-14B, desarrollado por el usuario lucataco. Su propósito es reescribir borradores de tuits generados por IA (Claude Opus 5.5, Grok 4.7, GPT o modelos abiertos) para que pasen como texto escrito por una persona real en X (Twitter), preservando hechos, entidades, cifras y postura del borrador original.

El modelo se distribuye como checkpoint fusionado en BF16 (14.768.307.200 parámetros, repositorio de 29,5 GB) y está pensado para servirse sin sobrecarga adicional en vLLM, SGLang, llama.cpp o MLX. La relevancia actual reside en que aborda un problema concreto: la detección de contenido generado por IA en redes sociales y la pérdida de naturalidad en la escritura automática, con métricas propias de evasión de detectores y fidelidad semántica.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; los benchmarks reportados proceden del autor y deben interpretarse con cautela, ya que no se han validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino SFT + DPO con regularización KL + RPO |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 4096` |
| Tipos de cuantizacion | BF16 nativo; FP8 soportado en vLLM (`--quantization fp8`); GGUF vía llama.cpp; MLX |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de 14,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) y posteriormente una fase de preferencias con DPO (Direct Preference Optimization) con regularización KL y RPO (Reward Preference Optimization), según describe el autor. El resultado se publica como checkpoint fusionado en BF16, de modo que no requiere cargar adaptadores LoRA en inferencia.

El entrenamiento se apoya en el dataset lucataco/tweet-human-vs-ai-v2, con 29.885 filas de detector, 24.388 pares de reescritura y 2.741 autores estrictamente disjuntos. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del corpus más allá de estas cifras. Como innovaciones destacables, el autor menciona la evaluación con detectores independientes (detector-v2 y un detector Jacob v5 "zero-Goodhart") y el uso de BoN-4 (best-of-N con 4 muestras) para mejorar las métricas de fidelidad y naturalidad.

## Capacidades

- Reescritura de texto: transforma borradores de tuits generados por IA en texto con cadencia, estructura y fraseo propios de escritura humana.
- Preservación de contenido: mantiene hechos, entidades, números y postura del borrador original, según las métricas de fidelidad NLI reportadas (96,5% en el conjunto frontier).
- Control de estilo: el system prompt permite imponer restricciones como evitar hashtags, guiones largos, la antítesis "no es X, es Y" o detalles inventados.
- Generación de texto conversacional: pipeline `text-generation` con plantilla de chat de Qwen3.
- Modo thinking desactivable: el ejemplo de la model card usa `enable_thinking: false` para respuestas directas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales: no se documentan visión, audio ni modo thinking avanzado más allá del flag estándar de Qwen3.

## Casos de uso

- Reescritura de borradores para redes sociales: un pipeline de generación de contenido puede enviar el borrador de un LLM al humanizador antes de publicarlo, manteniendo los datos y la postura original y reduciendo la huella estilística de IA.
- Moderación y análisis de autenticidad: combinado con el detector del mismo autor (tweet-human-detector-v2), permite construir un ciclo de evaluación de contenido humano frente a IA en plataformas sociales.
- Generación de variantes de copy para marketing: a partir de un mensaje base, el modelo produce versiones con registro humano para campañas en X, con control de temperatura (0,78) y penalización de repetición (1,05) según el ejemplo del autor.
- Investigación sobre detección de IA: sirve como modelo de referencia para estudiar la evasión de detectores y la fidelidad semántica en tareas de reescritura controlada.
- Creación de contenido asistida para community managers: reescribir respuestas y publicaciones generadas por IA para que suenen naturales sin alterar cifras ni afirmaciones verificables.
- Servicio de inferencia de bajo coste: al ser un checkpoint fusionado BF16 con soporte FP8 en vLLM, permite desplegar el modelo en una sola GPU Hopper o Blackwell con prefix caching y latencia reducida.
- Evaluación de calidad de redacción: usar el modelo como referencia de estilo humano para medir la naturalidad de otros generadores en tareas de comparación ciega.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (200 borradores frontier no vistos y 114 borradores externos Opus 5.5):

| Conjunto | Métrica | Borrador IA crudo | SFT (N=1 / BoN-4) | DPO+RPO (N=1 / BoN-4) |
|---|---|---:|---:|---:|
| Frontier no visto (n=200) | detector-v2 pass @ 0,5 | 9,0% | 77,5% / 96,5% | 81,0% / 95,5% |
| Frontier no visto (n=200) | detector Jacob v5 independiente | 0,287 (16%) | 0,350 / 0,396 | 0,435 (38%) / 0,476 (46%) |
| Frontier no visto (n=200) | Voice Gate Clean / NLI Faithful | — | 76,5% / 90,5% | 91,5% / 96,5% (99,5% / 100% BoN-4) |
| Externo v5 Opus 5.5 (n=114) | detector-v2 pass @ 0,5 | 28,1% | 93,0% / 100,0% | 91,2% / 100,0% |
| Externo v5 Opus 5.5 (n=114) | detector Jacob v5 independiente | 0,114 (1,8%) | 0,334 / 0,378 | 0,341 (26,3%, 14,6×) / 0,393 (30,7%) |
| Externo v5 Opus 5.5 (n=114) | Voice Gate Clean / NLI Faithful | — | 80,7% / 91,2% | 95,6% / 98,2% (100% / 100% BoN-4) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 29,5 GB de pesos, por lo que se necesitan al menos 32 GB de VRAM para inferencia sin cuantizar.
- VRAM estimada en FP8: aproximadamente 15 GB de pesos, viable en GPUs de 24 GB con margen para caché KV.
- GPUs recomendadas: H100, H200, B200 (Blackwell), DGX Spark, según la model card; también A100 de 40/80 GB para BF16.
- GPU de consumo: en FP8 o GGUF cuantizado puede caber en RTX 4090 (24 GB) con contexto limitado; en BF16 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: vLLM (recomendado, con `--quantization fp8` y `--enable-prefix-caching`), SGLang, llama.cpp, MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-14B-Tweet-Humanizer | 14,77 B | no disponible (ejemplo a 4096) | Apache 2.0 | Reescritura de tuits con fidelidad factual |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible en esta ficha | Apache 2.0 | Modelo generalista de texto y razonamiento |
| lucataco/qwen3-14b-tweet-humanizer-dpo-v1 | 14,77 B (adaptador LoRA) | no disponible | Apache 2.0 | Adaptador del mismo autor para la misma tarea |
| lucataco/tweet-human-detector-v2 | no disponible | no disponible | no disponible | Detector de texto humano frente a IA |

La comparación con alternativas de la misma categoría (humanizadores de texto) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su comportamiento en castellano no está documentado.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre tuits reales puede heredar sesgos de estilo, registro y temática del corpus.
- Alucinación: aunque las métricas NLI reportan alta fidelidad (96,5% en frontier), no hay garantía absoluta de preservación de hechos; conviene validar cifras y entidades en producción.
- Contexto: la model card no especifica la longitud de contexto nativa; el ejemplo de servicio limita a 4096 tokens, lo que restringe entradas largas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para evadir detectores de IA, lo que puede entrar en conflicto con políticas de plataformas o normativas de transparencia.
- Benchmarks: todas las métricas proceden del autor y usan detectores propios; el propio autor reconoce el riesgo de sobreajuste a detectores (menciona un detector "zero-Goodhart" como mitigación), pero no hay validación externa.
- BoN-4: las mejores cifras requieren generar 4 muestras y seleccionar, lo que multiplica el coste de inferencia.
- Madurez: el repositorio tiene 45 descargas y 1 like en el momento de la consulta, lo que indica adopción muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucataco/Qwen3-14B-Tweet-Humanizer
- Adaptador LoRA asociado: https://huggingface.co/lucataco/qwen3-14b-tweet-humanizer-dpo-v1
- Detector ensemble: https://huggingface.co/lucataco/tweet-human-detector-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/lucataco/tweet-human-vs-ai-v2
- Dataset externo de evaluación: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
