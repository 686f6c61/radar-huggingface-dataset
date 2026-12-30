# iky1e/LibreYOLO26xl-obb

## Resumen

LibreYOLO26xl-obb es un detector de objetos orientados (oriented bounding boxes, OBB) de la familia LibreYOLO26, en su variante extra large y entrenado sobre el conjunto DOTA para 15 categorías de imagenes aereas. Detecta objetos y predice cajas delimitadoras rotadas que siguen el angulo de cada objeto, algo critico en teledeteccion donde los objetos aparecen en cualquier orientacion.

Este repositorio concreto, publicado por el usuario iky1e, no contiene los pesos originales de PyTorch sino una conversion a Core ML en precision FP16 del modelo base LibreYOLO/LibreYOLO26xl-obb, atribuida a Kyle Howells y con pesos originales de Xuban Ceccon. La conversion fija la entrada a imagenes de 1024 x 1024 pixeles y anade metadatos de modelo para Swift, de modo que se ejecuta en iOS 17+ y macOS 14+ mediante el paquete LibreYOLO26 for Swift.

Su relevancia practica es que permite llevar un detector orientado de teledeteccion a dispositivos Apple con aceleracion Core ML (Neural Engine y GPU), reduciendo la latencia frente a PyTorch sobre MPS: 57,99 ms frente a 221,09 ms en el benchmark publicado sobre un Apple M4. El modelo es solo de inferencia; para entrenamiento o ajuste fino hay que acudir al repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos orientado de la familia YOLO26 (LibreYOLO26), variante extra large; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada fija de 1024 x 1024 pixeles |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch esta en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); modelo base en PyTorch (.pt) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia LibreYOLO26 en configuracion extra large, especializado en deteccion orientada (OBB). La salida no son cajas axis-aligned sino cajas rotadas con angulo, cuatro esquinas y etiqueta de clase. La entrada del paquete Core ML esta fijada a 1024 x 1024 pixeles, y el pipeline de inferencia en Swift se encarga del preprocesado y del postprocesado, devolviendo angulos en sentido horario y coordenadas mapeadas a los pixeles de la imagen original medidas desde la esquina superior izquierda.

El modelo base fue entrenado sobre el conjunto DOTA para 15 clases de objetos en imagenes aereas. No se dispone en la informacion proporcionada del numero de tokens o imagenes de entrenamiento, de la composicion exacta del dataset ni de si se aplicaron tecnicas de ajuste adicionales. La conversion a Core ML FP16 la realizo Kyle Howells a partir de los pesos PyTorch de Xuban Ceccon, con dimensiones de imagen fijas y metadatos de modelo para Swift. Los pesos convertidos son exclusivamente para inferencia; el entrenamiento y el ajuste fino deben hacerse con el codigo upstream de LibreYOLO26.

## Capacidades

- Deteccion de objetos orientados (oriented bounding boxes) en imagenes aereas y de teledeteccion.
- Clasificacion en 15 categorias del conjunto DOTA.
- Prediccion de cajas rotadas con angulo en grados (sentido horario), cuatro esquinas y etiqueta de clase.
- Inferencia sobre imagenes de 1024 x 1024 pixeles con preprocesado y postprocesado gestionados por la API Swift.
- Ejecucion en iOS 17+ y macOS 14+ mediante Core ML, con soporte de FP16 y aceleracion en hardware Apple.
- Mapeo automatico de resultados a pixeles de la imagen fuente desde la esquina superior izquierda.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual de deteccion.

## Casos de uso

- Analisis de imagenes de satelite para inventario de infraestructuras: el modelo detecta y orienta objetos de 15 clases DOTA (por ejemplo, barcos, aviones o puentes) en recortes de 1024 x 1024, lo que permite medir su orientacion y tamano en el plano.
- Inspeccion aerea con dron en tiempo real en iOS: integrado en una app Swift con Core ML, procesa fotogramas a 1024 x 1024 con latencias del orden de 58 ms en un Apple M4, adecuado para supervision en campo sin conexion.
- Monitorizacion de puertos y trafico maritimo: las cajas rotadas se ajustan a la orientacion de los buques, lo que mejora el conteo y la estimacion de rumbo frente a cajas axis-aligned.
- Deteccion de cambios en cartografia: ejecutando el modelo sobre ortofotos de distintas fechas se comparan detecciones rotadas para localizar nuevas construcciones o variaciones en infraestructura.
- Procesado en dispositivo con privacidad: al ejecutarse en Core ML sobre iPhone, iPad o Mac, las imagenes no salen del dispositivo, lo que encaja en escenarios con datos sensibles o sin conectividad.
- Prototipado rapido en macOS: la API Swift permite cargar el modelo una vez y reutilizarlo entre imagenes, util para validar pipelines de teledeteccion antes de pasar a produccion en servidor con el modelo PyTorch original.
- Automatizacion de anotacion de datasets: las detecciones rotadas sirven como preetiquetado para acelerar la creacion de conjuntos de entrenamiento en proyectos de vision aerea.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion, medidos sobre 24 imagenes de validacion etiquetadas de DOTA y con latencia mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada (incluye preprocesado y postprocesado, excluye decodificacion y carga de fichero):

