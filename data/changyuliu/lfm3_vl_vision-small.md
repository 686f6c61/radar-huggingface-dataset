# ChangyuLiu/lfm3_vl_vision-small

## Resumen

`ChangyuLiu/lfm3_vl_vision-small` es un encoder de visión autónomo extraído del modelo multimodal LiquidAI/LFM3-VL-2B y empaquetado en formato BF16 por el usuario ChangyuLiu. Su función no es generar texto, sino producir representaciones vectoriales de imágenes (image feature extraction) que pueden reutilizarse como backbone visual en pipelines propios de visión o como componente de un sistema multimodal reconstruido manualmente.

El encoder consta de 14 capas, procesa parches de 16×16 píxeles y devuelve características de 1024 dimensiones por parche. Adicionalmente, el repositorio incluye `projector.safetensors`, que contiene el patch merger 2×2 preentrenado original y proyecta las características a 2048 dimensiones, replicando la salida del modelo multimodal completo.

Su relevancia es práctica: permite reutilizar el encoder visual de LFM3-VL-2B de forma aislada, sin cargar el modelo de lenguaje asociado, lo que reduce drásticamente los requisitos de memoria y facilita integrar la visión de LiquidAI en sistemas de recuperación de imágenes, clasificación o pipelines multimodales personalizados. El repositorio ocupa 0,4 GB y se carga mediante `Lfm3VlVisionModel` en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión transformer de 14 capas con parches de 16×16 (extraído de LFM3-VL-2B) |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan cuantizaciones alternativas |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | safetensors (repo de 0,4 GB; incluye `projector.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un encoder de visión de 14 capas que tokeniza la imagen en parches de 16×16 píxeles y devuelve características de 1024 dimensiones por parche (`last_hidden_state`). No es un modelo generativo ni un VLM completo: es el componente visual aislado del modelo LiquidAI/LFM3-VL-2B, del que hereda los pesos preentrenados. El repositorio añade un `projector.safetensors` con el patch merger 2×2 original, que agrupa parches y produce características de 2048 dimensiones, equivalentes a la salida que vería el proyector multimodal del modelo completo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo etapas de ajuste específicas para este empaquetado. El autor indica únicamente que se trata de un "standalone BF16 image encoder packaged from LiquidAI/LFM3-VL-2B". La innovación práctica del repositorio es el desacoplamiento del encoder visual respecto al LLM, lo que permite usarlo como extractor de características independiente con una huella de memoria muy reducida.

## Capacidades

- Extracción de características de imagen: devuelve embeddings por parche de 1024 dimensiones (o 2048 tras aplicar el patch merger 2×2).
- Procesamiento de imágenes RGB con tokenización en parches de 16×16 píxeles.
- Integración nativa con Transformers mediante `AutoImageProcessor`, `AutoModel` y `Lfm3VlVisionModel`.
- Aplicación opcional del `Lfm3VlMultiModalProjector` preentrenado para obtener la proyección multimodal de 2048 dimensiones.
- No realiza generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües.
- No incluye modo thinking, audio ni otras modalidades.

## Casos de uso

- Búsqueda y recuperación de imágenes (image retrieval): usar los embeddings por parche o una agregación de estos (por ejemplo, pooling) como índice vectorial para búsqueda por similitud en catálogos de producto, archivos fotográficos o bases de datos visuales.
- Clasificación de imágenes con cabezas personalizadas: congelar el encoder y entrenar un clasificador ligero (linear probe o MLP) sobre las características de 1024/2048 dimensiones para tareas de dominio específico como control de calidad industrial o triaje médico.
- Detección y segmentación con decoders propios: las características por parche con grid_thw permiten alimentar decoders tipo DETR o máscaras por parche para detección de objetos o segmentación semántica.
- Reconstrucción de pipelines multimodales personalizados: combinar el encoder con un LLM propio aplicando el `projector.safetensors` incluido, replicando la parte visual de LFM3-VL-2B sin cargar el modelo completo.
- Sistemas de moderación de contenido visual: extraer embeddings y aplicar clasificadores ligeros para filtrar imágenes no permitidas en plataformas, con menor coste que un VLM completo.
- Preprocesamiento para RAG multimodal: generar embeddings de imágenes para indexarlas junto a documentos de texto y habilitar consultas cruzadas en un sistema RAG.
- Extracción de características para clustering y deduplicación de imágenes: agrupar imágenes similares en grandes corpus mediante similitud coseno sobre los embeddings generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB en BF16; el encoder y el projector caben holgadamente en menos de 1 GB de VRAM, aunque el consumo real depende de la resolución de imagen y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en CPU para cargas ligeras.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers (vía `AutoModel`/`Lfm3VlVisionModel`), exportación a ONNX o TensorRT para producción; no se documentan integraciones con vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; dependen de la resolución de imagen, el tamaño de lote y el hardware. Al ser un encoder de 14 capas, la inferencia por imagen es del orden de milisegundos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/lfm3_vl_vision-small | Encoder de visión (14 capas, parches 16×16, salida 1024) | no disponible | no aplica | LFM Open License v1.0 | Hugging Face, Transformers |
| LiquidAI/LFM3-VL-2B (modelo base) | VLM completo (visión + LLM) | ~2B (según nombre) | no disponible | LFM Open License v1.0 | Hugging Face |
| SigLIP (encoder visual) | Encoder de visión | ~400M (variante base) | no aplica | Apache 2.0 (variantes abiertas) | Hugging Face, Transformers |
| CLIP ViT (encoder visual) | Encoder de visión | ~150M-300M | no aplica | MIT (variantes abiertas) | Hugging Face, Transformers |

La comparativa se ofrece a nivel cualitativo: este repositorio es un extracto del encoder de LFM3-VL-2B, por lo que su rendimiento depende del preentrenamiento original de LiquidAI, del que no se publican métricas en esta ficha. Frente a SigLIP o CLIP, la ventaja es la compatibilidad directa con el ecosistema LFM3-VL y el projector incluido; la desventaja es la ausencia de benchmarks públicos y de documentación sobre el entrenamiento.

## Limitaciones y advertencias

- No es un modelo generativo ni un VLM completo: no produce texto, respuestas ni razonamiento; solo características visuales.
- No se documentan sesgos conocidos, pero al heredar los pesos de LFM3-VL-2B puede arrastrar los sesgos del dataset original de LiquidAI, no disponible en esta ficha.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí existe riesgo de características poco fiables en dominios alejados del entrenamiento original.
- No se especifican idiomas soportados; al ser un encoder visual, no hay capacidades lingüísticas.
- Restricciones de licencia: LFM Open License v1.0 puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio tiene pocas descargas (25) y ningún like, lo que sugiere un empaquetado comunitario sin validación extensa; conviene verificar la fidelidad de los pesos frente al modelo base antes de usarlo en producción.
- La fecha de creación (2026-11-26) y actualización (2026-12-25) indican un repositorio reciente; no hay historial de mantenimiento.
- No se documentan cuantizaciones alternativas ni soporte para despliegue en motores de inferencia especializados (vLLM, llama.cpp, Ollama).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChangyuLiu/lfm3_vl_vision-small
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/ChangyuLiu/lfm3_vl_vision-small/blob/main/LICENSE
