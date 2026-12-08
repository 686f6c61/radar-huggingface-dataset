# guarin/dinov2-image-classification-eurosat-rgb-subset

## Resumen

`guarin/dinov2-image-classification-eurosat-rgb-subset` es un checkpoint de clasificacion de imagenes publicado en Hugging Face por el usuario `guarin`, construido sobre la arquitectura DINOv2 y ajustado (presumiblemente) sobre un subconjunto RGB del dataset EuroSAT, orientado a la clasificacion de imagenes de satelite. El modelo emplea la libreria `transformers` y se distribuye en formato `safetensors` con 22.064.266 parametros totales (aproximadamente 22 M), lo que lo situa en la gama de modelos ligeros desplegables en hardware modesto.

La relevancia de este checkpoint es acotada: se trata de un modelo derivado de un backbone auto-supervisado ampliamente conocido (DINOv2, Meta AI, 2023) y reutilizado para una tarea de dominio especifico (teledeteccion). No obstante, la model card esta practicamente vacia: es la plantilla autogenerada de Hugging Face sin rellenar, por lo que no hay informacion verificable sobre datos de entrenamiento, hiperparametros, metricas ni licencia. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

Por tanto, esta ficha debe leerse como una evaluacion de lo que se puede inferir de los metadatos tecnicos (arquitectura, numero de parametros, pipeline, tags) y de la literatura publica sobre DINOv2 y EuroSAT, marcando explicitamente como "no disponible" todo aquello que el autor no documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 (Vision Transformer auto-supervisado, segun tag `dinov2`) con cabeza de clasificacion |
| Parametros totales | 22.064.266 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Libreria | transformers |
| Tamano del repositorio | 0.1 GB |
| Dataset de referencia (por nombre) | EuroSAT, subconjunto RGB |
| Fecha de creacion | 2026-12-08 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El tag `dinov2` y el pipeline `image-classification` indican que el modelo es un Vision Transformer (ViT) preentrenado con el objetivo auto-supervisado DINOv2 y posteriormente adaptado a clasificacion supervisada. Con 22 M de parametros, el tamano encaja con un ViT pequeno (comparable a la variante ViT-S/14 de DINOv2, que ronda los 21-22 M de parametros), aunque el autor no especifica el patch size ni la resolucion de entrada. La existencia de una cabeza de clasificacion sobre el backbone es consistente con el pipeline declarado.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo ajuste fino completo o solo de la cabeza, ni sobre hiperparametros (learning rate, batch size, epocas, precision mixta). Por el nombre del repositorio se infiere que el ajuste se realizo sobre un subconjunto del dataset EuroSAT en su variante RGB (imagenes Sentinel-2 de 10 clases de cobertura del suelo, 64x64 px en la version original), pero el autor no documenta el filtrado aplicado ni el tamano efectivo del subconjunto. Tampoco consta el uso de RLHF/DPO (no aplicable a un clasificador) ni innovaciones tecnicas adicionales mas alla del propio preentrenamiento DINOv2.

## Capacidades

