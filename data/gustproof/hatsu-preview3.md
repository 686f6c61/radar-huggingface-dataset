# gustproof/hatsu-preview3

## Resumen

Hatsu Preview 3 es un modelo de generacion de imagenes en espacio de pixeles (pixel-space) desarrollado por el usuario gustproof, publicado como vista previa temprana en Hugging Face. A diferencia de los modelos texto-a-imagen convencionales, no utiliza las salidas de un codificador de texto como condicionamiento principal, sino los embeddings de un etiquetador (tagger) entrenado sobre Danbooru. Su objetivo declarado es establecer una linea base sencilla para modelos de tematica anime.

El modelo se entrena sobre un subconjunto de 7,5 millones de imagenes de Danbooru con ID hasta 11740611 (principios de julio de 2026), a una resolucion aproximada de 256x256 pixeles con relacion de aspecto variable. No es un unico modelo, sino una coleccion de seis modelos entrenados por etapas: tagger, generador de imagenes, generador de vectores de tagger, modelo de conteo de etiquetas, extractor de estilo y generador de vectores de estilo.

La relevancia de esta publicacion radica en su enfoque poco habitual: generacion directa en espacio de pixeles combinada con condicionamiento por embeddings de un tagger, lo que simplifica la logistica del pipeline y, segun el autor, funciona sorprendentemente bien. Se trata de una version preliminar con limitaciones conocidas, pensada para experimentacion mas que para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de 6 modelos por etapas (tagger, generador de imagenes, generador de vectores de tagger, modelo de conteo de etiquetas, extractor de estilo, generador de vectores de estilo); generacion en espacio de pixeles |
| Parametros totales | No disponible como cifra unica; por componente: tagger 157,2M (85,6M backbone + 71,6M cabeza), generador de imagenes 93,0M, generador de vectores de tagger 238,5M (+71,6M congelados), modelo de conteo 40,3M (+71,6M congelados), extractor de estilo 21,5M, generador de vectores de estilo 4,9M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); condicionamiento por etiquetas, no por texto libre |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (condicionamiento mediante etiquetas de Danbooru, predominantemente en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 2,5 GB; se mencionan directorios `demo/` y `demo/colab.ipynb`) |

## Arquitectura y entrenamiento

El modelo se compone de seis modulos entrenados en fases. El tagger (157,2M parametros entrenables, con backbone DINOv3 y 73,7M de datos adicionales) procesa imagenes y produce etiquetas; el generador de imagenes (93,0M parametros, ~50G FLOPs por forward) sintetiza directamente pixeles. El generador de vectores de tagger (238,5M parametros mas 71,6M congelados del tagger, ~0,8G FLOPs) produce el condicionamiento a partir de etiquetas. El modelo de conteo de etiquetas (40,3M mas 71,6M congelados; ~3G FLOPs en entrenamiento, ~62G en inferencia) existe para eliminar el sesgo derivado de condicionamientos parciales de etiquetas. El extractor de estilo (21,5M) y el generador de vectores de estilo (4,9M) aportan control de estilo.

En cuanto al entrenamiento, el generador de imagenes vio 160M muestras con ~2,4e19 FLOPs; el generador de vectores de tagger, 204M muestras con ~4,7e17 FLOPs; el modelo de conteo, 20,5M muestras con ~1,7e17 FLOPs; el extractor de estilo, 82M muestras con ~1,2e16 FLOPs; y el generador de vectores de estilo, 82M muestras con ~3,2e16 FLOPs (incluyendo el modelo profesor). La generacion en espacio de pixeles se eligio principalmente para simplificar la logistica. Los controles de estilo no estaban previstos inicialmente y se anadieron al comprobar que el vector del tagger transporta mucha informacion de estilo. No se especifican detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla del subconjunto de Danbooru.

## Capacidades

