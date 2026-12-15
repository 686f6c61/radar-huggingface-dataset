# Evillain/gemma-4-31B-it-H1b

## Resumen

Gemma 4 31B IT - H1b es una cuantización de precisión mixta del modelo google/gemma-4-31B-it, publicada por el usuario Evillain en Hugging Face. El modelo base es un modelo multimodal de Google (pipeline image-text-to-text, arquitectura gemma4) con 31.000 millones de parámetros nominales según su denominación, y esta variante redistribuye y comprime los pesos de las capas de atención y MLP del bloque de texto para reducir el tamaño del repositorio a 23,2 GB.

La publicación es relevante para desarrolladores que necesitan desplegar un modelo de 31B en GPUs profesionales con menos memoria que la requerida por los pesos en BF16. La cuantización emplea Humming W4A8 con SmoothQuant para las MLP, GPTQ simétrico con grupo de 128 y atención SQF W8A8 con proyecciones Q/K/V en INT8 y salida en FP8, manteniendo los embeddings de entrada y salida en BF16 y atados.

El autor advierte de que el modelo se ha probado únicamente con un runtime vLLM 0.35.0 parcheado con despacho mixto de compressed-tensors y kernels Humming, por lo que los runtimes estándar pueden no soportar la configuración. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4), base google/gemma-4-31B-it |
| Parámetros totales | 31B (según denominación del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Precisión mixta: MLP W4A8 (Humming + SmoothQuant alpha 0.8, GPTQ simétrico, grupo 128, damping 0.01; gate/up con activaciones INT8 dinámicas y down con FP8 dinámicas); atención SQF W8A8 (Q/K/V INT8, proyección de salida FP8); embeddings BF16 atados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 21,59 GiB |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer multimodal de Google que procesa texto e imágenes (pipeline image-text-to-text). Esta variante no reentrena el modelo: modifica los pesos de atención y MLP del bloque de texto y su configuración de cuantización, conservando el tokenizer y la plantilla de chat del modelo base (revisión 842da3794eaa).

La cuantización combina varias técnicas: SmoothQuant con alpha 0,8 para equilibrar activaciones y pesos antes de la cuantización, GPTQ simétrico con tamaño de grupo 128 y damping 0,01 para las capas MLP en W4A8, y cuantización W8A8 en la atención mediante el esquema SQF (INT8 para Q, K y V, FP8 para la proyección de salida). Los embeddings de entrada y salida permanecen en BF16 y comparten pesos. El autor menciona que el asistente MTP opcional se distribuye por separado, lo que sugiere soporte de decodificación especulativa multipaso, aunque no se detalla en la información disponible. No se han publicado datos sobre el entrenamiento original del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversacional, plantilla de chat del modelo base).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento opcional: el autor indica usar `enable_thinking=false` para respuestas directas, lo que implica que el modelo base dispone de modo thinking con etiquetas think.
- Capacidades de código, matemáticas y razonamiento general heredadas del modelo base (no detalladas en la información disponible).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en GPUs con VRAM limitada: con 21,59 GiB en cuatro shards, el modelo cabe en GPUs profesionales de 24 GB o más, permitiendo servir un modelo de 31B donde los pesos BF16 no entrarían.
- Inferencia multimodal en producción: al conservar el pipeline image-text-to-text, puede usarse para tareas de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas, siempre que el runtime soporte el despacho de kernels Humming.
- Asistente conversacional con modo thinking desactivable: la opción `enable_thinking=false` permite alternar entre respuestas directas de baja latencia y razonamiento extendido según la carga.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia para investigar precisiones mixtas (W4A8 en MLP, W8A8 en atención) y su impacto en la calidad de salida frente al modelo base.
- Investigación en despliegue con vLLM parcheado: útil para equipos que trabajan con compressed-tensors y kernels personalizados y quieren validar el flujo completo de serving.
- Integración en pipelines de transformers: al usar la librería transformers y safetensors, puede cargarse en entornos de experimentación que no requieran serving de alto rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 21,59 GiB en cuatro shards; con caché KV y overhead del runtime se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: el autor ha probado el modelo en una RTX 6000 Ada (48 GB). GPUs de 24 GB como RTX 4090 o A5000 podrían alojar los pesos, aunque no hay confirmación del autor.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) con margen ajustado; no confirmado.
- Opciones de despliegue: vLLM 0.35.0 con parche de despacho mixto compressed-tensors y kernels Humming. Los runtimes estándar (llama.cpp, Ollama, TGI) pueden carecer del soporte de despacho necesario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B IT - H1b (este) | 31B (no verificado) | no disponible | W4A8 MLP + W8A8 atención, 21,59 GiB | Apache 2.0 | Hugging Face, requiere runtime parcheado |
| google/gemma-4-31B-it | 31B | no disponible | BF16 | Apache 2.0 (según este repo) | Hugging Face, runtime estándar |
| Otras cuantizaciones de Gemma 4 31B IT | 31B | no disponible | no disponible | Apache 2.0 | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre esta cuantización y el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la cuantización puede cambiar las salidas respecto al modelo base.
- Los runtimes estándar pueden no soportar el despacho mixto de compressed-tensors y los kernels Humming; solo se ha probado con vLLM 0.35.0 parcheado en RTX 6000 Ada.
- El asistente MTP opcional no está incluido en el repositorio.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni evaluación de calidad tras la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-31B-it.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria de su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Evillain/gemma-4-31B-it-H1b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Revisión del modelo base: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
