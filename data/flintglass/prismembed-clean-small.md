# flintglass/PrismEmbed-Clean-Small

## Resumen

PrismEmbed-Clean-Small es un modelo de embeddings de frases y recuperación densa desarrollado por Flintglass Labs, un fine-tune del encoder `jhu-clsp/mmBERT-small` (140,5 millones de parámetros) orientado a tareas de retrieval. Emplea una arquitectura ModernBERT con representaciones Matryoshka (MRL) que permiten truncar el vector de salida a 128, 256 o 384 dimensiones sin reentrenar, y soporta una ventana de contexto de 8.000 tokens.

Su rasgo diferencial es la procedencia de los datos: se ha entrenado exclusivamente sobre corpus sintéticos de negativos duros liberados bajo Apache-2.0 (PrismRetrieve-General, Clean y Hard), sin MS MARCO, sin GooAQ, sin RepliQA y sin destilación de profesores entrenados con MS MARCO. Esto lo hace relevante para equipos que necesitan un modelo de recuperación con cadena de licencias limpia y trazabilidad completa del dataset.

Incluye exportaciones ONNX verificadas en FP32 e INT8 (QUInt8 por canal) con paridad coseno respecto a PyTorch de 1,0 y 0,99744 respectivamente, lo que facilita su despliegue en CPU. El modelo se publica bajo licencia Apache-2.0 y declara soporte para más de 1.800 idiomas, aunque los benchmarks independientes disponibles son en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, fine-tune de `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | FP32 y QUInt8 por canal (exportacion ONNX); safetensors en precision completa |
| Idiomas soportados | Ingles y multilingue (la model card declara mas de 1.800 idiomas) |
| Licencia | Apache-2.0 (modelo base MIT, aviso preservado en `LICENSE-mmBERT` y `NOTICE`) |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |
| Dimension de embedding | 384d con Matryoshka (truncable a 128d y 256d) |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT preentrenado solo con objetivo MLM (sin datos de MS MARCO) y distribuido bajo licencia MIT. Sobre esa base, Flintglass Labs aplica un fine-tune de recuperación densa con negativos duros y representaciones Matryoshka, de modo que el mismo vector puede truncarse a 128, 256 o 384 dimensiones manteniendo calidad de recuperación.

El entrenamiento utiliza 39.494 grupos de negativos duros (aproximadamente 136.000 pares query-passage) procedentes íntegramente de tres corpus sintéticos propios: `PrismRetrieve-General-Corpus/train` (31.604 grupos en 11 idiomas), `PrismRetrieve-Clean-Corpus/train` (4.000 grupos multilingües y de documentos largos) y `PrismRetrieve-Hard-Corpus/train` (3.890 grupos adversariales de tipo empresarial). La selección de checkpoint se realizó exclusivamente sobre 1.753 grupos de validación (checkpoint paso 1236, época 2.0, `val sel_score=0.9774`), sin acceso a BEIR ni a conjuntos de test. No se empleó destilación desde modelos entrenados con MS MARCO.

## Capacidades

- Generación de embeddings de frases y pasajes para recuperación densa (bi-encoder).
- Representaciones Matryoshka truncables a 128d, 256d y 384d con degradación mínima.
- Recuperación multilingüe: la model card declara cobertura de más de 1.800 idiomas, aunque la evaluación publicada se centra en inglés.
- Manejo de documentos largos gracias a la ventana de 8.000 tokens (evaluado en el subconjunto Clean LongDoc).
- Recuperación con negativos adversariales: entrenado específicamente para distinguir pasajes muy similares (subconjunto Hard).
- Exportación ONNX para inferencia en CPU, con variante cuantizada INT8.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un modelo puramente de extracción de características.

## Casos de uso

- Búsqueda semántica en base de conocimiento interna: indexar documentación técnica con vectores de 384d (o 128d para ahorrar memoria) y recuperar pasajes relevantes con contexto de hasta 8.000 tokens, útil para documentos largos que no caben en encoders de 512 tokens.
- RAG sobre corpus propios con requisitos de licencia estrictos: al no derivar de MS MARCO ni de destilación de profesores, simplifica las auditorías de procedencia en entornos corporativos o públicos.
- Recuperación multilingüe en catálogos de producto: la cobertura declarada de más de 1.800 idiomas permite indexar descripciones en varios idiomas en un único espacio vectorial, aunque conviene validar la calidad por idioma antes de producción.
- Deduplicación y clustering de documentos: los embeddings de 384d con truncado Matryoshka a 128d permiten calcular similitudes coseno a gran escala con menor huella de memoria.
- Despliegue en CPU sin GPU: las exportaciones ONNX FP32 (562,5 MB, 73,41 ms por secuencia de 256 tokens) e INT8 (533,7 MB, 65,81 ms) permiten servir el modelo en infraestructura sin acelerador.
- Filtrado de candidatos en pipelines de búsqueda híbrida: usar el modelo como primera etapa de recuperación densa y combinar con BM25 o un re-ranker posterior para mejorar precisión.
- Detección de pasajes adversarialmente similares: el entrenamiento con el corpus Hard lo hace adecuado para distinguir documentos casi idénticos en entornos empresariales (políticas, contratos, versiones de normativa).

## Benchmarks y rendimiento

Resultados de recuperación densa publicados en la model card (`eval_suite_results.json`). Las columnas Clean y Hard corresponden a conjuntos de test sintéticos del mismo generador; BEIR-3 son conjuntos independientes escritos por humanos (zero-shot).

| Modelo | Dim | Clean Top-1 | Clean NDCG@10 | Clean Multi | Clean LongDoc | Hard NDCG@10 | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-m3` | 1024d | 80,36% | 91,27% | 90,49% | 92,48% | 93,96% | 64,05 | 31,78 | 41,09 | 45,64 |
| `intfloat/multilingual-e5-base` | 768d | 67,33% | 85,06% | 83,94% | 86,80% | 87,03% | 69,01 | 31,66 | 33,42 | 44,70 |
| `sentence-transformers/all-MiniLM-L6-v2` | 384d | 36,47% | 54,33% | 38,43% | 78,91% | 72,85% | 65,37 | 31,15 | 36,03 | 44,18 |
| `flintglass/PrismEmbed-Clean-Small` | 384d | 100,00% | 98,12% | 97,70% | 98,77% | 99,95% | 41,89 | 17,89 | 16,07 | 25,28 |
| `flintglass/PrismEmbed-Clean-Multilingual` | 768d | 100,00% | 98,62% | 98,34% | 99,05% | 99,94% | 49,37 | 22,46 | 20,85 | 30,89 |
| `flintglass/PrismEmbed-Clean-Large` | 1024d | 99,00% | 96,80% | 95,40% | 98,96% | 100,00% | 51,60 | 19,69 | 25,51 | 32,27 |

