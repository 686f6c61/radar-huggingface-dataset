# ChangyuLiu/qwen3_5-vision-small

## Resumen

ChangyuLiu/qwen3_5-vision-small es un codificador de imagenes independiente (vision encoder) extraido del modelo multimodal Qwen/Qwen3.5-0.8B y empaquetado en BF16 para su uso como modelo de extraccion de caracteristicas visuales. Lo publica el usuario ChangyuLiu en Hugging Face bajo licencia Apache 2.0 y se carga en Transformers como clase `Qwen3_5VisionModel`, con pipeline `image-feature-extraction`.

El modelo resuelve un problema muy concreto: permitir reutilizar el encoder visual de Qwen3.5 sin arrastrar el modelo de lenguaje completo. Consta de 12 capas, procesa parches de 16 x 16 pixeles y devuelve caracteristicas de 768 dimensiones por parche, mas caracteristicas espaciales de 1024 dimensiones tras el merger 2 x 2 original. Con 100.592.896 parametros y un repositorio de 0,2 GB, es lo bastante ligero para tareas de vision por computador en GPU de consumo.

Su relevancia actual es acotada pero util: sirve como bloque de vision reutilizable para pipelines de recuperacion multimodal, clasificacion o anclaje de modelos propios sobre la base de Qwen3.5, aunque el proyecto tiene muy poca traccion (48 descargas y 0 likes en el momento de la consulta) y la documentacion es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de 12 capas, parches de 16 x 16, merger 2 x 2 (`Qwen3_5VisionModel`) |
| Parametros totales | 100.592.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; la resolucion de imagen se define en el procesador, no documentada) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un vision transformer de 12 capas que opera sobre parches de 16 x 16 pixeles y produce caracteristicas de 768 dimensiones por parche en `last_hidden_state`. El merger 2 x 2 heredado de Qwen3.5 combina parches adyacentes y entrega un tensor espacial de 1024 dimensiones en `pooler_output`. El modelo se carga con `AutoModel.from_pretrained(..., dtype="auto")` y se invoca pasando `pixel_values` y `grid_thw` obtenidos con `AutoImageProcessor`.

No hay informacion publicada sobre el proceso de entrenamiento: no se documentan volumen de tokens, composicion del dataset, ni si hubo ajuste con RLHF o DPO. Tampoco se describen innovaciones tecnicas propias del encoder. Todo apunta a un empaquetado directo (`base_model: Qwen/Qwen3.5-0.8B`, con tag `base_model:finetune`) de los pesos visuales del modelo original, sin cambios documentados.

## Capacidades

- Extraccion de caracteristicas de imagen: devuelve embeddings por parche (768 dimensiones) y caracteristicas espaciales fusionadas (1024 dimensiones).
- Procesamiento de imagenes RGB mediante `AutoImageProcessor` con rejilla de parches (`image_grid_thw`).
- Uso como bloque de vision en pipelines de `image-feature-extraction` (recuperacion de imagenes, similitud visual, clasificacion con cabezales propios).
- Generacion de texto: no disponible (el componente de lenguaje no esta incluido).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, audio, video): no disponibles.

## Casos de uso

- Recuperacion multimodal de imagenes: usar `last_hidden_state` o `pooler_output` como embedding visual para indexar un catalogo de imagenes y buscar por similitud coseno en una base vectorial.
- Clasificacion de imagenes con cabezal ligero: congelar el encoder y entrenar una capa lineal o un MLP sobre `pooler_output` de 1024 dimensiones para tareas de etiquetado o deteccion de contenido.
- Anclaje visual en modelos propios de vision-lenguaje: reutilizar el encoder como torre visual de un VLM casero sobre la misma convencion de parches que Qwen3.5.
- Duplicado y near-duplicate detection: calcular embeddings por imagen y comparar distancias para detectar copias o versiones modificadas en un archivo.
- Filtrado de calidad de imagenes en pipelines de datos: generar embeddings por lotes en CPU o GPU de consumo para descartar imagenes corruptas, de baja resolucion o fuera de dominio antes de entrenar.
- Busqueda visual en aplicaciones de gestion documental: extraer caracteristicas de escaneos y fotografias para agrupar documentos por tipo o encontrar capturas relacionadas.
- Servicio de feature extraction con el endpoint de Hugging Face: el tag `endpoints_compatible` permite desplegarlo como inferencia gestionada para prototipos, aunque la falta de documentacion de rendimiento limita su uso en produccion con SLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,2 GB de pesos (100,6 millones de parametros) mas el coste de activaciones, que depende de la resolucion de entrada y del numero de parches; no hay cifras oficiales.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente; no requiere A100, H100 ni tarjetas de gama alta.
- GPU de consumo: cabe en cualquier tarjeta equipada con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `AutoImageProcessor` y `AutoModel` (flujo documentado); no se documenta soporte en llama.cpp, Ollama, TGI ni vLLM. El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo, por lo que la comparativa se limita a atributos estructurales documentados.

| Modelo | Parametros | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/qwen3_5-vision-small | 100.592.896 | 768 (parche) / 1024 (espacial) | Apache 2.0 | Hugging Face, repo de 0,2 GB |
| Qwen/Qwen3.5-0.8B (modelo base completo) | 0,8 B (metadatos del modelo base) | multimodal completo | Apache 2.0 | Hugging Face |
| Encoders visuales tipo CLIP ViT-B/16 | no disponible en la informacion proporcionada | 512-768 | no disponible | no disponible |
| SigLIP / DINOv2 en variantes base | no disponible en la informacion proporcionada | 768-1024 | no disponible | no disponible |

La comparacion con CLIP, SigLIP o DINOv2 es referencial por categoria (encoders visuales de tamano pequeño), sin datos verificados en la informacion disponible; no se deben asumir ventajas de rendimiento sin benchmarks.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas; solo devuelve caracteristicas visuales.
- Documentacion minima: sin informacion de dataset, entrenamiento, resolucion de entrada ni rendimiento; cualquier uso en produccion exige evaluacion propia.
- Sesgos: no disponibles; al heredar pesos de Qwen3.5-0.8B, los sesgos del dataset visual del modelo base no estan documentados.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si en interpretacion: los embeddings pueden ser poco discriminativos en dominios alejados del entrenamiento original.
- Contexto y resolucion: la longitud de contexto/aprendizaje visual no esta documentada; resoluciones muy altas pueden degradar el rendimiento o disparar el consumo de memoria.
- Idioma: no aplica al encoder; la informacion multilingue del modelo base no se traslada a este repositorio.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se incluya el aviso de licencia; el modelo deriva de Qwen3.5-0.8B, tambien Apache 2.0 segun los metadatos.
- Proyecto con muy baja adopcion (48 descargas, 0 likes) y sin mantenimiento visible documentado; conviene fijar una revision concreta antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/qwen3_5-vision-small
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/ChangyuLiu/qwen3_5-vision-small/blob/main/LICENSE
- Paper, blog, repositorio y demo: no disponibles.
