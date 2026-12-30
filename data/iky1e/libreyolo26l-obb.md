# iky1e/LibreYOLO26l-obb

## Resumen

LibreYOLO26l-obb es un detector de objetos orientados (oriented object detection, OBB) de la familia LibreYOLO26, en su variante "large" entrenada sobre el conjunto DOTA con 15 clases. Este repositorio concreto, publicado por el usuario iky1e, es una conversion a Core ML en precision FP16 del modelo original en PyTorch de LibreYOLO/LibreYOLO26l-obb, pensada para ejecutarse en iOS 17+ y macOS 14+ mediante el paquete Swift LibreYOLO26.

El modelo resuelve la deteccion de objetos en imagenes aereas donde las cajas axis-aligned no son adecuadas: predice cajas rotadas que siguen el angulo de cada objeto, devolviendo angulos en sentido horario, cuatro esquinas y etiquetas de clase. La entrada fija es de 1024 x 1024 pixeles.

Su relevancia practica reside en que permite desplegar un detector orientado de alta resolucion directamente en dispositivos Apple con aceleracion Core ML, con una latencia medida de 38,67 ms por imagen en un Apple M4, frente a 130,73 ms del modelo PyTorch FP32 sobre MPS. Los pesos conservan la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos orientados (familia YOLO26, variante large); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada fija de 1024 x 1024 pixeles |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base en PyTorch se distribuye en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); modelo base en PyTorch (.pt) |
| Tamano del repositorio | 0,1 GB (paquetes Core ML: 64,74 MB) |
| Pipeline | object-detection |
| Clases | 15 clases del conjunto DOTA |
| Resolucion de entrada | 1024 x 1024 |

## Arquitectura y entrenamiento

Se trata de un detector de objetos orientados de la familia LibreYOLO26 en variante large, entrenado sobre el conjunto DOTA con 15 categorias. La model card no detalla la arquitectura interna (bloques, cabezas de deteccion, funcion de perdida) ni el numero de parametros, por lo que esos datos quedan como no disponibles.

La innovacion destacable de este repositorio es la conversion del modelo PyTorch original a Core ML en FP16 con dimensiones de imagen fijas y metadatos Swift, realizada por Kyle Howells a partir del archivo LibreYOLO26l-obb.pt de Xuban Ceccon. Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream LibreYOLO26. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste adicionales.

## Capacidades

- Deteccion de objetos orientados en imagenes aereas: devuelve cajas rotadas con angulo en sentido horario, cuatro esquinas y etiqueta de clase.
- Clasificacion en 15 categorias del conjunto DOTA.
- Procesamiento de imagenes de 1024 x 1024 pixeles con preprocesado y postprocesado gestionados por la API Swift.
- Mapeo de resultados a pixeles de la imagen original medidos desde la esquina superior izquierda.
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante Core ML.
- Reutilizacion del modelo entre fotogramas: la API recomienda cargarlo una vez fuera del hilo principal.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Inspeccion de imagenes aereas y satelitales: el modelo detecta objetos con orientacion arbitraria (por ejemplo, barcos, aviones o vehiculos) en imagenes de 1024 x 1024, donde las cajas axis-aligned introducirian error de localizacion.
- Aplicaciones moviles de analisis de terreno en iOS: al estar en Core ML FP16, puede integrarse en una app nativa que procese capturas aereas o imagenes de dron directamente en el dispositivo, sin enviar datos a la nube.
- Procesamiento en tiempo casi real en macOS: con 38,67 ms por imagen en un Apple M4, es adecuado para flujos de inspeccion donde se analizan varias imagenes por segundo en un Mac.
- Automatizacion de inventario en imagenes de dron: la deteccion de 15 clases DOTA permite contar y localizar elementos de forma orientada en mosaicos aereos.
- Pipelines de teledeteccion en el borde: el modelo puede ejecutarse en un dispositivo Apple para prefiltrar regiones de interes antes de un analisis mas costoso en servidor.
- Prototipado rapido con Xcode: el paquete .mlpackage se anade directamente a un target de Xcode y se compila a .mlmodelc, lo que simplifica la integracion en demos y pruebas de concepto mediante las apps de ejemplo del autor.

