# immanuelpeter/DeepSeek-ViT

## Resumen

DeepSeek-ViT es un paquete de pesos que extrae la torre de visión (ViT) y el proyector MLP de dos capas del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario immanuelpeter. No es un modelo nuevo entrenado desde cero, sino un export reproducible de los tensores `vision.*` y `aligner.*` del checkpoint original de DeepSeek, empaquetados de forma aislada para tareas de extracción de características de imagen (pipeline `image-feature-extraction`).

La torre consta de 32 capas con 1024 dimensiones ocultas, 16 cabezas de atención, tamaño de parche 14 y RoPE 2D, con compresión de tokens mediante `unfold` 3x3 y `pixel-unshuffle`. El alineador es un MLP de dos capas (`Linear(9216, 5120)`, GELU, `Linear(5120, 5120)`) que proyecta las características visuales al espacio de embedding del modelo de lenguaje padre.

Su relevancia es práctica: permite reutilizar el codificador visual de DeepSeek-V4.1-Flash en pipelines de visión por separado, sin cargar el modelo completo, con verificación de paridad tensor a tensor frente al checkpoint original y bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con RoPE 2D y compresion de tokens 3x3 unfold / pixel-unshuffle; alineador MLP de dos capas |
| Parametros totales | No disponible (el recuento de parametros de la ficha de HF no esta verificado; el repo pesa 2.9 GB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas propias) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` con 259 tensores; `projector.safetensors` con 4 tensores) |

## Arquitectura y entrenamiento

La torre visual tiene 32 capas, 1024 dimensiones ocultas, 16 cabezas de atención y 2816 dimensiones intermedias en el MLP, con parches de 14x14 y RoPE 2D para codificar posición espacial. Antes de entrar en el transformer se aplica una compresión de tokens mediante `unfold` 3x3 con `pixel-unshuffle` y padding, que reduce el número de tokens visuales. El alineador es un MLP de dos capas con GELU y sesgo en ambas: `Linear(9216, 5120)` seguido de `Linear(5120, 5120)`.

No se realizó entrenamiento adicional en este repositorio: los pesos son una exportación directa del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El script de exportación lee los tensores `vision.*` y `aligner.*` de los shards del modelo padre, elimina los prefijos y escribe los tensores originales en BF16. Existe una comprobación de paridad que compara los 259 tensores de la torre y los 4 del alineador con el checkpoint padre usando `torch.equal`. El modelo padre se describe en el artículo "DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression".

## Capacidades

- Extracción de características de imagen (pipeline `image-feature-extraction`).
- Codificación visual con compresión de tokens 3x3 para reducir el coste computacional de la secuencia visual.
- Proyección de características visuales al espacio de embedding de 5120 dimensiones del modelo padre mediante el alineador MLP.
- Uso como componente visual independiente en pipelines multimodales propios (por ejemplo, acoplado a un LLM distinto).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües por sí mismo: es únicamente un codificador visual.
- No se documentan modos de razonamiento, visión generativa ni audio.

## Casos de uso

- Búsqueda y recuperación de imágenes: usar las características del ViT como embeddings para indexar un corpus de imágenes y recuperar las más similares mediante similitud coseno.
- Clasificación de imágenes con cabezas ligeras: congelar la torre y entrenar un clasificador lineal o MLP sobre las características extraídas, aprovechando que los pesos ya están alineados con el espacio del modelo padre.
- Reconstrucción de un pipeline multimodal propio: sustituir el codificador visual de otro VLM por DeepSeek-ViT y conectar el alineador de 5120 dimensiones a un LLM con la misma dimensión de embedding.
- Detección y segmentación con adaptadores: usar los mapas de características por parche como entrada a cabezas de detección o segmentación, ya que la salida mantiene estructura espacial con RoPE 2D.
- Análisis de documentos y capturas: extraer representaciones de páginas escaneadas o pantallas para tareas de clasificación, agrupación o deduplicación.
- Investigación en compresión de tokens visuales: el bloque `unfold` 3x3 / `pixel-unshuffle` sirve como referencia reproducible para estudiar el impacto de la reducción de tokens en tareas posteriores.
- Verificación de paridad en cadenas de exportación: usar el repositorio como caso de prueba para validar que un proceso de extracción de submodelos reproduce exactamente los tensores del checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2.9 GB en BF16 (259 + 4 tensores). La VRAM necesaria para inferencia depende del tamaño de lote y de la resolución de entrada; no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la documentación. Por tamaño de pesos, el modelo cabe en GPUs consumer con 8 GB o más en BF16, y en GPUs de datacenter (A100, H100) para lotes grandes.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI. La carga estándar con `AutoModel.from_pretrained` no funciona según el autor; se debe usar el archivo `vision.py` incluido en el repositorio junto con `examples/inference.py`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-ViT (este repo) | ViT + alineador MLP | No disponible (repo de 2.9 GB) | No aplica | MIT | Hugging Face, 152 descargas |
| DeepSeek-V4.1-Flash-1214 | Modelo multimodal completo | No disponible | No disponible | MIT (según el repo derivado) | Hugging Face |
| CLIP ViT-L/14 | ViT + proyección texto-imagen | ~304 M | No aplica | MIT | Hugging Face |
| SigLIP ViT-SO400M | ViT + proyección | ~400 M | No aplica | Apache 2.0 | Hugging Face |

La comparación con CLIP y SigLIP es aproximada: ambos son codificadores visuales con alineación texto-imagen, mientras que DeepSeek-ViT solo alinea con el espacio de embedding del modelo padre y no incluye torre de texto.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera texto ni responde instrucciones; requiere un LLM u otra cabeza para tareas downstream.
- La carga con `AutoModel.from_pretrained` no funciona; hay que usar `vision.py` y `examples/inference.py` del repositorio, lo que complica la integración con frameworks estándar.
- No se documentan sesgos, datos de entrenamiento ni composición del dataset original; la evaluación de sesgos queda fuera del alcance de este repositorio.
- El recuento de parámetros de la ficha de Hugging Face no está verificado y no debe usarse para estimar VRAM.
- No se publican benchmarks ni métricas de calidad; el rendimiento real en tareas downstream es desconocido.
- La licencia MIT se hereda del modelo padre; conviene revisar los términos del checkpoint original de DeepSeek antes de uso comercial.
- El repositorio tiene 0 likes y 152 descargas: es un artefacto de investigación sin soporte comunitario ni mantenimiento garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/DeepSeek-ViT
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos (1017): https://huggingface.co/immanuelpeter/DeepSeek-ViT/tree/41630d5bc2f905b7158a4ccd6f151b0b16d1b1e6
- Pesos originales: https://huggingface.co/immanuelpeter/DeepSeek-ViT/tree/ddf337b9a2c324e747fae71ed8ea0112b733ab4c
- Comprobación de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/deepseek_v41.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/deepseek_v41.py
- Artículo del modelo padre: https://www.alphaxiv.org/abs/2609.deepseek-v4-1-flash
