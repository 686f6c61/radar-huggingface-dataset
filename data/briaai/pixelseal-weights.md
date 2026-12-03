# briaai/pixelseal-weights

## Resumen

Pixel Seal weights es un paquete de pesos de inferencia derivado del modelo Pixel Seal de Meta FAIR, un sistema de marcado de agua (watermarking) para video desarrollado originalmente en el repositorio facebookresearch/videoseal. Bria (briaai) ha extraido de forma independiente los dos componentes esenciales del checkpoint de entrenamiento de Meta: el embedder (UNet con embeddings de mensaje, 43,9 millones de parametros) y el detector (ConvNeXt V2 tiny con cabeza de clasificacion, 33,4 millones de parametros), de modo que un servicio que solo necesite insertar una marca o solo leerla pueda cargar unicamente la parte que requiere.

El modelo resuelve el problema de insertar y detectar marcas de agua imperceptibles en contenido audiovisual, una capacidad cada vez mas demandada para trazabilidad de contenido generado por IA, verificacion de procedencia y cumplimiento normativo. A diferencia de los modelos de lenguaje, Pixel Seal es un sistema de vision por computador especializado: opera sobre fotogramas de video y produce una senal de marca robusta frente a compresion y transformaciones.

El paquete tiene un tamano de repositorio de 0,3 GB, se distribuye bajo licencia MIT (Copyright Meta Platforms) y esta pensado exclusivamente para inferencia. No es un modelo generativo de texto ni multimodal en el sentido habitual, sino una herramienta de infraestructura para pipelines de watermarking. La relevancia actual radica en que la trazabilidad del contenido sintetico es un requisito creciente en plataformas y regulaciones, y contar con pesos separados y verificables por hash facilita su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedder: UNet + embeddings de mensaje; detector: ConvNeXt V2 tiny + cabeza de clasificacion |
| Parametros totales | 77.328.192 (43.955.647 embedder + 33.372.545 detector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (Copyright Meta Platforms, Inc. and affiliates) |
| Formato de pesos | archivos `.pt` (dict `{name: tensor}` en float32, cargables con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El sistema consta de dos redes independientes. El embedder es una UNet que incorpora embeddings de mensaje: recibe el fotograma y una representacion de la marca, y produce la imagen marcada. El detector es una ConvNeXt V2 tiny seguida de una cabeza que extrae la marca insertada. Los pesos se han extraido del checkpoint de entrenamiento de Meta (`checkpoint.pth`, 1.237.429.197 bytes, SHA-256 `0c5665cff20eb6ce1b5aaa7d91c19dafb418bfee32d02dd3344e4ed60d9d75bd`) conservando unicamente el state dict `model`; se descartan el discriminador, los optimizadores y el estado EMA del entrenamiento.

Los buffers fijos (kernels JND y matriz de conversion RGB a YUV) son constantes definidas en el codigo y no se incluyen en los pesos. Bria verifica los hashes SHA-256 antes de cargar los archivos, lo que anade una capa de integridad al despliegue. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque al tratarse de un modelo de watermarking de video el entrenamiento se realiza sobre secuencias de fotogramas con pares marca/no marca. El paper asociado es arXiv:2512.16874.

## Capacidades

- Insercion de marcas de agua imperceptibles en fotogramas de video mediante el embedder.
- Deteccion y extraccion de la marca insertada mediante el detector.
- Separacion de componentes: permite cargar solo el embedder o solo el detector segun la necesidad del servicio.
- Verificacion de integridad por hash SHA-256 de cada archivo de pesos.
- Carga ligera en PyTorch con `weights_only=True`, sin dependencias de estado de entrenamiento.
- Orientado a pipelines de video; no se documentan capacidades de texto, codigo, matematicas, vision general, tool calling ni agentes.
- No se documentan capacidades multilingues ni modo de razonamiento extendido (no aplica).

## Casos de uso

- Trazabilidad de contenido generado por IA: insertar una marca en videos sinteticos para poder verificar su procedencia posteriormente, usando el embedder en el momento de generacion y el detector en la verificacion.
- Verificacion de procedencia en plataformas de video: integrar el detector en el pipeline de subida para comprobar si un video contiene una marca conocida, gracias a la ligereza del detector (33,4 M de parametros).
- Cumplimiento normativo y auditoria: desplegar el embedder en sistemas de publicacion para cumplir requisitos de marcado obligatorio de contenido sintetico, manteniendo el detector separado en el equipo auditor.
- Proteccion de derechos de autor en distribucion: marcar copias distribuidas y detectar filtraciones comparando la marca extraida con el identificador asignado.
- Servicios especializados de solo lectura: un servicio de verificacion puede cargar unicamente `pixelseal_detector.pt`, reduciendo el consumo de memoria y el tiempo de arranque.
- Servicios especializados de solo escritura: un pipeline de generacion puede cargar unicamente `pixelseal_embedder.pt` para no exponer el detector.
- Investigacion en robustez de watermarking: usar ambos componentes como linea base reproducible con hashes verificables para experimentos de ataque y defensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el embedder (43,9 M de parametros en float32) ocupa aproximadamente 176 MB de pesos; el detector (33,4 M) aproximadamente 134 MB. La VRAM total en inferencia depende del tamano de fotograma y del batch, pero es muy reducida en comparacion con modelos generativos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede usar RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna e incluso CPU para lotes pequenos.
- Opciones de despliegue: PyTorch nativo (`torch.load` con `weights_only=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel Seal weights (este) | 77,3 M (43,9 M embedder + 33,4 M detector) | no aplica | Watermarking de video | MIT | Hugging Face (briaai/pixelseal-weights) |
| VideoSeal (Meta FAIR) | no disponible | no aplica | Watermarking de video | no disponible en la informacion | GitHub facebookresearch/videoseal |
| Alternativas de watermarking de imagen/video | no disponible | no aplica | Watermarking | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene pesos de inferencia: no incluye discriminador, optimizadores ni estado EMA, por lo que no sirve para reentrenar directamente.
- No se documentan sesgos, pero al ser un modelo de vision puede comportarse de forma distinta segun el tipo de contenido (resolucion, compresion, dominio).
- Riesgo de que la marca no sea detectable tras transformaciones agresivas del video; no se aportan datos de robustez en la informacion disponible.
- No procesa texto ni idiomas; las filas de idiomas y contexto no aplican.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de Meta Platforms.
- Los pesos dependen de constantes definidas en el codigo (kernels JND, matriz RGB a YUV); un uso fuera del repositorio original requiere replicar esas constantes.
- Verificar siempre los hashes SHA-256 antes de cargar los pesos en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un paquete recien publicado y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/briaai/pixelseal-weights
- Paper: https://arxiv.org/abs/2512.16874
- Repositorio de Meta FAIR: https://github.com/facebookresearch/videoseal
- Checkpoint original: https://dl.fbaipublicfiles.com/videoseal/pixelseal/checkpoint.pth