Truncado Matryoshka (NDCG@10): 128d obtiene Clean 97,66% y Hard 99,86%; 256d obtiene Clean 97,83% y Hard 100,00%.

Rendimiento ONNX en CPU (secuencia de 256 tokens): FP32 73,41 ms con paridad coseno 1,0 frente a PyTorch; QUInt8 65,81 ms con paridad coseno 0,99744.

## Requisitos de hardware

- Inferencia en FP32: el checkpoint safetensors ocupa aproximadamente 562 MB en pesos; con activaciones y overhead, cabe holgadamente en cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Inferencia en INT8 (ONNX QUInt8): 533,7 MB, apta para CPU sin GPU; 65,81 ms por secuencia de 256 tokens en el entorno de medición del autor.
- GPU recomendadas: no requiere GPU de datacenter; A100, H100 o RTX 4090 solo tendrían sentido para indexación masiva por lotes. Para servir en producción, una RTX 4090 o una L4 son suficientes.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (FP32 o INT8), `text-embeddings-inference`, y cualquier runtime compatible con endpoints de Hugging Face.
- Throughput: no disponible más allá de la latencia por secuencia de 256 tokens publicada para ONNX en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/PrismEmbed-Clean-Small` | 140,5 M | 384d (MRL 128/256/384) | 8.000 | 25,28 | Apache-2.0 | Hugging Face (38 descargas) |
| `sentence-transformers/all-MiniLM-L6-v2` | 22,7 M | 384d | 256 | 44,18 | Apache-2.0 | Hugging Face, ampliamente adoptado |
| `intfloat/multilingual-e5-base` | 278 M | 768d | 512 | 44,70 | MIT | Hugging Face |
| `BAAI/bge-m3` | 568 M | 1024d | 8.192 | 45,64 | MIT | Hugging Face |

La comparativa muestra que PrismEmbed-Clean-Small obtiene resultados muy altos en los conjuntos sintéticos de su mismo generador, pero queda claramente por detrás de los tres modelos de referencia en BEIR-3 zero-shot (25,28 frente a 44-46). El autor lo reconoce explícitamente en la model card y atribuye la diferencia al entrenamiento sin MS MARCO y con un volumen mucho menor de pares (39.494 grupos frente a más de 100 millones de pares en bge-m3).

## Limitaciones y advertencias

- Brecha de generalización: el rendimiento en BEIR-3 zero-shot (25,28 de media) es sustancialmente inferior al de modelos entrenados con MS MARCO; no debe asumirse que los resultados de los conjuntos Clean y Hard se trasladen a dominios no vistos.
- Sesgo de generador: los conjuntos Clean y Hard son sintéticos y del mismo generador que los datos de entrenamiento, por lo que sus métricas (98-100%) sobreestiman la calidad real en recuperación general.
- Cobertura multilingüe no verificada: aunque se declaran más de 1.800 idiomas, los benchmarks publicados solo evalúan inglés; la calidad por idioma es no disponible.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings, no generativo), pero sí existe riesgo de recuperaciones erróneas en dominios fuera de distribución.
- Licencia: Apache-2.0 permite uso comercial; el modelo base MIT mantiene su aviso en `LICENSE-mmBERT` y `NOTICE`, que deben conservarse al redistribuir.
- Adopción muy baja: 38 descargas y 0 likes en el momento de la consulta; no hay validación independiente de terceros.
- Repositorio de 1,7 GB por incluir múltiples formatos; conviene descargar solo los archivos necesarios para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Clean-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset General: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Dataset Clean: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Dataset Hard: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Autor: https://huggingface.co/flintglass
- Paper, blog o demo adicionales: no disponible
