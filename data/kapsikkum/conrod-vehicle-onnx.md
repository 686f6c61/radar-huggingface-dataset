# kapsikkum/conrod-vehicle-onnx

## Resumen

Conrod Vehicle v3.1.0 es un clasificador de imagenes en formato ONNX publicado por kapsikkum (repositorio `kapsikkum/conrod-vehicle-onnx`) para el reconocimiento local de la marca y la familia de modelo de vehiculos, orientado a un producto llamado Conrod. El paquete combina un backbone de extraccion de caracteristicas (`backbone.onnx`) que convierte un recorte de vehiculo en un embedding de 768 valores y una cabeza lineal de clasificacion definida en `head.json`, donde tambien se guardan el mapa de etiquetas y los ajustes de confianza.

El backbone es una version modificada de SigLIP 2 exportada a ONNX, con un adaptador de entrada anadido y sin metadatos de depuracion del exportador. El repositorio ocupa 0,4 GB y esta etiquetado como `onnx`, `image-classification` y region `us`. El modelo esta pensado para fotografias de carretera, de concentraciones de coches (meet) y de motorsport, no para imagenes genericas.

Su relevancia actual es limitada pero concreta: es un ejemplo practico de despliegue local de un clasificador de vehiculos con un encoder de vision moderno, sin dependencia de servicios en la nube, y con un formato de salida (embedding de 768 dimensiones) que permite reutilizar el backbone para busqueda por similitud. No hay informacion publica sobre rendimiento, licencia del conjunto completo ni idiomas; conviene tratarlo como un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de vision tipo SigLIP 2 modificado (transformer de vision) + cabeza clasificadora lineal en `head.json` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de 384 × 384 pixeles, NCHW, float32) |
| Tipos de cuantizacion | No disponible (pesos exportados a ONNX sin cuantizacion declarada) |
| Idiomas soportados | No disponible |
| Licencia | Backbone: Apache License 2.0 (`LICENSE-APACHE-2.0.txt`); licencia del paquete ONNX y de `head.json`: no disponible |
| Formato de pesos | ONNX (`backbone.onnx`), mas `head.json` con mapa de etiquetas, pesos del clasificador lineal y ajustes de confianza |

## Arquitectura y entrenamiento

El backbone deriva de SigLIP 2, un encoder de vision–lenguaje entrenado con objetivo sigmoide de contraste imagen-texto. La version publicada aqui es una exportacion ONNX modificada con un adaptador de entrada adicional y sin metadatos de depuracion del exportador. La parte de extraccion funciona como encoder imagen→embedding: recibe un tensor float32 en formato NCHW de 384 × 384 pixeles y devuelve un vector de 768 dimensiones por imagen.

El preprocesado indicado por el autor es especifico: redimensionar con Lanczos, preservar la relacion de aspecto, centrar el recorte sobre relleno RGB (114, 114, 114) y aplicar la normalizacion por canal definida en `head.json`. La clasificacion final la realiza una cabeza lineal cuyos pesos y mapa de etiquetas viven en ese mismo JSON, junto con los umbrales de confianza. No se publican datos sobre el corpus de entrenamiento de la cabeza, el numero de tokens o imagenes, la composicion del dataset, ni si hubo RLHF, DPO o ajuste fino especifico; tampoco se describe ninguna tecnica de decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de imagenes de vehiculos: reconoce marca y familia de modelo a partir de un recorte.
- Extraccion de embeddings de 768 dimensiones para busqueda por similitud, agrupacion o matching entre imagenes.
- Reconocimiento especifico para fotos de carretera, concentraciones de vehiculos (meet) y motorsport, segun declara el autor.
- Gestion de confusion mediante umbrales de confianza configurables en `head.json` y mapa de etiquetas explícito.
- Ejecucion local en formato ONNX, compatible con runtimes de inferencia onnxruntime (CPU o GPU).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- Capacidades multilingues: no aplicables (no es un modelo de lenguaje); los nombres de etiqueta dependen del mapa incluido en `head.json`.

## Casos de uso

