# iky1e/LibreYOLO26n-obj365

## Resumen

LibreYOLO26n-obj365 es un detector de objetos de la familia LibreYOLO26, en su variante nano, entrenado sobre el conjunto Objects365 con 365 categorias. Su autor original es Xuban Ceccon y el modelo upstream es `LibreYOLO/LibreYOLO26n-obj365`; esta ficha corresponde a la conversion de Kyle Howells (`iky1e`) a Core ML en precision FP16. El problema que resuelve es disponer de deteccion de objetos con un vocabulario mucho mas amplio que las 80 clases de COCO, directamente sobre dispositivos Apple (iOS 17+ y macOS 14+) con latencias de pocos milisegundos.

El paquete Core ML ocupa 7,16 MB en total y trabaja sobre imagenes de 640 x 640. En una prueba con 100 imagenes etiquetadas del split de validacion de Objects365, la conversion FP16 obtiene un box AP de 23,57 frente a 23,70 del modelo PyTorch FP32 original en MPS, lo que indica una perdida de precision practicamente nula por la cuantizacion. La latencia media de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada es de 3,87 ms, incluyendo preprocesado y postprocesado, frente a 20,71 ms en PyTorch sobre MPS.

Es relevante ahora porque permite ejecutar un detector de 365 clases en la NPU/GPU de Apple sin salir del entorno Swift, y la licencia Apache 2.0 facilita su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa (familia LibreYOLO26, variante nano); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el modelo nano upstream no publica el recuento en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija de 640 x 640) |
| Tipos de cuantizacion | FP16 (conversion Core ML) |
| Idiomas soportados | No aplica (salida de etiquetas de clase en ingles: 365 clases de Objects365) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilable a `.mlmodelc`); el modelo upstream en PyTorch `.pt` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia LibreYOLO26, en configuracion nano, entrenado sobre Objects365 (365 categorias). La model card de esta conversion no detalla la arquitectura interna, el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si hubo ajuste con RLHF o DPO; esos detalles corresponden al modelo upstream `LibreYOLO/LibreYOLO26n-obj365`.

La innovacion tecnica de esta ficha concreta es la conversion a Core ML en FP16 con dimensiones de imagen fijas (640 x 640) y metadatos de modelo en Swift. La conversion fue realizada por Kyle Howells a partir de los pesos `.pt` de Xuban Ceccon. El paquete Core ML devuelve cajas axis-aligned, etiquetas de clase y puntuaciones de confianza; la libreria Swift se encarga del preprocesado y mapea los resultados a pixeles de la imagen original medidos desde la esquina superior izquierda. Los pesos convertidos estan pensados solo para inferencia: para entrenamiento o ajuste fino debe usarse el proyecto upstream LibreYOLO26.

## Capacidades

- Deteccion de objetos en 365 categorias de Objects365 (vocabulario mas amplio que las 80 clases de COCO).
- Salida de cajas axis-aligned con etiqueta de clase y puntuacion de confianza.
- Inferencia de imagen unica a 640 x 640 con preprocesado y postprocesado incluidos en la libreria Swift.
- Ejecucion nativa en dispositivos Apple mediante Core ML (iOS 17+, macOS 14+).
- API asincrona en Swift (`model.predict(image)`) con retorno de resultados tipados.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision para deteccion.

## Casos de uso

- Escaneo de documentos y objetos en apps iOS: integrar el `.mlpackage` en un target de Xcode y procesar fotogramas de camara con latencias de ~4 ms en un Apple M4, suficiente para deteccion en tiempo real.
- Clasificacion y localizacion en galerias fotograficas: etiquetar imagenes con 365 categorias en local, sin enviar datos a la nube, aprovechando que la inferencia Core ML es completamente offline.
- Automatizacion de inventario en retail: detectar productos y categorias de Objects365 sobre fotos capturadas con un iPhone, usando la API Swift para obtener cajas y confianza y añadir logica de negocio en la app.
- Pipelines de vision en macOS: procesar lotes de imagenes desde una herramienta de escritorio en Swift, reutilizando el modelo cargado entre imagenes para amortizar la carga inicial.
- Prototipado rapido de funcionalidades de deteccion: el tamano de 7,16 MB y la carga via `Bundle.main` permiten incluir el modelo en binarios de app sin infraestructura adicional.
- Investigacion y evaluacion de convertidores Core ML: comparar el AP y la latencia FP16 frente al modelo PyTorch original (23,57 vs 23,70 box AP; 3,87 vs 20,71 ms) como referencia para decidir conversiones de otros modelos YOLO.
- Aplicaciones de realidad aumentada: localizar objetos en el flujo de camara con 365 clases y dibujar superposiciones usando las cajas devueltas en coordenadas de pixeles de origen.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre 100 imagenes etiquetadas de validacion de Objects365 y latencia mediana de 30 llamadas en caliente con imagen unica en un Apple M4 con 16 GB de memoria unificada (preprocesado y postprocesado incluidos; decodificacion de fichero y carga excluidas):

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 3,87 ms | 23,57 |
| Python · PyTorch FP32 en MPS | 20,71 ms | 23,70 |

