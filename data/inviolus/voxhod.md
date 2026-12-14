# inviolus/VoxHOD

## Resumen

VoxHOD es un detector de personas para imágenes aéreas de tamano extremadamente reducido, desarrollado por el usuario independiente inviolus. Su proposito es localizar personas en teselas de 160x160 pixeles procedentes de camaras orientadas hacia abajo, de modo que un dron pueda senalar zonas que merezcan una inspeccion mas cercana. Esta pensado para busqueda y rescate, y su principal singularidad es que cabe en un microcontrolador de la clase ESP32-S3: 136.547 parametros y un fichero TensorFlow Lite int8 de 197 KB en la variante v3, o 37.363 parametros y 75 KB en la variante nano.

La arquitectura es de tipo CenterNet, anchor-free, con backbone depthwise-separable hasta stride 16 y una pequena FPN que vuelve a stride 4. La salida es una rejilla de 40x40x3 con mapa de calor de centros de persona y canales de logaritmo de ancho y alto de caja. Existen tambien variantes "heat-only" con salida 40x40x1 que prescinden de los canales de tamano.

El modelo se entrena desde cero sobre el conjunto HERIDAL (fotos aereas de terreno croata con personas) y se ha medido en su test set, ademas de verificarse en una placa ESP32-P4. No se ha probado aun en vuelo. Es relevante para despliegues TinyML de bajo consumo donde no es viable ejecutar detectores convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet anchor-free con backbone depthwise-separable y FPN ligera |
| Parametros totales | 136.547 (v3); 37.363 (nano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 160x160 RGB) |
| Tipos de cuantizacion | int8 completo (TensorFlow Lite); entrenamiento float + QAT |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Keras (.keras/.h5) y TensorFlow Lite (.tflite) int8 |

## Arquitectura y entrenamiento

El modelo sigue el esquema CenterNet sin anclas, similar en espiritu a PP-PicoDet. La entrada es una tesela RGB de 160x160 normalizada a [-1, 1]. El backbone aplica convoluciones depthwise-separables hasta stride 16 y una FPN minima remonta hasta stride 4, produciendo una rejilla de 40x40. El canal 0 es el mapa de calor de centros de persona con activacion sigmoide; los canales 1 y 2 codifican log(ancho) y log(alto) de la caja en celdas de rejilla. Solo emplea Conv2D, DepthwiseConv2D, batch norm, ReLU, Add y upsampling nearest, operaciones que cuantizan limpiamente y existen en TFLite Micro. Las detecciones se obtienen como maximos locales del mapa de calor mediante max-pool 3x3 por encima de un umbral.

El entrenamiento usa HERIDAL (licencia CC BY 3.0), con 1.391 imagenes de train, 155 de validacion y 101 de test. Las teselas se cortan a 320, 480 y 640 px y se redimensionan a 160 para simular distintas alturas de vuelo; se combinan teselas centradas en personas, teselas aleatorias mayoritariamente vacias y teselas CopyPaste con personas pegadas sobre otros fondos. La validacion y el test cubren cada foto con una rejilla regular de recortes de 640 px (5.425 teselas de validacion con 317 personas y 3.507 de test con 372 personas); a esa escala una persona mide entre 10 y 28 px de alto. La funcion de perdida es focal sobre el mapa de calor mas 0,1 x L1 sobre el logaritmo del tamano en los centros. La aumentacion incluye volteos, giros de 90 grados, cambios de color y contraste, neblina, desenfoque y ruido de sensor. El calendario es entrenamiento en float con decaimiento coseno de la tasa de aprendizaje seguido de entrenamiento consciente de cuantizacion (QAT). Las variantes heat-only incorporan perdida balanceada de negativos, self-distillation con ensemble de tres modelos y Model Soup.

## Capacidades

- Deteccion de personas en imagenes aereas cenitales sobre teselas de 160x160 px.
- Localizacion mediante mapa de calor de centros y regresion de caja (ancho y alto en celdas de rejilla).
- Variantes heat-only que emiten solo el mapa de calor 40x40x1, sin regresion de tamano.
- Inferencia int8 en microcontroladores de la clase ESP32-S3 y ESP32-P4.
- Ejecucion en navegador mediante demo en Hugging Face Space sobre WASM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector visual puro.
- No lee texto; el OCR se delega a un modelo hermano separado (InviolusOCR).

## Casos de uso