- Clasificacion automatica de fotos en una galeria de coches: se recorta el vehiculo, se preprocesa a 384 × 384 con relleno 114 y se obtiene la marca y familia; encaja porque el paquete ya incluye el mapa de etiquetas y los umbrales de confianza en `head.json`.
- Indexacion y busqueda visual en un catalogo de vehiculos: los embeddings de 768 dimensiones permiten construir un indice vectorial y recuperar imagenes similares sin reentrenar el encoder.
- Monitorizacion de marcas en fotografia de concentraciones: el modelo esta orientado explicitamente a fotos de meet, por lo que puede contar apariciones de una marca o modelo concreto.
- Analisis de cobertura en eventos de motorsport: clasifica recortes de coches en parrilla o pista para etiquetar automaticamente lotes de imagenes de prensa.
- Deteccion de duplicados o variantes de un mismo anuncio: comparar embeddings de dos recortes permite agrupar publicaciones que muestran el mismo modelo con angulos distintos.
- Prototipado de un modulo de vision embebido: al ser ONNX de 0,4 GB, se puede integrar en aplicaciones de escritorio o servidores sin GPU usando onnxruntime.
- Etiquetado asistido para construir datasets: el modelo propone marca y familia sobre imagenes nuevas y un humano revisa solo los casos con confianza baja segun el umbral de `head.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 0,4 GB, por lo que el backbone en float32 deberia caber en menos de 1 GB de memoria, pero el autor no publica cifras de parametros activos.
- GPU recomendadas: no disponibles; cualquier GPU compatible con onnxruntime (CUDA o DirectML) sirve, y el modelo es lo bastante pequeno para ejecutarse en GPU consumer.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 4 GB o mas, aunque no hay mediciones publicadas.
- Opciones de despliegue: onnxruntime (Python, C++, C#, JS), con `backbone.onnx` para extraccion y la logica de `head.json` reimplementada en la aplicacion; no hay conversiones GGUF, vLLM ni Ollama para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conrod Vehicle v3.1.0 (este) | No disponible | Imagen 384 × 384, embedding de 768 | No disponible | Backbone Apache 2.0; paquete completo no disponible | Hugging Face, 0 descargas |
| SigLIP 2 (upstream, generico) | No disponible en la informacion | Vision–lenguaje, clasificacion cero-shot | No disponible en la informacion | Apache 2.0 | Amplia, referencia de la arquitectura base |
| Clasificadores de vehiculos genericos en ONNX | No disponible | Variable | No disponible en la informacion | Variable | Repositorios comunitarios; no verificable aqui |
| Modelos de clasificacion de marca/version especificos (p. ej. Stanford Cars) | No disponible | Variable | No disponible en la informacion | Variable | Datasets academicos; no comparable directamente |

No hay datos suficientes para establecer una comparacion cuantitativa con alternativas concretas; las filas anteriores son referencias de categoria, no resultados medidos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento de la cabeza y la composicion del dataset no se documentan, por lo que no se puede evaluar sesgo geografico, de marca o de condiciones de iluminacion.
- Riesgo de alucinacion: en un clasificador no hay alucinacion textual, pero si confusion entre modelos de coche similares; los umbrales de confianza de `head.json` deben calibrarse antes de automatizar decisiones.
- Limitaciones de contexto e idioma: la entrada esta fijada a 384 × 384 con un esquema de preprocesado muy concreto (Lanczos, relleno 114, normalizacion del JSON); un preprocesado distinto degrada el resultado. No hay informacion sobre idiomas de etiquetas.
- Restricciones de licencia: el backbone esta cubierto por Apache 2.0, pero la licencia del paquete ONNX como conjunto y de `head.json` no esta declarada; para uso comercial conviene verificar con el autor.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-28, sin historial de mantenimiento. La dependencia en dos archivos coordinados (`backbone.onnx` y `head.json`) exige versionar ambos juntos. No hay tests ni metricas publicadas, ni documentacion sobre el dominio de aplicacion real del conjunto de etiquetas.
- Los resultados de la busqueda web encontrados (conversores de mods de GTA 5 para FiveM y un repositorio de conversion de modelos de addon) no guardan relacion con este modelo y no se han usado como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/kapsikkum/conrod-vehicle-onnx
- Carpeta del repositorio con `backbone.onnx`, `head.json` y `LICENSE-APACHE-2.0.txt`: https://huggingface.co/kapsikkum/conrod-vehicle-onnx/tree/main
- No se han encontrado papers, blogs, repositorios ni demos adicionales relacionados en la busqueda web.
- Enlaces irrelevantes encontrados en la busqueda (no relacionados con el modelo): https://www.gta5modsconvertor.com/ y https://github.com/FrazzIe/addon-model-converter
