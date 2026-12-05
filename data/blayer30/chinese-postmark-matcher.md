# blayer30/chinese-postmark-matcher

## Resumen

Chinese postmark matcher es un modelo de extraccion de caracteristicas visuales especializado en matasellos chinos del periodo Qing y Republica temprana (1897-1917). Lo desarrolla blayer30 como fine-tune de Perception Encoder Core L/14 a 336 px de Meta FAIR, y resuelve un problema muy concreto: dada la fotografia de un matasellos, encontrar las estrias de referencia mas parecidas en la biblioteca estandar de Stephen Yen (嚴平西), devolviendo las oficinas de correos candidatas ordenadas por similitud junto con nombre de estria, fecha y pagina del libro de referencia.

Tecnicamente es un ViT de 317 millones de parametros del que se han ajustado los ultimos 4 bloques transformer, el attention pool y la cabeza (64M de parametros). La salida es un vector unitario de 1024 dimensiones pensado para busqueda por similitud coseno sobre un indice de 5.544 estrias. El modelo no lee caracteres ni fechas: solo mide parecido visual, y no localiza matasellos dentro de una foto completa, por lo que hay que recortar primero.

Es relevante porque aplica un encoder visual de proposito general a un dominio de nicho (filatelia historica china) con un conjunto de entrenamiento curado manualmente, y porque su model card documenta de forma inusualmente honesta los resultados de evaluacion, incluido el solapamiento entre entrenamiento y test del release final. La licencia Apache-2.0 y el formato safetensors facilitan su reutilizacion, aunque el indice de referencia depende de materiales de terceros que no se redistribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (Perception Encoder Core L/14, patch 14, 336 px) con attention pool y cabeza de proyeccion |
| Parametros totales | 317.152.256 |
| Parametros activos | no disponible (no es MoE) |
| Parametros ajustados | 64M (ultimos 4 bloques, attention pool y cabeza) |
| Longitud de contexto | no aplica (modelo de vision; entrada 336x336 px) |
| Dimension del embedding | 1024 (vector unitario) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; el indice se distribuye en fp16) |
| Idiomas soportados | zh, en (etiquetas de oficina y metadatos; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria timm) |
| Modelo base | facebook/PE-Core-L14-336 |
| Tamano del repo | 1,3 GB |
| Indice de referencia | library/vectors.npy (5.544 x 1024, fp16) y library/strikes.jsonl |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de Perception Encoder Core L/14 de Meta FAIR, un ViT con parches de 14 px y resolucion de entrada 336x336. El fine-tune congela la mayor parte de la red y ajusta los ultimos 4 bloques transformer, el attention pool y la cabeza de proyeccion, un total de 64M de los 317M de parametros. La salida es un embedding de 1024 dimensiones normalizado a norma unitaria, de modo que la similitud entre matasellos se calcula con producto escalar o distancia coseno. El preprocesado es parte del contrato del modelo: escala de grises, estiramiento de contraste (autocontrast), redimensionado a 336x336 y normalizacion con media y desviacion tipica de 0,5.

El entrenamiento usa la biblioteca de estrias estandar de Stephen Yen: dibujos a mano (摹绘) de cada estria, primeros planos de estrias reales (实寄) y recortes de sobres (实寄封), etiquetados por oficina y tipo de estria, hasta 5.544 estrias. Las estrias reales se aumentaron para simular desgaste sobre papel (color de tinta, desvanecimiento, desenfoque, estrias parciales). Las etiquetas siguen los pies de foto de Yen, y las oficinas de sus volumenes en ingles (principalmente las de Manchuria) conservan la denominacion inglesa. No se documenta el uso de RLHF, DPO ni datos de texto; es un entrenamiento puramente contrastivo o de similitud visual segun el objetivo de retrieval implicito en el pipeline.

## Capacidades

