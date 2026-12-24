# Chottokun/ruri-v3-30m-lite

## Resumen

ruri-v3-30m-lite es una conversión optimizada del modelo de embeddings japonés cl-nagoya/ruri-v3-30m, publicada por el usuario Chottokun. Su propósito es ejecutar inferencia de embeddings en japonés sin dependencias de PyTorch ni de Transformers (Zero-Torch), distribuyendo los pesos en formato ONNX y un wheel precompilado del tokenizador SentencePiece Lite, de modo que no se requiere compilación C++ en el entorno.

El paquete incorpora una implementación de inferencia propia (ruri_v3_lite.py) y un wrapper opcional de búsqueda híbrida con BM25 (ruri_v3_hybrid_lite.py). Con cuatro precisiones disponibles (FP32, FP16, INT8_Wo_FP16 e INT8_full), el autor declara un archivo INT8_Wo_FP16 de 39,3 MiB con una similitud coseno media de 0,99923 frente al modelo original, lo que reduce drásticamente el coste de despliegue en CPU.

Es relevante ahora porque permite servir recuperación semántica en japonés en entornos ligeros (contenedores pequeños, máquinas sin GPU, funciones serverless) manteniendo la arquitectura del modelo base de 30 millones de parámetros y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (modelo base cl-nagoya/ruri-v3-30m convertido a ONNX); detalles internos de capas no disponibles |
| Parametros totales | 30 millones (según el identificador del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, INT8_Wo_FP16 (INT8 en la mayoría de matrices, con attn.Wo y mlp.Wo en FP16) e INT8_full |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_fp16.onnx, model_int8_wo_fp16.onnx, entre otros); tokenizador SentencePiece en FlatBuffers (.spm.fb); wheel de sentencepiece_lite para CPython 3.11 abi3 Linux x86_64 |

## Arquitectura y entrenamiento

Es una reconversión del modelo de embeddings japonés ruri-v3-30m, desarrollado por Hayato Tsukagoshi y Ryohei Sasano en el laboratorio de procesamiento de lenguaje natural de la Universidad de Nagoya. El autor no describe nueva arquitectura ni nuevo entrenamiento: los pesos originales en safetensors se convierten a ONNX en FP32, FP16 e INT8_Wo_FP16, y el modelo SentencePiece oficial se serializa en FlatBuffers para su uso con SentencePiece Lite.

La innovación técnica reside en la inferencia: se elimina la dependencia de PyTorch y Transformers mediante una implementación independiente (ruri_v3_lite.py), y el tokenizador se empaqueta como wheel C++20 precompilada con soporte de Safe Boundary Pre-tokenization (SBP). La cuantización INT8_Wo_FP16 excluye attn.Wo y mlp.Wo de la cuantización a INT8 y las almacena en FP16 para evitar el colapso de precisión. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre etapas de RLHF o DPO del modelo base a partir de la documentación disponible.

## Capacidades

- Generación de embeddings de frases y documentos en japonés (pipeline feature-extraction).
- Cálculo de similitud semántica entre consultas y documentos mediante producto escalar de embeddings.
- Búsqueda híbrida opcional combinando embeddings con BM25 a través del wrapper ruri_v3_hybrid_lite (requiere bm25s).
- Modos de precisión seleccionables en tiempo de instanciación (fp32, fp16, int8_wo_fp16, int8_full), con selección automática según el dispositivo: FP16 en GPU con CUDA CC >= 7.0 e INT8_Wo_FP16 en CPU.
- Ejecución sin PyTorch ni Transformers (Zero-Torch) y sin compilación de C++ en el entorno de destino.
- Prefijos de tarea en los ejemplos de la model card ("検索クエリ:" para consultas y "文章:" para documentos), orientados a la recuperación semántica.
- Solo japonés; no se documentan capacidades multilingües, tool calling, razonamiento, visión ni audio.

## Casos de uso

