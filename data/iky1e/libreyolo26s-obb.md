# iky1e/LibreYOLO26s-obb

## Resumen

LibreYOLO26s-obb es un modelo de deteccion de objetos orientados (oriented object detection, OBB) de tamano pequeno, derivado de LibreYOLO26s-obb y entrenado sobre el conjunto de datos DOTA para 15 categorias. Este repositorio concreto, publicado por el usuario iky1e, contiene una conversion a Core ML en FP16 del modelo original en PyTorch, pensada para su ejecucion en dispositivos Apple con iOS 17 o superior y macOS 14 o superior.

El modelo resuelve la deteccion de objetos en imagenes aereas y de teledeteccion prediciendo cajas delimitadoras rotadas que siguen la orientacion de cada objeto, algo que los detectores de cajas alineadas a los ejes no capturan bien en este dominio. La conversion permite ejecutar el detector de forma nativa en el cliente con el paquete Swift LibreYOLO26, sin depender de un servidor.

Es relevante ahora porque reduce la inferencia a unos 22 ms por imagen de 1024 x 1024 en un chip Apple M4, con un paquete Core ML de 19,38 MB, lo que facilita desplegar deteccion orientada en movil y escritorio Apple. El modelo base tiene licencia Apache 2.0 y esta pensado unicamente para inferencia; el entrenamiento y el ajuste fino deben hacerse sobre el modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (detector de objetos orientado, familia LibreYOLO26); no se detalla la variante interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 1024 x 1024 pixeles) |
| Tipos de cuantizacion | FP16 en Core ML |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); el original es PyTorch (.pt) |
| Tarea | object-detection (OBB) |
| Clases | 15 (conjunto DOTA) |
| Entrada | imagen de 1024 x 1024 |
| Salida | cajas rotadas con cuatro esquinas, angulo en grados y etiqueta de clase |
| Tamano del repo | 0.0 GB (paquetes Core ML: 19,38 MB) |

## Arquitectura y entrenamiento

El modelo original es LibreYOLO26s-obb, un detector de objetos orientados de tamano "s" (small) desarrollado por Xuban Ceccon dentro de la familia LibreYOLO26, con arquitectura YOLO y salida orientada por encima del pipeline habitual de deteccion. Se entrena sobre DOTA, un conjunto de imagenes aereas de teledeteccion anotado con 15 categorias, y predice cajas rotadas ajustadas al angulo de cada objeto. La informacion proporcionada no detalla el numero de parametros, la composicion exacta del dataset, el numero de tokens o muestras de entrenamiento ni si se aplicaron etapas de RLHF o DPO; tampoco se describe ninguna innovacion concreta como decodificacion especulativa o atencion lineal.

Este repositorio es una conversion realizada por Kyle Howells a Core ML FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift. La conversion elimina las dependencias de PyTorch y H100 en escritorio, permitiendo que el modelo se ejecute en el motor Core ML de Apple; los pesos convertidos son solo para inferencia y el entrenamiento o ajuste fino debe realizarse sobre el modelo original LibreYOLO26s-obb. El paquete Swift LibreYOLO26 (version 0.1.0) se encarga del preprocesado y devuelve las cajas rotadas con angulo en sentido horario, cuatro esquinas y etiquetas de clase, mapeadas a pixeles de la imagen original desde la esquina superior izquierda.

## Capacidades

- Deteccion de objetos orientados en imagenes aereas con 15 categorias del conjunto DOTA.
- Prediccion de cajas delimitadoras rotadas con angulo y cuatro esquinas, adecuadas para objetos con orientacion arbitraria.
- Preprocesado y postprocesado incluidos en el paquete Swift, que mapea resultados a coordenadas de la imagen original.
- Inferencia local en dispositivo con Core ML en iOS 17 y macOS 14, sin servidor.
- Ejecucion de inferencia en FP16 con un unico pase de imagen fija de 1024 x 1024.
- No se describen capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, audio o multilingue; no disponibles.

## Casos de uso

