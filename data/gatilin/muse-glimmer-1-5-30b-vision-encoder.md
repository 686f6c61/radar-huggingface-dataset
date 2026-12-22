# gatilin/muse-glimmer-1.5-30b-vision-encoder

## Resumen

Muse-Glimmer-1.5-30B vision encoder es un checkpoint comunitario que extrae y aísla la ruta visual del modelo multimodal meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario gatilin en Hugging Face y no incluye los pesos de lenguaje ni el codigo de generacion: es exclusivamente un codificador de vision mas un conector (adapter) para extraer caracteristicas de imagen. Resuelve un problema muy concreto: permitir que terceros reutilicen el torre de vision de un modelo multimodal grande para analisis de representaciones o para integrarlo en arquitecturas compatibles, sin descargar ni ejecutar el modelo completo de 30B.

El componente contiene 1.921.845.760 parametros en 809 tensores BF16 repartidos en 27 ficheros safetensors (3,8 GB en total). La torre de vision tiene 50 bloques transformer con 16 cabezas de atencion y ancho 1.536, combinando atencion de ventana y atencion completa. Un pixel shuffle 2x2 produce caracteristicas de 6.144 dimensiones que el adapter mapea a ancho 4.096 y luego proyecta a 6.656. El pipeline declarado es feature-extraction y la licencia es Apache 2.0.

Su relevancia es acotada pero util: es un ejemplo de descomposicion de modelos multimodales en componentes reutilizables, con metadatos de extraccion (offsets de origen, digests, mapeo de tensores) y un informe de validacion que cubre la carga estricta por modulo y un forward en FP32 sobre CPU. No es un modelo de proposito general sino una pieza de infraestructura para investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de 50 bloques con atencion mixta (ventana y completa), 16 cabezas, ancho 1.536; pixel shuffle 2x2 a 6.144 dims; adapter a 4.096 y proyeccion a 6.656 |
| Parametros totales | 1.921.845.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es un codificador de vision, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (27 ficheros, 809 tensores BF16, 3,8 GB) |

## Arquitectura y entrenamiento

El componente es un vision transformer de 50 capas con 16 cabezas de atencion y dimension oculta de 1.536. La atencion alterna entre ventanas locales y atencion completa, un patron habitual en codificadores de vision de segunda generacion para reducir el coste cuadratico en imagenes de alta resolucion sin perder alcance global. La salida espacial se reduce mediante un pixel shuffle 2x2 que agrupa 4 parches en un vector de 6.144 dimensiones; despues un adapter lo lleva a 4.096 y una proyeccion final lo situa en 6.656, que es la dimension de entrada esperada por el modelo de lenguaje del Muse-Glimmer-1.5-30B original.

El repositorio no entrena nada nuevo: filtra y reempaqueta los tensores visuales del checkpoint upstream meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) conservando nombres originales y bytes BF16. Incluye source_config.json con la configuracion del padre, extraction.json con offsets de origen, digests y mapeo de salida, y validation.json con la verificacion. La extraccion se hizo con lecturas por rangos desde Hugging Face y un espejo de ModelScope con tamano de fichero y SHA-256 publicados coincidentes; se cruzaron cabeceras y muestras de bytes por shard entre ambos hosts, pero no se recalculo el digest completo del fichero padre. No hay datos publicados sobre dataset de entrenamiento, numero de tokens, RLHF ni DPO, porque el componente hereda el entrenamiento del modelo base y la model card no lo detalla.

## Capacidades

- Extraccion de caracteristicas de imagen: devuelve tokens visuales empaquetados con forma [N, 6656] a partir de pixel_values e image_grid_thw.
- Procesamiento de imagen y video: incluye los ajustes del procesador de imagen y video del modelo upstream (MuseGlimmerImageProcessor).
- Integracion con arquitecturas compatibles: el adapter y la proyeccion estan disenados para alimentar la ruta de lenguaje del Muse-Glimmer-1.5-30B.
- Analisis de representaciones: util para estudiar embeddings visuales, attention maps y comportamiento de capas intermedias.
- Carga estricta por modulo: el informe de validacion cubre todos los tensores y la carga estricta de cada modulo.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: los pesos de lenguaje y el codigo de generacion estan excluidos explicitamente.

## Casos de uso

