# inviolus/VoxHOD

## Resumen

VoxHOD es un detector de personas disenado especificamente para imagenes aereas captadas por drones, con un enfoque extremo en la eficiencia: el modelo principal tiene solo 136.547 parametros y ocupa 197 KB en formato TensorFlow Lite int8, mientras que la variante nano reduce esto a 37.363 parametros y 75 KB. Lo desarrolla inviolus, el mismo autor del proyecto InviolusOCR, y esta pensado para ejecutarse en microcontroladores de la clase ESP32-S3, lo que lo situa en el ambito del TinyML aplicado a busqueda y rescate.

El modelo recibe teselas RGB de 160x160 pixeles procedentes de una camara orientada hacia abajo y produce un mapa de calor de 40x40 que marca los centros de las personas detectadas, junto con las dimensiones de las cajas delimitadoras. La arquitectura es de tipo CenterNet ancla-libre, con un backbone depthwise-separable y una FPN ligera, disenada para cuantizarse limpiamente a int8 y ejecutarse en TFLite Micro.

Su relevancia actual reside en la combinacion de un caso de uso critico (busqueda y rescate con drones) con unas restricciones de hardware extremas: el modelo ha sido verificado en una placa ESP32-P4 real, con latencias de 155 a 336 ms por tesela segun la variante, lo que demuestra que la deteccion de personas en vuelo es viable en hardware de bajo coste y bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet ancla-libre, backbone depthwise-separable con FPN ligera (stride 16 a 4) |
| Parametros totales | 136.547 (v3); 37.363 (nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 160x160 RGB) |
| Tipos de cuantizacion | int8 completa (QAT); archivos TFLite int8 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TensorFlow Lite (.tflite), Keras (.keras, .h5) |

## Arquitectura y entrenamiento

VoxHOD sigue el paradigma CenterNet ancla-libre, similar en espiritu a PP-PicoDet. La entrada es una tesela RGB de 160x160 normalizada a [-1, 1]. El backbone depthwise-separable reduce la resolucion hasta stride 16 y una FPN ligera la recupera hasta stride 4, produciendo una salida de 40x40x3: el canal 0 es el mapa de calor de centros de persona (sigmoide), y los canales 1 y 2 codifican log(ancho) y log(alto) de la caja en celdas de la rejilla. El modelo emplea unicamente Conv2D, DepthwiseConv2D, batch norm, ReLU, Add y upsampling nearest, operaciones todas que cuantizan limpiamente y estan presentes en TFLite Micro. Las detecciones se extraen como maximos locales del mapa de calor (max-pool 3x3) por encima de un umbral. Las variantes heat-only eliminan los canales de tamano y emiten solo un mapa de calor de 40x40x1.

El entrenamiento se realiza desde cero sobre el conjunto HERIDAL (CC BY 3.0), con 1391 imagenes de entrenamiento, 155 de validacion y 101 de test, fotografias aereas de 4000x3000 de personas en terreno croata. Las teselas se cortan a 320, 480 y 640 px y se redimensionan a 160 para imitar distintas alturas de vuelo; el entrenamiento combina teselas centradas en personas, teselas aleatorias mayoritariamente vacias y teselas CopyPaste con personas pegadas sobre otros fondos. La validacion y el test cubren cada foto con una rejilla regular de recortes de 640 px (5.425 teselas de validacion con 317 personas y 3.507 de test con 372 personas). La perdida es focal sobre el mapa de calor mas 0,1 x L1 sobre el logaritmo del tamano en los centros. La aumentacion incluye volteos y giros de 90 grados, color, contraste, neblina, desenfoque y ruido de sensor. El entrenamiento es en flotante con decaimiento coseno del learning rate, seguido de entrenamiento consciente de cuantizacion (QAT). El proyecto incluye ademas recetas de poda (prune a 70% de ancho con reentrenamiento), destilacion por ensemble de tres modelos (HSD) y Model Soup.

## Capacidades

- Deteccion de personas en imagenes aereas cenitales, con salida de mapa de calor de centros y cajas delimitadoras.
- Entrada fija de tesela RGB de 160x160, pensada para recortes de camara downward-looking de dron.
- Deteccion ancla-libre con extraccion de maximos locales y umbral configurable.
- Variantes heat-only que emiten unicamente el mapa de calor, sin regresion de tamano de caja.
- Cuantizacion int8 completa apta para microcontroladores (ESP32-S3, ESP32-P4) mediante TFLite Micro.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de deteccion.
- No lee texto: el OCR se delega al modelo hermano InviolusOCR.

## Casos de uso

