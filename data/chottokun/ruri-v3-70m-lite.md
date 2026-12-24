# Chottokun/ruri-v3-70m-lite

## Resumen

`ruri-v3-70m-lite` es una reedición optimizada del modelo de embeddings japonés `cl-nagoya/ruri-v3-70m`, publicado por el usuario Chottokun. Se trata de un modelo de extracción de características (feature-extraction) orientado a similitud semántica entre frases, con 70 millones de parámetros, entrenado por el laboratorio de PLN de la Universidad de Nagoya y distribuido aquí como pesos ONNX con una implementación de inferencia independiente.

La propuesta diferencial de esta variante es la ausencia total de dependencias de PyTorch y Transformers: los pesos originales en safetensors se han convertido a ONNX en FP32, FP16 e INT8, el modelo SentencePiece oficial se ha reserializado en formato FlatBuffers (`.spm.fb`) y la tokenización se realiza mediante una rueda precompilada de SentencePiece Lite (C++20) para Linux x86_64. De este modo, el pipeline completo funciona con `onnxruntime` y `numpy`, sin compilación local ni stack pesado de Python.

Es relevante ahora por dos motivos: reduce de forma drástica el coste de despliegue de un modelo multilingüe de búsqueda semántica en japonés (compatible con entornos ligeros, contenedores mínimos y máquinas sin GPU) y añade un wrapper opcional de búsqueda híbrida con BM25 (`ruri_v3_hybrid_lite`). El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings de frases (modelo base `cl-nagoya/ruri-v3-70m`); la variante lite es una conversión ONNX del original |
| Parametros totales | 70 millones (según el nombre del modelo base; la model card no desglosa el recuento exacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16 e INT8 (variantes `int8_wo_fp16`, con `attn.Wo`/`mlp.Wo` excluidos de la cuantización y almacenados en FP16, e `int8_full`) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`, `model_int8_wo_fp16.onnx`, FP32); tokenizador en FlatBuffers (`.spm.fb`); rueda `sentencepiece_lite-0.1.1-cp311-abi3-linux_x86_64.whl` |

## Arquitectura y entrenamiento

En esta ficha no se describe el entrenamiento del modelo base `cl-nagoya/ruri-v3-70m`: los datos sobre número de tokens, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada. La citación asociada remite al artículo «Ruri: Japanese General Text Embeddings» (arXiv:2409.07737), de Hayato Tsukagoshi y Ryohei Sasano (Universidad de Nagoya).

La conversión de la variante lite consiste en tres cambios técnicos declarados por el autor: transformación de los safetensors PyTorch a ONNX en tres precisiones, serialización del modelo SentencePiece oficial a FlatBuffers y una implementación de inferencia propia (`ruri_v3_lite.py`) más un wrapper opcional de búsqueda híbrida (`ruri_v3_hybrid_lite.py`). La política de precisión es automática: en CUDA (compute capability ≥ 7.0) se selecciona FP16; en CPU se selecciona `int8_wo_fp16` (77,4 MiB), donde la exclusión de las capas de salida de atención y MLP de la cuantización a INT8 evita el colapso de precisión, con un `mean_cos` reportado de 0,99810 frente a la referencia. El tokenizador empaquetado añade soporte de pre-tokenización con frontera segura (SBP).

## Capacidades

- Generación de embeddings de frases y documentos en japonés para similitud semántica y búsqueda.
- Extracción de características (`feature-extraction`) mediante `model.encode(...)`, con vectores normalizados calculables por producto escalar.
- Búsqueda semántica densa sobre corpus japoneses.
- Búsqueda híbrida opcional combinando embeddings con BM25 a través de `RuriV3HybridLite` (requiere `bm25s`).
- Selección explícita de precisión (`fp32`, `fp16`, `int8_wo_fp16`, `int8_full`) y de dispositivo (`cpu` / GPU CUDA).
- Inferencia sin PyTorch ni Transformers (`onnxruntime` + `numpy`), sin compilación C++ local gracias a la rueda precompilada.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en corpus japoneses: indexación de artículos, fichas de producto o documentación interna con `model.encode()` y recuperación por producto escalar entre consulta y documentos, con la ventaja de no requerir stack de PyTorch en el servidor.
- Motor de preguntas frecuentes en atención al cliente: embeddings de consultas de usuario comparados contra una base de respuestas en japonés, desplegable en contenedores mínimos con `onnxruntime` en CPU.
- Recuperación aumentada (RAG) en japonés: capa de retriever para un pipeline generativo, usando la variante `int8_wo_fp16` en CPU y `fp16` en GPU según el presupuesto de latencia.
- Deduplicación y agrupación de documentos: cálculo de similitud entre pares de textos para detectar duplicados o clústeres temáticos en repositorios de contenido en japonés.
- Búsqueda híbrida léxico-semántica: combinación de BM25 y embeddings con `RuriV3HybridLite` y modos como `strict_w80` para consultas con términos exactos (números de referencia, nombres propios).
- Sistemas de recomendación basados en contenido: representación vectorial de ítems y consultas en japonés para ranking por similitud, con huella de memoria reducida en CPU (modelo INT8 de 77,4 MiB).
- Filtrado de moderación o clasificación por similitud: comparación de textos entrantes contra prototipos etiquetados, ejecutable en entornos edge sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de calidad reportado por el autor es el `mean_cos = 0.99810` de la variante `int8_wo_fp16` frente a la referencia en FP32, que mide fidelidad de la cuantización y no rendimiento en tareas estándar.

## Requisitos de hardware

- VRAM estimada: con FP16, el modelo de 70 M de parámetros ocupa del orden de 140 MB de pesos, más activaciones para lotes pequeños; la variante INT8 pesa 77,4 MiB.
- GPU recomendadas: cualquier GPU NVIDIA con compute capability ≥ 7.0 (por ejemplo, RTX 2080 o superior, A100, H100), al seleccionarse FP16 automáticamente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con soporte CUDA CC ≥ 7.0; también funciona íntegramente en CPU.
- Opciones de despliegue: `onnxruntime` (CPU o CUDA) con el wrapper `ruri_v3_lite`; opcionalmente `bm25s` para el modo híbrido. No está planteado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; el autor lo describe como «ultra-rápido» y «zero-torch», sin cifras publicadas.
- Requisito de plataforma: la rueda de SentencePiece Lite es específica para Linux x86_64 (ABI `cp311-abi3`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / dependencias | Notas |
|---|---|---|---|---|---|
| `Chottokun/ruri-v3-70m-lite` | 70 M | No disponible | Apache 2.0 | ONNX + SentencePiece Lite, sin PyTorch | Variante optimizada del base |
| `cl-nagoya/ruri-v3-70m` | 70 M | No disponible | Apache 2.0 | Safetensors, requiere PyTorch/Transformers | Modelo original del que deriva |
| Otras variantes de la familia Ruri v3 | No disponible | No disponible | Apache 2.0 (según la información disponible) | No disponible | No se dispone de datos comparativos en fuentes proporcionadas |
| Alternativas de embeddings en japonés de otros proveedores | No disponible | No disponible | No disponible | No disponible | No hay datos en la información disponible |

## Limitaciones y advertencias

- Ámbito lingüístico restringido: el modelo está entrenado y etiquetado solo para japonés (`ja`); no hay garantías de rendimiento en castellano u otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso debe ser de representación vectorial.
- No hay datos publicados de contexto máximo ni de benchmarks estándar, por lo que la evaluación debe hacerse internamente sobre el dominio concreto de aplicación.
- La cuantización `int8_full` puede degradar la calidad de los embeddings; el autor recomienda `int8_wo_fp16` en CPU.
- Dependencia de plataforma: la rueda precompilada de SentencePiece Lite está orientada a Linux x86_64 con ABI `cp311-abi3`; fuera de ese entorno habría que recompilar el tokenizador.
- El repositorio ocupa 1,4 GB porque incluye los wheels y múltiples precisiones; el despliegue debe descargar solo las variantes necesarias.
- Licencia Apache 2.0 con obligaciones de la Sección 4: redistribución de los binarios convertidos exige mantener avisos de copyright y de modificación de los componentes río arriba (cl-nagoya/ruri-v3-70m, Google SentencePiece).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de similitudes espurias en dominios muy alejados de los datos de entrenamiento del base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en septiembre de 2026: la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chottokun/ruri-v3-70m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-70m
- Artículo Ruri (arXiv): https://arxiv.org/abs/2409.07737
- SentencePiece (Google): https://google.github.io/sentencepiece/lite/
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
- Fichero LICENSE del repositorio: https://huggingface.co/Chottokun/ruri-v3-70m-lite/blob/main/LICENSE
