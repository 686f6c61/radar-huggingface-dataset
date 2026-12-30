# iky1e/LibreYOLO26m-cls

## Resumen

LibreYOLO26m-cls es un clasificador de imágenes de tamano medio derivado de la familia LibreYOLO26, entrenado sobre ImageNet con 1.000 clases. Esta ficha concreta corresponde a la conversion a Core ML en precision FP16 realizada por Kyle Howells (usuario iky1e) a partir del modelo original en PyTorch de Xuban Ceccon, publicado como `LibreYOLO/LibreYOLO26m-cls`.

El modelo resuelve clasificacion de imagen completa: dada una imagen de 224 x 224 pixeles, devuelve probabilidades ordenadas sobre las 1.000 etiquetas de ImageNet. Su relevancia practica radica en que permite ejecutar inferencia en dispositivo (iOS 17+ y macOS 14+) mediante el paquete Swift LibreYOLO26, con una latencia medida de 1,09 ms por imagen en un Apple M4, lo que lo hace adecuado para pipelines de vision en tiempo real en aplicaciones nativas de Apple.

La conversion fija las dimensiones de entrada, aplica cuantizacion FP16 y anade metadatos especificos de Swift para simplificar la integracion en Xcode. Los pesos convertidos estan pensados solo para inferencia; para entrenamiento o ajuste fino debe usarse el modelo upstream en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificacion de imagenes (familia YOLO26, variante medium); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilado a `.mlmodelc` por Xcode); el modelo base upstream en `.pt` (PyTorch) |

## Arquitectura y entrenamiento

Se trata de un clasificador de imagenes de la familia LibreYOLO26 en su variante medium (`m`), orientado a clasificacion sobre ImageNet con 1.000 clases. La model card no detalla la arquitectura interna (numero de capas, canales, bloques concretos) ni el procedimiento de entrenamiento del modelo original; esa informacion corresponde al repositorio upstream `LibreYOLO/LibreYOLO26m-cls`.

La innovacion tecnica de esta publicacion es la conversion a Core ML: Kyle Howells tomo `LibreYOLO26m-cls.pt` de Xuban Ceccon y lo convirtio a FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift. El paquete resultante ocupa 15,23 MB en total. La libreria Swift asociada realiza el preprocesado (incluido un recorte central de la imagen para clasificacion) y devuelve las probabilidades ordenadas; por defecto muestra las cinco etiquetas mas probables y permite obtener la distribucion completa con `topK: nil`.

## Capacidades

- Clasificacion de imagen completa sobre 1.000 clases de ImageNet.
- Devuelve probabilidades ordenadas por clase, con configuracion de top-K (por defecto 5, o distribucion completa).
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26 (version 0.1.0).
- Preprocesado integrado en la API Swift: recorte central y normalizacion gestionados por la libreria.
- Reutilizacion del modelo entre frames: la API permite cargar una vez fuera del hilo principal y reutilizar la instancia.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de vision.

## Casos de uso

- Clasificacion en tiempo real en apps iOS y macOS: con 1,09 ms de latencia mediana por imagen en un M4, el modelo puede clasificar fotogramas de camara o video sin bloquear la interfaz, integrándose directamente en el pipeline de captura.
- Etiquetado automatico de bibliotecas fotograficas: la app puede procesar lotes de imagenes localmente y asignar categorias de ImageNet sin enviar datos a la nube, lo que resulta adecuado por privacidad y coste.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o enrutar imagenes antes de modelos mas costosos (deteccion, segmentacion u OCR), aprovechando su bajo coste computacional.
- Moderacion o cribado de contenido en dispositivo: clasificar imagenes subidas por el usuario en categorias conocidas antes de decidir si requieren revision adicional o envio a un servidor.
- Funciones de accesibilidad: describir el contenido principal de una imagen capturada con la camara mediante las etiquetas de ImageNet, con la ventaja de funcionar completamente offline.
- Organizacion y busqueda visual en apps de notas o archivos: indexar imagenes por categoria para permitir busquedas por tipo de objeto sin infraestructura de servidor.
- Prototipado rapido de funciones de vision en Swift: gracias a la API sencilla (`YOLO26Classification`) y a los ejemplos publicados, sirve para validar ideas de producto antes de invertir en modelos personalizados.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre un subconjunto de 1.000 imagenes etiquetadas de validacion de ImageNet. La latencia es la mediana de 30 llamadas en caliente de una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo decodificacion de archivo y carga del modelo.

