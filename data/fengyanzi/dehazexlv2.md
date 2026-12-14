# fengyanzi/Dehazexlv2

## Resumen

DehazeXLv2 es un modelo de vision por computador especializado en eliminacion de niebla y nubes en imagenes de teledeteccion (remote sensing). Lo desarrolla el usuario fengyanzi y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red convolucional de imagen a imagen que toma una imagen RGB afectada por niebla o nubosidad y devuelve una version restaurada. Resuelve un problema concreto del procesado de imagenes satelitales y aereas, donde la presencia de nubes y neblina degrada la calidad de los datos y complica tareas posteriores de segmentacion, deteccion o analisis de cambios.

El modelo es de tamano reducido: 36,20 millones de parametros y aproximadamente 145 MB en pesos. Se distribuye como un unico fichero `.pth` de PyTorch acompanado de un fichero de configuracion YAML obligatorio (`dehazexlv2_default.yaml`). La arquitectura declarada en la model card es una red con canales 80, 128, 256 y 512, y un esquema de procesamiento por teselas con halo de 256/32, lo que permite aplicar el modelo a imagenes de gran tamano dividiendolas en parches.

Su relevancia es acotada pero practica: es un modelo pequeno, ligero y de licencia permisiva que puede ejecutarse en CPU o en una sola GPU, orientado a pipelines de preprocesado de imagenes de satelite. No hay informacion publicada sobre datos de entrenamiento, benchmarks ni comparativas, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de imagen a imagen (canales 80, 128, 256, 512; procesamiento por teselas con halo 256/32) |
| Parametros totales | 36,20 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); configuracion en YAML |

## Arquitectura y entrenamiento

La model card describe una red de restauracion de imagen con cuatro niveles de canales (80, 128, 256 y 512) y un esquema de inferencia por teselas con halo de 256 y 32 pixeles. Este diseno es habitual en modelos de eliminacion de niebla y restauracion de imagenes de alta resolucion: la imagen se divide en parches solapados, cada parche se procesa y los resultados se recombinan, lo que permite aplicar el modelo a escenas satelitales de gran tamano sin cargar la imagen completa en memoria. La entrada es RGB con pixeles normalizados al rango `[0, 1]`.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino (RLHF, DPO u otras) ni innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa. El fichero de pesos contiene unicamente los parametros del modelo, sin estado del optimizador ni metadatos de entrenamiento. La configuracion `dehazexlv2_default.yaml` es obligatoria y debe acompanar a los pesos, ya que la red se construye a partir de los valores declarados en ella.

## Capacidades

- Restauracion de imagenes RGB afectadas por niebla y nubosidad, con salida de imagen a imagen.
- Especializacion en imagenes de teledeteccion (satelite y aerea), segun la descripcion del autor.
- Procesamiento por teselas con halo, lo que permite tratar imagenes de alta resolucion por fragmentos.
- Seleccion automatica de dispositivo: CPU si no hay GPU, una GPU si hay una disponible y reparto de imagenes entre varias GPU cuando existen varias.
- Soporte de entrada RGB con normalizacion a `[0, 1]`.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision multimodal ni capacidades de agente: es exclusivamente un modelo de restauracion de imagen.

## Casos de uso

- Preprocesado de imagenes satelitales: eliminar la neblina de escenas Sentinel-2 o Landsat antes de aplicar algoritmos de segmentacion o clasificacion de cubierta terrestre, mejorando la relacion senal-ruido de los datos de entrada.
- Deteccion de cambios: limpiar pares de imagenes de la misma zona tomadas en fechas distintas para que las diferencias detectadas correspondan a cambios reales y no a variaciones de nubosidad.
- Monitorizacion agricola: restaurar imagenes aereas de parcelas para estimar indices de vegetacion (NDVI, por ejemplo) con menos interferencia atmosferica.
- Analisis de infraestructuras: mejorar imagenes de satelite de carreteras, puentes o tendidos electricos antes de pasarlas a modelos de deteccion de objetos.
- Generacion de mosaicos: integrar el modelo en un pipeline que procese teselas de forma paralela en varias GPU para construir mosaicos limpios de grandes extensiones.
- Investigacion en vision por computador: usar el modelo como componente de restauracion en experimentos de superresolucion, segmentacion o deteccion sobre imagenes de teledeteccion.
- Despliegue en entornos sin GPU: al ser un modelo de 36,20 M de parametros, puede ejecutarse en CPU para procesar lotes pequenos de imagenes en servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 36,20 M de parametros y pesos de aproximadamente 145 MB en precision de 32 bits, la huella en memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo esta disenado para funcionar en CPU cuando no hay GPU disponible.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta consumer reciente (RTX 3060, RTX 4060, RTX 4090, entre otras), aunque no se especifican requisitos minimos.
- Opciones de despliegue: inferencia nativa en PyTorch mediante la clase `DehazeXL` del paquete `dehazexlv2`; soporte de multiples GPU para procesar varias imagenes en paralelo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas genericas de la misma categoria (restauracion de imagen y eliminacion de niebla), marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DehazeXLv2 | 36,20 M | Imagen RGB, teselas 256/32 | Apache 2.0 | Hugging Face |
| Alternativas de eliminacion de niebla (genericas) | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo, pero al entrenarse presumiblemente con imagenes de teledeteccion, su comportamiento fuera de ese dominio (fotografia cotidiana, imagenes medicas, etc.) es incierto.
- Riesgo de alucinacion: como todo modelo generativo de imagen a imagen, puede introducir texturas o detalles inexistentes al restaurar zonas muy degradadas; no se documenta ninguna evaluacion al respecto.
- La configuracion YAML es obligatoria y debe coincidir con los pesos; usar una configuracion distinta puede producir errores o resultados incorrectos.
- El fichero de pesos no incluye estado del optimizador ni metadatos de entrenamiento, lo que limita la reproducibilidad y el ajuste fino a partir del checkpoint.
- No se especifican los idiomas ni la procedencia de los datos de entrenamiento; las etiquetas zh/en de la model card no implican capacidades linguisticas, ya que el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el origen de los datos de entrenamiento, lo que puede ser relevante para auditorias de cumplimiento.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.
- No se documentan limites de resolucion de entrada, comportamiento con imagenes no RGB ni rendimiento en escenas nocturnas o con niebla densa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fengyanzi/Dehazexlv2
