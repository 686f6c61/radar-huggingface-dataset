# Infinite888/ALBUM

## Resumen
ALBUM (Asset Localization By Unified Matching) es un modelo de reconstruccion de escenas 3D desarrollado por Infinite888 que resuelve un problema concreto de vision por computador: a partir de imagenes RGB multivista sin poses conocidas y de indicaciones puntuales (point prompts) sobre los objetos, recupera el asset 3D exacto de una libreria de candidatos configurable y estima su disposicion 3D de 7 grados de libertad (traslacion, escala uniforme y orientacion) en una sola pasada feed-forward.

El modelo combina coincidencia de assets (asset retrieval/matching), estimacion de layout y reconstruccion de escena multi-vista, lo que evita el ajuste iterativo propio de pipelines de reconstruccion clasicos. El checkpoint publicado, `album.pt`, ocupa 10.9 GB en el repositorio de Hugging Face y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia actual radica en que unifica tareas que habitualmente requieren varias etapas separadas (deteccion, retrieval, estimacion de pose 6DoF + escala), con soporte tanto para prompts en vista ancla como en vistas arbitrarias. No se dispone de informacion sobre idiomas, parametros ni longitud de contexto, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de vision 3D feed-forward; detalles en el paper arXiv:2612.39740) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`album.pt`, checkpoint unico) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna. Por los tags y la descripcion del pipeline (`image-to-3d`, `scene-reconstruction`, `asset-retrieval`, `layout-estimation`, `multi-view`), se trata de un modelo de vision que opera sobre conjuntos de imagenes RGB multivista sin poses y point prompts, realizando coincidencia unificada entre la escena observada y una libreria de assets candidata, y prediciendo directamente la transformacion 7DoF (traslacion, escala uniforme y orientacion) del asset seleccionado.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables en este dominio). El dataset asociado (`Infinite888/ALBUM-Dataset`) aparece marcado como "Coming Soon" en la model card, por lo que los datos de entrenamiento no estan disponibles todavia. La innovacion tecnica destacable es la prediccion en una sola pasada feed-forward del matching de asset y su layout 7DoF, con soporte para prompts en vista ancla y en vistas arbitrarias.

## Capacidades
- Recuperacion de assets 3D exactos desde una libreria de candidatos configurable a partir de imagenes RGB multivista.
- Estimacion de layout 3D de 7 grados de libertad (traslacion 3D, escala uniforme y orientacion 3D).
- Reconstruccion de escena multi-vista a partir de imagenes sin poses conocidas (unposed multi-view).
- Soporte de point prompts, tanto en vista ancla como en vistas arbitrarias.
- Inferencia feed-forward en una sola pasada (sin optimizacion iterativa por escena).
- No es un modelo de lenguaje: no dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Catalogacion automatica de inventario 3D: dado un conjunto de fotos de una estancia tomadas desde varios angulos, el modelo identifica cada mueble contra un catalogo de assets 3D y devuelve su posicion, escala y orientacion, lo que permite poblar una escena digital sin modelado manual.
- Digitalizacion de interiores para inmobiliaria o realidad aumentada: a partir de fotos sin calibrar, se obtiene el layout 7DoF de los objetos presentes, util para generar gemelos digitales de viviendas.
- Generacion de escenas sinteticas para entrenamiento de robots: el pipeline permite etiquetar objetos reales contra una libreria de assets y trasladar esas poses a un simulador, acelerando la creacion de datasets de manipulation.
- E-commerce y configuracion de producto: a partir de fotos de un producto fisico, recuperar el asset 3D exacto del catalogo y estimar su pose para vistas 3D interactivas o probadores virtuales.
- Reconstruccion asistida en arquitectura e ingenieria: estimar la disposicion de elementos repetidos (sillas, luminarias, paneles) contra una libreria interna para acelerar el levantamiento de planos as-built.
- Prototipado de videojuegos y escenas virtuales: sustituir objetos fotografiados por assets 3D reutilizables del engine, manteniendo su transformacion espacial, para reducir el trabajo de blockout.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El checkpoint `album.pt` pesa 10.9 GB en el repositorio, lo que orienta un requisito de VRAM en el rango de 12-16 GB para inferencia directa en fp32/fp16, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de checkpoint, GPU de clase consumer alta (RTX 4090, 24 GB) o profesional (A100/H100) son candidatas razonables, pero no confirmadas por el autor.
- Compatibilidad con GPU consumer: probable en GPUs con >= 16 GB de VRAM; no confirmado.
- Opciones de despliegue: el autor proporciona `scripts/infer.py` en el repositorio de GitHub (https://github.com/Inception3D/ALBUM) con soporte CUDA (`CUDA_VISIBLE_DEVICES=0`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de tarea | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALBUM (Infinite888) | Asset retrieval + layout 7DoF desde multi-vista sin poses | No disponible | Apache 2.0 | Checkpoint en HF + codigo en GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; se recomienda consultar el paper arXiv:2612.39740 para la comparativa oficial del autor.

## Limitaciones y advertencias
- La arquitectura interna y el numero de parametros no estan publicados en la model card, lo que dificulta estimar coste computacional y requisitos de VRAM con precision.
- El dataset de entrenamiento (`Infinite888/ALBUM-Dataset`) esta marcado como "Coming Soon", por lo que no se conocen sesgos ni distribucion de datos.
- El modelo depende de una libreria de assets candidata: si el objeto real no esta en la libreria, la coincidencia sera incorrecta, con riesgo de falsos positivos en el matching.
- La reconstruccion asume cobertura multi-vista suficiente; escenas con oclusiones severas o puntos de vista muy limitados pueden degradar la calidad del layout estimado.
- No hay informacion sobre idiomas ni soporte multilingue (no aplica, al ser un modelo de vision).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de las librerias de assets 3D empleadas (p. ej. modelos como Objaverse) si se redistribuyen resultados.
- El modelo no incluye benchmarks publicos en la informacion disponible; cualquier evaluacion en produccion debe realizarse ad hoc.
- Idoneidad no confirmada para tiempo real: la latencia no esta documentada y el tamano del checkpoint (10.9 GB) sugiere cargas no triviales.

## Enlaces
- Hugging Face: https://huggingface.co/Infinite888/ALBUM
- Paper: https://arxiv.org/abs/2612.39740
- Project Page: https://gaohchen.github.io/ALBUM/
- Codigo: https://github.com/Inception3D/ALBUM
- Dataset: https://huggingface.co/datasets/Infinite888/ALBUM-Dataset (proximamente)
