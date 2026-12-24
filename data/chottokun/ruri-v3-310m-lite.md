# Chottokun/ruri-v3-310m-lite

## Resumen

ruri-v3-310m-lite es una redistribución optimizada del modelo de embeddings japonés cl-nagoya/ruri-v3-310m (Nagoya University NLP Laboratory). Su rasgo diferencial es que elimina por completo la dependencia de PyTorch y Transformers ("Zero-Torch"): los pesos se han convertido a ONNX (FP32, FP16 e INT8) y el tokenizador SentencePiece se ha recompilado como wheel C++20 precompilada con soporte de pre-tokenización de frontera segura (SBP), por lo que no requiere compilación en el entorno de ejecución.

El modelo mantiene la tarea original de generación de embeddings para similitud de frases y recuperación de información en japonés, pero se orienta a despliegues ligeros en CPU y GPU con onnxruntime, sin pila de Python pesada. Incluye un wrapper opcional de búsqueda híbrida con BM25 (RuriV3HybridLite).

Su relevancia actual está en entornos de producción donde instalar PyTorch es costoso (contenedores mínimos, funciones serverless, CPU sin GPU): el modo INT8_Wo_FP16 ocupa 373,2 MiB y presenta una similitud coseno media de 0,99548 frente al modelo de referencia según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base cl-nagoya/ruri-v3-310m, convertido a ONNX) |
| Parametros totales | 310M (según denominación del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, INT8_Wo_FP16 (373,2 MiB en CPU), INT8_full |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32, FP16, INT8); tokenizador SentencePiece en FlatBuffers (.spm.fb) |

## Arquitectura y entrenamiento

El modelo es una conversión del backbone de embeddings cl-nagoya/ruri-v3-310m, de arquitectura Transformer, a grafos ONNX ejecutables con onnxruntime. La conversión abarca tres precisiones: FP32, FP16 e INT8. En el modo INT8_Wo_FP16 se excluyen de la cuantización las matrices de salida de atención y MLP (`attn.Wo` y `mlp.Wo`), que se almacenan en FP16, una decisión técnica destinada a evitar el colapso de precisión que se produce al cuantizar esas capas. La model card reporta un coseno medio de 0,99548 para este modo frente al modelo original.

El tokenizador utiliza la biblioteca Google SentencePiece Lite, recompilada como wheel C++20 independiente con soporte de Safe Boundary Pre-tokenization (SBP) y serialización FlatBuffers. La inferencia se realiza mediante una implementación propia (`ruri_v3_lite.py`) que desacopla el modelo de PyTorch y Transformers. No se proporcionan en la información disponible datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que corresponden al modelo base original y no se detallan en esta model card.

## Capacidades

- Generación de embeddings de texto en japonés para similitud de frases (pipeline feature-extraction).
- Recuperación de información y búsqueda semántica de documentos mediante similitud coseno.
- Búsqueda híbrida opcional combinando embeddings densos con BM25 (wrapper `RuriV3HybridLite`, modo `strict_w80`).
- Convención de prefijos de tarea: las consultas se prefijan con "検索クエリ:" y los documentos con "文章:".
- Ejecución sin PyTorch ni Transformers (Zero-Torch) mediante onnxruntime y numpy.
- Selección automática de precisión: FP16 en GPU con CUDA CC >= 7.0 e INT8_Wo_FP16 en CPU.
- No tiene capacidades de generación de texto, razonamiento generativo, tool calling ni agentes: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en japonés en contenedores mínimos: al ejecutarse solo con onnxruntime, numpy y huggingface_hub, puede desplegarse en imágenes sin PyTorch y con huella de memoria reducida (373,2 MiB en INT8_Wo_FP16).
- Recuperación híbrida en pipelines RAG: el wrapper `RuriV3HybridLite` permite combinar embeddings densos con BM25 para consultas en japonés donde la coincidencia léxica exacta importa (nombres propios, códigos, términos técnicos).
- Clasificación y deduplicación de documentos japoneses: comparación por coseno de embeddings de documentos para agrupar duplicados o detectar temas afines.
- Búsqueda dentro de aplicaciones serverless o funciones en la nube: la ausencia de compilación C++ (wheel precompilada) y de dependencias pesadas reduce el tiempo de arranque y el tamaño del paquete de despliegue.
- Sistemas de recomendación basados en contenido: embeddings de descripciones o artículos japoneses para calcular similitud entre elementos.
- Enrutamiento de consultas y detección de intenciones: representar preguntas de usuario y compararlas contra un conjunto de ejemplos etiquetados para asignar una intención.
- Indexación en CPU de corpi de tamaño medio: el modo INT8 ofrece el mejor equilibrio memoria/precisión documentado para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (JMTEB u otros) en la información disponible. El único dato de precisión reportado en la model card es la similitud coseno media del modo INT8_Wo_FP16 frente al modelo original: 0,99548 (el modo FP16 corresponde al modelo base FP16, pero no se da cifra). No se han publicado métricas de latencia ni throughput.

## Requisitos de hardware

- GPU: la model card indica que se selecciona FP16 automáticamente para CUDA compute capability 7.0 o superior (Volta en adelante: V100, T4, A100, H100, RTX 20xx/30xx/40xx).
- CPU: modo INT8_Wo_FP16 por defecto, con 373,2 MiB de peso; no se especifica el consumo de memoria total en ejecución.
- Cabe en GPU de consumo (gama RTX 20xx o superior) y ejecuta en CPU sin GPU.
- Despliegue: onnxruntime (backend de inferencia) con numpy y huggingface_hub; opcionalmente bm25s para el modo híbrido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Dependencia de PyTorch | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruri-v3-310m-lite (este) | 310M | ONNX (FP32/FP16/INT8) | No | Apache-2.0 | Hugging Face |
| cl-nagoya/ruri-v3-310m | 310M | Safetensors (PyTorch) | Sí | Apache-2.0 | Hugging Face |
| Otros embeddings japoneses | No disponible | No disponible | No disponible | No disponible | No disponible |

La alternativa directa es el modelo base original cl-nagoya/ruri-v3-310m, del que esta ficha es una conversión ONNX con wrapper sin PyTorch y con un modo INT8 adicional; el resto de modelos comparables no se detallan en la información disponible.

## Limitaciones y advertencias

- Idioma: solo japonés (ja); el rendimiento en otros idiomas no está documentado.
- El modo INT8_Wo_FP16 introduce una diferencia frente al modelo original (coseno medio 0,99548); para aplicaciones sensibles a la precisión puede requerirse FP16/FP32 y más memoria.
- No dispone de contexto documentado, y al ser un modelo de embeddings no genera texto ni responde preguntas: no mitiga alucinaciones en el sentido generativo, pero la calidad de la recuperación depende del corpus indexado.
- Sesgos: no se proporciona análisis de sesgos del modelo base en la información disponible.
- Licencia Apache-2.0: permite uso comercial; se exige mantener los avisos de modificación de la licencia respecto al modelo base de Nagoya University y a SentencePiece de Google LLC (recogidos en la model card y en LICENSE).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en septiembre de 2026; es una conversión reciente con poca validación comunitaria, por lo que conviene comparar sus salidas frente al modelo base antes de producción.
- El tamaño del repositorio es de 6,1 GB por contener múltiples precisiones ONNX y componentes auxiliares; el despliegue debe descargar solo los artefactos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chottokun/ruri-v3-310m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Paper Ruri (arXiv 2409.07737): https://arxiv.org/abs/2409.07737
- SentencePiece Lite: https://google.github.io/sentencepiece/lite/
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Paper SentencePiece (EMNLP 2018): https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
