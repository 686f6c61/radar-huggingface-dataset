# inviolus/voxOCR

## Resumen

VoxHOD (publicado en Hugging Face como `inviolus/voxOCR`) es un detector de personas de tipo TinyML disenado especificamente para imagenes aereas captadas por drones. Lo desarrolla el autor independiente inviolus, y su proposito es identificar personas desde el aire en escenarios de busqueda y rescate, con un modelo lo bastante pequeno como para ejecutarse en un microcontrolador ESP32-S3. La variante principal tiene 136.547 parametros y un fichero TensorFlow Lite int8 de 197 KB; la variante nano baja a 37.363 parametros y 75 KB.

El modelo procesa teselas RGB de 160x160 pixeles procedentes de una camara cenital y devuelve un mapa de calor de 40x40 que marca los centros de las personas detectadas, junto con las dimensiones de la caja en canales adicionales. Es un modelo hermano de InviolusOCR (OCR de lineas en turco) y comparte con el su cadena de herramientas, pero no lee texto: texto y personas se mantienen en modelos separados para que cada uno siga siendo minimo.

Su relevancia actual radica en que demuestra que la deteccion de personas en imagenes aereas es viable en hardware de muy bajo consumo, sin GPU ni conexion a la nube, lo que abre la puerta a payloads de dron ultraligeros con inferencia a bordo. El estado del proyecto es experimental: medido sobre el conjunto de test de HERIDAL y verificaciones externas, pero aun no probado en vuelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet-style, anchor-free, con backbone depthwise-separable y FPN ligera (estilo PP-PicoDet) |
| Parametros totales | 136.547 (variante v3); 37.363 (variante nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 160x160 RGB) |
| Tipos de cuantizacion | int8 completo (QAT); ficheros TFLite int8 de 197 KB (v3) y 75 KB (nano) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TensorFlow Lite (.tflite), Keras (.keras, .h5) |

## Arquitectura y entrenamiento

La arquitectura es un detector anchor-free de estilo CenterNet. El backbone usa convoluciones depthwise-separables hasta stride 16 y una FPN pequena que vuelve a subir hasta stride 4, produciendo una salida de 40x40x3: canal 0 con el mapa de calor de centros de persona (sigmoide), canales 1 y 2 con `log(width)` y `log(height)` de la caja en celdas de la rejilla. Solo emplea operaciones que cuantizan limpiamente y existen en TFLite Micro: Conv2D, DepthwiseConv2D, batch norm, ReLU, Add y upsampling por vecino mas cercano. Las detecciones se extraen como maximos locales del mapa de calor (max-pool 3x3) por encima de un umbral. Existen variantes "heat-only" con salida 40x40x1 que prescinden de los canales de tamano de caja.

El entrenamiento parte del dataset HERIDAL (CC BY 3.0): 4.000x3.000 fotos aereas de personas en terreno croata, con split oficial de 1391/155/101 imagenes. Las teselas se cortan a 320, 480 y 640 px y se redimensionan a 160 para imitar distintas alturas de vuelo; se usan teselas centradas en personas, teselas aleatorias (mayormente terreno vacio) y teselas CopyPaste con personas pegadas sobre otros fondos. La validacion y el test cubren cada foto con una rejilla regular de recortes de 640 px: 5.425 teselas de validacion (317 personas) y 3.507 de test (372 personas), con personas de aproximadamente 10 a 28 px de altura. La perdida combina focal loss sobre el mapa de calor mas 0,1 x L1 sobre el logaritmo del tamano en los centros. La aumentacion incluye volteos, giros de 90 grados, color, contraste, neblina, desenfoque y ruido de sensor. El entrenamiento es en flotante con decaimiento coseno del learning rate y despues QAT. El proyecto incluye tecnicas adicionales como self-distillation con ensemble de tres modelos (HSD) y Model Soup, ademas de poda a 70 por ciento de ancho con reentrenamiento.

## Capacidades

- Deteccion de personas en imagenes aereas cenitales, devolviendo centro y tamano de caja en la rejilla de salida.
- Inferencia en microcontrolador: ejecutable en ESP32-S3 y ESP32-P4 con ficheros int8 de 75 a 197 KB.
- Funcionamiento offline completo, sin dependencia de GPU ni de nube.
- Salida heat-only opcional (40x40x1) para aplicaciones que solo necesitan localizar, sin estimar tamano de caja.
- Soporte de cuantizacion int8 con QAT, lo que permite desplegar en aceleradores de bajo consumo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No lee texto (esa tarea corresponde a InviolusOCR).

## Casos de uso