## Benchmarks y rendimiento

Los datos publicados por el autor se miden sobre 24 imagenes de validacion DOTA etiquetadas, con latencia mediana de 30 llamadas en caliente sobre un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado y excluyendo la decodificacion y carga de archivos.

| Pipeline | Latencia | rotated AP |
|---|---:|---:|
| Swift · Core ML FP16 | 38,67 ms | 38,67 |
| Python · PyTorch FP32 on MPS | 130,73 ms | 38,75 |

El autor advierte de que estas puntuaciones sobre subconjunto y los tiempos dependientes del hardware pueden diferir de los resultados de validacion completa y del rendimiento en otros dispositivos. No se han publicado en la informacion disponible resultados de benchmarks completos sobre el conjunto DOTA de validacion.

## Requisitos de hardware

- VRAM/memoria: los paquetes Core ML ocupan 64,74 MB en disco; el modelo FP16 se ejecuta en memoria unificada de Apple Silicon, con 16 GB en el equipo de referencia.
- GPU recomendadas: Apple Silicon con Core ML (la medicion de referencia es un Apple M4 con 16 GB). No se proporcionan datos para GPU NVIDIA ni AMD.
- Compatibilidad de sistema: iOS 17+ y macOS 14+.
- Cabe en dispositivos consumer Apple (iPhone y Mac con Apple Silicon); no hay informacion sobre su ejecucion en GPU de escritorio convencionales.
- Opciones de despliegue: Core ML mediante el paquete Swift LibreYOLO26 (version 0.1.0) y Xcode; el modelo base PyTorch puede ejecutarse con PyTorch sobre MPS.
- Latencia y throughput estimados: 38,67 ms por imagen en Apple M4 (mediana de 30 llamadas en caliente, incluyendo preprocesado y postprocesado). No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Latencia | rotated AP | Licencia |
|---|---|---|---|---|---|---|
| LibreYOLO26l-obb (Core ML FP16) | no disponible | 1024 x 1024 | Core ML | 38,67 ms (M4) | 38,67 (subconjunto de 24 imagenes) | Apache 2.0 |
| LibreYOLO26l-obb (PyTorch FP32) | no disponible | 1024 x 1024 | PyTorch (.pt) | 130,73 ms (MPS) | 38,75 (subconjunto de 24 imagenes) | Apache 2.0 |

No se dispone en la informacion proporcionada de datos de otros detectores orientados comparables (por ejemplo, variantes de YOLO orientadas de terceros), por lo que la comparativa se limita a las dos implementaciones del mismo modelo.

## Limitaciones y advertencias

- Los pesos convertidos son solo para inferencia; no deben usarse para entrenamiento o ajuste fino, que requieren el repositorio upstream LibreYOLO26.
- Las metricas de rotated AP se han calculado sobre un subconjunto de 24 imagenes de validacion DOTA, por lo que no son representativas del rendimiento completo.
- La latencia medida corresponde a un Apple M4 con 16 GB; el rendimiento en otros dispositivos puede variar.
- La entrada esta fijada a 1024 x 1024 pixeles, lo que limita el uso con imagenes de otras resoluciones sin reescalado.
- Modelo especializado en imagenes aereas DOTA con 15 clases; no es un detector generico y su rendimiento fuera de ese dominio no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica en el sentido linguistico) ni limitaciones especificas de clases.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los creditos indicados en el archivo NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26l-obb
- Modelo base en PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Peso original LibreYOLO26l-obb.pt: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb/blob/93c4dadba8ea92166f5f941806c43f0260d9eb30/LibreYOLO26l-obb.pt
- Libreria Swift LibreYOLO26: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion de los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
