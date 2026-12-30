# iky1e/LibreYOLO26l-obj365

## Resumen

LibreYOLO26l-obj365 es un detector de objetos de la familia LibreYOLO26 en su variante grande (l), entrenado sobre el conjunto Objects365 con 365 clases. Esta ficha corresponde concretamente a la conversión a Core ML en precisión FP16 realizada por Kyle Howells a partir del modelo PyTorch original de Xuban Ceccon, publicada bajo el identificador iky1e/LibreYOLO26l-obj365. El resultado es un paquete `.mlpackage` de 63,70 MB pensado para ejecutarse en iOS 17 o superior y macOS 14 o superior mediante la librería LibreYOLO26 para Swift.

Su relevancia radica en dos factores. Primero, amplía el vocabulario de detección de las 80 clases de COCO a 365 categorías de Objects365, lo que cubre objetos cotidianos que los detectores COCO habituales no reconocen. Segundo, ofrece una ruta de despliegue nativa en el ecosistema Apple con latencias muy bajas: 14,80 ms de mediana en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado, frente a 54,34 ms del mismo modelo en PyTorch FP32 sobre MPS.

La entrada es una imagen fija de 640 × 640 píxeles y la salida son cajas alineadas con los ejes, etiquetas de clase y puntuaciones de confianza, mapeadas a píxeles de la imagen original medidas desde la esquina superior izquierda. Los pesos conservan la licencia Apache 2.0 del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia LibreYOLO26 (variante large); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base upstream esta en FP32 |
| Idiomas soportados | no disponible (las etiquetas de clase son nombres de categoria de Objects365) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (compilado a `.mlmodelc` por Xcode); el modelo base upstream esta en PyTorch `.pt` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia LibreYOLO26, en concreto la variante large entrenada sobre Objects365, un conjunto de anotaciones con 365 categorias de objetos. La model card no detalla la arquitectura interna (backbone, neck, cabeza de deteccion), el numero de parametros ni el volumen de datos de entrenamiento, por lo que esos datos quedan como no disponibles.

La contribucion tecnica de esta publicacion concreta es la conversion a Core ML en FP16 con dimensiones de imagen fijas y metadatos de modelo para Swift, realizada por Kyle Howells a partir del checkpoint PyTorch `LibreYOLO26l-obj365.pt` de Xuban Ceccon. Los pesos convertidos son solo para inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream de LibreYOLO26. La libreria Swift se encarga del preprocesado de la imagen y devuelve cajas, etiquetas y confianza ya mapeadas al espacio de la imagen de origen.

## Capacidades

- Deteccion de objetos en imagenes con 365 categorias de Objects365, un vocabulario mas amplio que las 80 clases de COCO.
- Salida de cajas delimitadoras alineadas con los ejes, etiquetas de clase y puntuaciones de confianza.
- Mapeo automatico de las detecciones a pixeles de la imagen original, medidas desde la esquina superior izquierda.
- Ejecucion nativa en iOS 17+ y macOS 14+ mediante Core ML y la libreria LibreYOLO26 para Swift.
- Inferencia en FP16 con entrada fija de 640 × 640 píxeles.
- Reutilizacion del modelo entre fotogramas: la API Swift permite cargarlo una vez fuera del hilo principal y reutilizarlo en streaming de video.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Deteccion de objetos en apps iOS: integrar el `.mlpackage` en un target de Xcode y usar `YOLO26Detection` para localizar objetos en fotos capturadas por el usuario, con la ventaja de que el modelo pesa 63,70 MB y no requiere conexion a red.
- Procesamiento de video en tiempo real en dispositivos Apple: cargar el modelo una vez y reutilizarlo fotograma a fotograma; con 14,80 ms de mediana en un M4, el margen para 30-60 fps es amplio incluso sumando captura y renderizado.
- Inventario y catalogacion visual: las 365 clases de Objects365 permiten etiquetar productos y objetos cotidianos que quedan fuera de las 80 clases de COCO, en flujos de escaneo con la camara del iPhone o del Mac.
- Automatizacion de accesibilidad: describir el entorno de una imagen para usuarios con discapacidad visual, generando avisos de presencia y posicion de objetos relevantes a partir de las cajas y etiquetas devueltas.
- Analisis de imagenes en macOS sin servidor: ejecutar la deteccion localmente en un Mac con memoria unificada, evitando enviar imagenes a la nube por privacidad o latencia.
- Filtrado y moderacion de contenido visual: detectar categorias concretas de Objects365 en imagenes subidas por usuarios antes de almacenarlas o publicarlas.
- Prototipado rapido de pipelines de vision: usar la version Core ML para validar la experiencia de usuario en dispositivo y, si se necesita reentrenar, pasar al repositorio upstream en PyTorch.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre 100 imagenes etiquetadas de validacion de Objects365. La latencia es la mediana de 30 llamadas en caliente con una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado pero excluyendo decodificacion y carga de fichero.

