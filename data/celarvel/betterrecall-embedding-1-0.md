# Celarvel/BetterRecall-Embedding-1.0

## Resumen

BetterRecall-Embedding-1.0 es un modelo de embeddings multimodales (texto e imagen) desarrollado por Celarvel, obtenido mediante fine-tuning del tower de visión de Google EmbeddingGemma 2. Su propósito es situar capturas de pantalla y las consultas en lenguaje natural que las describen en un mismo espacio vectorial, de modo que se pueda buscar en el historial de pantalla por significado ("la hoja de cálculo con el presupuesto del Q3", "ảnh chụp màn hình trình duyệt"). El tower de texto se mantiene intacto respecto al modelo base, por lo que los vectores de texto son idénticos a los de EmbeddingGemma 2.

El modelo se distribuye exclusivamente en formato ONNX, con grafos separados para texto y visión, y admite tres presupuestos de tokens por imagen (70, 140 y 280), entrenados de forma conjunta para permitir índices mixtos sin re-embeddear capturas antiguas. La salida es un vector de 768 dimensiones que debe normalizarse. Está pensado para aplicaciones de recuperación imagen-texto sobre escritorios reales (Windows, macOS, Linux) y capturas de aplicaciones de oficina y móviles.

Es relevante porque aborda un caso concreto poco cubierto por los modelos de embeddings generalistas: la búsqueda semántica sobre capturas de pantalla, con soporte bilingüe inglés-vietnamita y una licencia Apache 2.0 que permite uso comercial. El repositorio ocupa 2,7 GB e incluye variantes fp32, fp16 e int8 tanto del modelo completo como de una versión Lite solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de texto + tower de visión), exportado a ONNX; basado en google/embeddinggemma-2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 (pesos en fp16, cómputo en fp32), int8 dinámico (ONNX Runtime, per-channel signed int8 en todos los MatMul excepto `down_proj` de la MLP) |
| Idiomas soportados | inglés (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`text.onnx`, `vision.onnx`), tabla de embeddings `embed_tokens.bf16`, tokenizer SentencePiece (`tokenizer.model`), `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de EmbeddingGemma 2, con un tower de texto y un tower de visión que producen embeddings en un espacio compartido de 768 dimensiones. Solo se ha ajustado el lado de visión; el tower de texto es el original del modelo base. La imagen se procesa mediante pooling 3×3 de parches de 16 píxeles, con presupuestos de 70, 140 o 280 tokens por captura, y un único `vision.onnx` sirve para los tres presupuestos. Los tokens suaves resultantes se envuelven con un prefijo y un sufijo de imagen y se pasan por `text.onnx` como si fueran texto.

El entrenamiento se realizó sobre pantallas sintéticas de Windows (13 tipos, en modo claro y oscuro, con leyendas en inglés y vietnamita) y sobre capturas reales de escritorio, Office y móvil. Se aplicó destilación hacia el modelo base congelado sobre un conjunto de repetición de fotos para preservar la recuperación de fotografías generales. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones (consultas y documentos) mediante plantillas de prompt específicas: `task: search result | query: {text}` para consultas y `title: none | text: {text}` para documentos.
- Generación de embeddings de imagen (capturas de pantalla) en el mismo espacio vectorial que el texto, con presupuestos de 70, 140 o 280 tokens por imagen.
- Recuperación imagen-texto y texto-imagen: búsqueda de capturas por descripción semántica y localización de la foto contenida en una captura.
- Soporte de índices con presupuestos de tokens mixtos, sin necesidad de re-embeddear capturas antiguas al cambiar el presupuesto.
- Capacidades multilingües limitadas a inglés y vietnamita.
- Versión Lite solo de texto que puede embeber consultas y documentos para un índice construido con el modelo completo.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, visión general más allá de recuperación, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda en el historial de pantalla: el modelo indexa capturas y permite recuperarlas mediante consultas en lenguaje natural ("el chat sobre la foto del león"), gracias a que sitúa capturas y texto en un mismo espacio vectorial.
- Recuperación de documentos de oficina: con las capturas de Word, Excel y PowerPoint, permite localizar una hoja de cálculo o una presentación por su contenido descrito, útil en asistentes de productividad.
- Sistemas de memoria visual para agentes de escritorio: integrado en un pipeline que captura la pantalla periódicamente, el modelo genera embeddings que un agente puede consultar para recordar el estado previo de la interfaz.
- Búsqueda multimodal en aplicaciones móviles: las capturas de apps móviles (evaluadas en Screen2Words) se pueden indexar y recuperar por descripción, lo que sirve para herramientas de soporte o documentación.
- Recuperación de fotos dentro de capturas: permite encontrar una captura por la fotografía que contiene (conjunto content), útil en gestores de archivos y herramientas de organización personal.
- Despliegue en equipos de gama baja: las variantes int8 y los presupuestos de 70 tokens reducen el coste computacional y de almacenamiento, lo que permite ejecutar la búsqueda en portátiles sin GPU dedicada mediante ONNX Runtime.
- Indexación bilingüe inglés-vietnamita: aplicaciones de búsqueda para usuarios vietnamitas que mezclan consultas en ambos idiomas sobre capturas con leyendas en cualquiera de los dos.

## Benchmarks y rendimiento

Resultados de recall (%) sobre conjuntos held-out, en PyTorch bf16, comparando el modelo base (stock EmbeddingGemma 2) con BetterRecall-Embedding-1.0 a 70, 140 y 280 tokens.

| Conjunto | Base 70 | 1.0 a 70 | Base 140 | 1.0 a 140 | Base 280 | 1.0 a 280 |
|---|---|---|---|---|---|---|
| pair_screen | 92,60 | 96,15 | 94,64 | 99,02 | 96,60 | 99,02 |
| pair_photo | 61,21 | 89,13 | 70,26 | 89,96 | 76,00 | 96,68 |
| synth R@1 | 31,53 | 40,33 | 41,30 | 50,27 | 51,00 | 59,63 |
| synth R@10 | 49,80 | 61,97 | 60,37 | 71,43 | 70,73 | 78,37 |
| synth_vi R@1 | 24,50 | 31,07 | 31,90 | 40,43 | 41,60 | 49,10 |
| content R@10 | 72,83 | 76,75 | 75,32 | 77,74 | 75,92 | 78,11 |
| content_all R@10 | 52,40 | 56,57 | 59,70 | 63,80 | 65,33 | 68,53 |
| AgentNet R@10 | 71,27 | 65,53 | 80,33 | 77,47 | 86,07 | 84,73 |
| AgentNet Ubuntu R@10 | 58,38 | 58,47 | 78,19 | 78,02 | 86,97 | 87,32 |
| GUI-360 R@10 | 14,75 | 16,12 | 22,62 | 24,62 | 27,25 | 31,62 |
| Screen2Words R@10 | 54,50 | 55,65 | 54,90 | 57,20 | 55,65 | 57,60 |
| DOCCI R@10 | 92,75 | 92,75 | 94,80 | 95,00 | 94,25 | 94,70 |
| XM3600 R@1, inglés | 75,10 | 75,90 | 73,00 | 76,60 | 71,40 | 75,30 |
| XM3600 R@1, vietnamita | 84,40 | 85,30 | 82,60 | 85,70 | 80,90 | 84,10 |

Regresión conocida: en escritorios reales de Windows y macOS (AgentNet) el modelo pierde entre 1,3 y 5,7 puntos, sobre todo a 70 tokens. Dos ejecuciones adicionales orientadas a este conjunto movieron el resultado menos de un punto, por lo que la causa probable es el estilo de las leyendas de esos datos de entrenamiento y no el presupuesto de imagen. Con presupuestos mixtos, el rendimiento queda entre los resultados de presupuestos puros: por ejemplo, synth R@1 con la mitad de las pantallas a 70 y la otra mitad a 280 es 48,6, frente a 40,3 con todo a 70 y 59,7 con todo a 280.

## Requisitos de hardware

- Tamaño en disco: 1,4 GB (full/fp32), 844 MB (full/fp16), 782 MB (full/int8), 784 MB (lite/fp32), 523 MB (lite/fp16) y 466 MB (lite/int8). Cada carpeta incluye además `embed_tokens.bf16` (256 MB).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los grafos (text.onnx 548 MB, vision.onnx 672 MB en fp32) cabe en GPUs de consumo con 8 GB o más.
- Las variantes int8 reducen el tamaño y el coste de cómputo, adecuadas para equipos sin GPU dedicada mediante ONNX Runtime en CPU.
- Las variantes fp16 almacenan pesos en fp16 pero calculan en fp32, por lo que no son más rápidas que fp32; su ventaja es el menor tamaño de descarga.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| BetterRecall-Embedding-1.0 | no disponible | no disponible | en, vi | Apache 2.0 | ONNX | Embeddings multimodal texto-captura de pantalla |
| google/embeddinggemma-2 (base) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | Embeddings de texto y visión generalistas |
| Modelos de recuperación imagen-texto generalistas (p. ej., CLIP) | no disponible | no disponible | no disponible | no disponible | no disponible | Recuperación foto-texto, sin especialización en capturas |

La comparación cuantitativa directa con alternativas especializadas en capturas de pantalla no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Regresión en escritorios reales de Windows y macOS (AgentNet): pérdida de 1,3 a 5,7 puntos respecto al modelo base, más acusada a 70 tokens.
- Rendimiento bajo en GUI-360 (capturas reales de Word, Excel y PowerPoint): R@10 de 16,12 a 31,62 según el presupuesto, muy por debajo de otros conjuntos.
- Solo se han ajustado los idiomas inglés y vietnamita; no hay soporte declarado para castellano ni otros idiomas.
- El tower de texto no se ha fine-tuneado, por lo que los vectores de texto son idénticos a los de EmbeddingGemma 2 y las mejoras se limitan al lado de visión.
- Las variantes fp16 no aportan velocidad y calculan en fp32; las activaciones del modelo base alcanzan valores de hasta 2 millones, fuera del rango fp16, lo que produce NaN si se computa en fp16.
- La cuantización int8 excluye las capas `down_proj` de la MLP y reduce ligeramente la precisión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a recuperaciones irrelevantes más que a texto generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2 del que deriva.

## Enlaces

- Hugging Face: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.0
- Modelo base: https://huggingface.co/google/embeddinggemma-2
