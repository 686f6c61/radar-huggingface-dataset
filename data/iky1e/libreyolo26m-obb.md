# iky1e/LibreYOLO26m-obb

## Resumen

LibreYOLO26m-obb es un detector de objetos orientados (oriented bounding boxes, OBB) de tamano medio perteneciente a la familia LibreYOLO26, entrenado sobre el conjunto de datos DOTA para reconocer 15 categorias en imagenes aereas. Este repositorio concreto, publicado por el usuario iky1e, no contiene los pesos originales en PyTorch, sino una conversion a Core ML en precision FP16 del modelo base LibreYOLO/LibreYOLO26m-obb, pensada para ejecutarse en dispositivos Apple con iOS 17 o superior y macOS 14 o superior.

La relevancia de esta ficha radica en que permite desplegar un detector orientado en el ecosistema Apple sin depender de PyTorch en tiempo de inferencia. La conversion fija la entrada en 1024 x 1024 pixeles y expone una API en Swift (paquete LibreYOLO26-Swift, version 0.1.0) que devuelve cajas rotadas con angulo en grados, cuatro esquinas y etiqueta de clase, mapeadas a pixeles de la imagen original.

El modelo resuelve el problema de detectar objetos cuya orientacion es arbitraria en imagenes de teledeteccion (aviones, barcos, vehiculos, infraestructura), donde una caja axis-aligned introduce mucho ruido. Al estar empaquetado en Core ML, es adecuado para aplicaciones moviles y de escritorio en macOS con aceleracion por Neural Engine o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector tipo YOLO de la familia LibreYOLO26, salida con cajas orientadas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada fija 1024 x 1024 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base esta en FP32 PyTorch |
| Idiomas soportados | No disponible (modelo de vision sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc en Xcode); el modelo base en .pt |
| Tamano del paquete | 25.90 MB (paquetes Core ML totales) |
| Tarea | Object detection orientada (OBB) |
| Dataset de entrenamiento | DOTA (15 clases) |
| Resolucion de entrada | 1024 x 1024 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. Por la nomenclatura (LibreYOLO26m-obb) se trata de un detector de la familia YOLO de tamano medio ("m") con cabeza de deteccion orientada ("obb"), entrenado sobre DOTA con 15 clases. El modelo base es LibreYOLO/LibreYOLO26m-obb, desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO26, y su codigo de entrenamiento esta en el repositorio GitHub LibreYOLO/libreyolo26.

La conversion a Core ML fue realizada por Kyle Howells con dimensiones de imagen fijas y metadatos de modelo para Swift. Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino debe usarse el modelo PyTorch original. No se han publicado en la informacion disponible datos sobre numero de tokens, composicion del dataset, tecnicas de aumento de datos, funciones de perdida ni procesos de RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos orientados en imagenes aereas con cajas rotadas (cuatro esquinas y angulo en grados).
- Clasificacion en 15 categorias del conjunto DOTA.
- Salida con etiqueta de clase, angulo en sentido horario y coordenadas mapeadas a pixeles de la imagen fuente desde la esquina superior izquierda.
- Inferencia en iOS 17+ y macOS 14+ mediante Core ML, con aceleracion por Neural Engine o GPU.
- Integracion con Swift mediante el paquete LibreYOLO26-Swift (version 0.1.0), que gestiona preprocesado y postprocesado.
- Ejecucion con entrada fija de 1024 x 1024 pixeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Analisis de imagenes de satelite en aplicaciones macOS: el modelo detecta barcos, aviones o infraestructura con cajas orientadas, lo que reduce el ruido frente a cajas axis-aligned en objetos inclinados, y se ejecuta localmente con Core ML sin enviar imagenes a la nube.
- Inspeccion aerea en dispositivos iOS: una app de campo puede cargar el .mlmodelc una vez y reutilizarlo entre fotogramas, con una latencia mediana de 24.84 ms en un Apple M4 (16 GB de memoria unificada) segun las mediciones del autor.
- Procesamiento por lotes de ortofotos en macOS: al ejecutarse sobre MPS/Neural Engine, permite clasificar y localizar objetivos en grandes volumenes de imagenes aereas sin dependencia de PyTorch.
- Prototipado rapido de pipelines de teledeteccion en Swift: la API devuelve directamente etiquetas, angulos y esquinas, lo que simplifica la integracion en visores GIS o interfaces de anotacion.
- Control de calidad en inventarios de flotas o puertos: deteccion de vehiculos y embarcaciones en imagenes aereas con orientacion precisa para medir angulos de atraque o alineacion.
- Aplicaciones de vigilancia y monitorizacion en tiempo casi real: la latencia inferior a 25 ms por imagen en hardware Apple permite procesar secuencias de video aereo o drone a tasas superiores a 30 FPS en el dispositivo.
- Educacion e investigacion en vision por computador: el modelo sirve como referencia reproducible de un detector OBB en Core ML, con pesos y codigo de inferencia abiertos bajo Apache 2.0.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion (evaluados sobre 24 imagenes etiquetadas de validacion de DOTA; latencia medida como mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, excluyendo decodificacion y carga de fichero):