- Aplicaciones moviles de inspeccion de campo: el modelo se ejecuta directamente en un iPhone o iPad con Core ML y devuelve cajas rotadas sobre imagenes de dron o satelite, sin subir datos a la nube.
- Analisis de imagenes de satelite en macOS: un flujo de escritorio puede integrar el paquete Core ML para detectar barcos, aviones o depositos con orientacion sobre recortes de 1024 x 1024.
- Procesamiento por lotes en Apple Silicon: usando el paquete Swift o el modelo PyTorch original con MPS, se pueden clasificar y localizar objetos en conjuntos de imagenes aereas con latencias de decenas de milisegundos.
- Aplicaciones de gestion de desastres y seguimiento de cambios en infrastructura, donde las cajas alineadas a los ejes introducen errores en objetos orientados como barcos o puentes.
- Prototipado rapido de modelos de teledeteccion en apps Swift: el paquete LibreYOLO26 incluye apps de ejemplo que permiten cargar el modelo una vez y reutilizarlo entre fotogramas.
- Filtrado y anotacion asistida de datasets DOTA: el detector orientado puede preetiquetar imagenes para revisarlas a posteriori, aprovechando sus 15 categorias y la salida con angulo y esquinas.
- Integracion en pipelines de cartografia y vigilancia maritima con inferencia en el dispositivo para reducir la latencia y mantener la privacidad de las imagenes.

## Benchmarks y rendimiento

Los resultados proceden de una submuestra de 24 imagenes de validacion anotadas de DOTA, medidos con la mediana de 30 llamadas en caliente a una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado (sin decodificacion de archivo ni carga).

| Pipeline | Latencia | rotated AP |
|---|---:|---:|
| Swift + Core ML FP16 | 22,07 ms | 36,92 |
| Python + PyTorch FP32 en MPS | 60,09 ms | 36,83 |

No se han publicado resultados de benchmarks sobre el conjunto de validacion completo en la informacion disponible; el autor advierte de que los puntajes y tiempos de esta submuestra pueden diferir de resultados completos y de otros dispositivos.

## Requisitos de hardware

- Inferencia nativa en dispositivos Apple con iOS 17 o superior y macOS 14 o superior, mediante Core ML.
- El paquete Core ML pesa 19,38 MB en FP16, por lo que cabe con holgura en cualquier movil o Mac moderno; no se requieren GPU dedicadas.
- Latencias medidas en Apple M4 con 16 GB de memoria unificada: 22,07 ms por imagen de 1024 x 1024 con Core ML FP16.
- El modelo original PyTorch puede ejecutarse en Apple Silicon con MPS (60,09 ms por imagen en la medicion de referencia) y, presumiblemente, en GPU NVIDIA mediante PyTorch/ONNX, aunque no se han publicado esos datos.
- No se especifica VRAM necesaria para el modelo PyTorch ni compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, dado que es un detector de vision y no un modelo de lenguaje.
- Opciones de despliegue: Core ML + Swift (LibreYOLO26 for Swift 0.1.0), y PyTorch para entrenamiento y ajuste fino.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables dentro de la informacion proporcionada para construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26s-obb (Core ML FP16) | no disponible | no disponible (imagen 1024 x 1024) | rotated AP 36,92 en submuestra de 24 imagenes DOTA | Apache 2.0 | Hugging Face (este repo) |
| LibreYOLO26s-obb (PyTorch FP32) | no disponible | no disponible (imagen 1024 x 1024) | rotated AP 36,83 en la misma submuestra | Apache 2.0 | Hugging Face (modelo original) |
| Otros detectores orientados (DOTA) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos convertidos son solo para inferencia; para entrenar o ajustar fino hay que usar el modelo PyTorch original de LibreYOLO26.
- Los resultados de rotated AP (36,92) se han medido sobre una submuestra de 24 imagenes de validacion, no sobre el conjunto completo; el rendimiento real puede variar.
- La entrada esta fijada a 1024 x 1024; imagenes de otras dimensiones deben redimensionarse o recortarse, lo que puede afectar a la deteccion de objetos pequenos.
- Los tiempos de latencia son especificos de un Apple M4 con 16 GB de memoria unificada; en otros dispositivos puede haber diferencias notables.
- Limitado a las 15 clases de DOTA; no detecta categorias fuera de ese conjunto.
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios distintos a la teledeteccion aerea.
- Como todo detector, puede producir falsos positivos y falsos negativos, y la salida de angulos y cajas debe validarse antes de usarla en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones indicadas en el archivo NOTICE del repositorio.
- Es necesario fijar Core ML Model Class Generation Language a "None" en Xcode y mantener intactas las carpetas del paquete .mlpackage.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iky1e/LibreYOLO26s-obb
- Modelo original: https://huggingface.co/LibreYOLO/LibreYOLO26s-obb
- Coleccion con los 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Libreria Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Resultados de benchmarks y protocolo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Codigo fuente de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
