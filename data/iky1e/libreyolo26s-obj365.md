# iky1e/LibreYOLO26s-obj365

## Resumen

LibreYOLO26s-obj365 (Core ML) es la conversion a Core ML en precision FP16 del detector de objetos LibreYOLO26s-obj365, un modelo de la familia LibreYOLO26 entrenado sobre el conjunto Objects365 con 365 clases. Lo publica el usuario iky1e a partir del modelo original de LibreYOLO, y su proposito es ofrecer un detector de vocabulario amplio (365 categorias frente a las 80 de COCO) listo para ejecutarse de forma nativa en iOS 17+ y macOS 14+ mediante Core ML.

La relevancia de esta variante radica en el empaquetado: incluye un paquete `.mlpackage` con dimensiones de entrada fijas de 640 x 640, metadatos Swift y pesos cuantizados a FP16, lo que permite integrarlo directamente en aplicaciones Xcode y ejecutarlo con el paquete Swift LibreYOLO26 v0.1.0. Segun las mediciones del autor, la inferencia en un Apple M4 con 16 GB de memoria unificada alcanza 7,91 ms de latencia mediana frente a 24,78 ms de la version PyTorch FP32 en MPS, con un box AP de 31,66 frente a 31,57 sobre un subconjunto de 100 imagenes de validacion de Objects365.

Al tratarse de una conversion para inferencia, los pesos no estan pensados para entrenamiento ni ajuste fino: para esas tareas el autor remite al repositorio upstream de LibreYOLO26. La licencia Apache 2.0 se mantiene en los pesos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia LibreYOLO26 (YOLO); detalles internos de capas no disponibles |
| Parametros totales | No disponible (el paquete Core ML FP16 ocupa 18,89 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija de 640 x 640) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base PyTorch se distribuye en FP32 |
| Idiomas soportados | No disponible (modelo de vision; las etiquetas de clase son las 365 categorias de Objects365) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`LibreYOLO26s-obj365.mlpackage`, compilado a `.mlmodelc`); el modelo base en PyTorch (`LibreYOLO26s-obj365.pt`) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia LibreYOLO26 en su variante "small", entrenado sobre Objects365 con 365 clases. La conversion a Core ML fija las dimensiones de entrada en 640 x 640 y almacena los pesos en FP16 con metadatos Swift para la biblioteca LibreYOLO26-Swift. La API Swift se encarga del preprocesado y devuelve cajas axis-aligned, etiquetas de clase y puntuaciones de confianza, mapeando los resultados a pixeles de la imagen original medidos desde la esquina superior izquierda.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset mas alla de Objects365, ni sobre tecnicas de optimizacion como aumento de datos o funciones de perdida. El autor indica explicitamente que los pesos convertidos son solo para inferencia y que el entrenamiento o ajuste fino debe realizarse con el repositorio upstream de LibreYOLO26. La ficha tampoco documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), al no tratarse de un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes en 365 categorias de Objects365, frente a las 80 clases tipicas de COCO.
- Salida de cajas axis-aligned, etiquetas de clase y puntuaciones de confianza mediante la API Swift de LibreYOLO26.
- Inferencia nativa en iOS 17+ y macOS 14+ a traves de Core ML, con compilacion del paquete `.mlpackage` a `.mlmodelc` durante la build de Xcode.
- Preprocesado y postprocesado gestionados por la biblioteca Swift; el usuario solo debe cargar el modelo una vez fuera del hilo principal y reutilizarlo entre fotogramas.
- Mapeo de cajas a pixeles de la imagen fuente medidos desde la esquina superior izquierda.
- No dispone de tool calling, agentes, capacidades multilingues, modo thinking, vision generativa ni audio: es exclusivamente un modelo de deteccion.

## Casos de uso

- Deteccion de objetos en aplicaciones iOS: integrar el `.mlpackage` en un target de Xcode y usar `YOLO26Detection.predict(image)` sobre fotogramas de camara o fotos, aprovechando la latencia de 7,91 ms en M4 para procesamiento en tiempo real.
- Analisis de inventario y escaparates: con 365 clases de Objects365, el modelo cubre categorias que COCO no incluye, lo que permite etiquetar productos, utillaje o mobiliario en una app de gestion con una sola pasada de deteccion.
- Procesado por lotes en macOS: ejecutar la inferencia sobre carpetas de imagenes en una herramienta de escritorio para indexar contenido visual o generar metadatos automaticos, usando el `mlmodelc` compilado y reutilizando la instancia del modelo.
- Aplicaciones de accesibilidad: describir el entorno a partir de las etiquetas detectadas y sus cajas, con la ventaja de que el modelo corre localmente en el dispositivo sin conexion a red.
- Control de calidad industrial en macOS: inspeccionar piezas en imagenes fijas de 640 x 640 y filtrar por confianza y etiqueta, aprovechando el vocabulario amplio para distinguir componentes concretos.
- Filtrado previo en pipelines de vision: usar el detector como etapa de regiones de interes antes de un modelo mas costoso, reduciendo el area a procesar gracias a la salida de cajas axis-aligned.
- Prototipado rapido con las aplicaciones de ejemplo del autor: partir de los ejemplos de LibreYOLO26-Swift-Examples para validar el modelo en un dispositivo antes de integrarlo en un proyecto propio.

