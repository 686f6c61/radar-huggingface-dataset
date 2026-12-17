# data-desk/qwen4-pelican

## Resumen

Pelican (data-desk/qwen4-pelican) es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen4-35B-A3B que ensena al modelo base a generar contornos de instalaciones industriales a partir de imagenes de satelite, devolviendo trazados SVG. Lo desarrolla data-desk, empresa responsable del mapa Aerial, y su proposito es convertir puntos de catalogo y observaciones de emisiones en poligonos utilizables para revision cartografica. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

El adaptador se entreno con una unica GPU H200 usando contornos de OpenStreetMap e imagenes de satelite de alta resolucion de Esri, y cubre 21 tipos de instalacion (refinerias, centrales electricas, plantas de cemento, estaciones de bombeo, terminales de GNL, entre otras). Su interes practico radica en que demuestra un flujo de trabajo de inferencia local: disenado para ejecutarse en un MacBook Air M2 con 24 GB de memoria mediante una version parcheada del motor Sushi y cuantizacion de 2,25 bpw, con unos nueve segundos por dibujo y unos 17 segundos por emplazamiento cuando se requieren dos pasadas.

La ficha se basa en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (modelo base multimodal, presumiblemente MoE segun el sufijo A3B) |
| Parametros totales | No disponible (adaptador LoRA de 0,2 GB; el modelo base no se distribuye en este repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2,25 bpw (mencionado para el despliegue en Sushi); no se listan otras |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Pelican no es un modelo independiente, sino un adaptador LoRA acoplado a Qwen4-35B-A3B, un modelo de la familia Qwen4 con capacidad image-text-to-text. El adaptador ensena al modelo base a producir trazados SVG que delinean el perimetro de una instalacion industrial: el runner encuadra una imagen cuadrada de satelite centrada en un punto conocido, la rota para alinear los bordes dominantes y marca el punto con un anillo cian; el modelo recibe la imagen, el tipo de instalacion y una guia breve de decision, y responde con trazos horizontales, verticales y diagonales sobre una rejilla de 0 a 1.000. Un trazado de area cero significa que no se ha encontrado instalacion.

El entrenamiento se realizo en una sola GPU H200 con etiquetas derivadas de OpenStreetMap e imagenes de alta resolucion de Esri. La model card indica que se probaron mas de una docena de representaciones alternativas (listas de esquinas, cajas anguladas, cuadriculas, bocetos ASCII, formas numeradas de OpenStreetMap y un modelo de segmentacion), y que los trazados SVG dieron los mejores contornos. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de contornos de instalaciones industriales como trazados SVG a partir de imagenes de satelite.
- Clasificacion implicita del encuadre: un trazado de area cero indica que no se ha detectado emplazamiento (abstencion).
- Cobertura de 21 tipos de instalacion: planta de cemento, planta quimica, mina de carbon, terminal de carbon, planta de coque, estacion compresora, estacion de campo, almacenamiento de gas, terminal de gas, vertedero, terminal de GNL, instalacion de petroleo y gas, terminal petrolero, central electrica, planta de procesamiento, estacion de bombeo, refineria, escombrera, aceria, planta de aguas residuales y plataforma de pozo; el resto recibe la etiqueta generica "industrial site".
- Flujo de dos pasadas con zoom: si el contorno toca el borde del encuadre mas ancho, se repite el dibujo a mayor acercamiento.
- Procesamiento por lotes: la CLI `batch` lee un CSV con columnas `id,kind,lat,lon`, recupera imagenes de Esri World Imagery y escribe GeoJSON con estado de revision por emplazamiento.
- Soporte de observaciones de emisiones mediante la columna opcional `source` con valores `flare` o `plume`.
- Integracion con la aplicacion de barra de menus de macOS y con el servidor local Sushi.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Cartografia de instalaciones industriales: a partir de un catalogo de coordenadas, el modelo genera poligonos de contorno que se exportan como GeoJSON con estado de revision (`candidate`, `clipped`, `abstained` o `invalid`), lo que permite alimentar mapas como Aerial con propuestas verificables.
- Revision de emplazamientos con emisiones: usando la columna `source` con `flare` o `plume`, el flujo asocia observaciones de emisiones a un contorno dibujado, de modo que un analista puede contrastar la instalacion detectada con la senal observada.
- Procesamiento por lotes en portatil: el adaptador esta disenado para ejecutarse en un MacBook Air M2 de 24 GB con cuantizacion de 2,25 bpw, con unos 17 segundos por emplazamiento en dos pasadas, lo que hace viable revisar cientos de puntos en local sin infraestructura de GPU.
- Auditoria de datos de OpenStreetMap: el modelo se entreno con contornos de OSM y la comparacion visual de la model card muestra intersecciones sobre union de 0,91, 0,92 y 0,92 en tres estaciones de bombeo, por lo que sirve para detectar discrepancias entre el catalogo y la imagen.
- Deteccion de instalaciones no catalogadas: un trazado de area cero actua como abstencion y permite descartar puntos sin emplazamiento visible antes de una revision manual.
- Generacion de geometrias para analisis geoespacial: los vertices ajustados que devuelve el comando `draw` pueden alimentar calculos de superficie, distancias o cruces con otras capas SIG.
- Integracion en escritorio para analistas: la aplicacion de barra de menus permite introducir latitud y longitud, elegir tipo de emplazamiento y copiar un contorno como GeoJSON sin usar la linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una comparacion cualitativa y cuantitativa parcial: tres estaciones de bombeo en Estados Unidos con interseccion sobre union de 0,91, 0,92 y 0,92 frente a las referencias de OpenStreetMap. No hay datos de MMLU, HumanEval, GSM8K ni de otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el despliegue de referencia usa 24 GB de memoria unificada en un MacBook Air M2 con cuantizacion de 2,25 bpw.
- GPU recomendadas: la model card menciona una H200 para el entrenamiento; para inferencia no se listan GPU concretas.
- Cabe en GPU de consumo: si, segun el autor, en Apple silicon con 24 GB de memoria; no se confirma compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: motor Sushi (version parcheada, con servidor local), aplicacion de barra de menus para macOS 15 o superior en Apple silicon y CLI incluida en el mismo ejecutable (`Pelican.app/Contents/MacOS/Pelican`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente nueve segundos por dibujo y unos 17 segundos por emplazamiento cuando se necesitan dos pasadas, medidos en el MacBook Air M2 con 24 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores geoespaciales sobre modelos multimodales) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Los poligonos deben tratarse como propuestas para revision: instalaciones adyacentes, imagenes desactualizadas y coordenadas imprecisas provocan errores.
- Un poligono no establece la propiedad del terreno; la salida no tiene validez legal ni catastral.
- Riesgo de alucinacion: el modelo puede devolver un trazado aunque no exista instalacion; el mecanismo de abstencion es un trazado de area cero, pero no hay garantia de que se active correctamente.
- El adaptador depende del modelo base Qwen/Qwen4-35B-A3B y del motor Sushi parcheado; no es un modelo autonomo y no se distribuyen los pesos base en este repositorio.
- El despliegue documentado esta restringido a Apple silicon con macOS 15 o superior; no se documentan rutas para Linux o Windows.
- No se especifican sesgos conocidos, cobertura geografica del entrenamiento ni idiomas soportados.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base Qwen4-35B-A3B, no incluida en la informacion disponible.
- El repositorio tiene 21 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/data-desk/qwen4-pelican
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del proyecto: https://github.com/data-desk-eco/pelican
- Ultima release de la aplicacion: https://github.com/data-desk-eco/pelican/releases/latest
- Motor Sushi: https://github.com/beamivalice/sushi
- Mapa Aerial: https://aerial.datadesk.eco/
- Referencia al benchmark de pelicanos en bicicleta: https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/
- LoRA (Wikipedia): https://en.wikipedia.org/wiki/LoRA_(machine_learning)
- SVG (Wikipedia): https://en.wikipedia.org/wiki/SVG
