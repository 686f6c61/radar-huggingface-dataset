# gustproof/hatsu-preview3.1

## Resumen

Hatsu Preview 3.1 es un modelo de generacion de imagenes en espacio de pixeles (pixel-space) condicionado por etiquetas (tags) de Danbooru, desarrollado por el usuario gustproof. A diferencia de los modelos texto-a-imagen convencionales, no emplea las salidas de un codificador de texto como condicion principal, sino los embeddings de un etiquetador (tagger) entrenado sobre el propio dominio de imagenes anime. El objetivo declarado es establecer una linea base sencilla para modelos de anime.

Se trata de una coleccion de 6 modelos entrenados por etapas: un tagger de 157,2 M de parametros, un generador de imagenes de 125,0 M, un generador de vectores de tagger de 238,5 M, un modelo de conteo de tags de 40,3 M, un extractor de estilo de 21,5 M y un generador de vectores de estilo de 4,9 M. El entrenamiento se realizo sobre un subconjunto de 7,5 millones de imagenes de Danbooru con ID hasta 11740611 (principios de julio de 2026).

Resulta relevante ahora porque explora una via alternativa a los pipelines texto-a-imagen tradicionales (difusion con CLIP/T5), apoyandose en space de pixeles y condiciones de etiquetas estructuradas, y porque su arquitectura permite extrapolacion a resoluciones superiores a las de entrenamiento. Es una version preliminary y experimental, con los pesos publicados en un repositorio de 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de 6 modelos en pipeline: tagger, generador de imagenes en espacio de pixeles, generador de vectores de tagger, modelo de conteo de tags, extractor de estilo y generador de vectores de estilo |
| Parametros totales | ~587 M en total (tagger 157,2 M + generador 125,0 M + generador de vectores 238,5 M + conteo 40,3 M + extractor de estilo 21,5 M + generador de estilo 4,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre embeddings de tagger) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 2,6 GB; no se especifica formato) |

## Arquitectura y entrenamiento

Hatsu Preview 3.1 no es un unico modelo, sino un pipeline de 6 componentes entrenados en fases. El tagger (157,2 M parametros: backbone de 85,6 M y cabeza de 71,6 M) genera los embeddings de condicion a partir de tags; el generador de imagenes (125,0 M) sintetiza directamente en espacio de pixeles y consume entre ~66 G y ~288 G de FLOPs por forward segun el tamano de imagen. El generador de vectores de tagger (238,5 M, con 71,6 M congelados del tagger) y el modelo de conteo de tags (40,3 M, con 71,6 M congelados) completan el grafo de condiciones; el modelo de conteo se incluye para eliminar el sesgo debido a condiciones parciales de tags. El extractor y el generador de vectores de estilo anaden control estilisitco.

El generador de imagenes se entreno desde cero con arquitectura actualizada respecto a Hatsu Preview 3: es ligeramente mayor y maneja mejor la extrapolacion de resolucion. El entrenamiento se realizo mayoritariamente sobre imagenes de ~256x256 pixeles y posteriormente se afino con una mezcla de ~256x256 a ~512x512. El tagger se entreno sobre DINOv3 con 73,7M de muestras (~9e18 FLOPs); el generador de imagenes vio 106,2M de muestras (~2,5e19 FLOPs); el generador de vectores de tagger vio 204M de muestras (~4,7e17 FLOPs); el modelo de conteo de tags, 20,5M de muestras (~1,7e17 FLOPs). No se menciona el uso de RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Generacion de imagenes en espacio de pixeles condicionada por tags de Danbooru.
- Generacion de imagenes por personaje y copyright mediante tags especificos (por ejemplo `tachibana_arisu`, `atri`, `iwara_hikaru`), especificando cada categoria completa.
- Clonacion y variaciones de imagen zero-shot con referencia.
- Regeneracion de imagen con distinto ratio de aspecto.
- Completado de tags (tag completion): el modelo rellena las etiquetas no especificadas.
- Control de cantidad de tags para ajustar cuanto rellena el modelo.
- Extraccion y seguimiento de estilo a partir de una imagen de referencia.
- Extrapolacion a resoluciones superiores a las de entrenamiento (~512x512 y superiores).
- Resolucion de tags generales/meta de forma parcial (por ejemplo, `rating:g`, `rating:s`, `upper_body`).