| Pipeline | Latencia | top-1 % |
|---|---:|---:|
| Swift · Core ML FP16 | 1,09 ms | 76,90 |
| Python · PyTorch FP32 en MPS | 5,27 ms | 77,00 |

La diferencia de top-1 entre FP16 y FP32 es de 0,10 puntos porcentuales en este subconjunto. El autor advierte de que estas puntuaciones parciales y los tiempos dependen del hardware y pueden diferir de la validacion completa y de otros dispositivos.

## Requisitos de hardware

- El paquete Core ML ocupa 15,23 MB en disco; el modelo base en PyTorch no tiene tamano publicado en la informacion disponible.
- Inferencia oficial en iOS 17+ y macOS 14+ sobre hardware Apple con Neural Engine o GPU integrada; el benchmark se realizo en un Apple M4 con 16 GB de memoria unificada.
- No se publican requisitos de VRAM para GPU dedicadas (NVIDIA, AMD) ni resultados en esos entornos.
- No hay datos sobre ejecucion en GPU de consumo tipo RTX 4090; el formato Core ML no esta pensado para ese ecosistema.
- Despliegue: Core ML dentro de apps Xcode (`.mlpackage` compilado a `.mlmodelc`), con la libreria Swift LibreYOLO26 version 0.1.0. Para otros entornos debe usarse el modelo upstream en PyTorch.
- Latencia medida: 1,09 ms por imagen en Core ML FP16 en M4; 5,27 ms en PyTorch FP32 sobre MPS.
- Throughput estimado: no disponible de forma explicita; a partir de la latencia mediana, el orden de magnitud en M4 es de varios cientos de imagenes por segundo en llamadas individuales en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LibreYOLO26m-cls Core ML FP16 (esta ficha) | no disponible | 224 x 224 | 76,90 % (subconjunto de 1.000 imagenes) | Core ML | Apache 2.0 | Hugging Face, iky1e/LibreYOLO26m-cls |
| LibreYOLO26m-cls PyTorch FP32 (base) | no disponible | 224 x 224 | 77,00 % (mismo subconjunto) | PyTorch `.pt` | Apache 2.0 | Hugging Face, LibreYOLO/LibreYOLO26m-cls |
| Otras variantes de la coleccion LibreYOLO26 (30 modelos) | no disponible | no disponible | no disponible | Core ML / PyTorch | Apache 2.0 | Coleccion iky1e/libreyolo26 en Hugging Face |

La comparativa con clasificadores de otras familias (por ejemplo, ResNet o EfficientNet) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imagen completa: no localiza objetos ni devuelve cajas delimitadoras; para deteccion debe usarse otra variante de la familia.
- El limite de 1.000 clases de ImageNet restringe su uso a categorias presentes en ese conjunto; no reconoce conceptos fuera de esas etiquetas.
- La entrada esta fija a 224 x 224 pixeles y la libreria aplica recorte central, lo que puede descartar informacion relevante en imagenes con objetos descentrados o relaciones de aspecto extremas.
- Los pesos convertidos son solo para inferencia; no deben usarse para entrenamiento o ajuste fino, que requieren el modelo upstream en PyTorch.
- Los resultados de precision publicados corresponden a un subconjunto de 1.000 imagenes de validacion, no a la validacion completa de ImageNet, y pueden no ser representativos.
- Las latencias publicadas son especificas de un Apple M4 con 16 GB; el rendimiento en otros dispositivos Apple puede variar.
- Riesgo de sesgo heredado de ImageNet y del dataset de entrenamiento original, no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion; deben consultarse los archivos LICENSE y NOTICE del repositorio para los creditos exigidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26m-cls
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26m-cls
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Libreria Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Coleccion con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
