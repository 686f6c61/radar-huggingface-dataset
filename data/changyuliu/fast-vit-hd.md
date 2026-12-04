# ChangyuLiu/fast-vit-hd

## Resumen

FastViT-HD es un codificador de imagenes independiente (image encoder) extraido del modelo vision-lenguaje FastVLM-7B, desarrollado originalmente por Apple en el marco de su investigacion en modelos multimodales eficientes. Este repositorio, publicado por el usuario ChangyuLiu, empaqueta unicamente la torre visual del modelo base como un `TimmWrapperModel` compatible con Transformers, de modo que puede utilizarse de forma aislada para extraccion de caracteristicas visuales sin cargar el modelo completo de 7 mil millones de parametros.

El modelo emplea la arquitectura FastViT, concretamente la variante `fastvit_mci3`, una red convolucional hibrida con bloques de atencion (repMixer y MCI, Multi-scale Convolutional Interaction) disenada para reducir el coste computacional manteniendo una calidad de representacion competitiva. Con 122,7 millones de parametros, procesa imagenes de 1024 x 1024 pixeles y devuelve un mapa de caracteristicas espacial de 3072 canales con una rejilla de 16 x 16 localizaciones.

Su relevancia practica reside en que permite reutilizar el encoder visual de FastVLM en pipelines propios de vision por computador (busqueda visual, clasificacion, segmentacion o como backbone para tareas downstream) sin necesidad de desplegar el modelo multimodal completo, con un repositorio de apenas 0,2 GB y pesos en BF16. Es un modelo de nicho, con muy poca traccion en la plataforma (2 descargas, 0 likes), pero tecnicamente interesante por su origen y su licencia de investigacion de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastViT (variante `fastvit_mci3`), red convolucional hibrida con atencion; empaquetada como `TimmWrapperModel` |
| Parametros totales | 122.749.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 1024 x 1024) |
| Tipos de cuantizacion | pesos en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de extraccion de caracteristicas visuales, sin salida de texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement) |
| Formato de pesos | safetensors |
| Dimension de salida | mapa espacial de 3072 canales, 16 x 16 localizaciones |
| Tamano del repositorio | 0,2 GB |
| Modelo base | KamilaMila/FastVLM-7B (revision 188ae63c204c762af941caabb7d32c221f54793d) |

## Arquitectura y entrenamiento

La arquitectura corresponde a FastViT, una familia de redes neuronales para vision que combina operaciones convolucionales con mecanismos de atencion para lograr un buen equilibrio entre precision y eficiencia. La variante `fastvit_mci3` incorpora bloques de interaccion convolucional multi-escala (MCI) y un diseno de "reparameterizacion estructural" que permite fusionar ciertas capas en tiempo de inferencia, reduciendo la latencia sin perder capacidad expresiva. El modelo se carga a traves del wrapper nativo de Transformers para modelos de timm, lo que facilita su integracion en pipelines existentes.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si hubo fases de ajuste fino posteriores (RLHF, DPO u otras) en la informacion proporcionada. El modelo se presenta como un "standalone BF16 image encoder" empaquetado a partir de FastVLM-7B, por lo que hereda los pesos del encoder visual de ese modelo base, pero el repositorio no documenta el proceso de entrenamiento original ni el preprocesado mas alla de los parametros de resize, crop y normalizacion expuestos en `pretrained_cfg`.

## Capacidades

- Extraccion de caracteristicas visuales: genera un mapa espacial de 3072 canales con 16 x 16 posiciones a partir de imagenes RGB de 1024 x 1024.
- Preprocesado integrado: el image processor lee resize, crop y normalizacion directamente de `pretrained_cfg` y de `preprocessor_config.json`.
- Compatibilidad con Transformers: se carga con `AutoImageProcessor` y `AutoModel`, y expone `last_hidden_state`.
- Integracion con timm: requiere la libreria `timm` para el backbone `fastvit_mci3`.
- Uso como backbone: las caracteristicas extraidas pueden alimentar cabezales de clasificacion, retrieval, deteccion o segmentacion.
- No genera texto, no soporta tool calling, no tiene capacidades de agente ni modo de razonamiento; es puramente un encoder visual.

