# iky1e/LibreYOLO26n-cls

## Resumen

LibreYOLO26n-cls (Core ML) es la conversion a Core ML en precision FP16 del clasificador de imagenes nano LibreYOLO26n-cls, desarrollado originalmente por Xuban Ceccon dentro del proyecto LibreYOLO y convertido por Kyle Howells (iky1e). El modelo resuelve clasificacion de imagen completa sobre las 1.000 clases de ImageNet, devolviendo probabilidades ordenadas para toda la imagen.

La relevancia de esta variante concreta es su empaquetado para el ecosistema Apple: se distribuye como paquetes `.mlpackage` que Xcode compila a `.mlmodelc`, y se ejecuta en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26. Al ser un modelo nano con pesos FP16, su huella es minima (5,82 MB en total) y la latencia medida en un Apple M4 es de 0,53 ms por imagen, lo que lo hace apto para inferencia en tiempo real en dispositivo.

No es un modelo de lenguaje: no tiene parametros en el sentido de un LLM ni ventana de contexto textual. Las filas de la tabla de especificaciones que no aplican a un clasificador de imagen se marcan como "no disponible" o "no aplica".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLO26 en variante de clasificacion (nano), convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada fija de 224 x 224 px) |
| Tipos de cuantizacion | FP16 (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible (salida en etiquetas de clase de ImageNet) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilado a `.mlmodelc` por Xcode) |

## Arquitectura y entrenamiento

El modelo es la variante de clasificacion de la familia LibreYOLO26 en tamano nano, derivada de la arquitectura YOLO26. La model card no detalla la arquitectura interna, el numero de capas ni el esquema de entrenamiento del modelo original; unicamente indica que la entrada es una imagen de 224 x 224 px y que la salida es una distribucion de probabilidades sobre 1.000 clases de ImageNet. El modelo base es `LibreYOLO/LibreYOLO26n-cls`, entrenado por Xuban Ceccon.

La innovacion de esta publicacion es la conversion: Kyle Howells transformo el checkpoint PyTorch `LibreYOLO26n-cls.pt` a Core ML con dimensiones de imagen fijas, metadatos Swift y precision FP16. Los pesos convertidos son solo para inferencia; para entrenamiento o fine-tuning hay que usar el repositorio upstream de LibreYOLO26. La libreria Swift se encarga del preprocesado (recorte central de la imagen) y del postprocesado (devolucion de probabilidades ordenadas, con top-5 por defecto y `topK: nil` para la distribucion completa).

## Capacidades

- Clasificacion de imagen completa sobre 1.000 clases de ImageNet.
- Salida de probabilidades ordenadas por clase, con top-k configurable (5 por defecto).
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante Core ML y el paquete Swift LibreYOLO26 (version 0.1.0).
- Preprocesado integrado en la API Swift: recorte central y redimensionado a 224 x 224.
- Ejecucion en CPU/GPU/Neural Engine de Apple a traves de Core ML (el backend concreto depende de la configuracion del runtime).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de vision generativa: solo etiquetado de imagen.

## Casos de uso

- Clasificacion en tiempo real en apps iOS: con 0,53 ms por imagen en un M4, el modelo puede clasificar cada fotograma de una camara a 60 fps o mas, integrandose en un pipeline de Vision/Core ML sin bloquear el hilo principal.
- Etiquetado automatico de fotos en la biblioteca del dispositivo: al ocupar 5,82 MB y ejecutarse en local, permite categorizar miles de imagenes sin enviar datos a la nube ni consumir red.
- Filtrado previo en apps de camara o escaneo: usar la clasificacion top-1 para descartar rapidamente imagenes que no pertenecen a la categoria esperada antes de aplicar un modelo mayor o un OCR.
- Prototipado rapido de funciones de vision en macOS: la API Swift devuelve etiquetas y confidencias en pocas lineas, lo que facilita validar una idea de producto antes de invertir en un modelo mayor.
- Clasificacion offline en entornos sin conectividad: al ser un modelo local de bajo coste, es adecuado para apps de campo, educacion o dispositivos gestionados donde no se permite salida a red.
- Benchmarking y comparacion de backends en Apple Silicon: el par Core ML FP16 frente a PyTorch FP32 en MPS (0,53 ms frente a 3,09 ms) sirve como referencia para medir el impacto de la conversion en otros modelos del mismo proyecto.
- Componente auxiliar en pipelines de vision: como etapa de pre-clasificacion para enrutar imagenes hacia modelos especializados (deteccion, segmentacion, OCR) segun la clase predicha.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre 1.000 imagenes etiquetadas de validacion de ImageNet. La latencia es la mediana de 30 llamadas en caliente con una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo decodificacion de fichero y carga del modelo.

| Pipeline | Latencia | top-1 % |
|---|---:|---:|
| Swift · Core ML FP16 | 0,53 ms | 69,60 |
| Python · PyTorch FP32 en MPS | 3,09 ms | 69,40 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes de hardware pueden diferir de la validacion completa y del rendimiento en otros dispositivos.

## Requisitos de hardware

- Huella en disco: 5,82 MB para el conjunto de paquetes Core ML.
- Memoria en inferencia: no se publica cifra explicita; por el tamano del modelo es del orden de decenas de MB, dominada por el buffer de la imagen de entrada.
- Plataformas soportadas: iOS 17 o superior y macOS 14 o superior.
- Hardware de referencia medido: Apple M4 con 16 GB de memoria unificada.
- No esta pensado para GPU de servidor (A100, H100, RTX 4090); es un artefacto Core ML para el ecosistema Apple.
- Despliegue: integracion en Xcode anadiendo `LibreYOLO26n-cls.mlpackage` al target (con Core ML Model Class Generation Language en None) y uso del paquete Swift LibreYOLO26 0.1.0. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 0,53 ms por imagen en Core ML FP16 sobre M4; throughput no publicado de forma explicita, pero implicaria del orden de miles de imagenes por segundo en ese hardware si se encadenan llamadas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros clasificadores de imagen. La unica comparacion interna es la del propio modelo frente a su version PyTorch FP32 en MPS, recogida en la seccion de benchmarks. Como referencia de categoria, el modelo compite con clasificadores ligeros tipo MobileNet o EfficientNet, pero no hay datos en la informacion proporcionada para establecer una comparativa numerica.

## Limitaciones y advertencias

- Solo clasifica la imagen completa: no localiza objetos ni devuelve cajas, y la libreria aplica recorte central, lo que puede perder informacion en imagenes con el sujeto descentrado.
- Salida restringida a las 1.000 clases de ImageNet; cualquier categoria fuera de ese conjunto se mapeara a la clase mas parecida con posible confianza alta.
- Las puntuaciones de 69,60 % top-1 corresponden a un subconjunto de 1.000 imagenes de validacion, no a la validacion completa; no deben extrapolarse sin verificar.
- Las latencias son especificas de un Apple M4 con 16 GB; en dispositivos iPhone o Mac inferiores pueden ser mayores.
- Los pesos estan pensados solo para inferencia; para entrenar o hacer fine-tuning hay que acudir al repositorio upstream de LibreYOLO26.
- Requiere iOS 17+ o macOS 14+; no funciona en versiones anteriores del sistema.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE con las atribuciones.
- No hay informacion sobre sesgos del modelo; al estar entrenado sobre ImageNet hereda los sesgos de etiquetado de ese dataset.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26n-cls
- Modelo base PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26n-cls
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Libreria Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Apps de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