| Pipeline | Latencia | rotated AP |
|---|---:|---:|
| Swift · Core ML FP16 | 24.84 ms | 34.41 |
| Python · PyTorch FP32 en MPS | 69.76 ms | 34.63 |

El autor advierte que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- Paquete Core ML de 25.90 MB en FP16; el modelo cabe holgadamente en memoria de cualquier dispositivo Apple moderno.
- Dispositivos objetivo: iPhone y iPad con iOS 17 o superior, y Mac con macOS 14 o superior.
- Aceleracion: Neural Engine o GPU de Apple mediante Core ML; no requiere GPU dedicada ni CUDA.
- Latencia medida: 24.84 ms por imagen en Apple M4 con 16 GB de memoria unificada (mediana de 30 llamadas en caliente, incluyendo pre y postprocesado).
- Despliegue: integracion en Xcode anadiendo el .mlpackage al target de la app y compilandolo a .mlmodelc; inferencia en Swift con el paquete LibreYOLO26-Swift 0.1.0.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Para entrenamiento o ajuste fino se requiere el modelo PyTorch original (LibreYOLO/LibreYOLO26m-obb) y un entorno con GPU.

## Comparativa con modelos similares

| Modelo | Formato | Entrada | Latencia | rotated AP | Licencia |
|---|---|---|---|---|---|
| LibreYOLO26m-obb (este repo, Core ML FP16) | Core ML | 1024 x 1024 | 24.84 ms (M4) | 34.41 (subconjunto 24 img) | Apache 2.0 |
| LibreYOLO26m-obb (base, PyTorch FP32 en MPS) | PyTorch | 1024 x 1024 | 69.76 ms (M4) | 34.63 (subconjunto 24 img) | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas con otros detectores OBB (por ejemplo, variantes de YOLOv8-OBB, YOLO11-OBB u otros modelos DOTA) ni de sus metricas, por lo que no se incluyen cifras que no esten verificadas.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre DOTA (15 clases de imagenes aereas); su rendimiento fuera de ese dominio no esta garantizado.
- Las metricas publicadas (rotated AP 34.41) se han medido sobre un subconjunto de 24 imagenes de validacion, no sobre el conjunto completo, por lo que no son directamente comparables con cifras oficiales de DOTA.
- La entrada esta fijada a 1024 x 1024 pixeles; imagenes de otra resolucion deben redimensionarse, lo que puede afectar a objetos pequenos.
- Los pesos convertidos son solo para inferencia; no se pueden entrenar ni ajustar directamente en Core ML.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE para creditos y atribuciones.
- No se han publicado datos sobre sesgos, tasas de falsos positivos ni comportamiento en condiciones de baja iluminacion, nubosidad o imagenes no aereas.
- El paquete Swift dependiente esta en version 0.1.0, lo que sugiere una API joven y potencialmente sujeta a cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iky1e/LibreYOLO26m-obb
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
- Peso original PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb/blob/76655f003dc77931695c51af83ab4034fc903319/LibreYOLO26m-obb.pt
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Libreria Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Codigo de entrenamiento LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Licencia: https://huggingface.co/iky1e/LibreYOLO26m-obb/blob/main/LICENSE
- Creditos: https://huggingface.co/iky1e/LibreYOLO26m-obb/blob/main/NOTICE
