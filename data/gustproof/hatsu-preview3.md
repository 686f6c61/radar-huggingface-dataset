# gustproof/hatsu-preview3

## Resumen

Hatsu Preview 3 es un modelo de generacion de imagenes en espacio de pixeles (pixel-space) condicionado por etiquetas, desarrollado por el usuario gustproof y publicado en Hugging Face como una preview temprana. A diferencia de los modelos texto-a-imagen convencionales, no utiliza las salidas de un codificador de texto como condicion principal, sino los embeddings de un etiquetador (tagger) propio. El objetivo declarado del autor es establecer una linea base sencilla para modelos de estilo anime.

El sistema no es un unico modelo, sino una coleccion de seis modelos entrenados por etapas: tagger, generador de imagenes, generador de vectores de etiquetas, modelo de conteo de etiquetas, extractor de estilo y generador de vectores de estilo. El generador de imagenes tiene 93,0M de parametros entrenables y se entreno sobre un subconjunto de 7,5M de imagenes de Danbooru (IDs hasta 11740611, principios de julio de 2026) a una resolucion aproximada de 256x256 pixeles con relacion de aspecto variable.

Su relevancia radica en la simplicidad del enfoque: generacion en espacio de pixeles con condicionamiento por embeddings de tagger, lo que permite clonacion de imagenes zero-shot, variaciones, cambio de relacion de aspecto, completado de etiquetas y guiado de estilo. El repositorio ocupa 2,5 GB y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generacion de imagenes en espacio de pixeles condicionada por embeddings de tagger; coleccion de 6 modelos por etapas |
| Parametros totales | No disponible como cifra unica; el generador de imagenes tiene 93,0M entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo contiene un directorio `demo/` y un notebook de Colab) |

## Arquitectura y entrenamiento

Hatsu Preview 3 se compone de seis componentes entrenados en fases independientes. El tagger (157,2M parametros entrenables: 85,6M de backbone y 71,6M de cabeza) parte de DINOv3 y vio 73,7M de muestras, con aproximadamente 9e18 FLOPs de entrenamiento. El generador de imagenes (93,0M parametros, ~50G FLOPs por forward) se entreno con 160M de muestras y ~2,4e19 FLOPs. El generador de vectores de etiquetas tiene 238,5M parametros (mas 71,6M congelados del tagger), ~0,8G FLOPs por forward, 204M de muestras y ~4,7e17 FLOPs. El modelo de conteo de etiquetas tiene 40,3M parametros (mas 71,6M congelados), ~3G FLOPs en entrenamiento y ~62G en inferencia, con 20,5M de muestras y ~1,7e17 FLOPs; su funcion es eliminar el sesgo provocado por condiciones parciales de etiquetas. El extractor de estilo (21,5M parametros, ~43M FLOPs, 82M muestras, ~1,2e16 FLOPs) y el generador de vectores de estilo (4,9M parametros, ~9,6M FLOPs, 82M muestras, ~3,2e16 FLOPs incluyendo el modelo profesor) completan el sistema.

El entrenamiento uso un subconjunto de 7,5M de imagenes de Danbooru con ID hasta 11740611 (principios de julio de 2026), a resolucion aproximada de 256x256 pixeles y relacion de aspecto variable. La generacion en espacio de pixeles se eligio principalmente para simplificar la logistica, segun el autor, y funciono sorprendentemente bien. Los controles de estilo no estaban planificados inicialmente, ya que el tagger no se ajusto con senales de artista, pero se anadieron al observar que incluso el vector del tagger transporta mucha informacion de estilo. No se detalla el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de imagenes de estilo anime a partir de etiquetas (tags) de Danbooru.
- Clonacion y variaciones de imagenes zero-shot con imagen de referencia.
- Regeneracion de una imagen con una relacion de aspecto distinta.
- Completado de etiquetas: el modelo rellena las etiquetas que faltan; el conteo de etiquetas permite ajustar cuanto rellena.
- Generacion de personajes especificos mediante etiquetas de personaje (por ejemplo `hatsune_miku`, `nepgear`, `sakuma_mayu`).
- Guiado de estilo importado desde una imagen de referencia o generado por el propio modelo.
- Generalizacion a resoluciones superiores a la de entrenamiento (el autor muestra ejemplos a 1x de resolucion generada, con 208x320 como resolucion de entrenamiento).
- Condicionamiento parcial de etiquetas generales/meta; las etiquetas de personaje y copyright son opcionales, pero si se especifican deben darse completas por categoria.
- No se documentan capacidades de texto, codigo, razonamiento, tool calling, agentes ni audio.

