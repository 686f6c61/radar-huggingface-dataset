# immanuelpeter/DeepSeek-ViT

## Resumen

DeepSeek-ViT es un repositorio que extrae y empaqueta de forma independiente el *vision tower* (torre de visión) y el proyector MLP de dos capas del modelo multimodal DeepSeek-V4.1-Flash-1017, publicado originalmente por DeepSeek. Lo mantiene el usuario immanuelpeter y su propósito es permitir el uso aislado del codificador visual como extractor de características de imagen, sin necesidad de cargar el modelo completo. El paquete contiene 411.842.560 parámetros repartidos entre la torre ViT (259 tensores) y el aligner (4 tensores), en formato BF16 safetensors.

La arquitectura de la torre consta de 32 capas con dimensión oculta 1024, 16 cabezas de atención, capa intermedia de 2816 y parches de 14x14 píxeles con 2D-RoPE. Incorpora una etapa de compresión de tokens mediante *unfold* 3x3 y *pixel-unshuffle* con padding, y el aligner proyecta de 9216 a 5120 dimensiones con GELU intermedio, lo que sugiere que la salida está pensada para alinearse con el espacio latente de un LLM de 5120 dimensiones.

Su relevancia es práctica: permite reutilizar el codificador visual de un modelo grande en tareas de *image-feature-extraction*, *retrieval* visual o como componente de pipelines multimodales propios, con licencia MIT y sin dependencia del resto del modelo. No obstante, es un artefacto de extracción, no un modelo entrenado de forma independiente, y su uso requiere código propio, ya que `AutoModel.from_pretrained` no lo carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 32 capas con 2D-RoPE, compresion de tokens 3x3 unfold / pixel-unshuffle y aligner MLP de dos capas |
| Parametros totales | 411.842.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no se especifica resolucion maxima de imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), con `config.json`, `vision.py` y `export_manifest.json` |

## Arquitectura y entrenamiento

La torre es un transformer visual de 32 capas con dimensión oculta 1024, 16 cabezas de atención, dimensión intermedia 2816 y tamaño de parche 14, usando 2D-RoPE para codificar la posición espacial. Antes de entrar en el transformer, aplica una compresión de tokens mediante *unfold* 3x3 seguido de *pixel-unshuffle* con padding, técnica que reduce el número de tokens visuales y, por tanto, el coste de atención. La salida se pasa por un aligner compuesto por `Linear(9216, 5120)` + GELU + `Linear(5120, 5120)`, ambos con sesgo, que proyecta las características visuales al espacio de 5120 dimensiones del modelo lingüístico asociado.

No hay entrenamiento propio: los pesos se extraen del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (shard 1), eliminando los prefijos `vision.*` y `aligner.*` y conservando los tensores BF16 originales. El autor documenta una comprobación de paridad tensor a tensor (`torch.equal`) contra el checkpoint padre para los 259 tensores de la torre y los 4 del aligner. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esa información pertenece al modelo original y no se reproduce aquí.

## Capacidades

- Extracción de características de imagen (*image-feature-extraction*), pipeline declarado del repositorio.
- Codificación visual con compresión de tokens para reducir el coste computacional en imágenes de alta resolución.
- Proyección de embeddings visuales a un espacio de 5120 dimensiones compatible con el LLM del que se extrajo.
- Uso como componente de sistemas multimodales propios (visión + LLM) reconstruidos por el usuario.
- Soporte de *retrieval* visual y similitud entre imágenes mediante embeddings.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un codificador visual.
- No dispone de modo *thinking*, audio ni otras capacidades especiales.

## Casos de uso

