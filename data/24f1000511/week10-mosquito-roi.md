# 24f1000511/week10-mosquito-roi

## Resumen

`week10-mosquito-roi` es un modelo de deteccion de objetos publicado por el usuario `24f1000511` en Hugging Face, disenado para localizar mosquitos en fotografias tomadas con telefonos moviles en el marco de un proyecto de ciencia ciudadana. El modelo se distribuye en formato safetensors con un tamano de repositorio de 0,4 GB y esta etiquetado con la tarea `object-detection` en el pipeline de Hugging Face.

La model card describe el dataset asociado: 7.500 imagenes de entrenamiento etiquetadas y 525 imagenes de test sin etiquetar, cada una con una caja delimitadora de mosquito y una de seis clases taxonomicas (`aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` o `japonicus/koreicus`). El conjunto presenta un fuerte desbalance de clases, ya que `albopictus` y `culex` representan aproximadamente el 89% de las muestras de entrenamiento, por lo que las clases minoritarias recibieron mayor peso durante el ajuste del clasificador de recortes.

El modelo es relevante en el contexto de vigilancia entomologica y salud publica, donde la identificacion automatizada de vectores (como *Aedes aegypti* o *Aedes albopictus*) a partir de fotos de ciudadanos puede complementar los sistemas tradicionales de trampas y muestreo manual. No obstante, la informacion publicada es muy escasa: no se detalla la arquitectura, el numero de parametros ni los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. El pipeline declarado es `object-detection`, lo que sugiere un modelo de vision por computador con un cabezal de deteccion de cajas delimitadoras, pero no se especifica si se trata de un detector de una etapa (tipo YOLO o DETR) o de dos etapas (tipo Faster R-CNN), ni el backbone empleado.

Respecto al entrenamiento, la model card indica que se uso un conjunto de 7.500 imagenes etiquetadas con una caja por imagen y una etiqueta de especie entre seis clases. El desbalance de clases se mitigo mediante ponderacion de las clases minoritarias durante el ajuste del clasificador de recortes (*crop classifier*), lo que sugiere un enfoque en dos fases: primero deteccion de la region del mosquito y despues clasificacion de la especie sobre el recorte. No se detallan el numero de epocas, la funcion de perdida, el optimizador ni si hubo aumento de datos.

## Capacidades

- Deteccion de mosquitos en imagenes: localizacion mediante caja delimitadora de un mosquito por imagen.
- Clasificacion taxonomica en seis clases: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`.
- Procesamiento de fotografias tomadas con telefonos moviles, segun el origen declarado de los datos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a un detector de imagenes).
- No se documentan capacidades de vision adicionales (segmentacion, conteo multiple, etc.).

## Casos de uso

- Vigilancia entomologica ciudadana: procesar lotes de fotos enviadas por voluntarios para localizar y preclasificar mosquitos, reduciendo el trabajo manual de triaje antes de la revision por un entomologo.
- Sistemas de alerta temprana de vectores: integrar el detector en una aplicacion movil que avise de la presencia de especies de interes sanitario (por ejemplo, *Aedes aegypti*) en una zona geografica concreta.
- Monitorizacion de campañas de control vectorial: analizar imagenes de trampas o capturas para estimar la composicion de especies antes y despues de una intervencion.
- Apoyo a la investigacion en biodiversidad: clasificar automaticamente muestras fotograficas de mosquitos en estudios de distribucion de especies, aprovechando las seis clases taxonomicas cubiertas.
- Filtrado previo en pipelines de datos: descartar imagenes sin mosquito o generar recortes candidatos que alimenten un clasificador de mayor precision o un modelo especializado.
- Educacion y divulgacion: herramientas interactivas que identifiquen la especie probable a partir de una foto del usuario, con la advertencia de que no sustituye una identificacion experta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,4 GB en safetensors, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, pero no se especifica el peso exacto ni la precision.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que funcione en GPU de consumo como RTX 3060 o superiores, pero es una estimacion no confirmada por el autor.
- Cabe en consumer GPU: probablemente si, dado el tamano del repositorio (0,4 GB), aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documentan. Al estar en safetensors y con pipeline `object-detection`, deberia poder cargarse con la libreria `transformers` si el modelo sigue la interfaz estandar, pero no se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de deteccion de mosquitos con los que establecer una comparativa fiable.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan arquitectura, parametros, datos de evaluacion ni metricas (mAP, precision, recall), lo que impide valorar su rendimiento real.
- Desbalance de clases severo en entrenamiento: `albopictus` y `culex` concentran cerca del 89% de las muestras, por lo que el rendimiento en clases raras (`aegypti`, `anopheles`, `culiseta`, `japonicus/koreicus`) es probablemente inferior y debe validarse antes de uso en produccion.
- Una sola caja por imagen: el dataset de entrenamiento contiene una unica caja por foto, por lo que el modelo puede fallar en imagenes con varios mosquitos.
- Sesgo de dominio: las imagenes provienen de telefonos moviles en un proyecto de ciencia ciudadana, lo que puede limitar la generalizacion a otros dispositivos, condiciones de iluminacion o resoluciones.
- Riesgo de confusion taxonomica: especies morfologicamente similares pueden clasificarse erroneamente; no se recomienda su uso como unico criterio en decisiones sanitarias.
- Licencia AGPL-3.0: es una licencia copyleft fuerte. El uso comercial es posible, pero si se distribuye el modelo o se ofrece como servicio en red, pueden activarse obligaciones de liberar el codigo fuente derivado. Debe revisarse con el equipo legal antes de integrarlo en productos propietarios.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes, y no se documenta soporte ni actualizaciones futuras.

## Enlaces

- Hugging Face: https://huggingface.co/24f1000511/week10-mosquito-roi
