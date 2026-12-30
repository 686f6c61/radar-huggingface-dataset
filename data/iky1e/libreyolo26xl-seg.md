# iky1e/LibreYOLO26xl-seg

## Resumen

LibreYOLO26xl-seg es un modelo de segmentación de instancias basado en la arquitectura YOLO26 en su variante extra large, entrenado sobre el conjunto de datos COCO con 80 clases. El modelo original en PyTorch fue desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO, y esta ficha corresponde a la conversión a Core ML en precisión FP16 realizada por Kyle Howells (usuario iky1e) para su ejecución nativa en dispositivos Apple.

El modelo resuelve el problema de segmentación de instancias: identifica objetos de 80 categorías y predice una máscara binaria independiente por cada instancia, incluso cuando varios objetos comparten la misma etiqueta. La conversión a Core ML con dimensiones fijas de 640 × 640 píxeles y metadatos específicos para Swift permite integrarlo directamente en aplicaciones iOS 17+ y macOS 14+ sin necesidad de un runtime de PyTorch.

Su relevancia actual radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) para segmentación de instancias en el ecosistema Apple, con una latencia medida de 25,20 ms por imagen en un Apple M4 y un mask AP de 53,70 sobre un subconjunto de 100 imágenes de validación de COCO. El repositorio ocupa aproximadamente 0,1 GB y los paquetes Core ML suman 115,43 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante extra large, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); el modelo base en PyTorch usa .pt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26 en su variante extra large orientada a segmentación de instancias. Se trata de un detector de una sola etapa que, además de predecir cajas delimitadoras y etiquetas de clase, genera una máscara binaria por instancia. La conversión a Core ML fija las dimensiones de entrada en 640 × 640 píxeles y utiliza precisión FP16 para reducir el tamaño y la latencia en hardware Apple.

El modelo original fue entrenado sobre COCO con 80 clases por Xuban Ceccon. No se dispone en la información proporcionada de datos sobre el número de tokens, composición del dataset de entrenamiento, ni sobre si se aplicaron técnicas de refuerzo como RLHF o DPO (no aplicables habitualmente a modelos de visión). La innovación técnica destacable de esta ficha es la conversión a Core ML con metadatos Swift que permiten a la librería LibreYOLO26 for Swift gestionar el preprocesado y devolver por objeto una caja, una etiqueta de clase y una máscara binaria recortada, con coordenadas mapeadas a los píxeles de la imagen original medidas desde la esquina superior izquierda.

## Capacidades

- Segmentación de instancias sobre 80 clases de COCO, con una máscara binaria independiente por cada objeto detectado.
- Detección de objetos con cajas delimitadoras y etiquetas de clase asociadas a cada instancia.
- Diferenciación de instancias múltiples de la misma clase dentro de una misma imagen.
- Inferencia nativa en iOS 17+ y macOS 14+ mediante Core ML.
- Integración con la librería LibreYOLO26 for Swift (versión 0.1.0), que gestiona el preprocesado de la imagen y devuelve resultados estructurados (label, mask.rect, mask.pixels).
- Entrada de imagen fija de 640 × 640 píxeles.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Segmentación de objetos en aplicaciones iOS: integrar el paquete `.mlpackage` en un target de Xcode y ejecutar inferencia on-device con la librería Swift, obteniendo máscaras por instancia para cada objeto detectado en la imagen.
- Procesamiento de vídeo en tiempo real en dispositivos Apple: cargar el modelo una vez fuera del hilo principal y reutilizarlo entre fotogramas, aprovechando la latencia de 25,20 ms por imagen en un Apple M4 para aplicaciones de cámara o análisis de vídeo.
- Edición de imágenes y eliminación de fondos por objeto: usar las máscaras binarias devueltas (píxeles de primer plano a 1 y fondo a 0) para recortar o aislar instancias concretas en herramientas de edición fotográfica.
- Análisis de escenas en aplicaciones de accesibilidad: detectar y segmentar objetos de las 80 clases de COCO para describir o resaltar elementos relevantes en la imagen capturada.
- Automatización de inventario o conteo de objetos: segmentar instancias individuales para contar objetos de una misma clase en una imagen, aprovechando la capacidad de separar instancias con la misma etiqueta.
- Prototipado rápido en macOS: ejecutar el modelo en un Mac con Apple Silicon mediante Core ML para validar pipelines de segmentación antes de portarlos a producción o a otros runtimes.
- Investigación y evaluación de modelos de segmentación: comparar el rendimiento del modelo convertido a FP16 frente al original en PyTorch FP32 (mask AP de 53,70 frente a 53,74 en el subconjunto de validación) para estudiar el impacto de la cuantización.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a un subconjunto de 100 imágenes de validación de COCO etiquetadas, con latencia medida como mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo la decodificación y carga de ficheros.

| Pipeline | Latencia | mask AP |
|---|---:|---:|
| Swift · Core ML FP16 | 25,20 ms | 53,70 |
| Python · PyTorch FP32 en MPS | 109,33 ms | 53,74 |

El autor advierte que estas puntuaciones sobre subconjunto y los tiempos específicos de hardware pueden diferir de los resultados de validación completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los paquetes Core ML suman 115,43 MB en FP16, lo que sugiere un uso de memoria moderado en hardware Apple con memoria unificada.
- GPU recomendadas: hardware Apple con Core ML (iOS 17+ o macOS 14+); las mediciones se realizaron en un Apple M4 con 16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en dispositivos Apple con Apple Silicon; no se proporcionan datos para GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML en Xcode (compilación de `.mlpackage` a `.mlmodelc`), librería LibreYOLO26 for Swift 0.1.0; el modelo base en PyTorch puede ejecutarse con PyTorch sobre MPS (109,33 ms en el benchmark citado).
- Latencia y throughput estimados: 25,20 ms por imagen en Swift con Core ML FP16 en Apple M4 (mediana de 30 llamadas en caliente); no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl-seg (Core ML FP16) | no disponible | 640 × 640 píxeles | mask AP 53,70 (subconjunto COCO, 100 imágenes) | Apache 2.0 | Hugging Face (iky1e/LibreYOLO26xl-seg) |
| LibreYOLO26xl-seg (PyTorch FP32) | no disponible | 640 × 640 píxeles | mask AP 53,74 (subconjunto COCO, 100 imágenes) | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26xl-seg) |
| Otras variantes LibreYOLO26 | no disponible | no disponible | no disponible | Apache 2.0 | Colección en Hugging Face (30 modelos) |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos comparables de otras familias (por ejemplo, otras arquitecturas de segmentación de instancias), por lo que la comparativa se limita a las variantes del propio proyecto LibreYOLO26.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al estar entrenado sobre COCO, hereda las limitaciones de cobertura y representación de ese conjunto de datos.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo se traduce en falsos positivos o máscaras imprecisas en objetos ocluidos o de clases poco representadas.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; la entrada es una imagen fija de 640 × 640 píxeles.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se recomienda revisar el fichero NOTICE para créditos. Los pesos convertidos son solo para inferencia; para entrenamiento o fine-tuning debe usarse el proyecto upstream LibreYOLO26.
- Caveats para producción: las puntuaciones de mask AP y las latencias publicadas corresponden a un subconjunto de 100 imágenes y a un hardware concreto (Apple M4), por lo que pueden diferir en validación completa y en otros dispositivos. La conversión fija las dimensiones de imagen a 640 × 640, lo que requiere redimensionar las entradas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26xl-seg
- Modelo base en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg
- Peso original en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg/blob/0d952f8090dcb27300190b686f638b35ab7e0075/LibreYOLO26xl-seg.pt
- Librería Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Colección de los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
