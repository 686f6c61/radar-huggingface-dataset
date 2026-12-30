# iky1e/LibreYOLO26l-seg

## Resumen

LibreYOLO26l-seg es un modelo de segmentacion de instancias de la familia LibreYOLO26, desarrollado originalmente por Xuban Ceccon y distribuido en el repositorio LibreYOLO/LibreYOLO26l-seg. Esta ficha corresponde a la conversion a Core ML en precision FP16 realizada por Kyle Howells y publicada por el usuario iky1e, pensada para ejecutar inferencia en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26.

El modelo segmenta objetos de 80 categorias COCO prediciendo una mascara binaria independiente por instancia, incluso cuando varios objetos comparten etiqueta. La variante "l" (large) usa una entrada fija de 640 x 640 pixeles y devuelve, por cada objeto detectado, una caja delimitadora, una etiqueta de clase y un recorte de mascara binaria.

Su relevancia practica radica en que ofrece segmentacion de instancias en dispositivo con latencia muy baja: en una Apple M4 con 16 GB de memoria unificada, el pipeline Swift + Core ML FP16 alcanza 16,88 ms de mediana por imagen (preprocesado y postprocesado incluidos), frente a 68,17 ms del modelo original en PyTorch FP32 sobre MPS. El paquete completo ocupa 66,69 MB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion y segmentacion de instancias de la familia YOLO (LibreYOLO26, variante large); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base existe en PyTorch FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilado por Xcode a `.mlmodelc`); el modelo base en `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo base LibreYOLO26l-seg sigue el paradigma YOLO de deteccion y segmentacion en una sola pasada, con una rama de prediccion de mascaras por instancia ademas de las salidas de cajas y clases. La variante large esta entrenada sobre el conjunto COCO con 80 clases. No se dispone de informacion sobre el numero de parametros, la composicion exacta del dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision).

La innovacion destacable de esta publicacion es la conversion a Core ML FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift. La conversion la realizo Kyle Howells a partir del archivo `LibreYOLO26l-seg.pt` de Xuban Ceccon. Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream LibreYOLO26. La API Swift se encarga del preprocesado y devuelve, por objeto, caja, etiqueta y mascara binaria recortada, con coordenadas mapeadas a los pixeles originales medidas desde la esquina superior izquierda (pixeles de primer plano = 1, fondo = 0).

## Capacidades

- Segmentacion de instancias sobre 80 categorias COCO, con una mascara binaria independiente por cada objeto.
- Deteccion de objetos con caja delimitadora y etiqueta de clase por instancia.
- Manejo de instancias multiples de la misma clase (varios objetos con la misma etiqueta reciben mascaras separadas).
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26 (version 0.1.0).
- Entrada de imagen fija de 640 x 640 pixeles con preprocesado y postprocesado gestionados por la libreria Swift.
- Salida con coordenadas mapeadas a los pixeles de la imagen fuente desde la esquina superior izquierda.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, soporte de agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Segmentacion de objetos en apps iOS y macOS: integrando el `.mlpackage` en un target de Xcode y usando la API Swift, la app puede segmentar fotogramas o imagenes con latencia de milisegundos en dispositivos Apple, sin depender de la nube.
- Procesamiento de video en tiempo real en dispositivo: con 16,88 ms por imagen en M4, el modelo permite segmentar flujos de video a decenas de fotogramas por segundo reutilizando la instancia del modelo entre fotogramas.
- Edicion fotografica y recorte automatico: las mascaras binarias por instancia permiten recortar objetos concretos (personas, vehiculos, animales) a partir de `mask.rect` y los pixeles de primer plano, habilitando funciones de "quitar fondo" o seleccion de sujeto.
- Analisis de escenas para accesibilidad: la deteccion de 80 clases COCO con cajas y mascaras puede alimentar descripciones o resaltados de objetos relevantes en apps de asistencia visual en iOS.
- Conteo y seguimiento de objetos en aplicaciones de campo: inventario, conteo de vehiculos o monitorizacion de espacios usando las cajas y etiquetas por instancia, ejecutando todo localmente por privacidad.
- Prototipado rapido de pipelines de vision: el modelo PyTorch original (`LibreYOLO26l-seg.pt`) sirve para experimentar y ajustar, y la version Core ML permite portar el resultado a produccion en Apple sin reescribir el pipeline.
- Automatizacion de flujos de trabajo con imagenes en macOS: procesado por lotes de imagenes (por ejemplo, catalogacion o control de calidad) aprovechando la inferencia local y la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre 100 imagenes de validacion COCO etiquetadas. La latencia es la mediana de 30 llamadas en caliente con una sola imagen en una Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado y excluyendo la decodificacion y carga de archivos.

| Pipeline | Latencia | mask AP |
|---|---:|---:|
| Swift · Core ML FP16 | 16,88 ms | 51,92 |
| Python · PyTorch FP32 on MPS | 68,17 ms | 52,14 |

El autor advierte de que estas puntuaciones de subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- El paquete Core ML completo ocupa 66,69 MB, por lo que el peso en disco y en memoria es reducido.
- Ejecucion en dispositivo Apple con iOS 17+ o macOS 14+; el benchmark publicado se realizo en una Apple M4 con 16 GB de memoria unificada.
- No se dispone de datos de VRAM para GPUs NVIDIA ni de requisitos para el modelo PyTorch original en CUDA.
- No cabe en GPU consumer NVIDIA segun la informacion disponible (no se han publicado requisitos); en Apple Silicon se ejecuta en la GPU integrada via Core ML.
- Opciones de despliegue: Core ML en Xcode (`.mlpackage` compilado a `.mlmodelc`) con el paquete Swift LibreYOLO26 0.1.0; el modelo base PyTorch puede ejecutarse con PyTorch sobre MPS (68,17 ms por imagen en M4).
- Latencia estimada: 16,88 ms por imagen en M4 con Core ML FP16; no se dispone de datos de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26l-seg (Core ML FP16, esta ficha) | no disponible | 640 x 640 pixeles | mask AP 51,92 (subconjunto COCO, 100 imagenes); 16,88 ms en M4 | Apache 2.0 | Hugging Face (iky1e/LibreYOLO26l-seg) |
| LibreYOLO26l-seg (PyTorch FP32) | no disponible | 640 x 640 pixeles | mask AP 52,14 (mismo subconjunto); 68,17 ms en M4 via MPS | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26l-seg) |
| Otras variantes LibreYOLO26 | no disponible | no disponible | no disponible | Apache 2.0 | Coleccion de 30 modelos en Hugging Face |

No se dispone de datos de benchmarks de otros modelos de segmentacion (por ejemplo, familias YOLO alternativas) en la informacion proporcionada, por lo que no se incluye comparacion numerica con ellos.

## Limitaciones y advertencias

- La evaluacion publicada usa solo 100 imagenes de validacion COCO etiquetadas; los valores de mask AP pueden no reflejar el rendimiento en validacion completa.
- Las latencias son especificas de Apple M4 con 16 GB de memoria unificada y pueden variar en otros dispositivos.
- La entrada es fija de 640 x 640 pixeles; no se soportan resoluciones dinamicas en esta conversion.
- Solo cubre las 80 clases de COCO; objetos fuera de esas categorias no se detectaran ni segmentaran.
- Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream LibreYOLO26.
- Requiere iOS 17+ o macOS 14+ y el paquete Swift LibreYOLO26 0.1.0; no es desplegable en plataformas no Apple en este formato.
- No se han publicado datos sobre sesgos, tasas de error por clase ni comportamiento en dominios distintos de COCO.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26l-seg
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-seg
- Repositorio Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion de 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
