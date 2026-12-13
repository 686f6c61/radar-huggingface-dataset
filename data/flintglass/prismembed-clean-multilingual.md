# flintglass/PrismEmbed-Clean-Multilingual

## Resumen

PrismEmbed-Clean-Multilingual es un modelo de embeddings de frases (feature-extraction) desarrollado por Flintglass Labs, afinado a partir del encoder `jhu-clsp/mmBERT-base`. Su propósito es la recuperación densa (dense retrieval) multilingüe, es decir, convertir consultas y documentos en vectores de 768 dimensiones para búsqueda semántica. Su rasgo diferencial es la procedencia de los datos: se entrena exclusivamente sobre corpus sintéticos con negativos duros bajo licencia Apache-2.0, sin usar MS MARCO ni destilación de profesores entrenados con MS MARCO.

El modelo tiene 306.939.648 parámetros (aproximadamente 307M), una ventana de contexto de 8K tokens, soporte declarado para más de 1.800 idiomas y embeddings Matryoshka (MRL) truncables a 256, 512 o 768 dimensiones. Se distribuye con pesos safetensors y exportaciones ONNX (FP32 e int8) verificadas para inferencia en CPU.

Es relevante para equipos que necesitan un encoder de recuperación con cadena de licencias limpia (Apache-2.0 de extremo a extremo) y que quieran evitar dependencias de datos con condiciones de uso restrictivas. El autor advierte explícitamente de que, en benchmarks BEIR zero-shot independientes, modelos más grandes entrenados con MS MARCO siguen siendo superiores; el punto fuerte del modelo está en los conjuntos sintéticos de su propia familia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 306.939.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (8K) |
| Tipos de cuantizacion | ONNX FP32 y ONNX QUInt8 per-channel; no se documentan GGUF ni otras |
| Idiomas soportados | en y multilingue (declara mas de 1.800 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |
| Dimension del embedding | 768 (Matryoshka: 256 / 512 / 768) |
| Funcion de similitud | coseno (paridad verificada en export ONNX) |
| Tamano del repositorio | 3,6 GB |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT heredado de `jhu-clsp/mmBERT-base`, un modelo preentrenado solo con objetivo MLM (masked language modeling) y sin datos de MS MARCO. Sobre esa base se aplica un afinado para recuperación densa con pares consulta-pasaje y negativos duros. La salida es un vector de 768 dimensiones con entrenamiento Matryoshka, de modo que las primeras 256 o 512 dimensiones pueden usarse como embeddings truncados con pérdida mínima de calidad.

El entrenamiento usa 39.494 grupos de negativos duros (aproximadamente 136.000 pares consulta-pasaje) procedentes de tres corpus del propio autor: `PrismRetrieve-General-Corpus` (31.604 grupos reales en 11 idiomas), `PrismRetrieve-Clean-Corpus` (4.000 grupos multilingües y de documentos largos) y `PrismRetrieve-Hard-Corpus` (3.890 grupos adversariales de tipo empresarial). El autor declara cero MS MARCO, cero GooAQ, cero RepliQA y cero destilación desde modelos entrenados con MS MARCO. La selección de checkpoint se hizo únicamente sobre validación: el paso 1236 (época 2.0) se eligió con 1.753 grupos de validación y una puntuación de selección de 0,9815, sin mirar los conjuntos de test de BEIR.

## Capacidades

- Generación de embeddings de frases para recuperación densa (consultas y pasajes) en 768 dimensiones.
- Embeddings Matryoshka truncables a 256 y 512 dimensiones, útiles para indexación con menor huella de almacenamiento.
- Recuperación multilingüe: declaración de soporte para más de 1.800 idiomas, con corpus de entrenamiento en 11 idiomas.
- Manejo de documentos largos gracias a la ventana de 8K tokens.
- Exportación ONNX para inferencia en CPU, con variante int8 (QUInt8 per-channel) y paridad coseno de 0,99224 frente a PyTorch.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (según etiquetas del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de representación.

## Casos de uso

- Búsqueda semántica en bases documentales corporativas: indexar pasajes de hasta 8K tokens y recuperar por similitud coseno; la ventana larga evita trocear documentos extensos en exceso.
- Búsqueda multilingüe en catálogos de producto: un mismo índice sirve consultas en varios idiomas gracias al entrenamiento multilingüe y a la alineación de espacios vectoriales.
- RAG (retrieval-augmented generation) con cadena de licencias limpia: al ser Apache-2.0 de extremo a extremo y no depender de MS MARCO, encaja en productos donde la procedencia de datos debe auditarse.
- Deduplicación y agrupación de documentos: generar embeddings truncados a 256 dimensiones para clustering rápido y barato en memoria, y recalcular a 768 solo en la fase de refinamiento.
- Moderación y clasificación semántica de tickets de soporte: comparar la consulta del usuario contra una base de respuestas canónicas mediante similitud de embeddings.
- Despliegue en CPU sin GPU: usar `onnx/model_quantized.onnx` (1.112,1 MB, latencia de 130,73 ms a 256 tokens en CPU) para servicios de recuperación de bajo coste o entornos edge.
- Filtrado de candidatos en pipelines de comercio electrónico: recuperación inicial con MRL a 256 dimensiones y reordenación posterior con el vector completo de 768.

## Benchmarks y rendimiento

Resultados de recuperación densa reportados por el autor (mismo script de evaluación para todos los modelos):

| Modelo | Dim | Clean Top-1 | Clean NDCG@10 | Clean Multi | Clean LongDoc | Hard NDCG@10 | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-m3` | 1024 | 80,36% | 91,27% | 90,49% | 92,48% | 93,96% | 64,05 | 31,78 | 41,09 | 45,64 |
| `intfloat/multilingual-e5-base` | 768 | 67,33% | 85,06% | 83,94% | 86,80% | 87,03% | 69,01 | 31,66 | 33,42 | 44,70 |
| `sentence-transformers/all-MiniLM-L6-v2` | 384 | 36,47% | 54,33% | 38,43% | 78,91% | 72,85% | 65,37 | 31,15 | 36,03 | 44,18 |
| `flintglass/PrismEmbed-Clean-Small` | 384 | 100,00% | 98,12% | 97,70% | 98,77% | 99,95% | 41,89 | 17,89 | 16,07 | 25,28 |
| **`flintglass/PrismEmbed-Clean-Multilingual`** | 768 | 100,00% | 98,62% | 98,34% | 99,05% | 99,94% | 49,37 | 22,46 | 20,85 | 30,89 |
| `flintglass/PrismEmbed-Clean-Large` | 1024 | 99,00% | 96,80% | 95,40% | 98,96% | 100,00% | 51,60 | 19,69 | 25,51 | 32,27 |

Truncamiento Matryoshka (NDCG@10): 256 dimensiones, Clean 98,30% y Hard 99,91%; 512 dimensiones, Clean 98,71% y Hard 99,93%.

Advertencia del autor: los conjuntos Clean y Hard son sintéticos y generados por el mismo generador que los datos de entrenamiento, por lo que sus cifras muy altas no son comparables con benchmarks humanos. En BEIR-3 zero-shot (SciFact, NFCorpus, FiQA), el modelo queda claramente por debajo de `bge-m3` y de `multilingual-e5-base` (30,89 frente a 45,64 y 44,70 de media).

## Requisitos de hardware

- Inferencia en CPU: viable con `onnx/model_quantized.onnx` (1.112,1 MB) o `onnx/model.onnx` (1.228,4 MB); latencia medida de 130,73 ms y 163,19 ms respectivamente para 256 tokens.
- VRAM estimada en GPU: alrededor de 1,3 GB en FP16 para los 307M parámetros, más memoria de activaciones según longitud de secuencia; en FP32, aproximadamente 2,5 GB.
- Cabe en cualquier GPU de consumo con 4 GB o más (RTX 3050, RTX 4060, RTX 4090, etc.).
- GPU de centro de datos (A100, H100) solo necesarias para indexación a gran escala o lotes muy grandes.
- Despliegue: sentence-transformers, ONNX Runtime, text-embeddings-inference; no se documentan pesos GGUF para llama.cpp u Ollama.
- Throughput: no disponible más allá de las latencias puntuales en CPU indicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/PrismEmbed-Clean-Multilingual` | 307M | 768 (MRL 256/512) | 8K | 30,89 | Apache-2.0 | Hugging Face, ONNX |
| `BAAI/bge-m3` | no disponible en la informacion | 1024 | no disponible en la informacion | 45,64 | MIT (segun el autor no verificado aqui) | Hugging Face |
| `intfloat/multilingual-e5-base` | no disponible en la informacion | 768 | no disponible en la informacion | 44,70 | MIT (segun el autor no verificado aqui) | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` | no disponible en la informacion | 384 | no disponible en la informacion | 44,18 | Apache-2.0 | Hugging Face |

En los conjuntos sintéticos propios, PrismEmbed-Clean-Multilingual supera ampliamente a los tres modelos de referencia; en BEIR-3 zero-shot queda por detrás. La comparación debe leerse con esa separación: rendimiento in-domain frente a generalización fuera de dominio.

## Limitaciones y advertencias

- Generalización limitada fuera de dominio: BEIR-3 medio de 30,89 frente a 44,70 de `multilingual-e5-base` y 45,64 de `bge-m3`.
- Riesgo de sobreajuste a los corpus sintéticos del propio autor: las cifras Clean y Hard (superiores al 98%) proceden de un generador de datos compartido con el entrenamiento.
- Sesgos no documentados: no se publica análisis de sesgo demográfico, geográfico ni lingüístico; el entrenamiento cubre 11 idiomas aunque la model card declara más de 1.800.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de recuperación de pasajes irrelevantes en dominios alejados del entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre los corpus sintéticos más allá de su declaración de procedencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.
- No hay pesos GGUF ni soporte documentado para llama.cpp u Ollama; el despliegue se limita a sentence-transformers, ONNX Runtime y text-embeddings-inference.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Clean-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Modelos relacionados: https://huggingface.co/flintglass/PrismEmbed-Clean-Small y https://huggingface.co/flintglass/PrismEmbed-Clean-Large
