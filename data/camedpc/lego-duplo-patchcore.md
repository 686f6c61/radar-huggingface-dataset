# Camedpc/lego-duplo-patchcore

## Resumen

Lego duplo patchcore es un conjunto de modelos de deteccion de anomalias visuales basados en PatchCore y exportados a OpenVINO, desarrollados por Camedpc para la inspeccion automatica de ladrillos LEGO DUPLO. Se publican cuatro variantes, una por color de ladrillo (azul, rojo, beige y verde), con dos extractores de caracteristicas posibles: Wide ResNet-50-2 (el desplegado) y ResNet-18 (alternativa mas ligera no desplegada). El modelo resuelve un problema concreto de vision industrial: determinar si un ladrillo presenta defectos superficiales (marcas, cintas, arañazos) a partir de imagenes de una camara de muneca.

El sistema forma parte de la cadena de inspeccion del equipo Robot'X de la Ecole polytechnique en el Intel Physical AI Hackathon de Zurich 2026. Cada modelo genera un mapa de anomalias crudo de 64 x 64 sobre un recorte cuadrado de 256 x 256 pixeles del ladrillo; posteriormente, unos 100 fotogramas de un giro de camara se proyectan sobre las seis caras del ladrillo, se fusionan temporalmente y se comparan con ladrillos correctos mediante una referencia estadistica (`verdict_refs.npz`). El ladrillo se declara defectuoso si la puntuacion fusionada supera 5.93.

No es un modelo generativo ni un LLM: es un detector de anomalias por memoria de parches, sin entrenamiento de pesos (el backbone Wide ResNet-50-2 conserva los pesos de ImageNet de timm). Su relevancia radica en el enfoque practico de inspeccion visual con hardware modesto (CPU, OpenVINO) y en la publicacion de una evaluacion honesta con validacion cruzada de 5 folds sobre 99 escaneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchCore (memoria de parches sobre extractor convolucional), Anomalib 2.8.0 |
| Parametros totales | no disponible (el backbone Wide ResNet-50-2 tiene ~68.9 M; la memoria de parches añade 5333-5341 vectores de 1536 dimensiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 256 x 256 pixeles) |
| Tipos de cuantizacion | exportacion OpenVINO (FP32); no se documentan otras precisiones |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | OpenVINO IR (`model.xml` + `model.bin`); los checkpoints PyTorch no se conservaron |

## Arquitectura y entrenamiento

PatchCore es un metodo de deteccion de anomalias que no entrena los pesos del extractor: congela un backbone preentrenado en ImageNet (Wide ResNet-50-2 de timm, capas 2 y 3) y construye una memoria bancaria con los descriptores de parches de imagenes correctas. En inferencia, calcula la distancia de cada parche de la imagen de entrada al vecino mas cercano en la memoria y produce un mapa de anomalias. La memoria se reduce mediante un coreset voraz: se solicitan 6000 vectores y se conservan entre 5333 y 5341 de dimension 1536 (31 MB en float32) para Wide ResNet-50-2, o de dimension 384 (8 MB) para ResNet-18.

El entrenamiento se realizo en CPU con Anomalib 2.8.0 y torch CPU, con un tiempo de 4 a 13 minutos por color para Wide ResNet-50-2 y unos 3 minutos para ResNet-18. Los datos de entrenamiento son los 61 escaneos correctos del dataset `Camedpc/lego-duplo-anomaly-scans` (todos los folds), tomando un fotograma de cada seis escaneos correctos: 513, 521, 555 y 525 recortes para azul, rojo, beige y verde respectivamente, con un 10 % reservado por Anomalib. La entrada es un recorte cuadrado ajustado del ladrillo, con el fondo exterior al contorno dilatado pintado en gris, redimensionado a 256 x 256 sin recorte central y normalizado con estadisticas de ImageNet. La salida es el mapa de distancia crudo de PatchCore, sin posprocesamiento de Anomalib (no se usa la puntuacion de imagen ni su umbral). Los escaneos defectuosos nunca formaron parte de la memoria.

## Capacidades

- Deteccion de anomalias visuales superficiales en ladrillos LEGO DUPLO, con un mapa de anomalias de 64 x 64 por fotograma.
- Especializacion por color: cuatro modelos independientes (azul, rojo, beige, verde) entrenados con escaneos correctos de cada color.
- Fusion temporal y multi-vista: los mapas de unos 100 fotogramas se proyectan sobre las seis caras del ladrillo usando los angulos articulares del brazo robotico y una pose ajustada, y se combinan mediante un percentil 25 sobre las vistas que observaron cada punto.
- Robustez a reflejos: el criterio de percentil 25 hace que una marca persistente permanezca mientras un reflejo en movimiento se desvanece.
- Puntuacion de veredicto calibrada: z-score contra ladrillos correctos del mismo color y pose, suavizado 3 x 3 y maximo como puntuacion final, con umbral 5.93 (media + 4 desviaciones tipicas de los escaneos correctos).
- Dos extractores alternativos: Wide ResNet-50-2 (132 MB, mayor precision) y ResNet-18 (19.5 MB, mas rapido).
- Despliegue en CPU mediante OpenVINO, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingues: es exclusivamente un modelo de vision para inspeccion.