- Extraccion de caracteristicas visuales: genera un embedding de 1024 dimensiones por imagen de matasellos.
- Retrieval por similitud: ordena las 5.544 estrias del indice por cercania al embedding de consulta.
- Identificacion de oficina candidata: devuelve las oficinas de correos mas probables con su puntuacion de similitud.
- Metadatos asociados: cada resultado incluye nombre de estria, fecha, tipo, libro de Yen y pagina de referencia.
- Robustez parcial a desgaste: entrenado con aumentos que simulan tintas desvaidas, desenfoque y estrias parciales.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No procesa texto: no lee caracteres, fechas ni leyendas del matasellos.
- No localiza matasellos en una foto completa: requiere recorte previo.
- Capacidades multilingues limitadas a metadatos en chino e ingles; el modelo en si es visual.

## Casos de uso

- Catalogacion de colecciones filatelicas: dado un recorte de matasellos, el modelo devuelve las estrias de referencia mas parecidas con libro y pagina, lo que acelera la identificacion manual frente a la consulta pagina a pagina de los volumenes de Yen.
- Tasacion y peritaje en subastas: un perito puede usar el ranking de oficinas candidatas como punto de partida para verificar la autenticidad y procedencia de un lote antes de catalogarlo.
- Digitalizacion de archivos postales: en un proceso de escaneo masivo de sobres historicos, el modelo permite agrupar recortes por oficina de origen y construir indices navegables por similitud.
- Investigacion de historia postal: permite cuantificar la presencia de estrias de una oficina o periodo (1897-1917) en un corpus de imagenes y estudiar la evolucion de los cuños.
- Herramienta de apoyo en pipelines mixtos: combinado con un modelo vision-lenguaje que lea los caracteres, el modelo aporta candidatos visuales cuando el texto esta borroso o incompleto; la model card documenta que ambos aciertan estrias distintas y funcionan mejor juntos.
- Control de calidad de catalogos: comparar estrias de un catalogo nuevo contra la biblioteca de referencia para detectar duplicados o asignaciones de oficina erroneas.
- Deteccion de falsificaciones por comparacion: una estria sospechosa que no se parece a ninguna de la biblioteca estandar de su oficina declarada puede senalar una pieza dudosa, siempre con verificacion humana posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card. La evaluacion principal usa 433 estrias reales reservadas (aproximadamente el 20% de las estrias reales de oficinas con al menos dos estrias), eliminando del indice toda estria de la misma oficina y fecha durante la puntuacion:

| Metrica (estrias reales reservadas) | Oficina correcta en primera posicion | En top 5 | En top 10 |
|---|---|---|---|
| Este modelo | 54% | 71% | 74% |

Advertencia del autor: los pesos publicados se reentrenaron con las 5.544 estrias, incluidas esas 433, por lo que re-puntuarlas con los pesos liberados da un 62% en primera posicion y no constituye una prueba justa.

Comparacion con un modelo vision-lenguaje general (Claude Sonnet) sobre los mismos recortes (420 estrias con etiquetas en chino):

| Escenario | Oficina correcta en primera posicion |
|---|---|
| Este modelo | 54% (evaluacion reservada) |
| Claude Sonnet | 67% |
| Claude Sonnet con las 6 oficinas mas cercanas de este modelo como pistas | 76% (cifra algo inflada por el solapamiento de entrenamiento) |

Sobres completos de subasta (25 lotes reales, oficina tomada de la descripcion del lote, fuera del entrenamiento), con deteccion automatica de contornos por OpenCV y hasta 3 recortes por sobre:

| Pipeline | Oficina etiquetada entre las listadas | Oficinas listadas por sobre |
|---|---|---|
| Recortes OpenCV + este modelo (mejor oficina por recorte) | 28% | 2,5 |
| Claude Sonnet leyendo las fotos solo | 60% | 2,1 |
| Claude Sonnet + recortes y oficinas candidatas de este modelo | 56% | 2,2 |