- Generacion de imagenes anime a partir de etiquetas (tags) de Danbooru, con resolucion de entrenamiento de ~256x256 y relacion de aspecto variable.
- Clonacion y variaciones de imagen zero-shot a partir de una referencia.
- Regeneracion de una imagen con una relacion de aspecto distinta.
- Completado de etiquetas: el modelo rellena etiquetas parciales (por ejemplo, `1girl solo original rating:g`).
- Generacion de personajes concretos mediante etiquetas de personaje y copyright (por ejemplo, `hatsune_miku`, `nepgear`, `tennoji_rina`).
- Guia de estilo importada desde una imagen de referencia.
- Guia de estilo generada por el propio modelo.
- Generalizacion a resoluciones distintas de la de entrenamiento (con artefactos cerca de los bordes en resoluciones extrapoladas).
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo de generacion de imagenes, no de texto.

## Casos de uso

- Prototipado rapido de ilustracion anime: dado un conjunto de etiquetas de Danbooru, el modelo genera una imagen de ~256x256 en una sola pasada, adecuado para explorar composiciones antes de pasar a un modelo de mayor calidad.
- Generacion de variaciones de una imagen existente: mediante clonacion zero-shot con referencia, se pueden producir alternativas de una ilustracion manteniendo la composicion general.
- Reencuadre y cambio de formato: la regeneracion con distinta relacion de aspecto permite obtener la misma escena en formato vertical u horizontal sin reescribir el prompt.
- Completado de prompts incompletos: util para artistas que solo tienen una idea parcial (por ejemplo, `1girl solo rating:s dress original`) y quieren que el modelo rellene el resto de etiquetas de forma coherente.
- Exploracion de estilos: la guia de estilo importada desde una imagen de referencia permite probar variaciones estilisticas sobre una misma composicion base.
- Investigacion sobre condicionamiento por tagger: al sustituir el codificador de texto por embeddings de un tagger, sirve como linea base para estudiar alternativas de condicionamiento en modelos de imagen.
- Generacion de personajes concretos para fan art: con etiquetas de personaje y copyright completas, el modelo produce representaciones de personajes conocidos, util para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente aporta metricas de entrenamiento por componente (parametros entrenables, FLOPs por forward, muestras vistas y FLOPs de entrenamiento), recogidas en la tabla de la seccion de arquitectura, pero no resultados de evaluacion como FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,5 GB y el mayor componente entrenable es de 238,5M parametros, por lo que la inferencia completa deberia caber holgadamente en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponibles; la model card menciona ejecutar la demo en Colab con runtime de GPU, sin especificar modelo.
- Cabe en GPU de consumo: probablemente si, dado el tamano de los componentes, pero no se confirma en la informacion disponible.
- Opciones de despliegue: demo web local mediante el directorio `demo/` y cuaderno `demo/colab.ipynb` para Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos texto-a-imagen o etiqueta-a-imagen, ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Artefactos cerca de los bordes al generar a resoluciones extrapoladas fuera de la de entrenamiento.
- Mezcla de atributos entre personajes: combinaciones como `2girls char1 char2` no funcionan correctamente.
- Practicamente no genera manos ni detalles finos.
- La referencia de estilo solo se sigue de forma laxa y el contenido de la imagen de referencia se filtra en el resultado.
- Es una vista previa temprana en desarrollo, no un modelo listo para produccion.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Idiomas no disponibles: el condicionamiento se basa en etiquetas de Danbooru, predominantemente en ingles, no en lenguaje natural libre.
- Riesgo de sesgos derivado del dataset de Danbooru (7,5M imagenes), no documentado en la model card.
- No dispone de benchmarks publicados que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/gustproof/hatsu-preview3
- Referencia de showcase 1: https://x.com/ponpokotanutan1/status/2126925675168989466
- Referencia de showcase 2: https://x.com/kun_chacha7/status/2130973192886055228
- Referencia de showcase 3: https://x.com/mnbvcxz3349/status/2131933876410864038
- Referencia de showcase 4: https://x.com/po_yo_ta_ma/status/2126574510103290084
- Referencia de showcase 5: https://x.com/ichika087/status/2125061852149289118
- Referencia de showcase 6: https://x.com/o_kizo/status/1978124949597405393