- Búsqueda visual y *retrieval* de imágenes: generar embeddings de 5120 dimensiones por imagen y usar similitud coseno para indexar y recuperar imágenes en un catálogo, aprovechando la compresión de tokens para mantener bajo el coste por imagen.
- Clasificación de imágenes por *transfer learning*: congelar la torre y entrenar una cabeza lineal sobre las características extraídas, útil cuando no se dispone de presupuesto para entrenar un ViT desde cero.
- Componente visual en pipelines multimodales propios: conectar la salida del aligner a un LLM de dimensión 5120 para construir un sistema VLM casero, ya que el proyector está explícitamente alineado con ese espacio.
- Detección de duplicados y near-duplicates en grandes repositorios de imágenes: los embeddings permiten agrupar imágenes visualmente similares en tareas de deduplicación de datasets.
- Moderación de contenido visual asistida: extraer características y alimentar un clasificador ligero para filtrar imágenes en plataformas, con la ventaja de que el codificador es pequeño (411 M de parámetros) y desplegable en una sola GPU.
- Preprocesado para *captioning* o VQA: usar la torre como extractor congelado y entrenar solo el módulo de lenguaje o el proyector, reduciendo drásticamente los requisitos de entrenamiento.
- Investigación en interpretabilidad visual: analizar las activaciones de 32 capas con 2D-RoPE para estudiar cómo se codifica la posición espacial en modelos multimodales de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es la comprobación de paridad tensor a tensor contra el checkpoint padre, que verifica la fidelidad de la extracción pero no mide calidad de representación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 (411 M de parámetros x 2 bytes), más memoria para activaciones según resolución y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. En consumer GPU cabe sin problemas.
- Despliegue: no es compatible con `AutoModel.from_pretrained`; requiere el `vision.py` incluido en el repositorio o una implementación propia. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la resolución de imagen, el batch y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-ViT (este) | 411 M | no disponible | MIT | Hugging Face, requiere codigo propio |
| SigLIP (ViT-SO400M) | ~400 M | 384 px tipico | Apache 2.0 | Hugging Face, transformers nativo |
| CLIP ViT-L/14 | ~428 M | 224 px tipico | MIT | Hugging Face, transformers nativo |
| DINOv2 ViT-B/14 | ~86 M | 518 px tipico | Apache 2.0 | Hugging Face, transformers nativo |

La comparación con SigLIP, CLIP y DINOv2 es orientativa por tamaño y tarea (extracción de características visuales), no por resultados medidos: no se dispone de benchmarks de este repositorio que permitan una comparación cuantitativa. La principal diferencia práctica es la integración nativa con `transformers` en los alternativos, frente a la necesidad de código propio en DeepSeek-ViT.

## Limitaciones y advertencias

- No es un modelo entrenado de forma independiente: es una extracción de pesos del checkpoint DeepSeek-V4.1-Flash-1017, por lo que hereda sus sesgos visuales sin documentación específica.
- `AutoModel.from_pretrained` no carga el repositorio; es necesario usar el `vision.py` incluido o reimplementar la arquitectura.
- No se documentan sesgos conocidos, riesgo de alucinación (no genera texto) ni limitaciones de idioma, pero tampoco se ofrece ninguna evaluación de robustez o equidad.
- No se especifica la resolución máxima de imagen soportada ni el comportamiento fuera de la distribución de entrenamiento.
- La licencia MIT se hereda del modelo fuente; conviene verificar los términos del checkpoint original de DeepSeek antes de uso comercial a gran escala.
- El repositorio tiene 137 descargas y 0 *likes* en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Al ser un artefacto de extracción, no hay garantía de mantenimiento ni de compatibilidad futura con versiones de `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/DeepSeek-ViT
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pesos originales Flash (commit): https://huggingface.co/immanuelpeter/DeepSeek-ViT/tree/ddf337b9a2c324e747fae71ed8ea0112b733ab4c
- Script de inferencia: https://huggingface.co/immanuelpeter/DeepSeek-ViT/blob/main/examples/inference.py
- Comprobación de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/deepseek_v41.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/deepseek_v41.py
- Paper citado: https://www.alphaxiv.org/abs/2609.deepseek-v4-1-flash