- Clasificacion de imagenes: salida de etiquetas de clase sobre imagenes de entrada, presumiblemente las 10 clases de EuroSAT (AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake).
- Extraccion de caracteristicas visuales: al derivar de DINOv2, el backbone puede emplearse para embeddings de imagen, aunque el checkpoint publicado esta orientado a clasificacion.
- Reconocimiento de patrones en imagenes de satelite: cobertura del suelo, uso del territorio, masas de agua y vegetacion, segun el dominio de EuroSAT.
- Inferencia ligera: 22 M de parametros permiten ejecucion en CPU y GPU de gama baja.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Clasificacion de cobertura del suelo en imagenes Sentinel-2: el modelo recibe un recorte RGB y devuelve la clase dominante, adecuado para inventarios rapidos de uso del territorio en entornos con recursos limitados por su tamano de 22 M de parametros.
- Prototipado de pipelines de teledeteccion: sirve como baseline ligero para comparar contra clasificadores mayores antes de invertir en modelos mas costosos.
- Filtrado y triaje de imagenes satelitales: descartar o etiquetar automaticamente recortes en grandes lotes antes de una revision humana, aprovechando el bajo coste de inferencia.
- Educacion y experimentacion: ejemplo reproducible de ajuste de DINOv2 sobre un dataset publico, util para cursos de vision por computador.
- Monitorizacion de cambios en pequenas areas: clasificar pares de imagenes de la misma zona en fechas distintas y detectar transiciones entre clases (por ejemplo, de vegetacion a suelo urbano).
- Despliegue en el borde (edge): con 0.1 GB de pesos, puede ejecutarse en dispositivos con poca memoria o en servicios serverless con GPU minima para clasificacion en tiempo real de flujos de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada (todas las entradas aparecen como "[More Information Needed]") y el repositorio no registra metricas de exactitud, F1 ni matriz de confusion sobre el conjunto de test de EuroSAT.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 90 MB solo para pesos (22 M x 4 bytes), mas activaciones; en la practica, menos de 1 GB en la mayoria de configuraciones.
- VRAM estimada en fp16/bf16: aproximadamente 45 MB para pesos, mas activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para estas ultimas.
- Cabe holgadamente en GPU consumer e incluso en CPU; tambien es viable en dispositivos embebidos con suficiente RAM.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), exportacion a ONNX Runtime, TorchScript o TensorRT para optimizacion; no se documenta soporte de vLLM, llama.cpp ni Ollama (no aplicables a un clasificador de vision).
- Latencia y throughput estimados: no disponibles; al ser un ViT de 22 M, la latencia por imagen en GPU moderna deberia ser del orden de milisegundos, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `guarin/dinov2-image-classification-eurosat-rgb-subset` | 22 M | Clasificacion EuroSAT RGB | no documentada | no disponible | Hugging Face, 0 descargas |
| DINOv2 ViT-S/14 (backbone base, Meta AI) | ~21-22 M | Embeddings visuales auto-supervisados | 518x518 px en preentrenamiento | Licencia DINOv2 (uso comercial con condiciones) | Hugging Face / GitHub |
| ResNet-50 ajustado a EuroSAT | ~25 M | Clasificacion EuroSAT | 64x64 px (dataset original) | variable segun checkpoint | Multiples checkpoints comunitarios |
| ViT-B/16 ajustado a EuroSAT | ~86 M | Clasificacion EuroSAT | 224x224 px tipico | variable segun checkpoint | Multiples checkpoints comunitarios |

La comparativa es aproximada: no hay metricas publicadas para este checkpoint concreto que permitan situarlo frente a alternativas. La ventaja principal frente a ResNet-50 y ViT-B/16 es el menor numero de parametros y la herencia del preentrenamiento DINOv2, que suele mejorar la transferencia en dominios visuales especializados; la desventaja es la ausencia total de documentacion y de licencia explicita.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni procedencia del ajuste fino, lo que impide reproducir o auditar el modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del backbone DINOv2 original impone condiciones propias que el autor no aclara.
- Sesgos potenciales: al entrenarse presumiblemente sobre EuroSAT (imagenes Sentinel-2 de Europa), el modelo puede generalizar mal a otras regiones geograficas, sensores o condiciones atmosfericas.
- Riesgo de alucinacion: en clasificacion se traduce en predicciones erroneas con alta confianza; sin metricas de calibracion no se puede evaluar este riesgo.
- Limitaciones de resolucion e idioma: la resolucion de entrada no esta documentada; el modelo no procesa texto, por lo que no aplican capacidades multilingues.
- Caveat para produccion: con 0 descargas y 0 likes, el checkpoint no tiene validacion comunitaria; se recomienda evaluarlo sobre un conjunto de test propio antes de cualquier uso real.
- Fecha de creacion futura (2026-12-08): metadato anomalo que sugiere que el repositorio puede haber sido creado con fines de prueba o migracion, lo que refuerza la cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guarin/dinov2-image-classification-eurosat-rgb-subset
- Paper DINOv2 (Oquab et al., 2023): https://arxiv.org/abs/2304.07193
- Repositorio oficial DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- Dataset EuroSAT (Helber et al., 2019): https://arxiv.org/abs/1709.00029
- Paper citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
