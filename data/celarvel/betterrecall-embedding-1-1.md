# Celarvel/BetterRecall-Embedding-1.1

## Resumen

BetterRecall-Embedding-1.1 es un modelo de embeddings multimodal (texto e imagen) desarrollado por Celarvel, obtenido mediante fine-tuning del tower de visión de Google EmbeddingGemma 2 (licencia Apache 2.0). Su objetivo es alinear capturas de pantalla con las consultas en lenguaje natural que un usuario emplearía para encontrarlas, en un único espacio vectorial de 768 dimensiones. Está pensado para búsqueda semántica sobre historiales de pantalla: desde "la hoja de cálculo con el presupuesto del Q3" hasta "la captura del navegador" o "aquel chat sobre la foto del león".

La versión 1.1 añade una cabeza NSFW opcional sobre el vector de imagen, pero mantiene idénticos los pesos de embedding y todos los resultados de recuperación respecto a 1.0, de modo que un índice construido con la versión anterior no requiere re-embedding. Solo se ha ajustado el lado de visión; el tower de texto es el original de EmbeddingGemma 2, por lo que los vectores de texto son idénticos a los del modelo base y los ficheros Lite (solo texto) pueden usarse para consultar un índice construido con el modelo completo.

El modelo se distribuye exclusivamente en formato ONNX, con variantes fp32, fp16 e int8, y soporta tres presupuestos de tokens de imagen por captura (70, 140 o 280), lo que permite mezclar vectores generados a distintos presupuestos en un mismo índice. Es relevante ahora porque aborda un caso de uso creciente (búsqueda en historiales de pantalla y agentes de escritorio) con un modelo pequeño, desplegable en local y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de visión + tower de texto de EmbeddingGemma 2), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (grafos ONNX); tabla de embeddings en bf16 |
| Idiomas soportados | inglés (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`text.onnx`, `vision.onnx`, `nsfw_head.onnx`), tabla de embeddings `embed_tokens.bf16`, tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos torres: un tower de visión que procesa la imagen y devuelve tokens suaves, y un tower de texto (el original de EmbeddingGemma 2, congelado) que recibe esos tokens suaves envueltos entre un prefijo y un sufijo de imagen y produce un vector de 768 dimensiones que debe normalizarse. La imagen se redimensiona a uno de tres presupuestos de tokens (70, 140 o 280) mediante pooling 3×3 de parches de 16 píxeles; el tower de visión se ejecuta con `pixel_values`, `position_ids` y `pool_weights`, y el resultado se introduce en `text.onnx` como si fuera texto.

El fine-tuning se realizó únicamente sobre el lado de visión, con datos sintéticos de pantallas de Windows (13 tipos, tema claro y oscuro, leyendas en inglés y vietnamita) y con pantallas reales de escritorio, suites ofimáticas y móvil. Se entrenó a los tres presupuestos de tokens simultáneamente. Para preservar la recuperación de fotos generales se aplicó destilación hacia el modelo base congelado sobre un conjunto de repetición de fotografías. No se documenta el número de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generación de embeddings de texto e imagen en un espacio vectorial compartido de 768 dimensiones.
- Recuperación imagen-texto (image-text retrieval) orientada a capturas de pantalla y búsqueda por contenido.
- Aceptación de tres presupuestos de tokens de imagen (70, 140, 280) y mezcla de vectores de distintos presupuestos en un mismo índice.
- Capacidades multilingües limitadas a inglés y vietnamita.
- Cabeza NSFW opcional sobre el vector de imagen (ficheros `nsfw_head.onnx` y `nsfw_head.json`).
- Variantes Lite solo texto para embeber consultas y documentos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo de extracción de características, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en el historial de pantalla: el usuario describe con lenguaje natural lo que recuerda ("la hoja de cálculo con el presupuesto del Q3") y el modelo recupera la captura correspondiente gracias a la alineación entre imagen y texto en un mismo espacio vectorial.
- Indexación local en aplicaciones de productividad: BetterRecall Lite puede embeber consultas y documentos con los ficheros solo texto, mientras el índice completo se construye con el modelo multimodal, sin necesidad de re-embedding.
- Búsqueda en dispositivos con recursos limitados: el presupuesto de 70 tokens y las variantes int8 (215 MB texto, 331 MB visión) permiten ejecutar la inferencia en equipos modestos conservando buena parte de la mejora.
- Recuperación de capturas de aplicaciones ofimáticas: el modelo fue entrenado con pantallas reales de Word, Excel y PowerPoint, lo que permite localizar documentos por su contenido visual.
- Filtrado de contenido en historiales de pantalla: la cabeza NSFW opcional permite clasificar el vector de imagen y marcar capturas sensibles antes de mostrarlas o indexarlas.
- Búsqueda de fotografías dentro de capturas: la consulta puede referirse a la foto contenida en una captura ("la foto del león"), con un R@10 de 78,11 en el conjunto content a 280 tokens.
- Sistemas de memoria visual para agentes de escritorio: el modelo puede alimentar un índice de estados de pantalla que un agente consulte para recordar contextos previos, aunque con la regresión conocida en escritorios reales de Windows y macOS.

