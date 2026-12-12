# Mungert/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP). La innovación principal de la familia Qwen4 es su arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), que reduce drásticamente la huella de caché y permite una ventana de contexto nativa de 1.048.576 tokens.

El repositorio aquí descrito, Mungert/Qwen4-35B-A3B-GGUF, es una conversión a formato GGUF del modelo original, generada con llama.cpp en el commit `0a59041a3`. El autor, Mungert, aplica una técnica propia de cuantización que eleva selectivamente la precisión de capas críticas mediante la opción `--tensor-type` de llama.cpp, con el objetivo de mejorar el rendimiento a bajos niveles de bits, especialmente en modelos MoE. El resultado es un conjunto de pesos cuantizados listos para inferencia local con llama.cpp y ecosistemas compatibles.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte, generación de código, tareas multimodales (texto e imagen) y despliegue autoalojado. Su licencia Apache 2.0 facilita el uso comercial. La relevancia actual radica en que combina una arquitectura de contexto ultralargo con un número reducido de parámetros activos, lo que abarata la inferencia frente a modelos densos de tamaño comparable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y embeddings n-gram |
| Parámetros totales | 56.376.690.560 (según safetensors); 35B del LM + 20B de embeddings n-gram + 2B de MTP |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | GGUF en múltiples niveles (el autor no detalla la lista completa en la información disponible); cuantización con "layer bumping" selectivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo original |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en un diseño de 40 capas con disposición `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. Gated DeltaNet aporta atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario de salida tiene 248.320 entradas (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP de una capa, entrenado con múltiples pasos, acelera la generación. El modelo se entrenó en dos etapas (preentrenamiento y postentrenamiento); la información disponible no detalla el número de tokens ni la composición del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo claramente separados.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Capacidades agénticas multi-paso para tareas sostenidas de larga duración.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Predicción multi-token (MTP) para acelerar la decodificación.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede ejecutar tareas que requieren múltiples pasos y sesiones prolongadas gracias a su contexto de 1.048.576 tokens y a su entrenamiento orientado a productividad sostenida.
- Análisis de documentos extensos: con un millón de tokens de contexto, permite procesar libros completos, bases de código o expedientes sin truncamiento, con una caché reducida por la atención lineal.
- Generación de código en producción: su soporte de tool calling y su capacidad para frontend y desarrollo de videojuegos lo hacen adecuado para pipelines de CI/CD y asistentes de IDE.
- Automatización multimodal: al incluir codificador de visión, puede procesar capturas, diagramas o interfaces para tareas de descripción, extracción o generación de código a partir de bocetos.
- Despliegue local autoalojado: la versión GGUF con solo 3B parámetros activos permite ejecutar el modelo en hardware de consumo con llama.cpp u Ollama, reduciendo costes de infraestructura.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y razonamiento conciso, con menos rondas de interacción y menor coste por tarea.
- Investigación y evaluación de arquitecturas híbridas: el repositorio sirve para estudiar el efecto del "layer bumping" en cuantizaciones de baja precisión sobre modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 69,5 GB, por lo que la cuantización de mayor tamaño requiere en torno a esa cifra; las cuantizaciones de menor bits reducen el requisito, pero el autor no detalla los tamaños por nivel en la información disponible.
- GPU recomendadas: A100 (80 GB) o H100 (80 GB) para las cuantizaciones mayores y contexto largo; RTX 4090 (24 GB) solo para cuantizaciones agresivas y contexto reducido.
- GPU de consumo: viable en RTX 4090 y GPUs con 24 GB o más si se emplean cuantizaciones bajas; el número reducido de parámetros activos (3B) favorece el throughput.
- Opciones de despliegue: llama.cpp (formato nativo del repo), Ollama, y para el modelo original en safetensors: vLLM, SGLang, TokenSpeed y Transformers.
- Latencia y throughput: no disponibles en la información proporcionada; el módulo MTP y la atención lineal están diseñados para reducir la latencia y la huella de caché.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos (safetensors y GGUF) |
| Qwen4-Max | no disponible | no disponible | no disponible | Flagship de la serie Qwen4; servicio y blog oficiales |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referenciado en la model card como predecesor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks ni evaluaciones independientes en la información disponible, por lo que el rendimiento real no está verificado.
- Los idiomas soportados no están documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones específicas publicadas.
- La cuantización GGUF introduce pérdida de precisión adicional respecto al modelo original en safetensors; el autor reconoce que la cuantización estándar IMatrix rinde peor a bajos bits en modelos MoE.
- El "layer bumping" aumenta el tamaño de los archivos, lo que puede encarecer el despliegue en memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo original y del servicio Qwen Cloud si se usa la API oficial.
- El repositorio tiene muy poca tracción (9 descargas, 0 likes), lo que limita la validación comunitaria de la conversión.
- El contexto de un millón de tokens es nativo, pero el rendimiento efectivo a esa longitud no está documentado en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mungert/Qwen4-35B-A3B-GGUF
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Guía de selección de GGUF del autor: https://readyforquantum.com/huggingface_gguf_selection_guide.html
- Implementación del layer bumping: https://github.com/Mungert69/GGUFModelBuilder/blob/main/model-converter/tensor_list_builder.py
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggerganov/llama.cpp/commit/0a59041a37667478c8dd35f5b37ed264455372ef
