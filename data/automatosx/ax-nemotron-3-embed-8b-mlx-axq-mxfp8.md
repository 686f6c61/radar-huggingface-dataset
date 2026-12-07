# AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP8

## Resumen

AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP8 es un checkpoint de embeddings en formato MLX, cuantizado en precisión mixta con el toolkit AXQuant (AXQ), desarrollado por AutomatosX a partir del modelo base `nvidia/Nemotron-3-Embed-8B-BF16`. Está pensado específicamente para ejecución en Apple Silicon mediante MLX-LM, y su propósito es ofrecer un modelo de similitud de frases y extracción de características (feature extraction) de 7,95 mil millones de parámetros con un consumo de almacenamiento reducido (8,20 GB de safetensors, 8,25 bits por peso medidos) frente a los aproximadamente 16 GB del original en BF16.

El modelo hereda la arquitectura densa `Ministral3Model` de la familia `mistral3`, con un contexto máximo configurado de 262.144 tokens. La cuantización aplica pisos de protección AXQuant: las capas de embeddings, las normalizaciones y otros tensores sensibles se mantienen en mayor precisión, mientras que el resto del camino de texto se cuantiza a 8 bits con grupos de tamaño 32. El resultado es un checkpoint de 100% de pesos principales en 8 bits y un 0,00% en BF16 (282.624 parámetros), sin sidecars de visión ni de MTP.

Es relevante ahora porque permite desplegar un modelo de embeddings de casi 8B en hardware de consumo Apple con un footprint inferior a 9 GB, algo inviable con el BF16 original. No obstante, el propio autor lo etiqueta explícitamente como evidencia de desarrollo, no como release certificado: no publica mediciones de calidad, de contexto largo ni de velocidad de kernel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral3Model (densa, familia mistral3) |
| Parametros totales | 7.952.683.008 (7,95B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico según memoria unificada |
| Tipos de cuantizacion | MXFP8 (8 bits) con pisos de protección AXQuant; grupo de 32; mezcla 8bit + bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medidos | 8,2503 (modelo principal y total) |
| Tamano de pesos | 8,20 GB safetensors; ~8,22 GB descarga completa |
| Libreria | mlx (MLX-LM 0.31.3, MLX 0.32.1 registrados en conversión) |
| MTP | no incluido |
| Vision / audio | no incluido |
| Cuantizador | AXQuant 1.9.0 |

## Arquitectura y entrenamiento

El checkpoint es una conversión cuantizada del modelo `nvidia/Nemotron-3-Embed-8B-BF16` (revisión de origen `d1f2f25730bbd775b99b29185134bc86653bf2d1`), que emplea la arquitectura densa `Ministral3Model` de la familia Mistral 3. Se trata de un modelo de embeddings y similitud de frases, no de un modelo generativo de propósito general, aunque conserva el backbone de texto completo. No hay sidecars de visión, audio ni MTP en este paquete.

El proceso de entrenamiento del modelo base no está documentado en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible). La innovación técnica de este checkpoint concreto es la cuantización AXQuant: un esquema de precisión mixta que aplica pisos de protección a tensores críticos (embeddings, normalizaciones) manteniéndolos en BF16 mientras cuantiza el resto a 8 bits en formato MXFP8 con grupos de 32. El autor corrigió el modo de contenedor de `affine` a `mxfp8` en una auditoría de formato de 2026-10-06, sin alterar los bytes de pesos ni las asignaciones de precisión por módulo. No se añadieron tensores n-gram.

## Capacidades

