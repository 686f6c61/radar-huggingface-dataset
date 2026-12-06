# immanuelpeter/Qwen3.8-27B-Vision

## Resumen

Qwen3.8-27B Vision es un repositorio derivado de Qwen/Qwen3.8-27B que extrae y empaqueta unicamente el componente de vision del modelo original: la torre visual (Tower) y el merger aprendido. Lo publica el usuario immanuelpeter y no constituye un modelo generativo completo, sino un extractor de caracteristicas de imagen. Su proposito es permitir reutilizar el encoder visual de Qwen3.8-27B de forma aislada, sin cargar los pesos del modelo de lenguaje.

El repositorio contiene un unico fichero de pesos safetensors con 333 tensores y 460.730.096 parametros (aproximadamente 0,46 mil millones), lo que ocupa 0,9 GB en BF16. La torre consta de 27 capas con 1152 dimensiones ocultas, 16 cabezas de atencion, tamano de parche 16 y compresion espacial 2x2. El merger aprendido proyecta de 4608 a 5120 dimensiones, que es la anchura del modelo de lenguaje de origen.

Su relevancia es acotada pero practica: sirve para tareas de extraccion de caracteristicas visuales, recuperacion multimodal o como bloque congelado en pipelines propios, con la ventaja de que la paridad bit a bit con el checkpoint original esta verificada. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (Qwen3_5VisionModel), 27 capas, patch size 16 |
| Parametros totales | 460.730.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (el componente no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de vision puro. La torre tiene 27 capas con 1152 dimensiones ocultas, 16 cabezas de atencion y 4304 dimensiones intermedias en el feed-forward, con parches de 16x16 pixeles. Aplica compresion de tokens mediante agrupacion espacial 2x2, lo que reduce a la cuarta parte el numero de tokens visuales antes del merger. El merger aprendido integra LayerNorm(1152), una capa Linear(4608, 4608), activacion GELU y una Linear(4608, 5120); la salida queda a 5120 dimensiones, la anchura del modelo de lenguaje de Qwen3.8-27B. Qwen implementa este merger dentro de Qwen3_5VisionModel, por lo que no se distribuye un fichero Projector separado.

No se ha realizado entrenamiento adicional: los pesos se extraen del shard 1 del checkpoint original Qwen/Qwen3.8-27B, se elimina el prefijo `model.visual.*` y se escriben los tensores BF16 originales. El autor documenta una comprobacion de paridad que compara los 333 tensores con el checkpoint padre fijado mediante `torch.equal`, y verifica que las salidas de la torre y del merger coinciden bit a bit en CPU y en BF16 sobre una NVIDIA A100. La salida `last_hidden_state` contiene los tokens crudos de la torre y `pooler_output` las caracteristicas fusionadas a la anchura del modelo de lenguaje. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales a partir de imagenes de entrada.
- Salida dual: tokens crudos de la torre (`last_hidden_state`) y caracteristicas fusionadas a 5120 dimensiones (`pooler_output`).
- Compresion espacial 2x2 para reducir el coste computacional en etapas posteriores.
- Compatible con la libreria transformers y con el pipeline `image-feature-extraction`.
- No incluye generacion de texto, razonamiento, codigo ni matematicas: carece de modelo de lenguaje.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No procesa audio ni texto; su unica modalidad de entrada es la imagen.
- Capacidades multilingues no aplicables.

## Casos de uso

- Recuperacion de imagenes por similitud: usar `pooler_output` como embedding de imagen en un indice vectorial para busqueda semantica o deduplicacion de un catalogo visual.
- Clasificacion y etiquetado de imagenes: alimentar las caracteristicas fusionadas a un clasificador ligero entrenado sobre ellas, aprovechando que la torre ya esta entrenada.
- Bloque congelado en pipelines multimodales propios: conectar la salida de 5120 dimensiones a un modelo de lenguaje compatible con la anchura de Qwen3.8-27B para reconstruir un pipeline vision-lenguaje.
- Moderacion de contenido visual: extraer caracteristicas de imagenes subidas por usuarios y pasarlas a un detector entrenado para filtrar contenido no permitido.
- Analisis de documentos escaneados: generar embeddings de paginas o recortes para tareas de agrupacion, indexacion o extraccion de regiones relevantes.
- Investigacion en representaciones visuales: comparar activaciones de la torre con las del checkpoint original, ya que la paridad bit a bit esta verificada y permite reproducibilidad exacta.
- Preprocesado en sistemas de recomendacion visual: calcular embeddings de productos para similitud entre articulos con un coste de 0,46 mil millones de parametros, muy inferior al del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la comprobacion de paridad bit a bit frente al checkpoint padre en CPU y en BF16 sobre A100, sin metricas de calidad en tareas como clasificacion, recuperacion o VQA.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en BF16 para los pesos (0,9 GB de repositorio), mas memoria de activaciones segun resolucion y tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en BF16 con lotes pequenos; A100 o H100 para lotes grandes y maxima velocidad.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con el pipeline `image-feature-extraction`; el repositorio incluye `examples/inference.py`. Para servir en produccion puede envolverse en un servidor propio o en TGI si el soporte de la arquitectura `qwen3_5_vision` esta disponible.
- Latencia y throughput: no disponibles. Al tratarse de un encoder de 27 capas y 0,46 mil millones de parametros, se espera una latencia baja por imagen, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B Vision (este) | 460,7 M (solo vision) | no disponible | Extraccion de caracteristicas de imagen | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (padre) | no disponible en la informacion | no disponible | Modelo multimodal completo | Apache 2.0 | Hugging Face |
| Otros encoders visuales de la familia Qwen | no disponible | no disponible | Extraccion de caracteristicas | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo devuelve caracteristicas visuales.
- Depende de la calidad y de los sesgos del encoder original de Qwen3.8-27B, que no se documentan en esta ficha.
- No hay informacion sobre el dataset de entrenamiento, por lo que no pueden evaluarse sesgos demograficos o culturales.
- Riesgo de alucinacion no aplicable al no generar texto, pero las caracteristicas pueden no ser representativas para dominios alejados de la distribucion de entrenamiento.
- No se documentan limitaciones de resolucion de imagen ni de idioma; el preprocesador sigue la configuracion de Qwen.
- El repositorio tiene 85 descargas y 0 likes, con validacion limitada a la paridad de pesos; no hay evaluacion independiente de calidad.
- Uso comercial permitido por la licencia Apache 2.0, con las obligaciones habituales de atribucion y conservacion del aviso de licencia.
- Para produccion, conviene fijar la revision del repositorio y verificar la compatibilidad de la arquitectura `qwen3_5_vision` con la version de transformers instalada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/immanuelpeter/Qwen3.8-27B-Vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/qwen3_5.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/qwen3_5.py
- Ejemplo de inferencia: https://huggingface.co/immanuelpeter/Qwen3.8-27B-Vision/blob/main/examples/inference.py
- Licencia Apache 2.0: https://huggingface.co/immanuelpeter/Qwen3.8-27B-Vision/blob/main/LICENSE