| Pipeline | Latencia | box AP |
|---|---:|---:|
| Swift · Core ML FP16 | 14,80 ms | 37,83 |
| Python · PyTorch FP32 sobre MPS | 54,34 ms | 38,53 |

La conversion a FP16 reduce la latencia aproximadamente un 73 % respecto a PyTorch FP32 sobre MPS, con una perdida de 0,70 puntos de box AP en este subconjunto. El autor advierte de que estas puntuaciones parciales y los tiempos dependen del hardware y pueden diferir de la validacion completa y de otros dispositivos.

## Requisitos de hardware

- Inferencia en dispositivo Apple con Core ML: iOS 17 o superior y macOS 14 o superior.
- Tamano del paquete Core ML: 63,70 MB en disco; el repositorio completo ocupa 0,1 GB.
- Memoria: el benchmark se realizo en un Apple M4 con 16 GB de memoria unificada; no se publican requisitos minimos de memoria.
- Latencia de referencia: 14,80 ms de mediana por imagen de 640 × 640 en Apple M4, incluyendo preprocesado y postprocesado.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no aplica a esta conversion, que esta pensada para Core ML; para GPU NVIDIA habria que usar el modelo PyTorch upstream.
- Despliegue: Core ML en Xcode (el `.mlpackage` se compila a `.mlmodelc`), con la libreria LibreYOLO26 para Swift en version 0.1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Throughput: no se publica una cifra explicita de imagenes por segundo; a partir de la latencia mediana de 14,80 ms en M4 se puede estimar un orden de decenas de imagenes por segundo en llamadas secuenciales, sin que el autor lo confirme.

## Comparativa con modelos similares

| Modelo | Clases | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LibreYOLO26l-obj365 (Core ML FP16, esta ficha) | 365 (Objects365) | no disponible | Imagen fija 640 × 640 | box AP 37,83 en subconjunto de 100 imagenes; 14,80 ms en M4 | Apache 2.0 | Hugging Face, formato Core ML |
| LibreYOLO26l-obj365 (PyTorch FP32 upstream) | 365 (Objects365) | no disponible | Imagen 640 × 640 | box AP 38,53 en el mismo subconjunto; 54,34 ms en M4 via MPS | Apache 2.0 | Hugging Face, formato PyTorch |
| Detector COCO de 80 clases de la misma familia LibreYOLO26 | 80 (COCO) | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun la coleccion de 30 modelos del autor) | Hugging Face, coleccion iky1e/libreyolo26 |

La comparativa se limita a variantes de la misma familia porque la informacion proporcionada no incluye datos de otros detectores externos. La diferencia principal entre las dos primeras filas es el formato y la precision: misma arquitectura y mismas clases, con una perdida de 0,70 puntos de AP a cambio de una latencia casi cuatro veces menor en el hardware medido.

## Limitaciones y advertencias

- Los resultados de box AP (37,83 y 38,53) se han medido sobre un subconjunto de 100 imagenes de validacion de Objects365, no sobre la validacion completa; pueden no ser representativos del rendimiento global.
- Las latencias son especificas de un Apple M4 con 16 GB de memoria unificada y pueden variar en otros dispositivos Apple.
- La entrada esta fijada a 640 × 640 píxeles; no se documenta soporte para otras resoluciones en esta conversion.
- El modelo esta pensado exclusivamente para inferencia; para entrenamiento o ajuste fino debe usarse el repositorio upstream en PyTorch.
- No se publican datos sobre sesgos, clases con peor rendimiento dentro de Objects365 ni comportamiento en condiciones de baja iluminacion u oclusion.
- No se dispone de informacion sobre calibracion de confianza ni sobre umbrales recomendados para produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio para creditos y atribuciones.
- Al ser un modelo de deteccion, no genera texto ni razona; cualquier uso que requiera descripcion linguistica necesita un modelo adicional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26l-obj365
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Checkpoint PyTorch original: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365/blob/8328b687e53ceb45478ffdaf9f1a0023c3768d90/LibreYOLO26l-obj365.pt
- Libreria LibreYOLO26 para Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26 (entrenamiento y ajuste fino): https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
- Coleccion con los 30 modelos de la familia: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
