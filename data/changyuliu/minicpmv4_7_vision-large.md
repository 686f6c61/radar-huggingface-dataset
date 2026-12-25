# ChangyuLiu/minicpmv4_7_vision-large

## Resumen

MiniCPM-V 4.7 Vision es el codificador visual independiente extraído del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, empaquetado por ChangyuLiu como un modelo de extracción de características de imagen en Transformers bajo la clase `MiniCPMV4_7VisionModel`. Se distribuye en precisión BF16 con 522.299.312 parámetros de pesos completos y un repositorio de 1,0 GB, y su función es convertir imágenes en representaciones vectoriales de 1152 dimensiones para ser consumidas por un LLM o por cualquier pipeline de visión.

El interés práctico de este paquete es que permite reutilizar el encoder visual de MiniCPM-V 4.7 sin cargar el modelo multimodal completo de 35B parámetros (MoE con 3B activos), lo que reduce drásticamente los requisitos de VRAM y facilita su uso en pipelines de recuperación, indexación de imágenes o investigación de representaciones visuales. La arquitectura consta de 27 capas con parches de 14 × 14 y un merger de atención por ventana de 2 × 2 que conserva un token por bloque de parches, configurable mediante `use_vit_merger=False`.

La licencia Apache 2.0 y el formato safetensors lo hacen directamente utilizable en producción y compatible con endpoints de Hugging Face. No obstante, el autor no publica datos de entrenamiento, idiomas, benchmarks ni cuantizaciones, por lo que la evaluación debe hacerse empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de 27 capas, parches 14 × 14, merger de atención por ventana 2 × 2 |
| Parametros totales | 522.299.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un encoder de imagen) |
| Tipos de cuantizacion | no disponible (distribuido en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder visual de 27 capas que procesa imágenes divididas en parches de 14 × 14 píxeles y produce características de 1152 dimensiones. Incluye un merger de atención por ventana de 2 × 2 integrado que reduce la secuencia a un token por bloque de parches; si se invoca el modelo con `use_vit_merger=False`, se conservan todos los tokens de parche. La salida principal es `last_hidden_state`, pensada para alimentar a un LLM multimodal o a un pipeline de extracción de características.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento. El modelo es un derivado (finetune/extracción) de openbmb/MiniCPM-V-4.7-35B-A3B, por lo que hereda las características del encoder visual de ese modelo base, pero la model card no detalla el proceso de empaquetado ni de conversión a BF16.

## Capacidades

- Extracción de características de imagen: genera representaciones de 1152 dimensiones por imagen, listas para búsqueda, clustering o alimentación de un LLM.
- Procesamiento de parches de 14 × 14 con reducción configurable mediante el merger de atención por ventana 2 × 2.
- Integración nativa con Transformers mediante `AutoImageProcessor` y `AutoModel`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, ya que es exclusivamente un encoder visual.

## Casos de uso

- Búsqueda e indexación de imágenes: usar `last_hidden_state` como embeddings para recuperación por similitud en catálogos, archivos fotográficos o sistemas de recomendación visual.
- Preprocesado para LLMs multimodales: sustituir el encoder visual de un pipeline propio y pasar las características de 1152 dimensiones a un LLM para tareas de VQA o captioning.
- Clasificación y clustering de imágenes: entrenar cabezas ligeras sobre las características extraídas para detección de duplicados, moderación de contenido o etiquetado automático.
- Investigación en representaciones visuales: analizar la calidad de las características del encoder de MiniCPM-V 4.7 sin cargar el modelo completo de 35B parámetros.
- Sistemas de control de calidad industrial: extraer características de imágenes de producto y comparar contra referencias para detectar defectos.
- Pipelines de visión en producción con requisitos moderados: al ocupar aproximadamente 1 GB en BF16, cabe en GPUs de consumo y permite despliegues con baja latencia.
- Fine-tuning de tareas visuales específicas: congelar el encoder y entrenar clasificadores o regresores sobre las características de 1152 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en BF16 (522M parámetros más activaciones), dependiendo del tamaño de la imagen y del número de parches.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y GPUs integradas con suficiente memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: Transformers (biblioteca principal), endpoints de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI al ser un encoder de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/minicpmv4_7_vision-large | 522M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-V-4.7-35B-A3B (modelo completo) | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face |
| Encoders visuales tipo CLIP/SigLIP | no disponible en la informacion | no aplica | no disponible | no disponible | Hugging Face |

La comparativa se limita a señalar que este paquete es una extracción del encoder del modelo base de 35B parámetros, con una huella de memoria mucho menor. No se dispone de datos de rendimiento para comparar objetivamente con alternativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un encoder visual hereda los sesgos del dataset de entrenamiento del modelo base, que no se detalla.
- Riesgo de alucinación no aplica directamente al ser un extractor de características; el riesgo recae en el LLM que consuma las características.
- No se especifican idiomas soportados ni limitaciones de contexto, ya que el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base openbmb/MiniCPM-V-4.7-35B-A3B para confirmar compatibilidad.
- El modelo tiene muy pocas descargas (32) y ningún like, lo que sugiere que es un empaquetado reciente y poco validado por la comunidad.
- No se publican benchmarks ni datos de entrenamiento, por lo que la calidad de las características debe validarse empíricamente antes de usarlo en producción.
- El pipeline declarado es `image-feature-extraction`, no generación; no debe esperarse salida de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyuLiu/minicpmv4_7_vision-large
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
