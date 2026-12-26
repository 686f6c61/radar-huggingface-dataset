# mobilint/YOLO26n_pose

## Resumen

YOLO26n_pose es una variante cuantizada del modelo de estimacion de pose YOLO26n de Ultralytics, preparada y publicada por Mobilint para su compilacion en el formato propietario MXQ (version MXQv7) orientado a sus aceleradores y librerias (etiqueta aries-rb). No es un modelo de lenguaje, sino un detector de keypoints de una sola etapa: localiza personas y predice los puntos clave de su esqueleto sobre imagenes.

El modelo parte del checkpoint Ultralytics/YOLO26 (la variante n, la mas pequena de la familia) y lo cuantiza con el esquema "asym-min16". El paquete publicado ocupa 6.667.640 bytes (unos 6,7 MB) y se distribuye como un unico artefacto MXQ con modos de ejecucion single, multi, global4 y global8, lo que indica soporte para distintos niveles de paralelismo o lotes en el runtime de Mobilint.

Su relevancia practica es acotada pero clara para quien integra vision por computador en hardware de Mobilint: ofrece un artefacto ya compilado y verificado (release check 1.5.1) con una metrica publicada de mAP50-95 de 0,55777 sobre 5.000 muestras del conjunto de validacion COCO, y una retencion del 99,19 % respecto al modelo de referencia tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de una etapa con cabeza de keypoints); variante n; cuantizada a MXQ |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | esquema "asym-min16" (cuantizacion asimetrica, variante de 16 bits); formato MXQv7 |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQ (version MXQv7); el tag indica ONNX como formato de origen/intermedio |
| Modelo base | Ultralytics/YOLO26 |
| Tamano del artefacto | 6.667.640 bytes (6,7 MB) |
| SHA-256 | 815e4ba54f0208fe6be819ec893e7157bff20764869cf349c2b032fd52ba7736 |
| Modos soportados | single, multi, global4, global8 |
| Pipeline | keypoint-detection |
| Herramienta de compilacion | release 1.5.1, toolchain 2ce0bc8a4676 |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO26 en su variante n, el modelo de la familia Ultralytics para deteccion de puntos clave. Se trata de un detector de una sola etapa con cabeza especifica de keypoints, que devuelve cajas de persona junto con las coordenadas y visibilidad de los puntos del esqueleto. El paquete publicado no es el checkpoint original de Ultralytics, sino una version cuantizada y compilada por Mobilint: el JSON de metadatos indica variante "asym-min16", esquema de inferencia "all", formato MXQv7 y una compilacion destinada a las librerias y aceleradores de Mobilint (etiqueta aries-rb).

No se dispone de informacion sobre el proceso de entrenamiento de YOLO26n en esta ficha: no se indica el numero de tokens (no aplica), la composicion del dataset de entrenamiento, ni si hubo etapas de ajuste conjunto. Lo unico documentado es el protocolo de evaluacion posterior a la cuantizacion: 5.000 muestras de COCO val2017, protocolo "coco/coco-keypoint-map@1", con hashes de anotaciones y listado de muestras registrados para garantizar la reproducibilidad. El dato mas relevante del proceso de cuantizacion es la retencion del 99,19 % de la metrica mAP50-95 respecto al modelo de referencia, lo que sugiere una perdida de precision marginal.

## Capacidades

- Deteccion de personas y estimacion de pose multi-persona en imagenes (keypoint detection sobre el esqueleto).
- Salida de cajas de persona junto con puntos clave, segun el pipeline keypoint-detection declarado.
- Ejecucion en cuatro modos de disparo o paralelismo: single, multi, global4 y global8, pensados para distintos grados de batching o de reparto de trabajo en el runtime de Mobilint.
- Inferencia compilada para el toolchain de Mobilint (formato MXQv7), con compilacion de inferencia "all".
- No soporta generacion de texto, razonamiento, matematicas, audio ni tool calling: es un modelo de vision puro.
- No hay informacion disponible sobre capacidades multilingues, modo de razonamiento ni otras funciones de proposito general.

## Casos de uso