| Pipeline | Latencia | rotated AP |
|---|---:|---:|
| Swift · Core ML FP16 | 57,99 ms | 38,77 |
| Python · PyTorch FP32 en MPS | 221,09 ms | 39,31 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de la validacion completa y del rendimiento en otros dispositivos. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, por clase o sobre el conjunto de validacion completo).

## Requisitos de hardware

- Almacenamiento: los paquetes Core ML ocupan 112,56 MB en total (repositorio de 0,1 GB); el modelo base PyTorch en FP32 no tiene tamano publicado en la informacion disponible.
- VRAM/memoria: no se especifica un requisito de memoria; la referencia medida usa un Apple M4 con 16 GB de memoria unificada.
- Hardware recomendado: dispositivos Apple con iOS 17+ o macOS 14+ (iPhone, iPad y Mac con chip Apple Silicon o equivalente compatible con Core ML). Para el modelo base PyTorch se uso MPS en Apple Silicon.
- GPU de servidor (A100, H100, RTX 4090): no disponible en la informacion proporcionada; este repositorio esta orientado a Core ML, no a CUDA.
- Despliegue: Core ML mediante Xcode (compilacion de .mlpackage a .mlmodelc) y el paquete Swift LibreYOLO26 (version 0.1.0). Para el modelo original, PyTorch y el repositorio upstream LibreYOLO26. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia: 57,99 ms medianos por imagen en Core ML FP16 y 221,09 ms en PyTorch FP32 sobre MPS, en Apple M4 con 16 GB. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LibreYOLO26xl-obb (Core ML FP16, este repo) | no disponible | 1024 x 1024 fija | Core ML | Apache 2.0 | 57,99 ms y rotated AP 38,77 en M4 (subconjunto DOTA) |
| LibreYOLO/LibreYOLO26xl-obb (PyTorch) | no disponible | no disponible | PyTorch (.pt) | Apache 2.0 | Modelo base; 221,09 ms y rotated AP 39,31 en MPS; permite entrenamiento |
| Otros modelos de la coleccion LibreYOLO26 (30 modelos) | no disponible | no disponible | Core ML y otros | Apache 2.0 | Variantes de distinto tamano y tarea publicadas por el mismo autor de la conversion |

No se dispone en la informacion proporcionada de datos de otros detectores orientados comparables (por ejemplo, variantes de YOLO con cabeza OBB) para una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo solo de inferencia: los pesos convertidos no sirven para entrenamiento ni ajuste fino; hay que usar el repositorio upstream LibreYOLO26.
- Entrada fija de 1024 x 1024: no admite resoluciones arbitrarias sin reescalado previo, lo que puede afectar a objetos muy pequenos o muy grandes.
- Entrenado para 15 clases de DOTA en imagenes aereas: no es un detector generalista y su rendimiento fuera de ese dominio (fotografia terrestre, escenas interiores) no esta garantizado ni documentado.
- Las metricas publicadas (rotated AP 38,77 y 39,31) proceden de solo 24 imagenes de validacion, por lo que son estimaciones con alta incertidumbre y no sustituyen a la validacion completa.
- Las latencias dependen del dispositivo; el dato de 57,99 ms corresponde a un Apple M4 y puede variar en iPhone, iPad u otros Mac.
- Riesgo de falsos positivos y negativos propio de un detector con AP moderado; en produccion conviene aplicar umbrales de confianza y validacion por clase.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; deben respetarse los creditos indicados en el fichero NOTICE y la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado con DOTA, heredara los sesgos de cobertura geografica y de clases de ese conjunto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26xl-obb
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb
- Pesos PyTorch originales: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb/blob/43d429741e50f084861b1a44a11099035599444f/LibreYOLO26xl-obb.pt
- Libreria Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos del benchmark: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
