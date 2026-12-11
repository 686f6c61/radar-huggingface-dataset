# ai-babai/giga-embeddings-0826-3b-lite-gguf

## Resumen

Giga Embeddings 3B Lite es una cuantización ternaria del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-3B-0826`, publicada por ai-babai. Su propósito es hacer viable la búsqueda semántica y el retrieval para RAG en ruso sobre hardware de consumo, sin GPU dedicada y con un consumo de memoria mínimo. El archivo GGUF ocupa 696 MB, aproximadamente una novena parte del BF16 original (6,308 GB), gracias al formato ternario `PTQ1_0` de PrismML (Bonsai).

El modelo base es un transformer de 3.150.605.312 parámetros orientado a generación de embeddings de 2.048 dimensiones, con pooling de media y normalización L2. Esta variante Lite no es un modelo generativo: es un encoder de frases que produce vectores para similitud semántica, con soporte para instrucciones de tarea mediante prefijos del tipo "Instruct: ... Query: ...". Los idiomas declarados son ruso e inglés, con especial énfasis en recuperación de documentos en ruso (RuBQ).

La relevancia actual reside en que demuestra que un modelo de embeddings de 3B puede comprimirse a menos de 700 MB manteniendo un nDCG@10 de 0,8025 en un subconjunto interno de RuBQ, lo que permite desplegar búsqueda semántica local en portátiles y equipos sin acelerador. La licencia MIT facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de embeddings), basado en `ai-sage/Giga-Embeddings-instruct-3B-0826` |
| Parámetros totales | 3.150.605.312 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por entrada (incluyendo tokens especiales) |
| Tipos de cuantización | Ternaria `PTQ1_0` (Bonsai, PrismML); el modelo base ofrece BF16, Q4_K_M, IQ2_M, IQ2_XS + Q4_K |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (ejecutable en Prism llama.cpp) |
| Dimensión de embedding | 2.048, mean-pooled y L2-normalizada |
| Tamaño del archivo | 696 MB (repo: 0,7 GB) |
| Modelo base | ai-sage/Giga-Embeddings-instruct-3B-0826 |
| Cuantizado por | ai-babai |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3B parámetros especializado en embeddings de frases, con un cabezal de pooling de media y normalización L2 que produce vectores de 2.048 dimensiones. Está diseñado para recibir instrucciones de tarea: las consultas se prefijan con "Instruct: \<descripción de la tarea\>\nQuery: \<texto\>", mientras que los documentos se codifican como texto plano. Esta separación entre instrucción y contenido permite adaptar el mismo modelo a distintos dominios de retrieval sin reentrenamiento.

La innovación principal de esta ficha no está en el entrenamiento del modelo base, sino en la cuantización: el formato ternario `PTQ1_0` de PrismML (Bonsai) reduce los pesos a valores {-1, 0, +1} con escalas, logrando una compresión de aproximadamente 9x respecto a BF16. Según la model card, la calidad se midió sobre pesos dequantizados y la paridad del formato empaquetado se verificó por separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda por vectores.
- Recuperación de pasajes (retrieval) para pipelines RAG, con soporte de instrucciones de tarea.
- Búsqueda semántica multilingüe limitada a ruso e inglés.
- Codificación de consultas y documentos con prefijos diferenciados ("Instruct:" / "Query:").
- Producción de vectores de 2.048 dimensiones, mean-pooled y L2-normalizados, listos para índices vectoriales.
- Inferencia en CPU pura (Windows x64, Linux x86-64/ARM64, macOS Intel y Apple Silicon con Metal).
- Servidor compatible con la API `/v1/embeddings` de Prism llama.cpp.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica local en ruso: indexar una base documental y consultar con lenguaje natural desde un portátil sin GPU, gracias a los 696 MB del GGUF y a la ejecución en CPU con Prism llama.cpp.
- RAG sobre corpus rusos en entornos con recursos limitados: recuperar pasajes relevantes de una base de conocimiento para alimentar a un LLM generativo, usando el prefijo de instrucción para adaptar la tarea de retrieval.
- Asistencia documental en estaciones de trabajo sin acelerador: desplegar `llama-server` con `--embeddings` en Windows o Linux y consumir la API `/v1/embeddings` desde una aplicación interna.
- Deduplicación y clustering de documentos: generar embeddings de pasajes y agrupar por similitud coseno para detectar contenido duplicado o temáticamente próximo en corpus bilingües ru/en.
- Motor de búsqueda para wikis y bases de conocimiento corporativas: el modelo está entrenado y evaluado sobre RuBQ (Wikipedia en ruso), lo que lo hace adecuado para documentación enciclopédica y técnica en ese idioma.
- Prototipado rápido de sistemas de recomendación de contenido: calcular similitud entre artículos o fichas y sugerir elementos relacionados sin infraestructura de GPU.
- Filtrado previo en pipelines de moderación o clasificación: usar los embeddings como特征 de entrada para clasificadores ligeros sobre texto ruso.

## Benchmarks y rendimiento

Resultados de retrieval en un subconjunto interno de RuBQ (192 consultas, 4.096 documentos), según la model card:

| Variante | Tamaño | nDCG@10 | MRR@10 | Recall@10 |
|---|---:|---:|---:|---:|
| BF16 GGUF | 6,308 GB | 0,90699 | 0,89958 | 0,99523 |
| Q4_K_M | 1,961 GB | 0,90553 | 0,89690 | 0,99523 |
| IQ2_M | 1,147 GB | 0,89200 | 0,88668 | 0,99349 |
| IQ2_XS + Q4_K | 989,2 MB | 0,87527 | 0,86915 | 0,98524 |
| PTQ1_0 Lite | 696 MB | 0,80254 | 0,78907 | 0,93924 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo GGUF de 696 MB cabe holgadamente en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no aplica para CPU; en macOS se ha verificado con Apple M4 Pro usando Metal (`-ngl 99`). En GPU NVIDIA/AMD sería necesario comprobar compatibilidad con Prism llama.cpp, no documentada en la ficha.
- Cabe en cualquier GPU de consumo por tamaño, pero el soporte de aceleración no está verificado más allá de Metal en Apple Silicon.
- Opciones de despliegue: Prism llama.cpp (`llama-server` con `--embeddings`), con binarios para Windows x64, Ubuntu x86-64, Ubuntu ARM64, macOS Apple Silicon y macOS Intel. No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp estándar.
- Configuración recomendada: `-c 1024`, `-ngl 0` en CPU, `--fit off`. La longitud de entrada por petición está limitada a 512 tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (RuBQ interno) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Giga Embeddings 3B Lite (PTQ1_0) | 3,15B | 512 | 0,80254 | MIT | GGUF ternario |
| Giga Embeddings 3B (BF16) | 3,15B | 512 | 0,90699 | MIT | GGUF |
| Giga Embeddings 3B (Q4_K_M) | 3,15B | 512 | 0,90553 | MIT | GGUF |
| Giga Embeddings 3B (IQ2_M) | 3,15B | 512 | 0,89200 | MIT | GGUF |

No se dispone de datos de otros modelos de embeddings comparables (por ejemplo, de la familia BGE, E5 o mE5) en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad notable frente a BF16: el nDCG@10 cae de 0,907 a 0,803 y el Recall@10 de 0,995 a 0,939; para aplicaciones sensibles a la precisión conviene usar Q4_K_M o IQ2_M.
- Contexto limitado a 512 tokens por entrada, incluyendo tokens especiales; no apto para documentos largos sin troceado previo.
- Solo ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto.
- Requiere el fork Prism llama.cpp y binarios específicos; no se garantiza compatibilidad con llama.cpp estándar, Ollama, vLLM o TGI.
- Los binarios para macOS Intel y Linux ARM64 no fueron probados con este archivo según la model card.
- Riesgo de sesgos y alucinaciones propio del modelo base: no se documentan evaluaciones de sesgo ni de robustez.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-sage/Giga-Embeddings-instruct-3B-0826` y del formato `PTQ1_0` de PrismML.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos; verificar la vigencia de los binarios y del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-lite-gguf
- GGUF Lite: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-lite-gguf/blob/main/giga-embeddings-0826-3b-lite-ptq1_0.gguf
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Colección GGUF de Giga Embeddings 0826: https://huggingface.co/collections/ai-babai/giga-embeddings-0826-gguf-llamacpp-and-ollama
- GGUF principal (BF16, Q4_K_M, IQ2_M, IQ2_XS): https://huggingface.co/ai-babai/giga-embeddings-0826-3b-gguf
- Repositorio Prism llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- Release Prism `prism-b10826-c9c34bc`: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b10826-c9c34bc
- README en ruso: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-lite-gguf/blob/main/README.ru.md
- Paper referenciado (arXiv:2608.23806): https://arxiv.org/abs/2608.23806
