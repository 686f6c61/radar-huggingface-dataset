# gatilin/visionpsy2-850m-vision-encoder

## Resumen

VisionPsy2-850M vision encoder es un componente extraído de forma no oficial del modelo multimodal qvac/VisionPsy2-850M. No se trata de un modelo completo, sino de un subconjunto de pesos que corresponde exclusivamente al codificador visual y al módulo merger del modelo original. Lo publica el usuario gatilin en Hugging Face bajo licencia Apache 2.0, y su función es la extracción de características de imagen (image-feature-extraction), no la generación de texto ni la respuesta a preguntas.

El componente incluye 153 tensores del prefijo `model.visual.*` del checkpoint original, que abarcan el patch embedder visual, los bloques transformer del codificador y el merger visual. Los pesos se han copiado preservando nombres y valores, y se cargan en la clase oficial `Qwen3_5VisionModel` de Transformers. El modelo de lenguaje y el pipeline multimodal completo no están incluidos, por lo que este artefacto no puede reproducir el comportamiento del modelo de origen de extremo a extremo.

Su relevancia es acotada: sirve para reutilizar el codificador visual de VisionPsy2-850M en pipelines propios de visión, para investigación sobre representaciones visuales o para integrarlo en sistemas multimodales personalizados. Con 100.592.896 parámetros en safetensors y un tamaño de repositorio de 0,2 GB, es un componente ligero y fácil de inspeccionar, pero su utilidad práctica depende de que el usuario aporte el resto del pipeline (procesador de imagen, modelo de lenguaje y lógica de fusión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual transformer (componente de VisionPsy2-850M, clase `Qwen3_5VisionModel`) |
| Parametros totales | 100.592.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual, no gestiona contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (componente sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente es un codificador visual de tipo transformer, extraído del modelo multimodal VisionPsy2-850M. Incluye el patch embedder visual, los bloques transformer del codificador y el merger visual, es decir, la parte que transforma parches de imagen en representaciones latentes y las proyecta hacia el espacio del modelo de lenguaje. La clase de destino es `Qwen3_5VisionModel` de Transformers, lo que sugiere una arquitectura de visión compatible con la familia Qwen 3.5, aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, número de cabezas).

No se dispone de información sobre el entrenamiento: la model card no indica número de tokens, composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas específicas del codificador, como atención lineal, decodificación especulativa o ventanas de atención. El autor sí menciona que los buffers RoPE no persistentes se reconstruyen en el loader, ya que no forman parte del checkpoint, y que se realizó una prueba de humo en CPU con FP32 sobre una imagen COCO128 redimensionada a 64 × 64, con salidas finitas. Esa validación no cubre el presupuesto de píxeles por defecto del procesador de imagen, ni vídeo, ni el modelo de lenguaje, ni la calidad de tareas de extremo a extremo.

## Capacidades

- Extracción de características de imagen: genera representaciones latentes a partir de parches visuales mediante el codificador y el merger incluidos.
- Integración con Transformers: se carga con la clase oficial `Qwen3_5VisionModel` a través del helper `load_visual`.
- Compatibilidad con el procesador de imagen del modelo de origen: requiere el `preprocessor_config.json` y el `source_config.json` para construir las entradas.
- No genera texto: el componente no responde preguntas ni produce lenguaje natural.
- No realiza recuperación multimodal: la model card indica explícitamente que el encoder devuelto no efectúa búsqueda multimodal.
- No reproduce el comportamiento completo del modelo: el modelo de lenguaje y el pipeline multimodal no están incluidos.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Sin capacidades de audio, vídeo o thinking mode documentadas.

## Casos de uso

- Investigación sobre representaciones visuales: usar el codificador para extraer embeddings de imágenes y analizar la geometría del espacio latente del modelo VisionPsy2-850M sin cargar el modelo completo.
- Integración en pipelines multimodales propios: combinar el encoder con un modelo de lenguaje distinto para construir un sistema visión-lenguaje personalizado, aportando la lógica de fusión y el procesador de imagen.
- Extracción de características para clasificación de imágenes: congelar el encoder y entrenar una cabeza de clasificación ligera sobre los embeddings generados, aprovechando que los pesos están en safetensors y son fáciles de inspeccionar.
- Búsqueda visual por similitud: generar embeddings de un corpus de imágenes y construir un índice vectorial para recuperación por similitud, siempre que se añada la capa de indexación y búsqueda.
- Destilación o investigación de componentes: estudiar el codificador visual de un modelo multimodal de referencia para replicar o mejorar su diseño en un modelo propio.
- Pruebas de reproducibilidad y auditoría: verificar la correspondencia entre los tensores extraídos y el checkpoint original usando `tensor_mapping.json` y `extraction.json`, útil en trabajos de auditoría de modelos.
- Prototipado rápido en CPU: al ser un componente de 0,2 GB y 100 millones de parámetros, permite pruebas de humo en CPU con FP32 antes de escalar a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente tiene 100.592.896 parámetros; en FP32 requiere aproximadamente 0,4 GB de VRAM solo para pesos, más activaciones y buffers. En FP16/BF16 bajaría a unos 0,2 GB, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para pruebas; para lotes grandes o imágenes de alta resolución se recomienda una RTX 3060/4090 o superior. No hay datos de rendimiento en A100/H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales, dado el reducido tamaño del componente.
- Opciones de despliegue: carga mediante Transformers con la clase `Qwen3_5VisionModel` y el helper `load_visual`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. La única referencia es una prueba de humo en CPU FP32 con una imagen de 64 × 64, sin métricas de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/visionpsy2-850m-vision-encoder | 100.592.896 | no aplica (componente visual) | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| qvac/VisionPsy2-850M (modelo completo) | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Codificadores visuales de la familia Qwen (p. ej. Qwen2-VL) | no disponible en la informacion | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. La comparación más directa es con el modelo completo del que se extrae, pero la información proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- Componente incompleto: no incluye el modelo de lenguaje ni el pipeline multimodal, por lo que no puede responder preguntas ni reproducir el comportamiento del modelo original.
- Exportación no oficial: es una extracción independiente, no una release de los autores originales de VisionPsy2-850M.
- Validación limitada: la prueba de humo se hizo en CPU FP32 con una imagen de 64 × 64, sin cubrir el presupuesto de píxeles por defecto, vídeo, el modelo de lenguaje ni la calidad de tareas finales.
- Procedencia parcial: el autor indica que los rangos seleccionados se leyeron del revisión fijada de Hugging Face, pero los archivos fuente completos no se descargaron ni hashearon de forma independiente.
- Riesgo de sesgos y alucinaciones: no evaluado; al ser un codificador visual, el riesgo se traslada al sistema que lo integre, no al componente en sí.
- Sin soporte documentado de idiomas: no aplica a un componente visual, pero limita su uso en tareas lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo de origen y la model card upstream para los términos completos.
- Sin garantías de producción: al no haber benchmarks ni pruebas de extremo a extremo, no se recomienda su uso en producción sin una validación propia exhaustiva.
- Dependencia de configuración externa: requiere el procesador de imagen y la configuración visual del modelo de origen, lo que introduce acoplamiento con la versión fijada del checkpoint.

## Enlaces

- Hugging Face del componente: https://huggingface.co/gatilin/visionpsy2-850m-vision-encoder
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Revisión fijada del modelo base: https://huggingface.co/qvac/VisionPsy2-850M/tree/b7281d837ca9cc9e76c956cdb37ee050ad0fffe8
