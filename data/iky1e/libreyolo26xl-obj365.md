# iky1e/LibreYOLO26xl-obj365

## Resumen

LibreYOLO26xl-obj365 es un detector de objetos de la familia LibreYOLO26 en su variante extra large (xl), entrenado sobre el conjunto Objects365 y capaz de localizar objetos en 365 categorias, frente a las 80 clases tipicas de COCO. El modelo original en PyTorch fue desarrollado por Xuban Ceccon dentro del proyecto LibreYOLO; esta ficha corresponde a la conversion a Core ML en precision FP16 realizada por Kyle Howells y publicada por el usuario iky1e.

La relevancia de esta version concreta es su orientacion a despliegue en el ecosistema Apple: se ejecuta en iOS 17 o superior y macOS 14 o superior mediante el paquete Swift LibreYOLO26, con entrada fija de 640 x 640 pixeles y salida de cajas alineadas a los ejes, etiquetas de clase y puntuaciones de confianza. Segun las mediciones del autor, la pipeline Core ML FP16 tarda 22,94 ms por imagen en un Apple M4 con 16 GB de memoria unificada, frente a 92,20 ms de la pipeline PyTorch FP32 sobre MPS.

El repositorio ocupa aproximadamente 0,1 GB y los paquetes Core ML suman 111,46 MB. La licencia es Apache 2.0 y los pesos convertidos estan pensados solo para inferencia; para entrenamiento o ajuste fino debe utilizarse el modelo original de LibreYOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector de objetos de la familia LibreYOLO26; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de vision, entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | No aplica (deteccion de objetos sobre imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); el modelo base esta en PyTorch (.pt) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de LibreYOLO26xl ni los detalles del entrenamiento: no se indican numero de parametros, capas, mecanismos de atencion ni volumen o composicion de los datos de entrenamiento. Lo unico documentado es que se trata de un detector de objetos de la familia LibreYOLO26 en variante extra large, entrenado sobre Objects365 con 365 clases, y que el modelo aqui publicado es una conversion a Core ML FP16 con dimensiones de imagen fijas y metadatos Swift.

La conversion la realizo Kyle Howells a partir del archivo LibreYOLO26xl-obj365.pt de Xuban Ceccon. Los pesos convertidos estan destinados exclusivamente a inferencia; el entrenamiento y el ajuste fino deben hacerse con el codigo upstream de LibreYOLO26. No se documenta en la informacion disponible si hubo tecnicas como decodificacion especulativa, aumento de datos o estrategias de destilacion.

## Capacidades

- Deteccion de objetos en imagenes con 365 categorias de Objects365, una taxonomia mas amplia que las 80 clases de COCO.
- Localizacion mediante cajas delimitadoras alineadas a los ejes, con etiqueta de clase y puntuacion de confianza por deteccion.
- Entrada de imagen fija de 640 x 640 pixeles; la libreria Swift se encarga del preprocesado y devuelve coordenadas mapeadas a los pixeles de la imagen original medidas desde la esquina superior izquierda.
- Ejecucion en dispositivos Apple: iOS 17 o superior y macOS 14 o superior a traves del paquete Swift LibreYOLO26 (version 0.1.0).
- Inferencia asincrona en Swift mediante `model.predict(image)`, pensada para reutilizar el modelo entre fotogramas.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision para deteccion.

## Casos de uso

- Deteccion de objetos en apps iOS: integrar el paquete .mlpackage en un target de Xcode y usar la API Swift para localizar objetos en fotos o fotogramas de camara, aprovechando la latencia de 22,94 ms por imagen medida en un M4.
- Procesado de video en tiempo real en dispositivos Apple: cargar el modelo una vez fuera del hilo principal y reutilizarlo entre fotogramas, con la inferencia asincrona de `predict(image)` para mantener el flujo de la camara.
- Catalogacion de imagenes con taxonomia amplia: las 365 clases de Objects365 permiten etiquetar productos, escenas o contenidos con una granularidad mayor que un detector COCO de 80 clases.
- Aplicaciones de accesibilidad en macOS e iOS: describir la presencia y posicion de objetos en una imagen capturada, convirtiendo las cajas devueltas en coordenadas de pantalla o de la foto original.
- Automatizacion de flujos de trabajo en macOS: procesar lotes de imagenes locales con un modelo que no requiere GPU dedicada ni servicios en la nube, al ejecutarse sobre memoria unificada de Apple.
- Prototipado de pipelines de vision antes de pasar a produccion: usar la version Core ML para validar el comportamiento en dispositivo y comparar con la pipeline PyTorch FP32 sobre MPS (92,20 ms) antes de decidir el despliegue final.
- Investigacion comparativa de detectores: emplear la version FP16 como referencia de rendimiento en Apple Silicon frente a implementaciones PyTorch, con el protocolo de medicion publicado por el autor.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor usan 100 imagenes etiquetadas del conjunto de validacion de Objects365 y latencias medianas de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo la decodificacion y carga de archivos.

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 22,94 ms | 42,79 |
| Python · PyTorch FP32 on MPS | 92,20 ms | 42,34 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, sobre el conjunto completo de validacion de Objects365).

