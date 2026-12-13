# gatilin/vgr-searcher-9b-vision-encoder

## Resumen

VGR-Searcher-9B vision encoder es un componente visual extraido de forma no oficial del modelo multimodal meituan-longcat/VGR-Searcher-9B, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un export independiente que contiene unicamente los tensores del submodulo visual (`model.visual.*`): el patch embedder, los bloques transformer de vision y el merger visual. El modelo de lenguaje, el sistema de recuperacion y el pipeline completo de busqueda visual no estan incluidos.

El componente pesa 456.010.480 parametros (unos 456 millones) y ocupa 0,9 GB en el repositorio en formato safetensors. Su proposito declarado es la extraccion de caracteristicas de imagen (pipeline `image-feature-extraction`), no la generacion de texto ni la respuesta a preguntas. El autor lo publica para facilitar su descubrimiento y reutilizacion como encoder visual aislado.

Un dato critico que el propio autor documenta: los 333 tensores visuales son byte a byte identicos a los del encoder visual de Qwen3.5-9B en las revisiones fijadas. Es decir, este export no aporta diversidad de pesos respecto a Qwen3.5-9B y no debe contarse como un encoder visual independiente en analisis de diversidad de modelos. Su interes practico es, por tanto, el de un encoder visual compatible con la arquitectura `Qwen3_5VisionModel` de Transformers, empaquetado de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (patch embedder + bloques transformer + merger visual), compatible con `Qwen3_5VisionModel` de Transformers |
| Parametros totales | 456.010.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (componente visual, no gestiona contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (componente visual sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente es un encoder visual de tipo transformer con tres partes: un patch embedder que convierte la imagen en parches, una serie de bloques transformer que procesan esos parches y un merger visual que proyecta las caracteristicas hacia el espacio del modelo de lenguaje. El autor confirma que los 333 tensores cargan estrictamente en la clase `Qwen3_5VisionModel` de Transformers, lo que fija la arquitectura de referencia y permite reconstruir el modulo con el procesador y la configuracion de vision del modelo original (`preprocessor_config.json` y `source_config.json`).

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO: este export no entrena nada, solo copia pesos. La validacion realizada por el autor consiste en una prueba de humo en CPU con precision FP32 sobre una imagen de COCO128 redimensionada a 64 x 64, usando los ajustes de parche, normalizacion y fusion del modelo fuente; las salidas fueron finitas. El propio autor advierte que esa prueba no evalua el tamano de imagen por defecto, video, el modelo de lenguaje, la recuperacion ni la calidad de extremo a extremo. La procedencia se documento leyendo rangos seleccionados de un espejo de ModelScope cuyo SHA-256 y tamano de shard coinciden con la fuente oficial de Hugging Face, aunque el shard completo no se descargo ni se hasheo de forma independiente.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales a partir de imagenes de entrada.
- Compatibilidad con el procesador y la configuracion de vision del modelo original (VGR-Searcher-9B / Qwen3.5-9B).
- Carga directa en `Qwen3_5VisionModel` de Transformers.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni dialogos.
- No incluye tool calling ni function calling.
- No incluye soporte de agentes ni razonamiento multi-paso.
- No incluye capacidades multilingues.
- No incluye modo thinking, audio ni video (el autor no valida video).
- No puede realizar recuperacion ni responder preguntas por si solo.

## Casos de uso

- Investigacion de arquitecturas multimodales: permite aislar y estudiar el encoder visual de la familia Qwen3.5-9B sin cargar el modelo de lenguaje completo, util para analisis de representaciones visuales.
- Prototipado de pipelines de vision: sirve como bloque de extraccion de caracteristicas en un sistema de recuperacion o busqueda visual que aporte su propio modelo de lenguaje y logica de recuperacion.
- Indexacion de imagenes para busqueda semantica: los embeddings generados pueden almacenarse en una base vectorial para busqueda por similitud, siempre que se anada la capa de recuperacion por separado.
- Evaluacion comparativa de encoders visuales: al ser byte a byte identico al de Qwen3.5-9B, permite verificar la equivalencia de pesos entre exports y validar pipelines de extraccion.
- Docencia y experimentacion: componente pequeno (0,9 GB) y bien delimitado para ensenar como se estructura un encoder visual transformer y como se integra con un LLM.
- Reutilizacion en entornos con recursos limitados: al contener solo el submodulo visual, reduce el coste de memoria frente a cargar el modelo multimodal completo, adecuado para tareas de solo extraccion de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo en CPU FP32 sobre una imagen de 64 x 64 con salidas finitas, que no constituye una evaluacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en FP16 y unos 3,6 GB en FP32 solo para los pesos del encoder; el coste real depende del tamano de imagen y del batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso en FP16; A100, H100 o RTX 4090 sobran para este componente aislado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) para inferencia en FP16.
- Opciones de despliegue: carga via Transformers con `Qwen3_5VisionModel`; el autor proporciona un helper `component.load_visual('.')`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gatilin/vgr-searcher-9b-vision-encoder | 456 M | no aplica | Apache-2.0 | Export no oficial del encoder visual; pesos identicos a Qwen3.5-9B |
| Qwen/Qwen3.5-9B (encoder visual) | no disponible | no disponible | no disponible | Fuente de los pesos; incluye el modelo completo |
| meituan-longcat/VGR-Searcher-9B | 9 B (aprox., segun nombre) | no disponible | Apache-2.0 | Modelo multimodal completo con LLM y pipeline de recuperacion |

La comparativa se limita a estos tres porque el autor solo documenta la relacion con el modelo base y con Qwen3.5-9B. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo completo: no genera texto, no responde preguntas y no realiza recuperacion; requiere un LLM y un sistema de recuperacion externos.
- Pesos identicos a Qwen3.5-9B: no aporta diversidad de pesos y no debe contarse como encoder visual independiente.
- Export no oficial: no es un lanzamiento de Meituan y no cuenta con el respaldo del autor original.
- Validacion limitada: la unica prueba realizada es un smoke test en CPU a 64 x 64; no se evaluo el tamano de imagen por defecto, video ni calidad end-to-end.
- Procedencia parcial: el shard completo no se descargo ni se hasheo de forma independiente; solo se verificaron rangos seleccionados contra metadatos del espejo.
- Sin datos de sesgos, alucinacion o rendimiento multilingue, al no incluir componentes linguisticos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la model card del modelo base por si impone condiciones adicionales.
- Riesgo de uso indebido: al ser un componente aislado, no incorpora salvaguardas de contenido propias de un modelo alineado.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/vgr-searcher-9b-vision-encoder
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Qwen3.5-9B (referencia de pesos): https://huggingface.co/Qwen/Qwen3.5-9B
- Revision fijada del modelo base: `336521cc81e0e85787dd65f446e28557a90f35d6`
- Ficheros de procedencia y validacion citados por el autor: `extraction.json`, `tensor_mapping.json`, `validation.json`, `comparison_qwen35_9b.json`, `preprocessor_config.json`, `source_config.json`