## Casos de uso

- Inspeccion de calidad en linea de produccion de juguetes: el modelo evalua cada ladrillo con una camara de muneca y la cadena de fusion multi-vista, declarando defectuoso todo ladrillo cuya puntuacion supere 5.93; es adecuado porque la validacion cruzada muestra 94.7 % de deteccion de defectos con 0 falsas alarmas en 61 escaneos correctos.
- Control de calidad en robotica de manipulacion: integrado en el bucle de un brazo robotico que gira el ladrillo frente a la camara, el modelo aprovecha los angulos articulares para proyectar los mapas sobre las seis caras; encaja en entornos donde la GPU no esta disponible porque corre en CPU con OpenVINO (620-830 ms por fotograma con Wide ResNet-50-2).
- Deteccion de defectos en tiempo casi real con hardware modesto: la variante ResNet-18 procesa cada fotograma en 165-230 ms en CPU (4 hilos), lo que permite inspeccionar un giro completo de unos 100 fotogramas en menos de 25 segundos con una tasa de deteccion similar (AUROC 0.984 frente a 0.991).
- Clasificacion de piezas por color y estado: los cuatro modelos especializados permiten discriminar el color del ladrillo y evaluar su integridad en una sola pasada, util en lineas de reciclaje o inventario automatizado de piezas.
- Prototipado rapido de inspeccion visual en laboratorio: el entrenamiento de un modelo por color tarda entre 4 y 13 minutos en CPU, lo que facilita iterar sobre nuevos materiales o iluminaciones sin infraestructura de GPU.
- Investigacion en deteccion de anomalias industriales: el modelo sirve como referencia reproducible de PatchCore con evaluacion honesta por folds, util para comparar metodos (memoria de parches, coreset, fusion multi-vista) en condiciones controladas.
- Despliegue en dispositivos de borde: la exportacion OpenVINO IR de 132 MB (o 19.5 MB con ResNet-18) cabe en equipos industriales sin acelerador dedicado, lo que permite integrar la inspeccion en controladores de celda robotica.

## Benchmarks y rendimiento

Resultados publicados en la model card. Evaluacion de 5 folds sobre 99 escaneos (modelos entrenados en cuatro folds de escaneos correctos, referencia y umbral del fold restante):

| Metrica | Resultado |
|---|---|
| Escaneos defectuosos detectados por los cinco modelos de fold | 36 / 38 (94.7 %, IC 95 %: 82-99 %) |
| Escaneos correctos marcados como defectuosos | 0 / 61 (tasa de falsa alarma inferior al 4.8 %, unilateral 95 %) |
| Defectos no detectados | una fina tira de cinta entre los studs de un ladrillo azul de lado (todos los modelos); rotulador en los bordes de un ladrillo rojo de lado (uno de cinco modelos) |

Comparativa de los dos backbones sobre 110 escaneos registrados (ejecucion del 2026-12-06):

| Metrica | Wide ResNet-50-2 | ResNet-18 |
|---|---|---|
| Escaneos correctos nunca usados (10): puntuaciones | 1.88-3.18, 10/10 correctos | 2.18-5.02, 10/10 correctos |
| Escaneos correctos en memoria (56 juzgados): puntuacion maxima | 5.72, sin falsa alarma | 6.03, 1 falsa alarma (ladrillo verde de lado) |
| Escaneos defectuosos juzgados (36): detectados / minimo / mediana | 35 / 3.48 / 12.5 | 35 / 3.50 / 12.5 |
| AUROC a nivel de escaneo | 0.991 | 0.984 |
| Tamano del modelo (OpenVINO) | 132 MB | 19.5 MB |
| Tiempo por fotograma (portatil, OpenVINO CPU, 4 hilos, emulacion x64 sobre ARM) | 620-830 ms | 165-230 ms |