- Investigacion de representaciones visuales: cargar el encoder en FP32 sobre CPU o en BF16 sobre GPU y extraer tokens de 6.656 dimensiones para analizar como se distribuyen las caracteristicas por capa en tareas de clasificacion o recuperacion.
- Integracion en un pipeline multimodal propio: sustituir la torre de vision de un sistema VLM casero por este encoder, siempre que la dimension de proyeccion 6.656 coincida con la entrada del modulo de lenguaje.
- Destilacion y transferencia: usar los tokens visuales como profesor para entrenar encoders mas pequenos en tareas de recuperacion imagen-texto o segmentacion.
- Analisis de atencion ventana vs completa: comparar las activaciones de las capas con atencion local y global para estudiar el campo receptivo efectivo del modelo.
- Evaluacion de robustez de encoders: alimentar el modelo con imagenes degradadas, redimensionadas o con distorsiones y medir la deriva de los embeddings respecto a la referencia limpia.
- Prototipado de sistemas de recuperacion visual: indexar los tokens de 6.656 dimensiones en una base vectorial para busqueda por similitud, aprovechando que el encoder es ligero (1,9B) frente al modelo completo de 30B.
- Validacion de extracciones de checkpoints: reutilizar extraction.json y validation.json como plantilla para auditar otras extracciones de componentes de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba de humo: un forward en FP32 sobre CPU con cuatro imagenes de COCO128 redimensionadas a 56x56, en la que todas las capas y la salida final fueron finitas, cada imagen produjo cuatro tokens fusionados y la forma empaquetada fue [16, 6656]. El propio autor advierte que esta prueba no mide precision, rendimiento en video ni paridad con el modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,8 GB en BF16 para los pesos; en FP32 (valor por defecto del loader en CPU) el requisito sube a aproximadamente 7,7 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas en BF16, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100 o H100. Para lotes grandes de imagenes de alta resolucion conviene 16 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16; en FP32 necesita al menos 8 GB y margen para activaciones.
- Opciones de despliegue: el repositorio incluye component.py con la funcion load_model, pensada para ejecutarse desde el directorio del snapshot con PyTorch, Transformers 5.21.1, safetensors, NumPy, Pillow y torchvision. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un componente sin cabecera de generacion no son aplicables de forma directa.
- Latencia y throughput estimados: no disponible. Solo se conoce el forward de prueba en CPU con imagenes de 56x56.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B vision encoder (este) | 1,92B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (modelo completo) | no disponible (30B nominales) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | ~0,3B | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| SigLIP ViT-SO400M | ~0,9B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa es orientativa: este checkpoint no es un encoder autonomo con cabecera de clasificacion o recuperacion, sino un componente de un VLM, por lo que no es intercambiable sin mas con CLIP o SigLIP. No se dispone de datos de rendimiento para ninguno de los modelos citados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un loader visual propio (component.py) y no incluye pesos de lenguaje ni codigo de generacion, por lo que no puede generar texto.
- La prueba de validacion es una prueba de humo: no mide precision, rendimiento en video ni paridad numerica con el modelo completo.
- No se recalculo el digest completo del fichero padre; la integridad se verifico mediante cabeceras, muestras de bytes por shard y coincidencia de tamano y SHA-256 publicados.
- Sesgos conocidos: no disponibles; al heredar los pesos del modelo base, arrastra los sesgos del dataset de entrenamiento upstream, que no se documenta.
- Riesgo de alucinacion: no aplica directamente al encoder, pero cualquier sistema que lo combine con un modulo de lenguaje heredara el riesgo de ese modulo.
- Limitaciones de contexto e idioma: no aplicables al ser un codificador de vision; no hay informacion sobre resolucion maxima soportada ni sobre rendimiento en video.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite tambien a la Muse Glimmer Usage Policy del proyecto upstream, cuyos terminos pueden anadir restricciones.
- Advertencia de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni mantenimiento activo.
- Dependencia de version: la carga requiere Transformers 5.21.1 y la clase MuseGlimmerImageProcessor, disponible solo en esa version o superior del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/muse-glimmer-1.5-30b-vision-encoder
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision del modelo base usada: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Loader incluido: component.py (en el repositorio)
- Indice de tensores: model.safetensors.index.json (en el repositorio)
- Configuracion del padre: source_config.json (en el repositorio)
- Metadatos de extraccion: extraction.json (en el repositorio)
- Informe de validacion: validation.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Politica de uso: USAGE_POLICY.md (en el repositorio)
