# kommandant/ASLAN-4B

## Resumen

ASLAN-4B es un modelo de lenguaje de 4.000 millones de parámetros orientado al turco, desarrollado por el usuario kommandant sobre el modelo base `empero-ai/Qwen3.8-4B-Distill`, que a su vez se apoya en la arquitectura híbrida Qwen3.5-4B. El modelo se ha construido mediante destilación de conocimiento desde un modelo de embeddings turco, `BILGEM-AI/Bilge-embedding-1B` (2048 dimensiones), desarrollado por TÜBİTAK BİLGEM, con el objetivo de transferir capacidad de representación semántica en turco a un modelo generativo causal.

La innovación principal es la técnica de destilación de representaciones multicapa (Multi-Layer Representation Knowledge Distillation) combinada con un anclaje CausalLM (CausalLM Anchor), que permite inyectar el conocimiento del modelo de embeddings sin destruir la capacidad generativa del modelo base. Todo el proceso de entrenamiento y cuantización se realizó sobre una GPU Intel Arc B580 con 12 GB de VRAM (XPU), y la conversión a GGUF empleó una matriz de importancia (`imatrix`) calculada con textos de calibración en turco.

El modelo se distribuye únicamente en formato GGUF, con versiones Q4_K_M (2,6 GB) y BF16 (7,9 GB), bajo licencia Apache 2.0. Su relevancia radica en ser un ejemplo de adaptación eficiente de un modelo pequeño a un idioma específico mediante destilación desde embeddings, con mejoras medibles en aritmética en turco (GSM8K-tr) manteniendo el rendimiento en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrida (base Qwen3.5-4B, según model card) |
| Parámetros totales | 4B (aproximado, según nombre y base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de ejecución con `-c 8192`) |
| Tipos de cuantización | Q4_K_M, BF16 |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `empero-ai/Qwen3.8-4B-Distill`, descrito en la model card como basado en la arquitectura híbrida Qwen3.5-4B. Sobre esta base se aplicó una destilación de conocimiento desde el modelo de embeddings `BILGEM-AI/Bilge-embedding-1B` de 2048 dimensiones, mediante la técnica Multi-Layer Representation Knowledge Distillation, que alinea las representaciones intermedias del modelo estudiante con las del modelo profesor, complementada con un CausalLM Anchor que preserva la capacidad de generación autoregresiva.

El conjunto de datos empleado es `BILGEM-AI/BILGE-Wiki-Tr-Plus`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización GGUF se realizó con `imatrix` calculada sobre textos de calibración en turco, lo que mejora la fidelidad de la cuantización para ese idioma. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la arquitectura base.

## Capacidades

- Generación de texto en turco e inglés.
- Razonamiento aritmético y resolución de problemas matemáticos (evaluado en GSM8K en turco e inglés).
- Razonamiento de cadena de pensamiento (el benchmark en inglés usa `gsm8k_cot` con 8 ejemplos).
- Representación semántica mejorada en turco gracias a la destilación desde un modelo de embeddings.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües limitadas a turco e inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia en turco para atención al cliente: el modelo puede mantener conversaciones multi-turno en turco con contexto de hasta 8192 tokens (configuración recomendada), adecuado para soporte de primer nivel en empresas turcohablantes.
- Resolución de problemas matemáticos en turco: su mejora en GSM8K-tr (53-60 % frente al 6,7 % del base Qwen3.5-4B) lo hace útil para herramientas educativas de tutoría matemática en turco.
- Búsqueda semántica y recuperación aumentada (RAG) en turco: la destilación desde un modelo de embeddings de 2048 dimensiones mejora la representación semántica, lo que puede aprovecharse en pipelines de recuperación de documentos en turco.
- Generación de contenido editorial en turco: redacción de textos, resúmenes y paráfrasis con calidad aceptable en un modelo de 4B ejecutable en hardware de consumo.
- Despliegue en hardware modesto: la versión Q4_K_M de 2,6 GB permite ejecución en GPUs de consumo y en CPU mediante llama.cpp, útil para prototipos y aplicaciones de borde.
- Traducción y adaptación turco-inglés: el modelo maneja ambos idiomas y puede emplearse en tareas de traducción asistida o localización de contenido.
- Experimentación académica en destilación: sirve como caso de estudio reproducible de destilación de embeddings a un modelo causal en un idioma de recursos medios.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado | Métrica |
|---|---|---|---|
| GSM8K-tr (primeras 30 preguntas) | Qwen3.5-4B-Q4_K_M (base) | 2/30 (6,7 %) | Precisión, 7,34 s/pregunta |
| GSM8K-tr (primeras 30 preguntas) | Qwen3.8-4B-Base-Q4_K_M | 12/30 (40,0 %) | Precisión, 5,57 s/pregunta |
| GSM8K-tr (primeras 30 preguntas) | ASLAN-4B-Q4_K_M | 16-18/30 (53,3-60,0 %) | Precisión, 4,53-4,71 s/pregunta |
| GSM8K (inglés, `gsm8k_cot`, lm-eval, --limit 50, 8-shot) | empero-ai/Qwen3.8-4B-Distill (base) | 0,720 | `flexible-extract` |
| GSM8K (inglés, `gsm8k_cot`, lm-eval, --limit 50, 8-shot) | ASLAN-4B (BF16 merged) | 0,720 | `flexible-extract` |
| GSM8K (inglés, `gsm8k_cot`, lm-eval, --limit 50, 8-shot) | ASLAN-4B (BF16 merged) | 0,700 | `strict-match` |