El autor senala que la muestra de 25 sobres tiene un margen de error de unos 10 puntos y que la mayor parte de la perdida en sobres completos proviene de localizar y recortar el matasellos, no de la comparacion en si.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 1,3 GB de pesos; en fp16 unos 0,65 GB. Con activaciones y margen de trabajo, menos de 3 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM. Una RTX 3060, RTX 4060 o superior es suficiente; A100 o H100 no aportan ventaja practica para una sola imagen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 20xx, 30xx, 40xx) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la libreria oficial es timm con PyTorch; tambien es viable exportar a ONNX o TorchScript. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Indice de referencia: vectors.npy ocupa 5.544 x 1024 en fp16, aproximadamente 11 MB; la busqueda por similitud coseno sobre ese tamano es trivial y no requiere FAISS, aunque puede usarse.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para una sola imagen en GPU consumer se espera latencia de decenas de milisegundos, pero es una estimacion no documentada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chinese postmark matcher (blayer30) | 317M (64M ajustados) | ViT de retrieval | 336x336 px, embedding 1024-d | 54% primera posicion en estrias reservadas | Apache-2.0 | Hugging Face (repo de 1,3 GB) |
| facebook/PE-Core-L14-336 (modelo base) | 317M | ViT de proposito general | 336x336 px | No especializado en matasellos; sin fine-tune no indexa la biblioteca de Yen | Apache-2.0 | Hugging Face |
| Claude Sonnet (referencia de la model card) | no disponible | Modelo vision-lenguaje propietario | no disponible | 67% primera posicion en los mismos recortes; 60% en sobres completos | Propietaria | API de Anthropic |

No se dispone de otros modelos publicos especializados en matasellos chinos con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura cerrada: solo reconoce oficinas y tipos de estria presentes en la biblioteca de Yen (Qing imperial y Republica temprana, 1897-1917). Matasellos posteriores, correos locales o oficinas extranjeras se asignaran a la estria mas parecida aunque no correspondan.
- Similitud, no certeza: los resultados son candidatos que deben verificarse contra la estria de referencia; el propio autor lo indica.
- No lee texto: no interpreta caracteres, fechas ni leyendas; solo compara apariencia visual.
- No localiza matasellos: requiere recorte previo del matasellos; el rendimiento en sobres completos con deteccion automatica cae al 28%, muy por debajo de un modelo vision-lenguaje.
- Sensibilidad a condiciones de captura: entrenado con escaneos y dibujos de Yen; fotos de movil, reflejos o tonos muy alterados reducen la precision.
- Sesgo de dominio: la biblioteca esta sesgada hacia las colecciones y seleccion editorial de Yen, y las oficinas de Manchuria conservan denominaciones en ingles de sus volumenes.
- Inflacion de metricas en el release: los pesos publicados incluyen en entrenamiento las 433 estrias de evaluacion; el 62% reportado al re-puntuar no es una medida valida de generalizacion.
- Dependencia de materiales de terceros: las imagenes de referencia no se redistribuyen y los derechos pertenecen a sus titulares; el usuario debe obtenerlas por su cuenta en la web de John Bull Stamp Auctions.
- Licencia: los pesos son Apache-2.0, pero el uso comercial debe respetar los derechos sobre las imagenes de referencia y sobre las obras de Yen, que no cubre la licencia del modelo.
- Madurez: repositorio con cero descargas y cero likes en el momento de la consulta; sin comunidad ni mantenimiento documentado.
- Riesgo de alucinacion en sentido estricto bajo (no genera texto), pero riesgo alto de asignacion erronea cuando la estria consultada no esta en la biblioteca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blayer30/chinese-postmark-matcher
- Modelo base Perception Encoder Core L/14 336: https://huggingface.co/facebook/PE-Core-L14-336
- Biblioteca de referencia de Stephen Yen, publicada por John Bull Stamp Auctions: https://jbull.com/en/content/yens-philatelic-corner