- Busqueda y rescate con drones: el modelo procesa teselas de 160x160 en tiempo real a bordo de un ESP32-P4 y marca las zonas con posibles personas para que el dron las senale a un operador o las revise a mayor resolucion. Es su caso de uso principal y el unico medido hasta la fecha.
- Vigilancia de areas remotas: integrado en un dron de bajo coste, permite detectar personas en terreno abierto sin necesidad de transmitir video a una estacion base, reduciendo el ancho de banda necesario.
- Deteccion en el borde (edge) con microcontroladores: con 197 KB en int8, cabe en la memoria flash y RAM de un ESP32-S3, lo que permite desplegar deteccion de personas en dispositivos de menos de 10 euros.
- Triaje de imagenes aereas post-catastrofe: procesar lotes de fotografias cenitales para priorizar las teselas con personas detectadas antes de que un analista humano las revise.
- Monitorizacion de multitudes en espacios abiertos desde camara cenital: el modelo detecta centros de persona y puede alimentar un conteo aproximado por tesela.
- Investigacion en TinyML: sirve como referencia reproducible para estudiar cuantizacion int8, poda, destilacion por ensemble y Model Soup en tareas de deteccion con restricciones extremas de parametros.
- Prototipado de sistemas de alerta en interiores o recintos: aunque entrenado en exterior, su backbone generico permite fine-tuning sobre otros dominios cenitales con pocos datos.

## Benchmarks y rendimiento

La model card describe la metodologia de evaluacion (recall priorizado sobre precision, deteccion valida si el centro cae dentro de la caja crecida una celda de rejilla, cada persona contada una vez) y menciona que el modelo esta medido sobre el test set de HERIDAL, con comprobaciones externas en un clip de WiSARD y en 4.000 teselas vacias de NOMAD de otra camara. Sin embargo, la informacion proporcionada se corta antes de exponer las cifras concretas de recall y precision, por lo que no se pueden presentar valores numericos de benchmarks.

Los unicos datos de rendimiento disponibles son los de latencia y memoria en la placa ESP32-P4 (rev v1.3) para las variantes heat-only:

| Variante | Latencia | Arena de memoria |
|---|---|---|
| FN_HSD (heat-only nano) | 155,1 ms/tesela | 211,9 KB |
| FV_HSD (heat-only v4) | 335,7 ms/tesela | 323,4 KB |

No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval, GSM8K ni de recall/precision sobre HERIDAL.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo esta pensado para ejecutarse en microcontroladores. En GPU, el modelo completo int8 ocupa 197 KB (v3) o 75 KB (nano), por lo que cabe en cualquier GPU con holgura.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en microcontroladores. Para entrenamiento o evaluacion por lotes es suficiente una GPU consumer moderna.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Microcontroladores verificados: ESP32-S3 (clase de destino) y ESP32-P4 (rev v1.3), con latencias de 155,1 a 335,7 ms por tesela en las variantes heat-only.
- Opciones de despliegue: TensorFlow Lite y TFLite Micro (destino principal), Keras para entrenamiento y exportacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 155,1 ms/tesela (FN_HSD) y 335,7 ms/tesela (FV_HSD) en ESP32-P4. El resto de variantes no tiene cifras de latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxHOD (v3) | 136.547 | 160x160 RGB | TFLite int8 | CC BY 4.0 | Hugging Face |
| VoxHOD nano | 37.363 | 160x160 RGB | TFLite int8 | CC BY 4.0 | Hugging Face |
| VoxScout | no disponible | no disponible | no disponible | no disponible | GitHub (proyecto separado del mismo autor, basado en EfficientNet-B0) |
| InviolusOCR | no disponible | no disponible | no disponible | no disponible | GitHub (modelo hermano de OCR de lineas, no comparable en tarea) |

No se dispone en la informacion proporcionada de datos de parametros, contexto ni rendimiento de otros detectores de personas aereos comparables, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Entrenado y medido unicamente sobre HERIDAL (terreno croata); el propio autor lo describe como un detector de uso general para imagenes aereas, pero la generalizacion a otros entornos esta poco validada (solo un clip de WiSARD y 4.000 teselas vacias de NOMAD como comprobaciones externas).
- No ha sido probado en vuelo real: todas las mediciones son en banco sobre ESP32-P4.
- Entrada fija de 160x160: las personas ocupan aproximadamente 10 a 28 px de alto en la tesela, por lo que a mayor altura de vuelo o menor resolucion la deteccion puede degradarse.
- Modelo puramente visual: no procesa texto ni lenguaje, no soporta tool calling ni agentes.
- Riesgo de falsos positivos y negativos inherente a la deteccion con modelos de muy baja capacidad; la model card prioriza recall sobre precision, lo que implica una tasa de falsas alarmas potencialmente alta.
- Sesgos conocidos: no se documentan sesgos demograficos ni de otro tipo en la informacion disponible; el entrenamiento sobre un unico dataset geografico puede introducir sesgo de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene verificar los terminos de los datasets de entrenamiento (HERIDAL es CC BY 3.0) y de las comprobaciones externas.
- El repositorio de Hugging Face figura con 0,0 GB de tamano, lo que sugiere que los pesos pueden no estar alojados directamente o que el tamano reportado no refleja los archivos.
- Las etiquetas de la model card no mencionan etiquetas think ni modos de razonamiento; no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/VoxHOD
- Repositorio del proyecto hermano InviolusOCR: https://github.com/ErdemWilkinson/InviolusOCR
- Proyecto hermano VoxScout (EfficientNet-B0): https://github.com/ErdemWilkinson/VoxScout
- Dataset HERIDAL: https://zenodo.org/records/5662351
