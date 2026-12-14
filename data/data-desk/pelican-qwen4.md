# data-desk/pelican-qwen4

## Resumen

Pelican es un adaptador LoRA desarrollado por Data Desk que se aplica sobre el modelo multimodal Qwen4-35B-A3B para una tarea muy concreta: generar contornos de instalaciones industriales a partir de imagenes satelitales, expresando el resultado como rutas SVG. El adaptador se entrena para convertir una imagen cuadrada con un punto marcado, junto con el tipo de instalacion, en un trazado vectorial que delimita la planta. Es un ejemplo claro de especializacion de un modelo generalista mediante ajuste fino de bajo rango.

El modelo base Qwen4-35B-A3B es un transformer multimodal de tipo MoE con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos, segun la nomenclatura del autor. Pelican anade un adaptador de 0,2 GB que se fusiona con el modelo base para su despliegue. La tarea resuelve un problema de geolocalizacion y cartografia: obtener limites de instalaciones para la capa Aerial de Data Desk, alimentada por observaciones de emisiones y puntos de catalogo.

La relevancia practica del adaptador radica en su eficiencia: esta disenado para ejecutarse en un MacBook Air M2 con 24 GB de memoria usando una cuantizacion de 2,25 bits por peso y una compilacion parcheada del motor de inferencia Sushi, con un tiempo de unos nueve segundos por dibujo y unos 17 segundos por sitio completo (dos pasadas). El adaptador esta publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal MoE (Qwen4-35B-A3B) |
| Parametros totales | 35B en el modelo base; adaptador de 0,2 GB |
| Parametros activos | ~3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,25 bpw (usada en el despliegue de referencia); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Pelican es un adaptador LoRA (Low-Rank Adaptation) acoplado a Qwen4-35B-A3B, un modelo base multimodal de arquitectura Mixture of Experts con 35B parametros totales y unos 3B activos. El adaptador no modifica la arquitectura del modelo; anade matrices de bajo rango que se fusionan con los pesos del modelo base para especializarlo en la generacion de rutas SVG a partir de imagenes satelitales. El pipeline declarado es image-text-to-text.

El entrenamiento se realizo en una unica GPU H200. Las etiquetas de entrenamiento provienen de 2.018 contornos de OpenStreetMap inspeccionados manualmente, combinados con imagenes satelitales de alta resolucion de Esri. Una segunda ronda de entrenamiento anadio objetivos descentrados, zoom variable y escenas vacias. El adaptador cubre 21 tipos de instalacion (cementera, planta quimica, mina de carbon, terminal de carbon, planta de coque, estacion compresora, estacion de campo, almacenamiento de gas, terminal de gas, vertedero, terminal de GNL, instalacion de petroleo y gas, terminal petrolero, central electrica, planta de procesamiento, estacion de bombeo, refmineria, escombrera, aceria, planta de aguas residuales y plataforma de pozo), con la etiqueta generica `industrial site` para el resto.

La innovacion tecnica clave es el uso de rutas SVG como representacion del contorno, en lugar de coordenadas, cajas anguladas, rejillas o modelos de segmentacion. El autor probo mas de una docena de enfoques y concluyo que las rutas SVG producian los mejores contornos. El runner que acompana al adaptador realiza un preprocesado geometrico: encuadra un cuadrado de imagen (de 1 a 9 km de lado segun el tipo), lo rota para alinear los bordes dominantes, marca el punto central con un anillo cian, y tras la generacion ajusta los vertices a las lineas de la imagen mediante una resolucion conjunta alrededor del anillo.

## Capacidades