## Casos de uso

- Generacion de ilustraciones anime por personaje: un pipeline que acepte el nombre del personaje como tag permite crear variaciones de un personaje concreto; el tagger integrado conoce miles de tags de personajes de Danbooru y evita depender de prompts en lenguaje natural.
- Clonacion de estilo artistico en produccion editorial: el extractor de estilo permite tomar una referencia y aplicar su estetica a nuevas imagenes de manera reproducible, lo que sirve para mantener consistencia visual en comisiones o portadas.
- Completado interactivo de prompts en herramientas de diseno: con `1girl solo rating:s dress original`, el modelo rellena los huecos restantes; el control de cantidad de tags permite ofrecer al usuario un deslizador de creatividad.
- Regeneracion multi-ratio para redes sociales: a partir de una imagen existente, el modelo regenera la misma escena en otros ratios de aspecto, util para adaptar banners, portadas o avatares.
- Explotacion en investigacion sobre generacion en espacio de pixeles: al ser un modelo pequeno (125 M en el generador) y entrenado sobre ~256x256, sirve como linea base reproducible para comparar contra modelos de difusion en espacio latente.
- Prototipado rapido en GPU de consumo: la extraccion de estilos y la generacion de variaciones son viables en una unica GPU doméstica, lo que permite a artistas e investigadores iterar localmente.
- Demos educativas y Colab: el repositorio incluye `demo/colab.ipynb`, pensado para demostraciones y talleres sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 2,6 GB, coherente con un conjunto de modelos pequenos (suma ~587 M parametros mas el backbone DINOv3 del tagger).
- VRAM estimada para inferencia: no disponible como cifra exacta; por el tamano de los modelos, deberia caber en GPUs de consumo modernas (tipo RTX 3060/4070), aunque el autor no publica mediciones.
- GPU recomendadas: no disponibles; el modelo se distribuye con demo local y cuaderno de Colab, lo que sugiere que el autor lo ha probado en GPUs de consumo y en el entorno gratuito de Colab.
- Cabe en GPU de consumo: previsiblemente si, según el tamano del repo, pero sin datos oficiales.
- Opciones de despliegue: demo local en `demo/` y `demo/colab.ipynb`; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles; el generador realiza ~66-288 G FLOPs por forward segun resolucion.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hatsu Preview 3.1 | ~587 M (pipeline de 6 modelos) | No aplica | No disponible | No disponible | Hugging Face (gustproof/hatsu-preview3.1) |
| Hatsu Preview 3 | No disponible | No aplica | No disponible | No disponible | Hugging Face (gustproof/hatsu-preview3) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Mezcla de atributos entre personajes: `2girls char1 char2` no funciona correctamente; el modelo no separa atributos por personaje.
- Practicamente no genera manos ni detalles finos.
- La referencia de estilo se sigue solo de forma laxa y se filtra contenido de la imagen de referencia en la salida.
- Es una version preliminar (preview) en desarrollo temprano; la calidad es irregular y puede cambiar en futuras versiones.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Entrenamiento con imagenes de Danbooru y un tagger derivado de DINOv3: posibles sesgos de dominio y de distribucion de datos del dataset.
- Los tags de personaje y copyright deben especificarse completos por categoria; los tags generales admiten especificacion parcial, pero un mal uso puede degradar la salida.
- Riesgo de alucinacion visual: al ser un modelo de generacion en espacio de pixeles sin un componente de lenguaje, puede producir composiciones incoherentes, especialmente en escenas complejas.
- No es un modelo de lenguaje: no soporta conversacion, tool calling ni razonamiento multi-paso en texto.
- El repositorio no documenta formatos de pesos ni cuantizaciones, lo que complica su integracion en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/gustproof/hatsu-preview3.1
- Hatsu Preview 3 (version anterior): https://huggingface.co/gustproof/hatsu-preview3
- Referencias de showcase citadas en la model card:
  - https://x.com/jeonghee1414/status/2137035750348632158/photo/2
  - https://x.com/CheLA_777/status/2134568155607716283/photo/3
  - https://static.wikitide.net/stellasorawiki/2/2b/Story_event_15_004.png
- Demo local y cuaderno: `demo/` y `demo/colab.ipynb` dentro del repositorio en Hugging Face.