## Requisitos de hardware

- Los paquetes Core ML suman 111,46 MB en disco, lo que da una idea del tamano del modelo en FP16.
- Ejecucion prevista en dispositivos Apple con iOS 17 o superior y macOS 14 o superior; la medicion de referencia se hizo en un Apple M4 con 16 GB de memoria unificada.
- No se especifica VRAM ni memoria minima requerida en la informacion disponible.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para aceleradores no Apple en esta version Core ML.
- Opciones de despliegue documentadas: Core ML en apps Xcode (paquete .mlpackage compilado a .mlmodelc) con el paquete Swift LibreYOLO26 0.1.0; para otros entornos debe usarse el modelo base PyTorch de LibreYOLO.
- Latencia medida: 22,94 ms por imagen en Core ML FP16 y 92,20 ms en PyTorch FP32 sobre MPS, en Apple M4 con 16 GB. No se publica throughput para lotes.

## Comparativa con modelos similares

| Modelo | Clases | Formato | Licencia | Contexto de despliegue | Rendimiento publicado |
|---|---|---|---|---|---|
| LibreYOLO26xl-obj365 (Core ML FP16) | 365 (Objects365) | Core ML | Apache 2.0 | iOS 17+, macOS 14+ | 42,79 box AP (subconjunto de 100 imagenes), 22,94 ms en M4 |
| LibreYOLO26xl-obj365 (PyTorch FP32) | 365 (Objects365) | PyTorch (.pt) | Apache 2.0 | Entrenamiento, ajuste fino e inferencia general | 42,34 box AP (mismo subconjunto), 92,20 ms en MPS |
| Detector COCO de 80 clases de la familia LibreYOLO26 | 80 (COCO) | No disponible en la informacion | Apache 2.0 (segun la coleccion del autor) | No disponible | No disponible |

La model card menciona que la coleccion del autor incluye 30 modelos LibreYOLO26, pero no se proporcionan datos comparativos de otros detectores de la misma categoria (por ejemplo, variantes de YOLO de terceros) en la informacion disponible.

## Limitaciones y advertencias

- Los pesos publicados son solo para inferencia; no deben usarse para entrenamiento ni ajuste fino, para lo cual hay que acudir al repositorio upstream de LibreYOLO26.
- La entrada esta fijada a 640 x 640 pixeles, lo que limita la deteccion de objetos muy pequenos en imagenes de alta resolucion sin reescalado previo.
- Las puntuaciones de 42,79 box AP corresponden a un subconjunto de 100 imagenes de validacion, no al conjunto completo; el rendimiento real puede diferir.
- Los tiempos de latencia son especificos de un Apple M4 con 16 GB y pueden variar en otros dispositivos; no se documenta rendimiento en hardware no Apple.
- La taxonomia de Objects365 (365 clases) puede no coincidir con las clases esperadas en una aplicacion concreta, lo que exigira mapeo o filtrado posterior.
- No se documentan sesgos del modelo, riesgos de alucinacion (no aplica a un detector) ni limitaciones por idioma; la model card no incluye analisis de sesgo ni evaluacion de robustez.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones indicadas en el archivo NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26xl-obj365
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Peso original .pt: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365/blob/db58e86b5ed52039cd7655197ee497c245fa49e0/LibreYOLO26xl-obj365.pt
- Libreria Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion de 30 modelos LibreYOLO26: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