- Analisis de movimiento en gimnasios o rehabilitacion: el modelo localiza a la persona y extrae los puntos clave para calcular angulos articulares y contar repeticiones en tiempo real; su tamano de 6,7 MB y su ejecucion en hardware con runtime propietario favorecen el despliegue en equipos de borde.
- Control de aforo y flujo de personas en comercios: las cajas de persona permiten contar individuos y trazar trayectorias entre fotogramas para estimar ocupacion y direccion de circulacion, con la ventaja de que la salida de pose ayuda a descartar falsos positivos como carteles o maniquies.
- Seguridad laboral en entornos industriales: deteccion de posturas de riesgo (trabajo agachado prolongado, elevacion de brazos fuera de zona segura) a partir de los keypoints, integrable en un pipeline de camaras IP con alertas.
- Deporte y analitica de video: extraccion de poses por fotograma para generar graficos de movimiento de atletas o arbitraje asistido, aprovechando los modos multi y global para procesar varios fotogramas o lotes.
- Interaccion humano-computador en dispositivos empotrados: reconocimiento de gestos y poses sencillas en pantallas o kioscos equipados con aceleradores compatibles con Mobilint, sin salida a red.
- Anonimizacion y analitica en video de vigilancia: usar los keypoints para cuantificar actividad sin almacenar identificadores biomedicos, reduciendo el volumen de datos sensibles en el pipeline.
- Prototipado academico de pose estimation: el paquete incluye metadatos de evaluacion reproducibles (hashes de dataset y protocolo) que facilitan comparar resultados en estudios sobre cuantizacion y deteccion de keypoints.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del release check 1.5.1:

| Metrica | Dataset | Muestras | Resultado |
|---|---|---|---|
| mAP50-95 (keypoint) | COCO val2017 | 5000 | 0,55777 |
| Retencion de mAP50-95 | COCO val2017 | 5000 | 99,187 % |

No se han publicado resultados comparativos con otros modelos, ni metricas de latencia o throughput, en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQ ocupa 6,7 MB, por lo que el modelo cabe holgadamente en cualquier GPU o acelerador moderno, con consumo dominado por el runtime y las activaciones.
- GPU recomendadas: no disponibles en la informacion; el artefacto esta compilado para el toolchain y las etiquetas de Mobilint (aries-rb), por lo que se asume despliegue en hardware compatible con su runtime mas que en GPU de proposito general.
- Cabe en GPU de consumo: si, por tamano, cualquier GPU de consumo actual soporta de sobra un modelo de 6,7 MB; no obstante, la ejecucion fuera del ecosistema Mobilint requeriria exportar o usar el modelo base Ultralytics/YOLO26.
- Opciones de despliegue: runtime y librerias de Mobilint (library_name: mobilint, formato MXQv7). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican, al no ser un modelo de lenguaje). Para despliegue estandar se usaria el modelo base Ultralytics/YOLO26 con ONNX o PyTorch.
- Latencia y throughput: no disponibles. Se conocen los modos de ejecucion (single, multi, global4, global8) y la compilacion con esquema "all", sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metrica de pose | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26n_pose | no disponible | imagen (no aplica contexto); modos single/multi/global4/global8 | mAP50-95 0,55777 en COCO val2017 | AGPL-3.0 | Hugging Face (artefacto MXQ) |
| Ultralytics/YOLO26 (n, pose) | no disponible | imagen; checkpoint PyTorch/ONNX de Ultralytics | retencion del 99,19 % respecto al base | AGPL-3.0 | GitHub Ultralytics y Hugging Face |
| Otras variantes YOLO26 de Mobilint (mismos tags) | no disponible en esta ficha | imagen | no disponible | AGPL-3.0 | repositorio mblt-model-arxiv |

No se dispone de cifras de terceros (YOLOv8-pose, YOLO11-pose, etc.) en la informacion proporcionada, por lo que no se incluyen valores comparativos adicionales.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft de red: el uso del modelo en un servicio accesible por red puede obligar a liberar el codigo fuente del servicio; para uso comercial propietario hay que evaluar la licencia de Ultralytics o acordar una licencia comercial.
- El artefacto esta compilado en formato propietario MXQv7 y vinculado al toolchain de Mobilint (release 1.5.1, hash 2ce0bc8a4676); versiones distintas del runtime pueden no ser compatibles.
- La cuantizacion asym-min16 introduce una perdida de precision del 0,81 % en mAP50-95 respecto al modelo de referencia; en escenas con oclusiones severas o personas pequenas ese margen puede notarse mas.
- Riesgo de alucinacion entendido como deteccion erronea de keypoints en personas parcialmente ocluidas o recortadas, tipico de detectores de una etapa; conviene aplicar umbrales de confianza y visibilidad.
- No hay informacion sobre sesgos por demografia, iluminacion o tipo de cuerpo en la documentacion disponible.
- No hay datos publicados de latencia, throughput ni consumo energetico, por lo que las estimaciones de produccion deben medirse en el hardware objetivo.
- El numero de descargas (11) y los likes (0) indican un modelo recien publicado, con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLO26n_pose
- Repositorio de artefactos de Mobilint (mblt-model-arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO26n_pose
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