- Generacion de contornos vectoriales (rutas SVG) de instalaciones industriales a partir de imagenes satelitales.
- Clasificacion implicita del tipo de instalacion mediante la etiqueta de tipo pasada al modelo (21 categorias mas generica).
- Generacion de rutas con trazos horizontales, verticales y diagonales sobre una rejilla de 0 a 1.000.
- Deteccion de ausencia de instalacion: una ruta con area cero indica que no se encontro sitio.
- Procesamiento multimodal imagen-texto: recibe imagen, tipo de instalacion y una guia textual corta.
- Capacidad de refinamiento iterativo: el runner puede repetir el dibujo con mayor zoom (hasta tres dibujos por sitio).
- Soporte de procesamiento por lotes mediante CLI (`batch`) con CSV de entrada y salida GeoJSON.
- Integracion con la aplicacion de barra de menus de macOS y con el motor de inferencia Sushi.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Cartografia de instalaciones industriales: el adaptador genera contornos GeoJSON a partir de coordenadas y tipo de instalacion, adecuado para construir capas cartograficas de plantas industriales a escala regional.
- Monitorizacion de emisiones: el CLI acepta una columna `source` con valores `flare` o `plume` para observaciones de emisiones, permitiendo delimitar la instalacion asociada a una pluma o antorcha detectada.
- Revision de limites en datos de OpenStreetMap: los contornos generados se comparan con referencias OSM (IoU de 0,91 a 0,92 en el ejemplo de tres estaciones de bombeo) para detectar discrepancias o datos desactualizados.
- Procesamiento por lotes de catalogos de sitios: el comando `batch` recibe un CSV con columnas `id,kind,lat,lon`, recupera imagenes de Esri World Imagery y escribe GeoJSON con estado de revision por sitio, reescribiendo el archivo tras cada sitio.
- Despliegue en portatil para trabajo de campo: el adaptador esta disenado para ejecutarse en un MacBook Air M2 con 24 GB, lo que permite generar contornos sin infraestructura de GPU en la nube.
- Generacion de propuestas para revision humana: los poligonos se tratan como propuestas que requieren revision, utiles en flujos de validacion cartografica donde se necesita un primer borrador rapido.
- Analisis de instalaciones especificas: con 21 tipos de instalacion (refinerias, terminales de GNL, acerias, plantas de aguas residuales, etc.), el adaptador permite generar contornos adaptados al tipo de planta con encuadres iniciales especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta una metrica especifica de la tarea: interseccion sobre union (IoU) de 0,91, 0,92 y 0,92 en tres estaciones de bombeo de Estados Unidos, comparando los contornos de Pelican con las referencias de OpenStreetMap.

| Metrica | Resultado | Contexto |
|---|---|---|
| IoU (estacion de bombeo 1) | 0,91 | Comparacion con referencia OSM |
| IoU (estacion de bombeo 2) | 0,92 | Comparacion con referencia OSM |
| IoU (estacion de bombeo 3) | 0,92 | Comparacion con referencia OSM |
| Tiempo por dibujo | ~9 s | MacBook Air M2, 24 GB, 2,25 bpw |
| Tiempo por sitio | ~17 s | Dos dibujos (zoom cercano) |

## Requisitos de hardware

- VRAM estimada: el adaptador requiere el modelo base Qwen4-35B-A3B. Con cuantizacion de 2,25 bpw, el autor lo ejecuta en un MacBook Air M2 con 24 GB de memoria unificada.
- GPU recomendadas: el entrenamiento se realizo en una H200. Para inferencia no se especifican GPU NVIDIA concretas; el despliegue de referencia es Apple silicon.
- Cabe en GPU de consumo: si, segun el autor, en un MacBook Air M2 con 24 GB. No se documenta su comportamiento en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: motor Sushi (compilacion parcheada), aplicacion de barra de menus de macOS 15 o superior, CLI incluido en el ejecutable `Pelican.app/Contents/MacOS/Pelican`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 9 segundos por dibujo y 17 segundos por sitio (dos dibujos) en el hardware de referencia. El servidor dibuja un sitio a la vez.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor menciona que probo mas de una docena de enfoques alternativos (listas de esquinas, cajas anguladas, cuadrados de rejilla, bocetos ASCII, formas de OpenStreetMap numeradas y un modelo de segmentacion con caja), pero no presenta comparativas cuantitativas con otros modelos publicados.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pelican (Qwen4-35B-A3B + LoRA) | 35B totales / ~3B activos | no disponible | Contornos SVG desde satelite | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los poligonos deben tratarse como propuestas para revision, no como limites definitivos.
- Instalaciones adyacentes, imagenes desactualizadas y coordenadas inexactas provocan errores en los contornos.
- Un poligono generado no establece la propiedad del terreno.
- El adaptador esta especializado en una unica tarea (contornos de instalaciones industriales); no es un modelo de proposito general.
- El despliegue de referencia depende de una compilacion parcheada del motor Sushi y de una cuantizacion especifica de 2,25 bpw; no se documenta su funcionamiento en otros motores.
- La aplicacion requiere macOS 15 o superior y Apple silicon.
- No se documentan los idiomas soportados ni sesgos conocidos del adaptador.
- No se documentan resultados de benchmarks estandar ni comparativas con modelos alternativos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-desk/pelican-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del proyecto: https://github.com/data-desk-eco/pelican
- Ultima release de la aplicacion: https://github.com/data-desk-eco/pelican/releases/latest
- Motor de inferencia Sushi: https://github.com/beamivalice/sushi
- Mapa Aerial de Data Desk: https://aerial.datadesk.eco/
- Benchmark "pelican on a bicycle" de Simon Willison: https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/
- Documentacion sobre LoRA: https://en.wikipedia.org/wiki/LoRA_(machine_learning)
- Documentacion sobre SVG: https://en.wikipedia.org/wiki/SVG