- Busqueda y rescate con dron: el modelo procesa teselas de camara cenital y marca zonas con posibles personas para que el operador o un sistema de planificacion de ruta las priorice, gracias a su coste computacional minimo a bordo.
- Vigilancia perimetral en tiempo real sobre ESP32-S3: al ocupar 197 KB en int8, puede ejecutarse en el propio microcontrolador de la camara sin enviar video a un servidor.
- Deteccion en areas remotas sin conectividad: la inferencia local en un dispositivo de bajo consumo permite operar en zonas sin red, algo inviable con detectores de mayor tamano.
- Prefiltrado en pipelines de analisis de imagenes aereas: descarta teselas vacias antes de pasarlas a un modelo mayor como VoxScout basado en EfficientNet-B0, reduciendo coste de computo.
- Monitorizacion de aforo en espacios abiertos filmados desde dron: el mapa de calor de centros permite contar personas por tesela en escenas cenitales.
- Prototipado TinyML educativo o de investigacion: el repositorio incluye scripts de preparacion de datos, entrenamiento, QAT, poda, barrido de umbrales y comparacion de variantes, util para reproducir el pipeline completo.
- Demo interactiva en navegador: la Space en WASM permite evaluar el comportamiento del modelo sobre imagenes propias sin instalar nada.

## Benchmarks y rendimiento

La informacion proporcionada no incluye cifras de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un detector visual. Los datos de rendimiento disponibles son medidas de despliegue en placa ESP32-P4 (rev v1.3) para los ficheros heat-only:

| Variante | Latencia por tesela | Arena de memoria |
|---|---|---|
| FN_HSD | 155,1 ms | 211,9 KB |
| FV_HSD | 335,7 ms | 323,4 KB |

El autor indica que el modelo esta medido sobre el test set de HERIDAL y, como comprobaciones externas, sobre un clip de WiSARD y sobre 4.000 teselas vacias de NOMAD de otra camara, pero las metricas concretas de deteccion (AP, precision, recall) no se detallan en la informacion disponible. Tampoco se han publicado resultados de benchmarks en la informacion disponible para comparacion cuantitativa con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo int8 ocupa 197 KB (v3) o 75 KB (nano) en almacenamiento y requiere una arena de memoria de aproximadamente 212-323 KB en las variantes heat-only medidas en ESP32-P4.
- GPU recomendadas: no necesarias para inferencia; el entrenamiento se realizo presumiblemente en GPU de consumo, aunque no se especifica el hardware de entrenamiento.
- Cabe en microcontroladores de la clase ESP32-S3 y ESP32-P4; tambien en cualquier GPU de consumo (RTX 4090, etc.) o CPU, aunque el objetivo del diseno es el extremo opuesto.
- Opciones de despliegue: TensorFlow Lite (int8), TFLite Micro para microcontroladores, Keras para carga en float, y demo en navegador via WASM en Hugging Face Spaces.
- Latencia: 155,1 ms por tesela (FN_HSD) y 335,7 ms por tesela (FV_HSD) en ESP32-P4; no se proporcionan cifras de throughput en GPU.
- No se ha probado en vuelo segun la model card.

## Comparativa con modelos similares

La informacion disponible no incluye datos cuantitativos de modelos comparables de deteccion de personas aereas en TinyML. El propio autor menciona VoxScout, un hermano mayor basado en EfficientNet-B0, como proyecto separado, pero sin cifras comparativas en la informacion proporcionada.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxHOD v3 | 136.547 | 160x160 RGB | CC BY 4.0 | Hugging Face |
| VoxHOD nano | 37.363 | 160x160 RGB | CC BY 4.0 | Hugging Face |
| VoxScout | no disponible | no disponible | no disponible | GitHub (proyecto separado) |
| Otros detectores TinyML | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado unicamente sobre HERIDAL (terreno croata); puede generalizar mal a otros entornos, altitudes o condiciones de iluminacion no representadas.
- Las personas en las teselas miden entre 10 y 28 px de alto; fuera de ese rango de escala el rendimiento puede degradarse.
- No se ha validado en vuelo real; las metricas proceden de test set y de comprobaciones en placa.
- Riesgo de falsos positivos y negativos no cuantificado en la informacion disponible; el umbral de deteccion debe ajustarse por escenario.
- No procesa texto ni ofrece capacidades linguisticas; no es un modelo de proposito general.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el dataset HERIDAL tiene su propia licencia CC BY 3.0 que conviene revisar para usos derivados.
- El modelo esta pensado para asistir, no sustituir, la decision humana en escenarios de busqueda y rescate.
- No dispone de informacion sobre sesgos demograficos, ya que opera sobre siluetas a distancia y no sobre atributos personales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/VoxHOD
- Demo en navegador (Space WASM): https://huggingface.co/spaces/inviolus/voxhod-demo
- Variante Offshore: https://huggingface.co/inviolus/VoxHOD-Offshore
- Variante Subsea (alpha): https://huggingface.co/inviolus/VoxHOD-Subsea
- Modelo hermano InviolusOCR: https://github.com/ErdemWilkinson/InviolusOCR
- Proyecto hermano VoxScout: https://github.com/ErdemWilkinson/VoxScout
- Dataset HERIDAL: https://zenodo.org/records/5662351