- Recuperación aumentada (RAG) sobre corpus en japonés: el modelo genera embeddings de consultas y de fragmentos documentales para seleccionar los más relevantes antes de enviarlos a un LLM generador, ejecutándose en CPU con el modo INT8_Wo_FP16.
- Motor de búsqueda semántica en entornos serverless o contenedores sin GPU: al no requerir PyTorch ni compilación C++, el modelo cabe en imágenes ligeras con onnxruntime y numpy, y el wheel precompilado evita pasos de build en la CI.
- Búsqueda híbrida (léxica + semántica): el wrapper RuriV3HybridLite combina embeddings con BM25, útil cuando se necesitan coincidencias exactas de términos junto con relevancia semántica.
- Deduplicación y agrupación de documentos japoneses: comparar embeddings de pares de textos para detectar duplicados o clusterizar contenidos similares.
- Clasificación por similitud o enrutado de consultas: comparar la consulta contra embeddings de prototipos de categoría para asignar etiquetas en sistemas de atención al cliente o de soporte.
- Recomendación de contenido relacionado: indexar artículos o productos y recuperar los vectores más próximos al elemento consultado.
- Detección de anomalías o similitud en catálogos internos: umbralizar la similitud coseno para marcar entradas fuera de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una métrica de fidelidad de la cuantización: el archivo INT8_Wo_FP16 (39,3 MiB) presenta una similitud coseno media de 0,99923 respecto al modelo original.

## Requisitos de hardware

- Huella de pesos: 39,3 MiB en INT8_Wo_FP16; el repositorio completo ocupa 0,8 GB; no se dan tamaños de los archivos FP32, FP16 e INT8_full.
- GPU: se usa FP16 por defecto en dispositivos con CUDA Compute Capability >= 7.0. No se especifican modelos concretos recomendados (A100, H100, RTX 4090 y similares serían sobredimensionados para un modelo de 30 millones de parámetros, pero no hay datos del autor).
- CPU: modo por defecto INT8_Wo_FP16, diseñado para ejecución sin GPU.
- Despliegue: ONNX Runtime + numpy + huggingface_hub, con sentencepiece_lite instalado desde el wheel CPython 3.11 abi3 para Linux x86_64; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Chottokun/ruri-v3-30m-lite | 30M | No disponible | ONNX + tokenizador FlatBuffers | Apache 2.0 | Zero-Torch, cuantización INT8_Wo_FP16, wrapper BM25 opcional |
| cl-nagoya/ruri-v3-30m | 30M | No disponible | Safetensors (PyTorch) | Apache 2.0 | Modelo base original; requiere PyTorch y Transformers |
| Alternativas de embeddings en japonés | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de otros modelos para comparar |

## Limitaciones y advertencias

- Solo japonés: no hay evidencia en la documentación de soporte multilingüe.
- No es un modelo generativo: produce embeddings de frase o documento; no genera texto ni ejecuta tareas de razonamiento directo.
- El autor no publica benchmarks de recuperación ni de similitud comparados con el modelo base más allá de la fidelidad media de la cuantización (0,99923), por lo que el impacto real de la cuantización por tarea debe validarse.
- La cuantización INT8 puede degradar tareas sensibles; el autor advierte del colapso de precisión si se cuantizan attn.Wo y mlp.Wo, motivo de su exclusión en INT8_Wo_FP16. INT8_full existe, pero no se dan métricas de fidelidad.
- El wheel de sentencepiece_lite está limitado a CPython 3.11 abi3 y Linux x86_64; en otras plataformas o versiones de Python habrá que resolver el tokenizador por otra vía o compilar.
- Riesgo de alucinación no aplica a la generación, pero sí existe el riesgo de falsos positivos y negativos en similitud cuando los textos son cortos o fuera de dominio.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución y aviso de modificación (sección 4), que el autor incluye explícitamente para el modelo base y para SentencePiece Lite.

## Enlaces

- Hugging Face: https://huggingface.co/Chottokun/ruri-v3-30m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Paper de Ruri: https://arxiv.org/abs/2409.07737
- SentencePiece Lite: https://google.github.io/sentencepiece/lite/
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
- Paper de SentencePiece: https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