Los autores advierten que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de la validacion completa y del rendimiento en otros dispositivos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, ya que no aplican a un detector de objetos.

## Requisitos de hardware

- Inferencia en Apple Silicon y dispositivos Apple compatibles con Core ML; la medicion de referencia usa un Apple M4 con 16 GB de memoria unificada.
- Requiere iOS 17+ o macOS 14+ para ejecutar el paquete Core ML.
- El paquete Core ML ocupa 7,16 MB en FP16, por lo que cabe sobradamente en cualquier iPhone, iPad o Mac moderno; no hay datos de consumo de VRAM especifico.
- No hay datos de despliegue en GPU NVIDIA (A100, H100, RTX 4090) ni en motores como vLLM, llama.cpp, Ollama o TGI: el formato Core ML esta orientado al ecosistema Apple. Para PyTorch/MPS existe el modelo upstream.
- Latencia estimada: 3,87 ms por imagen de 640 x 640 en M4 (mediana); throughput no publicado explicitamente, aunque corresponde a mas de 250 imagenes por segundo en ese hardware si se mantiene la latencia.
- Carga del modelo: debe hacerse una vez fuera del hilo principal y reutilizarse entre fotogramas segun la documentacion de la libreria Swift.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| LibreYOLO26n-obj365 (Core ML FP16, esta ficha) | No disponible | 640 x 640 | 23,57 box AP (subconjunto 100 imagenes); 3,87 ms en M4 | Apache 2.0 | Core ML `.mlpackage` |
| LibreYOLO26n-obj365 (upstream PyTorch) | No disponible | 640 x 640 | 23,70 box AP (mismo subconjunto); 20,71 ms en MPS | Apache 2.0 | PyTorch `.pt` |
| Detector COCO de 80 clases (referencia de categoria) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

Nota: la model card solo compara la conversion Core ML con el modelo PyTorch upstream; no se proporcionan datos de otros detectores comparables. El modelo COCO de 80 clases se menciona unicamente como referencia de vocabulario (80 frente a 365 clases).

## Limitaciones y advertencias

- El box AP de 23,57 se ha medido sobre un subconjunto de 100 imagenes de validacion, no sobre el conjunto completo; los resultados pueden diferir en validacion completa.
- Los tiempos de latencia son especificos del Apple M4 con 16 GB; en dispositivos mas antiguos o con menos memoria el rendimiento puede ser peor.
- La entrada es de dimensiones fijas (640 x 640); no admite resoluciones arbitrarias sin reconversion.
- Los pesos convertidos son solo para inferencia; no sirven para entrenamiento ni ajuste fino (usar el proyecto upstream LibreYOLO26).
- El modelo es de deteccion de objetos: no genera texto, no razona, no soporta tool calling ni agentes, y sus 365 clases provienen de Objects365, por lo que no cubre categorias fuera de ese conjunto.
- Riesgo de sesgo y alucinacion de detecciones: no hay informacion en la model card sobre analisis de sesgos, falsos positivos o casos de borde; en produccion conviene fijar umbrales de confianza y validar sobre datos propios.
- Licencia Apache 2.0: permite uso comercial con atribucion segun los terminos de la licencia; revisar el fichero NOTICE del repositorio para los creditos de los autores originales.
- La model card no documenta el rendimiento por clase ni el comportamiento en condiciones de iluminacion adversa, oclusion o dominios distintos al de Objects365.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26n-obj365
- Modelo upstream en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Pesos PyTorch originales: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365/blob/2cb935536a69aeb82bac5e78c31c687149c48d64/LibreYOLO26n-obj365.pt
- Libreria Swift (LibreYOLO26 for Swift): https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo y protocolo de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Resultados completos de comparacion: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion de los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
