# justin-guth-sima/lightglue-superpoint-1024-w16a16

## Resumen

LightGlue para SuperPoint (1024 x 1024, W16A16) es un paquete de inferencia del emparejador de caracteristicas LightGlue, compilado para la unidad MLA de SiMa.ai Modalix por el autor justin-guth-sima. No es un modelo de lenguaje: es un modulo de vision por computador que, dadas las codificaciones de puntos clave y descriptores de dos imagenes (1024 puntos por lado), devuelve la matriz de asignacion [1024, 1024] que relaciona correspondencias entre ambas.

Resuelve un problema concreto de localizacion visual: forma el emparejador del modo Navigate de una demo SuperPoint + LightGlue para Modalix, que situa fotografias capturadas por un dron sobre un mapa satelital. Su relevancia radica en que demuestra la ejecucion cuantizada a 16 bits en un acelerador de borde (edge) con una latencia mediana de 34,4 ms por llamada en el MLA, lo que lo hace util para sistemas de navegacion visual y registro geoespacial en plataformas con recursos limitados.

La arquitectura subyacente es el transformer de atencion cruzada de LightGlue para el extractor SuperPoint, exportado a ONNX a resolucion fija 1024 x 1024 y compilado con el compilador de modelos de SiMa.ai. El paquete incluye solo el emparejador; SuperPoint, cuyos pesos tienen terminos distintos, no forma parte del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGlue (transformer de atencion cruzada) para SuperPoint, exportado a ONNX a 1024 x 1024 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada fija de 1024 puntos clave por imagen) |
| Tipos de cuantizacion | W16A16 (pesos y activaciones a 16 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete compilado `.tar.gz` para SiMa.ai Modalix (`lightglue_superpoint_1024x1024_w16a16_mpk.tar.gz`, 49.761.504 bytes) |

## Arquitectura y entrenamiento

El paquete corresponde al emparejador LightGlue aplicado sobre descriptores SuperPoint de 256 valores y puntos clave normalizados segun la convencion de LightGlue. La entrada son, en este orden, la codificacion de puntos clave y descriptores de la primera imagen y, a continuacion, los de la segunda (1024 puntos clave cada una). La salida es la matriz de asignacion [1024, 1024]. Las posiciones que exceden el numero de puntos clave de una imagen se rellenan con descriptores cero en el centro de la imagen y no reciben correspondencias.

Los pesos originales proceden de LightGlue para SuperPoint del Computer Vision and Geometry Lab de ETH Zurich (repositorio cvg/LightGlue en el commit `5a650c4`, publicado en ETH-CVG/lightglue_superpoint, revision `5f5f626`). Se aplicaron cambios de grafo del proyecto sima-neat/models `lightglue_superpoint` (softmax en un solo eje y codificacion rotatoria plegada en los pesos de atencion), se exportaron a ONNX a 1024 x 1024 y se cuantizaron y compilaron con el compilador de modelos de SiMa.ai en W16A16, calibrando con 32 muestras compuestas por puntos clave SuperPoint de imagenes de COCO val2017 y deformaciones homograficas de estas con semilla fija. La validacion frente al ONNX en coma flotante sobre 8 muestras no vistas arroja una similitud coseno de la asignacion de 0,998 y conserva el 99,6 % de las correspondencias correctas del modelo en coma flotante.

## Capacidades

- Emparejamiento de puntos clave entre dos imagenes: 1024 puntos clave por imagen, descriptores SuperPoint de 256 valores.
- Salida directa como matriz de asignacion [1024, 1024] para derivar correspondencias uno-a-uno.
- Ejecucion en el acelerador MLA de SiMa.ai Modalix con cuantizacion W16A16.
- Manejo de imagenes con menos de 1024 puntos clave mediante relleno con descriptores cero (sin emparejamientos falsos asociados).
- Inferencia fija a 1024 x 1024; no admite resolucion variable.
- No soporta tool calling, agentes, razonamiento de multiples pasos ni capacidades multilingues.
- No incluye extraccion de caracteristicas (SuperPoint) en el paquete.

## Casos de uso

- Localizacion de fotografias de dron sobre imagen satelital: el emparejador establece correspondencias entre los puntos clave SuperPoint extraidos de la foto y del recorte del mapa satelital; la matriz de asignacion alimenta el calculo de la homografia o el posterior calculo de pose.
- Navegacion visual en plataformas de borde: con 34,4 ms medianos por llamada en el MLA de Modalix, cabe dentro de bucles de estimacion de pose a decenas de fotogramas por segundo siempre que la extraccion de caracteristicas ocurra en paralelo o en otro dispositivo.
- Registro de imagenes multiespectrales o multitemporales: emparejamiento de pares de imagenes con cambios de iluminacion o temporada, habitual en teledeteccion.
- Estimacion de movimiento y odometria visual: correspondencias entre fotogramas consecutivos de una camara aerea o embarcada para alimentar filtros de estado.
- Reconstruccion 3D y fotogrametria: generacion de correspondencias entre pares de vistas como etapa previa al ajuste de haces.
- Verificacion y control de calidad de alineamiento: deteccion automatica de fallos de registro al comprobar la coherencia de las correspondencias devueltas.
- Inspeccion aerea de infraestructura: localizacion de imagenes de drone dentro de ortofotos de referencia para georreferenciacion sin GNSS de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de fidelidad y latencia:

| Metrica | Valor |
|---|---|
| Latencia mediana en MLA de Modalix (pyneat 0.6.2) | 34,4 ms por llamada |
| Latencia incluyendo copias de tensores del host | ~39 ms |
| Similitud coseno de la asignacion frente al ONNX flotante (8 muestras retenidas) | 0,998 |
| Correspondencias correctas conservadas respecto al modelo flotante | 99,6 % |

## Requisitos de hardware

- Hardware objetivo: Modalix DevKit de SiMa.ai (acelerador MLA), con la libreria pyneat 0.6.2.
- Memoria: el paquete compilado ocupa 49.761.504 bytes; no se detalla el consumo de memoria en ejecucion.
- No hay datos publicados de ejecucion en GPU comerciales (A100, H100, RTX 4090) ni en GPU de consumo; el artefacto es un paquete compilado especifico para Modalix, no un modelo generico.
- Opciones de despliegue: carga mediante pyneat en Modalix. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia: 34,4 ms medianos por llamada en el MLA; ~39 ms contando las copias de tensores desde el host. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LightGlue para SuperPoint (este paquete, SiMa.ai Modalix) | Emparejador de puntos clave | 1024 x 1024 puntos clave | W16A16 | MLA de SiMa.ai Modalix | Apache-2.0 | Hugging Face (justin-guth-sima/lightglue-superpoint-1024-w16a16) |
| LightGlue para SuperPoint (ETH-CVG, pesos originales) | Emparejador de puntos clave | Resolucion configurable; pesos en coma flotante | Sin cuantizar | GPU/CPU genericas | Apache-2.0 | Hugging Face (ETH-CVG/lightglue_superpoint) |
| SuperPoint (extractor de caracteristicas) | Extractor de puntos clave y descriptores | Imagen completa | No disponible | GPU/CPU genericas | Terminos propios distintos de Apache-2.0 | Hugging Face / repositorios ETH-CVG |

Nota: el paquete SiMa.ai es un derivado compilado y cuantizado de los pesos de ETH-CVG; no se dispone de comparativas de exactitud frente a otras alternativas de emparejamiento como LoFTR o SuperGlue en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete contiene solo el emparejador; requiere extraer antes los puntos clave y descriptores con SuperPoint, que no se incluye y tiene terminos de licencia propios.
- Resolucion fija de 1024 x 1024 puntos clave por imagen: no admite numero variable de puntos clave ni imagenes con mas de 1024 caracteristicas sin descarte o solicitud previa al extractor.
- Artefacto especifico para el acelerador MLA de SiMa.ai Modalix: no es portable a GPU o CPU sin recompilar desde los pesos ETH-CVG.
- Las posiciones sobrantes se rellenan con descriptores cero en el centro de la imagen; si el extractor entrega puntos clave con normalizacion distinta a la de LightGlue, las correspondencias seran incorrectas.
- La cuantizacion W16A16 introduce una perdida medible frente al modelo flotante: similitud coseno 0,998 y 99,6 % de correspondencias correctas en las 8 muestras de validacion, sin datos de evaluacion a mayor escala.
- La calibracion se hizo con 32 muestras de COCO val2017 y deformaciones homograficas; puede degradarse en dominios muy distintos (imagenes termicas, nocturnas, satelitales de alta resolucion) no representados en la calibracion.
- No se publican sesgos, tasas de fallo por escena ni evaluaciones en condiciones de oclusion o cambios de escala extremos.
- Licencia Apache-2.0 para este derivado, con la advertencia de que los pesos de SuperPoint quedan fuera del paquete y bajo otros terminos.
- No se declaran idiomas soportados ni pipeline de Hugging Face; el repositorio no pesa nada visible (0,0 GB) y no tiene descargas ni likes registrados, por lo que su mantenimiento futuro no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin-guth-sima/lightglue-superpoint-1024-w16a16
- Pesos originales (ETH-CVG): https://huggingface.co/ETH-CVG/lightglue_superpoint
- Repositorio LightGlue (ETH Zurich CVG): https://github.com/cvg/LightGlue
- Proyecto sima-neat/models (referencia de cambios de grafo): no disponible (url no incluida en la informacion proporcionada)