## Benchmarks y rendimiento

Resultados de Recall (%) sobre conjuntos held-out, PyTorch bf16. Base es EmbeddingGemma 2 sin ajustar. Se muestran los presupuestos de 70 y 280 tokens.

| Conjunto | Base 70 | 1.1 a 70 | Base 280 | 1.1 a 280 |
|---|---|---|---|---|
| pair_screen | 92,60 | 96,15 | 96,60 | 99,02 |
| pair_photo | 61,21 | 89,13 | 76,00 | 96,68 |
| synth R@1 | 31,53 | 40,33 | 51,00 | 59,63 |
| synth R@10 | 49,80 | 61,97 | 70,73 | 78,37 |
| synth_vi R@1 | 24,50 | 31,07 | 41,60 | 49,10 |
| content R@10 | 72,83 | 76,75 | 75,92 | 78,11 |
| content_all R@10 | 52,40 | 56,57 | 65,33 | 68,53 |
| AgentNet R@10 | 71,27 | 65,53 | 86,07 | 84,73 |
| AgentNet Ubuntu R@10 | 58,38 | 58,47 | 86,97 | 87,32 |
| GUI-360 R@10 | 14,75 | 16,12 | 27,25 | 31,62 |
| Screen2Words R@10 | 54,50 | 55,65 | 55,65 | 57,60 |
| DOCCI R@10 | 92,75 | 92,75 | 94,25 | 94,70 |
| XM3600 R@1 inglés | 75,10 | 75,90 | 71,40 | 75,30 |
| XM3600 R@1 vietnamita | 84,40 | 85,30 | 80,90 | 84,10 |

Regresión conocida: en escritorios reales de Windows y macOS (AgentNet) se pierden entre 1,3 y 5,7 puntos, sobre todo a 70 tokens. Con presupuestos mixtos, el rendimiento queda entre los resultados de los presupuestos puros: por ejemplo, synth R@1 con la mitad a 70 y la mitad a 280 tokens es 48,6, frente a 40,3 con todo a 70 y 59,7 con todo a 280.

## Requisitos de hardware

- VRAM estimada: los grafos completos fp32 ocupan 1,4 GB en disco (548 MB texto + 672 MB visión); fp16, 844 MB; int8, 782 MB. La inferencia requiere además la tabla de embeddings de 256 MB en bf16. No se publica la VRAM pico de ejecución.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 2-4 GB de memoria libre debería poder cargar las variantes int8 o fp16.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los grafos (menos de 1 GB en fp16/int8), aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que los presupuestos de 70 tokens son adecuados para equipos lentos, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| BetterRecall-Embedding-1.1 | no disponible | no disponible | en, vi | Apache 2.0 | ONNX | Embeddings multimodal especializado en capturas de pantalla |
| google/embeddinggemma-2 (base) | no disponible | no disponible | multilingüe | Apache 2.0 | safetensors y otros | Embeddings multimodal general |
| CLIP / SigLIP (familia) | no disponible | no disponible | en (mayormente) | variable | safetensors, ONNX | Recuperación imagen-texto general |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los únicos datos comparativos son frente al modelo base EmbeddingGemma 2 en la tabla de benchmarks.

## Limitaciones y advertencias

- Regresión en escritorios reales de Windows y macOS (AgentNet): pérdida de 1,3 a 5,7 puntos frente al base, más acusada a 70 tokens.
- Idiomas limitados a inglés y vietnamita; no se documenta soporte de castellano ni de otras lenguas.
- El tower de texto está congelado: los vectores de texto son idénticos a los de EmbeddingGemma 2 y las mejoras solo afectan a la parte visual.
- Riesgo de alucinación en la recuperación: al ser un modelo de embeddings, puede devolver capturas semánticamente próximas pero incorrectas, especialmente en conjuntos difíciles como GUI-360 (R@10 de 16,12 a 70 tokens).
- El rendimiento en pantallas móviles (Screen2Words) y en fotos de stock (DOCCI) mejora poco respecto al base.
- La cabeza NSFW es opcional y no se documentan sus métricas de precisión ni de falsos positivos.
- No se publican datos sobre sesgos demográficos o culturales del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base EmbeddingGemma 2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