En el estudio de 5 folds con una memoria para los cuatro colores, ResNet-18 produjo 21 defectos no detectados de 190 (8 escaneos) con el umbral honesto por fold, frente a 11 (3 escaneos) de Wide ResNet-50-2, ambos con 0 falsas alarmas. Los modelos publicados (entrenados con los 61 escaneos correctos) juzgaron correctamente 10/10 escaneos correctos no usados (puntuaciones 1.9-3.2) y detectaron 34 de 38 escaneos defectuosos, con 1 no detectado (la tira de cinta) y 3 no juzgados (beige leido como amarillo; el paso de color se corrigio despues y no se volvio a medir).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU con OpenVINO. En GPU, el modelo de 132 MB cabe en cualquier GPU consumer con mas de 1 GB de memoria.
- GPU recomendadas: no se especifican; el despliegue documentado es en CPU con OpenVINO (4 hilos). Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutar la inferencia, pero no se han publicado mediciones en GPU.
- Compatibilidad con GPU consumer: si, cualquier GPU consumer actual puede alojar el modelo (132 MB con Wide ResNet-50-2, 19.5 MB con ResNet-18), aunque el rendimiento documentado es en CPU.
- Opciones de despliegue: OpenVINO Runtime (formato IR publicado); los checkpoints PyTorch no se conservaron, pero pueden reconstruirse con `scripts/train_patchcore.py` del repositorio de codigo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput documentados: 620-830 ms por fotograma con Wide ResNet-50-2 y 165-230 ms con ResNet-18 en un portatil con OpenVINO CPU, 4 hilos y emulacion x64 sobre ARM. El procesamiento se hace sobre uno de cada dos fotogramas del giro de camara.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lego duplo patchcore (Wide ResNet-50-2) | ~68.9 M en el backbone + memoria de 31 MB | 256 x 256 pixeles | AUROC 0.991 a nivel de escaneo; 94.7 % de deteccion en 5 folds | CC-BY-4.0 | Hugging Face (OpenVINO IR) |
| Lego duplo patchcore (ResNet-18) | ~11.7 M en el backbone + memoria de 8 MB | 256 x 256 pixeles | AUROC 0.984 a nivel de escaneo; 1 falsa alarma en 56 escaneos correctos | CC-BY-4.0 | Hugging Face (OpenVINO IR) |
| PatchCore original (Anomalib / paper) | Backbone variable (Wide ResNet-50-2 por defecto) | Variable | Resultados en MVTec AD; no comparable directamente con este dataset | Apache-2.0 (Anomalib) | Repositorio Anomalib |
| Otros detectores de anomalias (PaDiM, FastFlow) | Backbone variable | Variable | No hay resultados publicados en este dataset para comparar | Apache-2.0 / MIT segun implementacion | Repositorios publicos |

No se dispone de comparaciones directas con otros modelos sobre el mismo dataset de ladrillos DUPLO en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estricta: el modelo solo funciona con recortes de 256 x 256 de ladrillos DUPLO generados por `duplo_anomaly/brick_crop.py` a partir del video `sweep_wrist.mp4` de 640 x 480; no se han probado fotogramas en vivo ni otras resoluciones.
- Dependencia del color: hay un modelo por color y el color debe identificarse correctamente; en la ejecucion documentada, tres escaneos beige se leyeron como amarillo y no se juzgaron (el paso de color se corrigio despues y no se volvio a medir).
- Defectos no detectados conocidos: una fina tira de cinta entre los studs de un ladrillo azul de lado no se detecto con ninguno de los cinco modelos de fold; un rotulador en los bordes de un ladrillo rojo de lado se escapo en uno de los cinco modelos.
- Falsas alarmas: ResNet-18 marco un ladrillo verde correcto de lado (puntuacion 6.03 frente al umbral 5.93); Wide ResNet-50-2 no produjo falsas alarmas en los escaneos juzgados, pero la tasa de falsa alarma estimada es inferior al 4.8 % (cota unilateral del 95 %).
- La cadena de veredicto depende de la referencia `verdict_refs.npz` (medias y desviaciones de ladrillos correctos por color y pose) y del umbral 5.93; cambiar la camara, la iluminacion o la pose invalida la calibracion.
- Los checkpoints PyTorch no se conservaron: solo se publican las exportaciones OpenVINO; para reentrenar o modificar el modelo hay que reconstruirlo con el script del repositorio.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrece garantia; el autor declara no estar afiliado, respaldado ni patrocinado por The LEGO Group, y LEGO y DUPLO son marcas registradas del grupo.
- No es un modelo de texto ni multilingue: no procesa lenguaje, no soporta tool calling ni agentes, y su "contexto" es una imagen fija de 256 x 256 pixeles.
- El rendimiento medido corresponde a un portatil con emulacion x64 sobre ARM; en otras plataformas la latencia puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Camedpc/lego-duplo-patchcore
- Dataset: https://huggingface.co/datasets/Camedpc/lego-duplo-anomaly-scans
- Codigo: https://github.com/Camedpc/anomaly-detection-lego-duplo
- Modelo base: https://huggingface.co/timm/wide_resnet50_2.tv_in1k
- Anomalib (libreria): https://github.com/openvinotoolkit/anomalib
- OpenVINO: https://github.com/openvinotoolkit/openvino