## Benchmarks y rendimiento

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 7,91 ms | 31,66 |
| Python · PyTorch FP32 en MPS | 24,78 ms | 31,57 |

Datos del autor: las puntuaciones se calculan sobre 100 imagenes etiquetadas del conjunto de validacion de Objects365; la latencia es la mediana de 30 llamadas en caliente con una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, pero excluyendo la decodificacion y carga del archivo. El autor advierte de que estos resultados parciales y los tiempos dependientes del hardware pueden diferir de la validacion completa y de otros dispositivos.

## Requisitos de hardware

- Tamano del paquete: 18,89 MB en FP16 para Core ML, lo que permite incluirlo en aplicaciones moviles sin impacto apreciable en el binario.
- Entrada fija de 640 x 640; no se documenta soporte de resoluciones dinamicas en esta conversion.
- Ejecucion en iOS 17+ y macOS 14+ con Core ML; el hardware de referencia medido es un Apple M4 con 16 GB de memoria unificada.
- Latencia medida: 7,91 ms por imagen en M4 (Core ML FP16) y 24,78 ms en MPS con PyTorch FP32.
- No se dispone de datos de VRAM ni de rendimiento en GPU NVIDIA (A100, H100, RTX 4090) para esta variante Core ML; para esos entornos habria que usar el modelo base PyTorch.
- Opciones de despliegue: Core ML en Xcode con el paquete Swift LibreYOLO26 v0.1.0; el modelo base admite despliegue PyTorch/MPS.
- Throughput no disponible; solo se publica la latencia mediana por imagen.

## Comparativa con modelos similares

| Modelo | Clases | Entrada | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| LibreYOLO26s-obj365 (Core ML FP16) | 365 (Objects365) | 640 x 640 fija | Core ML | Apache 2.0 | 31,66 box AP y 7,91 ms en M4 (subconjunto de 100 imagenes) |
| LibreYOLO26s-obj365 (PyTorch FP32) | 365 (Objects365) | No disponible | PyTorch `.pt` | Apache 2.0 | 31,57 box AP y 24,78 ms en MPS (subconjunto de 100 imagenes) |
| Detector de 80 clases tipo COCO | 80 (COCO) | No disponible | No disponible | No disponible | No disponible |

No se han facilitado datos de otros detectores de la misma categoria para comparar parametros, contexto ni rendimiento con rigor; la unica comparacion documentada es entre esta conversion Core ML y el modelo base PyTorch.

## Limitaciones y advertencias

- Es una conversion para inferencia: no admite entrenamiento ni ajuste fino; para ello hay que acudir al repositorio upstream de LibreYOLO26.
- Los resultados publicados provienen de un subconjunto de 100 imagenes de validacion de Objects365, no de la validacion completa, por lo que el box AP puede no ser representativo.
- La latencia de 7,91 ms es especifica de un Apple M4 con 16 GB; en dispositivos iPhone u otros Mac puede variar.
- La entrada esta fijada a 640 x 640 en esta conversion; imagenes de otra relacion de aspecto requeriran redimensionado por parte de la aplicacion.
- Modelo solo de vision: no procesa texto, audio ni lenguaje natural, y no tiene capacidad de generacion.
- Las etiquetas de clase corresponden a las 365 categorias de Objects365; no se documenta el idioma de las etiquetas ni si se traducen en la API Swift.
- Riesgo de falsos positivos y negativos propio de un detector de 365 clases con box AP en torno a 31,6; conviene calibrar umbrales de confianza por caso de uso.
- Uso comercial permitido bajo Apache 2.0, manteniendo avisos de licencia y creditos del archivo NOTICE; los pesos derivados conservan la misma licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se dispone de informacion sobre sesgos del conjunto Objects365 ni sobre el comportamiento con objetos fuera de las 365 clases.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iky1e/LibreYOLO26s-obj365
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Peso original PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365/blob/705cc4bfc7e1097a73c44c5166aec3f52ef5853f/LibreYOLO26s-obj365.pt
- Libreria Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