## Casos de uso

- Prototipado rapido de ilustraciones anime: el modelo genera imagenes a ~256x256 a partir de etiquetas de Danbooru, adecuado para bocetos y exploracion de ideas antes de pasar a un modelo de mayor resolucion.
- Completado de etiquetas para catalogacion: dado un conjunto parcial de etiquetas, el modelo infiere las restantes y el modelo de conteo permite controlar el grado de relleno, util para enriquecer metadatos de un dataset.
- Variaciones de una imagen existente: con una imagen de referencia se generan variaciones zero-shot, util para explorar alternativas de una ilustracion sin reentrenar.
- Cambio de formato o recorte: regenerar una imagen con otra relacion de aspecto permite adaptar una ilustracion a formatos de redes sociales o impresion.
- Guiado de estilo en pipelines creativos: importar el estilo de una imagen de referencia o generarlo por el modelo para aplicar una estetica consistente a una serie de imagenes.
- Linea base de investigacion: al ser un modelo pequeno (93,0M parametros en el generador) y con condicionamiento por tagger, sirve como referencia reproducible para comparar enfoques de generacion anime en espacio de pixeles.
- Demostraciones locales o en Colab: el repositorio incluye un directorio `demo/` y `demo/colab.ipynb` para lanzar una demo web en maquina propia o en Colab con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,5 GB, lo que sugiere que el conjunto de pesos cabe en GPUs de consumo, pero no se detalla el desglose por componente.
- GPU recomendadas: no disponible; el autor menciona ejecucion en Colab con runtime de GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del generador (93,0M parametros) y el total del repo (2,5 GB), aunque no se confirma en la informacion.
- Opciones de despliegue: demo web local mediante el directorio `demo/` y notebook `demo/colab.ipynb` en Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion/generacion de imagenes de este tipo).
- Latencia y throughput: no disponibles; el modelo de conteo de etiquetas consume ~62G FLOPs en inferencia frente a ~3G en entrenamiento, lo que indica un coste de inferencia notable en ese componente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Artefactos cerca de los bordes en resoluciones extrapoladas (superiores a la de entrenamiento).
- Mezcla de atributos de personajes: `2girls char1 char2` no funciona correctamente.
- Practicamente sin manos ni detalles finos.
- La referencia de estilo solo se sigue de forma laxa y el contenido de la imagen de referencia se filtra en el resultado.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Es una preview temprana en desarrollo; el autor la publica porque el estado actual puede resultar interesante para experimentar, no como modelo listo para produccion.
- El entrenamiento usa imagenes de Danbooru, con las implicaciones de derechos de autor y sesgos del dataset que ello conlleva.
- Las etiquetas de personaje y copyright, si se especifican, deben darse completas por categoria; las etiquetas generales/meta admiten especificacion parcial.
- No hay datos de idiomas soportados ni de cuantizacion; el condicionamiento es por etiquetas, no por texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/gustproof/hatsu-preview3
- Referencias de showcase citadas en la model card:
  - https://x.com/ponpokotanutan1/status/2126925675168989466
  - https://x.com/kun_chacha7/status/2130973192886055228
  - https://x.com/MahjongSoul_JP/status/2125061844855316501
  - https://x.com/mnbvcxz3349/status/2131933876410864038
  - https://x.com/po_yo_ta_ma/status/2126574510103290084
  - https://x.com/ichika087/status/2125061852149289118
  - https://x.com/o_kizo/status/1978124949597405393
