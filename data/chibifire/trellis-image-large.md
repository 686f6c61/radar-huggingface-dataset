# chibifire/TRELLIS-image-large

## Resumen

TRELLIS-image-large es un modelo generativo de imagen a 3D desarrollado originalmente por Microsoft Research y distribuido en este repositorio como espejo (mirror) por el usuario chibifire. Su funcion es convertir una unica imagen RGB en un activo 3D completo, produciendo simultaneamente representaciones de Gaussianas 3D, campos de radiancia y mallas poligonales. El modelo se apoya en el paper "Structured 3D Latents for Scalable and Versatile 3D Generation" (arXiv:2412.01506) y en el repositorio oficial Microsoft/TRELLIS.

La arquitectura combina dos transformadores de flujo (flow transformers): uno que predice la estructura dispersa (sparse structure) del activo 3D y otro que genera el latente estructurado (structured latent) a partir de esa estructura. A estos se suman encoders y decoders especificos que traducen el latente a las distintas representaciones de salida. El repositorio ocupa 3,3 GB e incluye los checkpoints y sus ficheros de configuracion, ademas de la configuracion del pipeline.

Es relevante para desarrolladores que necesitan generar activos 3D a partir de una sola fotografia sin depender de servicios propietarios: la licencia MIT permite uso comercial y la integracion con el codigo de TRELLIS facilita el despliegue local. No obstante, se trata de un espejo no oficial, por lo que conviene verificar la procedencia de los pesos antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow transformers (sparse structure + structured latent) con encoders y decoders; representacion de salida en Gaussianas 3D, campos de radiancia y mallas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene checkpoints con sus configs; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

TRELLIS emplea un esquema de generacion en dos etapas. La primera etapa, un flow transformer sobre estructura dispersa, predice la geometria gruesa del objeto en forma de representacion dispersa (voxeles o puntos activos). La segunda etapa, un flow transformer sobre latentes estructurados, genera un latente denso condicionado por esa estructura, que posteriormente los decoders traducen a Gaussianas 3D, campos de radiancia o mallas. Este diseno desacopla la prediccion de la topologia de la sintesis de apariencia, lo que permite escalar la generacion a activos de alta resolucion.

La model card del espejo no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en generacion 3D). Para esos datos debe consultarse el paper original. La innovacion principal documentada es el uso de latentes 3D estructurados, que unifican distintas representaciones de salida bajo un mismo espacio latente y permiten generar Gaussianas, radiancia y malla desde el mismo modelo.

## Capacidades

- Generacion de activos 3D a partir de una unica imagen de entrada (image-to-3D).
- Produccion de tres representaciones de salida: Gaussianas 3D, campos de radiancia (radiance fields) y mallas poligonales.
- Generacion de estructura dispersa y latente estructurado mediante flow matching.
- Condicionamiento por imagen: la geometria y la apariencia del activo generado derivan de la imagen de entrada.
- Integracion con el pipeline de TRELLIS para carga de checkpoints y ejecucion.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues no aplicables; la etiqueta "en" de la model card no implica procesamiento de texto.

## Casos de uso

- Prototipado rapido de activos 3D para videojuegos: a partir de un concept art o una fotografia se obtiene una malla que puede importarse en Blender o en un motor como Unity para evaluar escala y silueta antes de modelar en detalle.
- Comercio electronico: generar modelos 3D de productos a partir de fotografias de catalogo para visores web o configuradores interactivos, reduciendo el coste frente al escaneo fotogrametrico.
- Realidad aumentada: producir mallas y campos de radiancia de objetos cotidianos para superponerlos en escenas AR, aprovechando que el modelo genera geometria y apariencia en una sola pasada.
- Investigacion en vision 3D: servir como baseline reproducible para comparar metodos de generacion 3D, ya que el codigo y los pesos son abiertos y la licencia MIT no restringe el uso academico.
- Generacion de assets para escenarios sinteticos: crear objetos 3D variados para entrenar detectores o segmentadores, usando la imagen como control de la categoria y la forma.
- Visualizacion arquitectonica y de interiores: reconstruir muebles u objetos decorativos a partir de una foto para poblar escenas 3D preliminares.
- Postproduccion de VFX: obtener una malla base de un objeto filmado para integrarlo en una escena CGI, con la posibilidad de elegir la representacion de salida segun el pipeline posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas (FID, CLIP-score, Chamfer distance u otras) ni comparaciones numericas con modelos alternativos. Para datos de evaluacion debe consultarse el paper arXiv:2412.01506.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 3,3 GB, lo que da una cota inferior del espacio en disco necesario, pero no de la VRAM requerida durante la inferencia.
- GPU recomendadas: no disponible. El paper y el repositorio oficial de TRELLIS son la fuente adecuada para consultar los requisitos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el modelo se ejecuta con el codigo de Microsoft/TRELLIS (https://github.com/Microsoft/TRELLIS). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS-image-large (este repo) | no disponible | no aplica | imagen a 3D (Gaussianas, radiancia, malla) | MIT | Hugging Face (espejo) y codigo en GitHub |
| Alternativas de image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Para una comparativa rigurosa conviene revisar el estado del arte en el paper de TRELLIS y en benchmarks publicos de generacion 3D.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio es chibifire, no Microsoft. Conviene verificar la integridad de los pesos frente al repositorio upstream antes de usarlos en produccion.
- Solo acepta una imagen como condicionamiento; la calidad del activo 3D depende fuertemente de la vista y la iluminacion de esa imagen.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso.
- La etiqueta de idioma "en" no implica capacidades multilingues reales, ya que el modelo no opera sobre texto.
- Riesgo de artefactos geometricos en objetos con oclusiones severas, materiales transparentes o superficies muy finas, algo habitual en generacion 3D monocular.
- No se documentan sesgos especificos, pero al entrenarse con datasets de objetos 3D puede reproducir sesgos de las categorias y estilos sobrerrepresentados.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright y verificar los terminos del paper y del codigo upstream.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento para produccion requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chibifire/TRELLIS-image-large
- Paper: https://huggingface.co/papers/2412.01506
- Codigo upstream: https://github.com/Microsoft/TRELLIS
- Pagina del proyecto: https://trellis3d.github.io/
- Licencia MIT: https://opensource.org/license/mit
