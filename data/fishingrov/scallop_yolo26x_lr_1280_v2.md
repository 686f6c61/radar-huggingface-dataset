# FishingROV/scallop_yolo26x_lr_1280_v2

## Resumen

FishingROV YOLO26x L/R 1280 v2 es un detector de objetos basado en la arquitectura YOLO26x de Ultralytics, especializado en la identificacion de vieiras (Pecten maximus) y otras clases asociadas en imagenes de fondo marino. Lo desarrolla FishingROV, un proyecto independiente de investigacion pesquera, y se publica como modelo profesor o pseudo-etiquetador dentro de un pipeline mayor de vision submarina. El modelo resuelve la tarea de detectar y clasificar cinco clases concretas (scallop, king, queen, dead y recessed) sobre fotogramas de video submarino capturados por arrastre y ROV.

La relevancia del modelo es acotada y experimental: la propia model card lo describe como un resultado provisional de investigacion, no validado como herramienta de censo o evaluacion de stocks. El autor ha retirado las metricas que figuraban en versiones anteriores de la ficha porque se midieron sobre conjuntos con pocos fotogramas de fondo vacio o sobre recortes que no representan fotogramas completos de censo. La unica cifra vigente es un F1 de aproximadamente 0,5 sobre imagenes de test reservadas, incluyendo fondo marino vacio.

Se distribuye en formato PyTorch (`.pt`) y TorchScript, con un tamano de repositorio de 0,1 GB, y se apoya en el dataset abierto del estudio de UHI Shetland y la Universidad de St Andrews sobre identificacion de vieiras en habitats marinos naturales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pt` y TorchScript sin cuantizar) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos y codigo); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch pickle (`.pt`) y TorchScript; no se publican safetensors ni ONNX en esta version |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26x de Ultralytics, una red de deteccion de objetos de una sola etapa con backbone convolucional y cabeza de prediccion densa. La variante "x" corresponde a la configuracion de mayor capacidad de la familia YOLO26, aunque la model card no detalla el numero de parametros ni la profundidad exacta de la red. La entrada se genera a partir de fotogramas de 1920x1080 divididos en paneles izquierdo y derecho, cada uno reescalado a 1280 pixeles para la deteccion (flujo de trabajo L/R).

Los datos de entrenamiento proceden del dataset abierto del estudio de Harlow, Ovchinnikova y James (2023, 2025), publicado en Zenodo bajo CC BY 4.0, con imagenes de censos de video por arrastre recogidos por NatureScot y Marine Scotland. FishingROV transformo esos datos dividiendo los fotogramas en paneles L/R a escala 1280 y convirtiendo las etiquetas a formato YOLO con cinco clases. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional.

## Capacidades

- Deteccion de objetos en imagenes submarinas con cinco clases: scallop, king, queen, dead y recessed.
- Localizacion con cajas delimitadoras sobre fotogramas de video de fondo marino.
- Funcion de pseudo-etiquetado o modelo profesor dentro del pipeline de FishingROV.
- Procesamiento de paneles izquierdo y derecho de fotogramas de 1920x1080 reescalados a 1280.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Pseudo-etiquetado de nuevos conjuntos de imagenes submarinas: el modelo actua como profesor para generar etiquetas preliminares que luego revisa un anotador humano, acelerando la construccion de datasets de vieiras.
- Preanotacion en proyectos de censo de moluscos: integrado en una herramienta de anotacion, propone cajas y clases sobre fotogramas de video por arrastre para que el biologo las valide.
- Investigacion academica sobre deteccion de especies marinas: sirve como linea base reproducible para comparar con otros detectores entrenados sobre el mismo dataset de Zenodo.
- Prototipado de sistemas de vision para ROV: permite probar rapidamente un pipeline de deteccion sobre video submarino antes de invertir en un modelo de produccion.
- Filtrado previo de fotogramas en grandes archivos de video: descarta o marca fotogramas con posibles vieiras para revision manual, reduciendo el volumen de inspeccion.
- Docencia y experimentacion con YOLO en dominio marino: ejemplo funcional de ajuste fino de YOLO26x sobre un dataset cientifico abierto con licencia compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explicitamente las cifras anteriores y solo indica un F1 de aproximadamente 0,5 sobre imagenes de test reservadas, incluyendo fondo marino vacio. No se proporcionan valores de mAP, precision, recall ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para una variante YOLO26x a 1280 px se espera un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no especificadas en la informacion disponible.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del repositorio (0,1 GB) y la naturaleza de los detectores YOLO, aunque no se confirma.
- Opciones de despliegue: Ultralytics (libreria oficial), exportacion a TorchScript ya incluida; otras opciones como ONNX, TensorRT o vLLM no se mencionan para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo provisional de investigacion: el autor lo declara no validado como herramienta de censo ni de evaluacion de stocks.
- Rendimiento limitado: F1 de aproximadamente 0,5 sobre test reservado, incluyendo fondo vacio; cualquier salida debe tratarse como propuesta a revisar por una persona.
- Metricas retiradas: las cifras de versiones anteriores de la ficha se midieron sobre conjuntos sesgados (pocos fotogramas vacios, recortes no representativos) y no deben usarse.
- Riesgo de seguridad en la carga de pesos: los archivos `.pt` y TorchScript usan pickle de Python y pueden ejecutar codigo al cargarse; deben cargarse solo desde el repositorio oficial.
- Licencia AGPL-3.0 en pesos y codigo: el uso en productos de codigo cerrado o propietarios requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento estan bajo CC BY 4.0 y cualquier reutilizacion debe mantener la atribucion indicada en la model card.
- El proyecto es independiente y no cuenta con el respaldo de los autores del dataset, UHI Shetland, la Universidad de St Andrews, NatureScot ni Marine Scotland.
- No se detallan sesgos conocidos, limitaciones de idioma (no aplica) ni caveats adicionales de produccion mas alla de los indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop_yolo26x_lr_1280_v2
- Sitio del proyecto: https://fishingrov.com
- Dataset de origen (Zenodo): https://doi.org/10.5281/zenodo.10156830
- Articulo PLOS ONE: https://doi.org/10.1371/journal.pone.0327824
- Informe Scottish Marine and Freshwater Science: https://doi.org/10.7489/12365-1
- Licencia de Ultralytics: https://www.ultralytics.com/license
