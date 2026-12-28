# ChangyuLiu/minicpmv4_7-vision

## Resumen

MiniCPM-V 4.7 Vision es un codificador de imágenes independiente (vision encoder) extraído del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B y publicado por el usuario ChangyuLiu en Hugging Face. Se distribuye en precisión BF16 y se carga en Transformers como la clase MiniCPMV4_7VisionModel, con pipeline image-feature-extraction: no es un modelo generativo de texto, sino un extractor de características visuales.

El componente cuenta con 522.299.312 parámetros en pesos completos según los metadatos del Hub, un repositorio de 1,0 GB y una arquitectura de 27 capas que trabaja con parches de 14 × 14 píxeles, devolviendo características de anchura 1152. Incluye un merger interno de atención de ventana 2 × 2 que conserva un token por bloque de parches, desactivable mediante use_vit_merger=False.

Su relevancia es práctica: permite reutilizar el codificador visual de MiniCPM-V 4.7 sin cargar el modelo completo de 35B parámetros con mezcla de expertos, lo que facilita la extracción de embeddings de imagen, la indexación multimodaldocumental y la construcción de pipelines de visión con un consumo de recursos muy inferior. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de 27 capas, parches 14 × 14, con merger de atención de ventana 2 × 2 |
| Parametros totales | 522.299.312 |
| Parametros activos | No aplica (no es MoE; el modelo base sí lo es: 35B-A3B) |
| Longitud de contexto | No aplica a un codificador de imagen; no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería Transformers) |

## Arquitectura y entrenamiento

El modelo es un vision transformer de 27 capas con tamaño de parche de 14 × 14 que produce representaciones de dimensión 1152 y devuelve la secuencia de características en `output.last_hidden_state`. Un merger interno de atención de ventana 2 × 2 condensa cada bloque de parches en un único token, reduciendo la longitud de la secuencia; el parámetro `use_vit_merger=False` permite conservar todos los tokens de parche cuando se necesita mayor resolución espacial.

Procede del ya entrenado openbmb/MiniCPM-V-4.7-35B-A3B, del que se ha empaquetado únicamente el codificador visual, por lo que no se realizó un entrenamiento específico para este repositorio: no hay información disponible sobre número de tokens, composición del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa. Se distribuye en BF16 y carga con `AutoImageProcessor` y `AutoModel` (clase `MiniCPMV4_7VisionModel`).

## Capacidades

- Extracción de características visuales por imagen a partir de parches de 14 × 14, con salida de dimensión 1152.
- Merger de atención de ventana 2 × 2 para reducir a un token por bloque de parches; desactivable para obtener todos los tokens.
- Uso con el pipeline de Hugging Face `image-feature-extraction` y con `AutoImageProcessor`.
- Inferencia en BF16 con `torch.inference_mode()`; tamaño de entrada gestionado mediante `pixel_values` y `target_sizes`.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni codificación aCode.

## Casos de uso

- Búsqueda y recuperación multimodal: generar embeddings de imagen con las características de 1152 dimensiones y almacenarlos en una base vectorial para búsqueda por similitud y recuperación detexto-a-imagen dentro de un catálogo documental propio.
- Indexación de archivos multimedia: procesar lotes de imágenes para construir índices internos sin desplegar el modelo base de 35B parámetros, reduciendo considerablemente los requisitos de memoria frente al modelo completo.
- Clasificación y detección con cabezas ligeras: congelar el codificador y entrenar clasificadores lineales o MLP sobre las características extraídas para tareas de etiquetado de imágenes.
- Análisis de documentos escaneados: extraer representaciones por bloques de parches para alimentar modelos de layout detection o reconocimiento de estructura de página.
- Control de calidad visual en producción: calcular similitud entre imágenes de referencia y cámaras de inspección para detectar derivas o defectos en línea de montaje.
- Pipeline de proximidad visual para búsqueda de productos: reutilizar el codificador del stack MiniCPM-V manteniendo coherencia de espacio de características con el modelo base para sistemas de recomendación visual.
- Extracción de características para modelos multimodales propios: usar el encoder como frontend visual de un sistema propio con un LLM independiente para tareas de descripción de imagen o pregunta-respuesta visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,0 GB para los pesos en BF16 (522,3 M de parámetros, repositorio de 1,0 GB), más el overhead de activaciones y del procesador de imágenes, que depende de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM libre para BF16; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media en adelante.
- Cabe sin problemas en GPU consumer, incluidas RTX 3060 y superiores; en tarjetas con poca VRAM puede ejecutarse en precisión reducida (FP16) si se convierte manualmente, aunque no se han publicado pesos cuantizados.
- Opciones de despliegue: transformers (AutoModel / AutoImageProcessor) es la vía documentada; también es compatible con endpoints de Hugging Face (tag endpoints_compatible). No hay información de soporte en vLLM, llama.cpp, Ollama o TGI por tratarse de un codificador de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/minicpmv4_7-vision | 522,3 M | Vision encoder (BF16) | No aplica | Apache 2.0 | Hugging Face (58 descargas) |
| openbmb/MiniCPM-V-4.7-35B-A3B | 35B totales (A3B MoE) | Modelo multimodal completo | No disponible | No disponible en la información | Hugging Face (modelo base) |
| Otros vision encoders (p. ej. SigLIP, CLIP) | No disponible en la información | Vision encoder | No aplica | No disponible en la información | No disponible en la información |

Comparativa no disponible más allá de la relación con el modelo base openbmb/MiniCPM-V-4.7-35B-A3B, del que este repositorio es un extracto del codificador visual.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni código.
- Al ser un extracto de MiniCPM-V 4.7, las características son coherentes con el espacio del modelo base; usarlo con otro modelo multimodal o con un fine-tuning independiente puede degradar resultados.
- El modelo card menciona el identificador "ChangyuLiu/minicpmv4_7_vision-large" en el ejemplo de uso, mientras que el repositorio es "ChangyuLiu/minicpmv4_7-vision": hay que verificar el identificador exacto antes de cargarlo.
- El uso de `use_vit_merger=False` multiplica la longitud de la secuencia de características y, con ello, la memoria y el tiempo de inferencia.
- No hay información publicada sobre sesgos, datos de entrenamiento ni evaluación de robustez; conviene validar con datos propios antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye documentación adicional de procedencia de los datos de entrenamiento del modelo base.
- Se han publicado 0 likes y 58 descargas en la fecha de consulta: el repositorio tiene muy poca adopción y no hay garantía de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChangyuLiu/minicpmv4_7-vision
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada.