- Busqueda y rescate con dron: el modelo procesa teselas de 160x160 de la camara cenital y marca donde hay personas, de modo que el dron pueda senalar zonas que merecen una inspeccion mas cercana sin transmitir video a una estacion en tierra.
- Payload de dron ultraligero: al ocupar 75-197 KB y requerir solo un ESP32-S3 o ESP32-P4, puede integrarse en drones de bajo coste donde no cabe una GPU ni un enlace de datos fiable.
- Deteccion en tiempo real a bordo: con 155,1 ms/tesela (FN_HSD) y 335,7 ms/tesela (FV_HSD) en ESP32-P4, permite barridos periodicos de la escena durante el vuelo.
- Vigilancia de areas remotas: desplegado en estaciones fijas con camara cenital y microcontrolador, puede alertar de presencia de personas en zonas de acceso restringido o peligroso.
- Monitorizacion de multitudes o aforo en recintos al aire libre, usando la salida heat-only para contar personas sin necesidad de estimar cajas.
- Investigacion en TinyML aplicada a vision aerea: sirve como referencia reproducible (cadena de scripts de preparacion, entrenamiento, QAT, poda y evaluacion) para experimentos de deteccion en microcontroladores.
- Prototipado de sistemas de rescate en montana o costa: con el split de HERIDAL como base de validacion, permite evaluar rapidamente variantes de cuantizacion y umbral antes de un despliegue de campo.

## Benchmarks y rendimiento

La model card indica que el modelo esta medido sobre el test de HERIDAL y verificaciones externas (un clip de WiSARD y 4.000 teselas vacias de NOMAD de otra camara), con metrica de recall y precision, pero los valores numericos concretos no aparecen en la informacion proporcionada. Los unicos datos numericos de rendimiento disponibles son de velocidad y memoria en ESP32-P4 (rev v1.3):

| Variante | Tiempo por tesela | Arena |
|---|---|---|
| FN_HSD (heat-only) | 155,1 ms | 211,9 KB |
| FV_HSD (heat-only) | 335,7 ms | 323,4 KB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU y microcontroladores, no requiere GPU.
- Hardware de referencia validado: ESP32-P4 (rev v1.3), con arena de 211,9-323,4 KB para las variantes heat-only.
- Hardware objetivo: ESP32-S3 (clase microcontrolador) para las variantes de 75-197 KB.
- Cabe en GPU consumer y en cualquier CPU moderna, pero su diseno esta orientado a microcontroladores y dispositivos de borde.
- Opciones de despliegue: TensorFlow Lite y TFLite Micro (formato nativo), Keras para entrenamiento y reentrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia estimada: 155,1 ms/tesela (FN_HSD) y 335,7 ms/tesela (FV_HSD) en ESP32-P4; no se proporcionan datos de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| VoxHOD (v3) | 136.547 | 160x160 RGB | TFLite int8 (197 KB) | CC BY 4.0 | Deteccion de personas aereas en microcontrolador |
| VoxHOD nano | 37.363 | 160x160 RGB | TFLite int8 (75 KB) | CC BY 4.0 | Variante minima del mismo detector |
| VoxScout | no disponible | no disponible | no disponible | no disponible | Hermano mayor basado en EfficientNet-B0, proyecto separado |
| InviolusOCR | no disponible | no disponible | no disponible | no disponible | OCR de lineas en turco, mismo toolchain, otra tarea |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con HERIDAL (terreno croata); el rendimiento en otros entornos, camaras o condiciones de iluminacion puede degradarse y solo se ha comprobado de forma limitada con WiSARD y NOMAD.
- No probado en vuelo real: todas las medidas son en banco con ESP32-P4, por lo que el comportamiento con vibracion, movimiento y cambios de altura no esta validado.
- Escala muy concreta: las personas ocupan aproximadamente 10-28 px de altura en la tesela; fuera de ese rango el detector puede fallar.
- Riesgo de falsos positivos y negativos inherente a un modelo de 136.547 parametros; la model card prioriza recall sobre precision, lo que implica mas falsas alarmas.
- No procesa texto ni lenguaje; no debe usarse para tareas de OCR, VQA ni razonamiento.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del dataset HERIDAL (CC BY 3.0) si se redistribuyen pesos derivados.
- El repositorio de Hugging Face figura con 0,0 GB, por lo que la disponibilidad efectiva de los ficheros de pesos debe verificarse antes de integrarlo en produccion.
- Estado experimental: la model card indica explicitamente que aun no se ha ejecutado en vuelo y que el proyecto sigue en evolucion (versiones v3, nano, heat-only, verificacion v1.0).

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/voxOCR
- Modelo hermano en Hugging Face: https://huggingface.co/inviolus/VoxHOD
- Repositorio InviolusOCR: https://github.com/ErdemWilkinson/InviolusOCR
- Proyecto VoxScout: https://github.com/ErdemWilkinson/VoxScout
- Dataset HERIDAL: https://zenodo.org/records/5662351