## Casos de uso

- Busqueda y recuperacion visual (image retrieval): usar el mapa de caracteristicas de 16 x 16 x 3072 como embedding denso para indexar imagenes en un motor de busqueda vectorial y recuperar imagenes similares por similitud coseno.
- Clasificacion de imagenes con cabezal propio: congelar el encoder y entrenar una capa lineal o un MLP sobre las caracteristicas globales (por ejemplo, pooling del mapa espacial) para tareas de clasificacion especificas de dominio.
- Segmentacion semantica ligera: aprovechar la resolucion espacial de 16 x 16 para tareas de segmentacion gruesa o como encoder de un modelo tipo U-Net en aplicaciones de bajo coste.
- Preprocesado para pipelines multimodales: reutilizar el encoder visual de FastVLM en un sistema propio que combine estas caracteristicas con un LLM externo, evitando cargar el modelo completo de 7B.
- Deteccion de similitud y deduplicacion de imagenes: calcular embeddings para agrupar o deduplicar grandes colecciones de imagenes en un catalogo.
- Analisis de contenido visual en produccion: extraer caracteristicas para moderacion o etiquetado automatico de imagenes con un coste computacional bajo (122,7M de parametros) frente a alternativas tipo ViT-L.
- Investigacion en eficiencia de arquitecturas: usar el modelo como referencia para comparar FastViT con otros backbones en tareas de extraccion de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 122,7M de parametros en BF16, los pesos ocupan aproximadamente 0,25 GB; con activaciones para imagenes de 1024 x 1024, el consumo total se situa en el rango de 1 a 3 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con 4 GB o mas.
- Opciones de despliegue: Transformers con `TimmWrapperModel` (requiere `timm`), exportacion a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte nativo para vLLM, llama.cpp u Ollama (no aplica a un encoder visual).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastViT-HD (este) | 122,7M | 1024 x 1024 | 16 x 16 x 3072 | apple-amlr | Hugging Face (2 descargas) |
| FastVLM-7B (modelo base) | ~7B (multimodal) | imagen + texto | texto | apple-amlr | Hugging Face |
| ViT-L/14 (CLIP) | ~304M | 224 x 224 | 257 x 1024 | MIT (segun variante) | Amplia |
| DINOv2 ViT-B/14 | ~86M | 518 x 518 | 37 x 37 x 768 | Apache 2.0 (segun variante) | Amplia |

La comparativa es orientativa: FastViT-HD es un encoder visual especifico extraido de un modelo multimodal, mientras que CLIP y DINOv2 son encoders genericos con ecosistemas mucho mas amplios. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License Agreement limita el uso comercial; es necesario revisar el texto completo de la licencia antes de cualquier despliegue en produccion.
- Modelo de nicho con muy poca validacion comunitaria: 2 descargas y 0 likes, sin documentacion de calidad ni evaluaciones independientes.
- No es un modelo generativo: no produce texto ni respuestas; solo devuelve caracteristicas visuales.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos del encoder ni del dataset de entrenamiento original.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero las caracteristicas pueden no ser representativas para dominios muy alejados del entrenamiento original.
- Dependencia de `timm`: el ejemplo de carga requiere esta libreria y una version compatible con `fastvit_mci3`.
- Preprocesado especifico: es necesario cargar `preprocessor_config.json` explicitamente con `TimmWrapperImageProcessor`; un preprocesado incorrecto degrada las caracteristicas.
- Sin garantias de mantenimiento: el repositorio es de un autor individual y no hay compromiso de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChangyuLiu/fast-vit-hd
- Modelo base FastVLM-7B: https://huggingface.co/KamilaMila/FastVLM-7B
- Revision concreta del modelo base: https://huggingface.co/KamilaMila/FastVLM-7B/tree/188ae63c204c762af941caabb7d32c221f54793d
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/ChangyuLiu/fast-vit-hd/blob/main/LICENSE
- Libreria timm: https://github.com/huggingface/pytorch-image-models
