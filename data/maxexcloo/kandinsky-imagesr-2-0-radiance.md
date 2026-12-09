# maxexcloo/kandinsky-imagesr-2.0-radiance

## Resumen

Kandinsky ImageSR 2.0 Radiance es una conversion de formato del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, desarrollado originalmente por el equipo Kandinsky Lab. El autor de esta ficha, maxexcloo, ha empaquetado los pesos originales en BF16 dentro de un contenedor `.rad` para que puedan servirse directamente con Radiance, un servidor de inferencia de imagenes que expone una API compatible con el endpoint `/v1/images/edits`. No se han modificado los pesos: el contenido es identico al original, solo cambia el empaquetado.

La relevancia de esta publicacion es practica: permite desplegar el upscaler de Kandinsky en infraestructuras que ya usan Radiance sin necesidad de convertir pesos manualmente ni de mantener un stack de inferencia separado. El repositorio ocupa 8,1 GB, lo que corresponde al archivo unico `kandinsky-imagesr-2.0-bf16.rad` de 8.090.505.472 bytes, con hash SHA-256 verificado y dos conversiones byte-identicas segun la model card.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y capacidades es muy limitada: la model card de esta conversion solo documenta el proceso de empaquetado y remite al modelo base. Los datos que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de superresolucion de imagenes; arquitectura del modelo base no documentada en la informacion proporcionada) |
| Parametros totales | no disponible (el archivo BF16 ocupa 8,1 GB, lo que sugiere un orden de magnitud de miles de millones de parametros, pero no se confirma) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | contenedor `.rad` (Radiance), generado desde los pesos originales del modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Kandinsky-ImageSR-2.0 en la documentacion proporcionada. Por el nombre y la tarea declarada (upscaler, image-super-resolution) se trata de un modelo de superresolucion de imagenes, pero no se detalla si emplea un transformer, una red convolucional, un modelo de difusion o una arquitectura hibrida.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de imagenes o pares de baja y alta resolucion utilizados, ni sobre tecnicas de alineamiento o refinamiento. La unica innovacion tecnica documentada en esta ficha es el proceso de conversion: los pesos se transformaron con `rad-convert` de Radiance 2.7.0 usando la receta `*-bf16.recipe` correspondiente, y se verifico la reproducibilidad comparando dos conversiones que resultaron byte-identicas.

## Capacidades

- Superresolucion de imagenes: el modelo esta disenado para aumentar la resolucion de imagenes de entrada, segun la etiqueta `image-super-resolution` del repositorio.
- Integracion con API de edicion de imagenes: al estar empaquetado para Radiance, se sirve a traves del endpoint `/v1/images/edits`.
- Inferencia en BF16: los pesos se distribuyen en precision bfloat16, sin variantes cuantizadas en este repositorio.
- Generacion de texto: no disponible; no se documenta como capacidad del modelo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible mas alla de la propia tarea de superresolucion.

## Casos de uso

- Restauracion de imagenes de baja resolucion en pipelines de publicacion: el modelo puede aplicarse como etapa de upscaling antes de servir imagenes en una web o aplicacion, usando el endpoint `/v1/images/edits` de Radiance para procesar lotes de forma programatica.
- Mejora de material grafico heredado: digitalizacion de archivos fotograficos o escaneos con resolucion insuficiente, aplicando el upscaler para obtener versiones ampliadas antes de su archivo o exhibicion.
- Preprocesado para modelos generativos: aumentar la resolucion de imagenes de referencia antes de pasarlas a un pipeline de generacion o edicion, de modo que el modelo posterior reciba una entrada de mayor calidad.
- Automatizacion en servidores de imagenes: despliegue del contenedor `.rad` en una instancia con Radiance para ofrecer upscaling como servicio interno, sin necesidad de integrar bibliotecas de difusion o vision por separado.
- Prototipado rapido de productos de imagen: al estar la licencia MIT y el formato listo para servir, un equipo puede montar un endpoint de superresolucion en pocas horas para validar un producto antes de invertir en infraestructura propia.
- Procesamiento por lotes en investigacion: uso del modelo como baseline de superresolucion en experimentos que comparan tecnicas de upscaling, aprovechando que los pesos son reproducibles y verificables por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El archivo BF16 ocupa 8,1 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas la memoria adicional para activaciones y buffers de imagen.
- GPU recomendadas: no disponible. Por el tamano del archivo, una GPU con 16 GB o mas de VRAM (por ejemplo, RTX 4090, A100 o H100) es un punto de partida razonable, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: probablemente en tarjetas con 16 GB o mas de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: Radiance 2.7.0 o superior, usando el contenedor `stilldeadcode/radiance:2.7.0` y el archivo `kandinsky-imagesr-2.0-bf16.rad`. No se documentan otras opciones de despliegue para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de superresolucion que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card solo documenta la conversion de formato; no describe el comportamiento, la calidad ni los sesgos del modelo base.
- No hay informacion sobre sesgos conocidos ni sobre el dominio de imagenes para el que el modelo fue entrenado.
- Riesgo de alucinacion: en modelos de superresolucion, el modelo puede inventar detalles plausibles al ampliar imagenes; no se documenta el grado en que esto ocurre.
- Limitaciones de contexto o idioma: no aplicables al ser un modelo de imagen, pero no se dispone de datos sobre resoluciones de entrada y salida soportadas.
- Licencia MIT: permite uso comercial y modificacion, pero esta conversion no otorga derechos adicionales sobre los pesos originales; los derechos pertenecen a los autores de Kandinsky-ImageSR-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- El formato `.rad` es especifico de Radiance; fuera de ese servidor sera necesario reconvertir los pesos al formato original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/kandinsky-imagesr-2.0-radiance
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Radiance (repositorio del servidor): https://codeberg.org/StillDeadcode/radiance