- Extracción de características (feature extraction) y generación de embeddings de texto.
- Similitud de frases (sentence-similarity) para búsqueda semántica y clustering.
- Procesamiento de contexto largo: hasta 262.144 tokens configurados, útil para documentos extensos.
- Inferencia de backbone de texto mediante MLX-LM.
- No incluye capacidades de visión.
- No incluye capacidades de audio.
- No incluye MTP (multi-token prediction) ni aceleración asociada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica en corpus documentales: el modelo genera embeddings de alta dimensionalidad que permiten indexar y recuperar documentos por similitud semántica en lugar de coincidencia léxica, aprovechando el contexto de 262.144 tokens para fragmentos largos.
- Sistemas RAG (retrieval-augmented generation) en local sobre Mac: al ocupar 8,22 GB y ejecutarse con MLX-LM, puede integrarse en un pipeline RAG que corra íntegramente en Apple Silicon sin GPU dedicada, generando embeddings de consultas y documentos.
- Clustering y deduplicación de textos: los embeddings permiten agrupar artículos, tickets o registros similares y detectar duplicados en grandes volúmenes, con el coste de almacenamiento reducido que aporta la cuantización a 8,25 BPW.
- Clasificación de textos por similitud a prototipos: se pueden calcular embeddings de referencia por categoría y asignar etiquetas a textos nuevos por proximidad, útil en moderación de contenido o triaje de correo.
- Motores de recomendación basados en contenido: comparar embeddings de ítems (descripciones, reseñas) para sugerir elementos similares sin depender de metadatos estructurados.
- Evaluación de similitud en investigación: reproducir experimentos de sentence-similarity en hardware Apple con un modelo de 8B, algo que el BF16 original no permite por memoria.
- Prototipado de pipelines de embeddings en desarrollo: al ser un paquete de evidencia de desarrollo, sirve para validar integraciones MLX-LM antes de pasar a un checkpoint certificado o al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos ~8,22 GB solo para pesos; con overhead de runtime MLX y contexto, se recomienda un mínimo de 12-16 GB de memoria unificada para contextos moderados, y bastante más para aprovechar los 262.144 tokens.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). No está pensado para CUDA; en A100/H100/RTX 4090 no se puede ejecutar directamente con MLX.
- Cabe en GPU de consumo: sí, en Mac con chip de la serie M con memoria unificada suficiente (M1/M2/M3/M4 con 16 GB o más como referencia práctica).
- Opciones de despliegue: MLX-LM (ruta soportada). vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato MLX Safetensors. AX Engine no está establecido: no se incluye un `model-manifest.json` nativo validado.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP8 | 7,95B | 262.144 | MLX Safetensors, 8,25 BPW | Apache 2.0 | Cuantizado para Apple Silicon; sin benchmarks publicados |
| nvidia/Nemotron-3-Embed-8B-BF16 (base) | 7,95B | 262.144 | Safetensors BF16 (~16 GB) | Apache 2.0 (según base) | Modelo original sin cuantizar; mayor precisión, mayor footprint |
| AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-8bit | 7,95B | 262.144 | MLX Safetensors | Apache 2.0 | Hermano con mayor precisión media cerca del presupuesto de 8 BPW |
| AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-4bit | 7,95B | 262.144 | MLX Safetensors | Apache 2.0 | Hermano de menor almacenamiento; consultar BPW exacto |

## Limitaciones y advertencias

- Evidencia de desarrollo, no certificado de calidad: el autor advierte que el paquete no publica mediciones de calidad, contexto largo ni velocidad, y que no debe interpretarse como benchmark.
- Rebuild programado: el 2026-11-25 se anunció que el paquete se reconstruirá con el toolkit AXQuant mejorado y se reemplazará como nueva revisión; conviene fijar un commit concreto en despliegues reproducibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a representaciones inexactas más que a texto generado.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Compatibilidad restringida: solo MLX-LM; no hay pesos PyTorch ni GGUF, por lo que no se puede usar con vLLM, llama.cpp, Ollama o TGI.
- AX Engine no establecido: no incluye manifiesto nativo validado; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad, no evidencia de ejecución.
- MLX-LM puede ignorar metadatos AXQuant y sidecars opcionales; el comando de ejemplo no establece aceleración MTP ni calidad visión-lenguaje.
- Contexto práctico limitado por memoria unificada: los 262.144 tokens configurados dependen del hardware disponible.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base de NVIDIA conviene revisar los términos del modelo original.
- Sin MTP y sin visión: no apto para tareas multimodales ni para aceleración por predicción multi-token.

## Enlaces

- Hugging Face: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Revisión del modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16/tree/d1f2f25730bbd775b99b29185134bc86653bf2d1
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