Nota: con `temperature=0.6` y muestreo múltiple, ASLAN-4B-Q4_K_M osciló entre 12 y 18 aciertos de 30 (40,0-60,0 %). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para Q4_K_M (2,6 GB de pesos) y 8-9 GB para BF16 (7,9 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; 10-12 GB para BF16. El autor entrenó y cuantizó en una Intel Arc B580 (12 GB).
- Compatibilidad con GPU de consumo: sí; cabe en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 y similares. En GPUs de 8 GB, la versión Q4_K_M deja margen para contexto.
- Opciones de despliegue: llama.cpp (recomendado por el autor), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio. No se documenta soporte para vLLM o TGI.
- Latencia y throughput: el autor reporta 4,53-4,71 s/pregunta en GSM8K-tr con Q4_K_M, frente a 7,34 s/pregunta del base Qwen3.5-4B, sobre Intel Arc B580.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-tr | Licencia | Formato |
|---|---|---|---|---|---|
| ASLAN-4B | 4B | no disponible | 53,3-60,0 % | Apache 2.0 | GGUF |
| empero-ai/Qwen3.8-4B-Distill | 4B | no disponible | 40,0 % | Apache 2.0 | no disponible |
| Qwen3.5-4B (base) | 4B | no disponible | 6,7 % | no disponible | no disponible |

No se dispone de datos de otros modelos turcos comparables (por ejemplo, modelos de la familia Trendyol o Cosmos) en la información proporcionada, por lo que la comparativa se limita a los modelos evaluados por el autor.

## Limitaciones y advertencias

- El modelo está entrenado principalmente para turco e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea limitado.
- El conjunto de evaluación es reducido (30 preguntas en GSM8K-tr, 50 en GSM8K inglés), por lo que las cifras tienen alta varianza y no deben extrapolarse sin cautela.
- Riesgo de alucinación inherente a modelos de 4B; no se documentan evaluaciones de fidelidad factual.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad.
- La licencia del modelo es Apache 2.0, pero el modelo profesor (`BILGEM-AI/Bilge-embedding-1B`) está bajo Bilge Community License 1.0 y el dataset bajo condiciones de BİLGEM; conviene revisar la compatibilidad para uso comercial, ya que la atribución "Built with Bilge" se exige explícitamente.
- El modelo se distribuye únicamente en GGUF; no hay pesos en safetensors, lo que limita el ajuste fino directo.
- No se especifica la longitud de contexto nativa; la configuración recomendada es 8192 tokens.
- No hay soporte documentado de tool calling ni de modo de razonamiento explícito con etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kommandant/ASLAN-4B
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Modelo profesor (embeddings): https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Dataset: https://huggingface.co/datasets/BILGEM-AI/BILGE-Wiki-Tr-Plus
- Licencia Bilge: https://bilge.gov.tr/license
