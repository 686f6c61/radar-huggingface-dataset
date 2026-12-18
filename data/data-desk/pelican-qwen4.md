# data-desk/pelican-qwen4

## Resumen

Pelican es un adaptador LoRA sobre el modelo Qwen4-35B-A3B (arquitectura MoE de 35 000 millones de parametros totales y 3 000 millones activos) desarrollado por data-desk. Su proposito es especializar un modelo multimodal generico en la generacion de contornos de instalaciones industriales a partir de imagenes satelitales, produciendo trazados SVG que representan los limites de la instalacion. El adaptador se entrena sobre imagenes de alta resolucion de Esri y etiquetas de contornos derivadas de OpenStreetMap.

El modelo resuelve un problema muy concreto: convertir una imagen satelital centrada en un punto conocido (coordenadas de catalogo o de una observacion de emisiones) en un poligono utilizable para revision cartografica en el visor Aerial de Data Desk. Es relevante porque demuestra que un adaptador LoRA pequeno (el repositorio pesa 0,2 GB) puede convertir un modelo generalista de 35B en una herramienta de teledeteccion operativa, con inferencia local en un MacBook Air de 24 GB mediante cuantizacion de 2,25 bits por peso.

La eleccion de SVG como formato de salida no es casual: los autores probaron mas de una docena de representaciones (listas de vertices, cajas anguladas, rejillas, bocetos ASCII, formas de OpenStreetMap) y los trazados SVG fueron los que produjeron mejores contornos, con un IoU de 0,91 a 0,92 frente a la referencia de OpenStreetMap en tres estaciones de bombeo de Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen4-35B-A3B (transformer MoE multimodal) |
| Parametros totales | 35B en el modelo base; el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | 3B (heredados del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,25 bpw (formato usado en el motor Sushi); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Libreria | peft |

## Arquitectura y entrenamiento

Pelican es un adaptador LoRA que se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3 000 millones activos por token, con capacidad multimodal de entrada imagen-texto. El adaptador no modifica la arquitectura del modelo base: anade matrices de bajo rango entrenadas para la tarea especifica de generar trazados SVG de contornos de instalaciones.

El entrenamiento se realizo en una unica GPU H200. Las etiquetas provienen de OpenStreetMap y las imagenes de satelite de alta resolucion de Esri. El conjunto de etiquetas cubre 21 tipos de instalacion: cementera, planta quimica, mina de carbon, terminal de carbon, planta de coque, estacion compresora, estacion de campo, almacenamiento de gas, terminal de gas, vertedero, terminal de GNL, instalacion de petroleo y gas, terminal petrolera, central electrica, planta de procesamiento, estacion de bombeo, refineria, escombrera, aceria, planta de aguas residuales y plataforma de pozo. Otros emplazamientos usan la etiqueta generica `industrial site`. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica principal es la representacion de la salida como trazado SVG sobre una rejilla de 0 a 1 000, con trazos horizontales, verticales y diagonales. El proceso de inferencia es iterativo: primero se encuadra un cuadrado de imagen centrado en el punto (de 1 km de ancho para una estacion compresora a 9 km para una refineria), se rota para alinear las aristas dominantes y se marca el punto con un anillo cian; despues el modelo dibuja el contorno con una guia textual; y finalmente, si es necesario, se repite el dibujo con un zoom mas cercano. Un trazado de area cero indica que no se encontro instalacion.

## Capacidades

- Generacion de contornos de instalaciones industriales en formato SVG a partir de imagenes satelitales.
- Clasificacion implicita de 21 tipos de instalacion industrial mediante la etiqueta de tipo que se pasa al modelo.
- Capacidad de abstenerse: devuelve un trazado de area cero cuando no detecta una instalacion en la imagen.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Generacion de poligonos con vertices ajustados, exportables a GeoJSON.
- Integracion con observaciones de emisiones (`flare`, `plume`) y coordenadas de catalogo.
- Capacidad de encuadre y zoom iterativo: el runner puede pedir un segundo dibujo a un zoom mayor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue especifico.

## Casos de uso

- Revision cartografica de instalaciones industriales: el modelo genera un poligono candidato a partir de un punto de catalogo y una imagen satelital, que se exporta como GeoJSON con estado de revision (`candidate`, `clipped`, `abstained` o `invalid`). Es adecuado porque el formato SVG produce contornos mas precisos que otras representaciones probadas.
- Monitorizacion de emisiones de metano: a partir de una observacion de tipo `flare` o `plume` con coordenadas, el modelo dibuja el contorno de la instalacion asociada para verificar la fuente de la emision.
- Generacion masiva de limites para bases de datos geoespaciales: el comando `batch` procesa un CSV con columnas `id,kind,lat,lon`, descarga imagenes de Esri World Imagery y escribe un GeoJSON con estado de revision por emplazamiento, reescribiendo el fichero tras cada sitio.
- Analisis de infraestructura energetica: con 21 tipos de instalacion (refinerias, terminales de GNL, plantas de gas, estaciones compresoras), el modelo puede generar contornos para inventarios de activos energeticos.
- Inferencia local en portatil: el adaptador, con cuantizacion de 2,25 bpw, cabe en un MacBook Air de 24 GB y dibuja un contorno en unos 9 segundos (17 segundos si requiere un segundo dibujo a mayor zoom), lo que permite uso de campo sin conexion a servidores.
- Integracion en aplicaciones de escritorio: la aplicacion de barra de menu para macOS 15 o superior permite introducir latitud y longitud, elegir tipo de sitio y copiar el contorno como GeoJSON, o cargar un CSV completo.
- Control de calidad de datos de OpenStreetMap: comparando los contornos generados con las referencias de OpenStreetMap se pueden detectar discrepancias o limites desactualizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado es la comparacion de contornos frente a OpenStreetMap en tres estaciones de bombeo de Estados Unidos:

| Emplazamiento | IoU frente a OpenStreetMap |
|---|---|
| Estacion de bombeo 1 | 0,91 |
| Estacion de bombeo 2 | 0,92 |
| Estacion de bombeo 3 | 0,92 |

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen4-35B-A3B con cuantizacion de 2,25 bpw cabe en 24 GB de memoria unificada; con cuantizaciones mayores (no documentadas) los requisitos serian proporcionalmente superiores.
- GPU recomendadas: H200 para entrenamiento (una sola unidad); para inferencia no se especifican GPU dedicadas, pero el caso de referencia es un MacBook Air con 24 GB de memoria.
- Cabe en hardware de consumo: si, en un MacBook Air de 24 GB con el motor Sushi parcheado y cuantizacion de 2,25 bpw.
- Opciones de despliegue: motor Sushi (https://github.com/beamivalice/sushi), con servidor local y CLI; aplicacion de barra de menu para macOS 15 o superior; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 9 segundos por dibujo y unos 17 segundos por sitio cuando se necesita un segundo dibujo a mayor zoom, en un MacBook Air de 24 GB. El servidor dibuja un sitio cada vez.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Pelican es un adaptador LoRA especializado en extraccion de contornos de instalaciones industriales a partir de imagenes satelitales, una tarea para la que no se ofrecen alternativas en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pelican (LoRA sobre Qwen4-35B-A3B) | 35B totales / 3B activos (base) | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los poligonos generados deben tratarse como propuestas para revision, no como limites definitivos.
- Instalaciones adyacentes, imagenes satelitales desactualizadas y coordenadas imprecisas causan errores en los contornos.
- Un poligono no establece la propiedad del terreno.
- El modelo puede abstenerse (trazado de area cero) cuando no encuentra una instalacion, pero no se documenta la tasa de falsos positivos o negativos.
- El adaptador esta entrenado para 21 tipos de instalacion concretos; otros emplazamientos usan la etiqueta generica `industrial site`, con menor especificidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio geoespacial.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El despliegue documentado depende de un motor de inferencia especifico (Sushi) y de macOS 15 o superior; no se documentan otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/data-desk/pelican-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/data-desk-eco/pelican
- Releases: https://github.com/data-desk-eco/pelican/releases/latest
- Motor Sushi: https://github.com/beamivalice/sushi
- Visor Aerial de Data Desk: https://aerial.datadesk.eco/
- Benchmark "pelican on a bicycle" de Simon Willison: https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/
- LoRA (Wikipedia): https://en.wikipedia.org/wiki/LoRA_(machine_learning)
- SVG (Wikipedia): https://en.wikipedia.org/wiki/SVG
