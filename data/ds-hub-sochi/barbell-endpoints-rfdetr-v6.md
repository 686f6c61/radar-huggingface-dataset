# ds-hub-sochi/barbell-endpoints-rfdetr-v6

## Resumen

RF-DETR v6 para extremos de barra es un modelo de deteccion de puntos clave (keypoint detection) especializado en localizar los dos extremos exteriores de los manguitos de una barra de halterofilia en imagenes capturadas por una camara frontal. Devuelve las coordenadas en pixeles del extremo izquierdo y del derecho sobre la imagen original, y puede devolver un resultado vacio si ninguna de las dos predicciones supera el umbral de confianza configurado.

Lo desarrolla el usuario ds-hub-sochi y se distribuye bajo licencia Apache 2.0. Se trata de un ajuste fino de RF-DETR Keypoint Preview 576, un detector basado en la familia RF-DETR (Roboflow Detection Transformer) orientada a tareas de deteccion con transformadores. El repositorio ocupa aproximadamente 0,1 GB e incluye un export ONNX (`endpoints.onnx`) junto con un refinador en TypeScript (`hard-refiner-gpu.ts`) que corrige las coordenadas sobre dos recortes de imagen.

Su relevancia es acotada pero practica: resuelve una subtarea muy concreta dentro del analisis automatico de levantamiento de peso (seguimiento de la barra, calculo de angulos, estimacion de trayectoria) con latencias bajas en GPU de datacenter y con un rendimiento medido en su propio conjunto de test. No es un modelo de lenguaje ni un modelo generativo: es un detector visual de proposito especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Keypoint Preview 576 (detector transformer con cabeza de puntos clave), ajuste fino |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (export ONNX; ejecucion con ONNX Runtime GPU y TensorRT 10) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`endpoints.onnx`) y refinador en TypeScript (`hard-refiner-gpu.ts`) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Keypoint Preview 576, un detector de la familia RF-DETR (DETR con backbone y mecanismo de atencion, adaptado a la prediccion de puntos clave) y se ha ajustado fino para la tarea de localizar los dos extremos de los manguitos de la barra. La salida son dos puntos ordenados (izquierdo y derecho) en las coordenadas de pixeles de la imagen original. El pipeline incluye un refinador (`hard-refiner-gpu.ts`) que reprocesa dos recortes alrededor de las predicciones iniciales para afinar las coordenadas, y una configuracion que combina predicciones consistentes sobre la imagen directa y su reflejo horizontal antes del refinado.

El conjunto de datos v6 consta de 20 000 fotogramas procedentes de 2308 videos. Tras los filtros de calidad quedaron 6193 muestras de entrenamiento, 1032 de validacion y 1158 de test. La anotacion de entrenamiento se genero con GPT-6.2 Sol y se refino sobre recortes ampliados. El test v6 cubre 199 intentos de una unica sesion de grabacion; el autor reporta ademas una muestra adicional de 215 fotogramas de otras sesiones y un conjunto de Sajalin. El entorno de ejecucion requiere `rfdetr==1.12.1`, OpenCV, PyTorch con CUDA y ONNX Runtime GPU con TensorRT 10; en el primer arranque se genera una cache de TensorRT.

## Capacidades

- Deteccion de puntos clave: localiza los dos extremos exteriores de los manguitos de la barra y devuelve coordenadas en pixeles de la imagen original.
- Salida ordenada: distingue extremo izquierdo y derecho, lo que permite calcular angulos y orientacion de la barra.
- Gestion de incertidumbre: si ninguna de las dos predicciones supera el umbral de confianza (0,25 en el ejemplo de la model card), puede devolver un resultado vacio.
- Refinado de coordenadas: el modulo `hard-refiner-gpu.ts` mejora la precision sobre dos recortes de imagen.
- Robustez por simetria: combina predicciones sobre la imagen directa y su reflejo horizontal (`flip_pair=True`) para filtrar inconsistencias.
- Aceleracion por hardware: export ONNX ejecutable con ONNX Runtime GPU y TensorRT 10, con cache de compilacion en el primer arranque.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues.

## Casos de uso

- Analisis de trayectoria de la barra en halterofilia: el modelo proporciona los dos extremos de la barra en cada fotograma, lo que permite reconstruir la trayectoria vertical y horizontal durante el levantamiento y comparar tecnicas entre atletas.
- Calculo de angulos y orientacion: con los dos puntos ordenados se puede derivar el angulo de la barra en el plano de la imagen, util para detectar desequilibrios o rotaciones durante el movimiento.
- Retroalimentacion automatica en entrenamiento: integrado en una aplicacion de captura con camara frontal, el modelo puede marcar en tiempo real la posicion de la barra y generar avisos de desviacion respecto a un patron de referencia.
- Arbitraje asistido y revision de intentos: en un entorno de competicion, el detector puede servir como primer filtro para localizar la barra en el fotograma y apoyar la revision de intentos validos o nulos.
- Etiquetado y anotacion semiautomatica de video: el modelo puede preanotar los extremos de la barra en nuevos videos para acelerar la creacion de datasets de vision deportiva, con revision humana posterior.
- Investigacion en biomecanica del deporte: la salida en pixeles y la latencia baja (9,74 ms P95 en H100 segun el autor) permiten procesar secuencias completas y estudiar la variabilidad de la tecnica entre sesiones.
- Control de calidad de captura: al devolver resultado vacio cuando la confianza es baja, el modelo puede senalar fotogramas en los que la barra no es visible o no es distinguible, ayudando a descartar tomas invalidas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el test v6 (199 intentos de una sesion de grabacion), comparando con una linea base YOLO mas corrector:

| Metrica en test v6 | YOLO + corrector | RF-DETR v6 + corrector |
|---|---:|---:|
| Ambos extremos dentro de 10 px | 1007/1158 | 1079/1158 |
| P95 de error de extremo (px) | 31,36 | 7,18 |
| P95 de error de angulo (grados) | 0,63 | 0,35 |
| P95 de latencia en H100 (ms) | 16,68 | 9,74 |

Resultados adicionales reportados por el autor:

| Conjunto | YOLO + corrector | RF-DETR v6 + corrector |
|---|---:|---:|
| Muestra de 215 fotogramas de otras sesiones | 164/215 | 199/215 |
| Conjunto de Sajalin (76 casos) | 66/76 | 61/76 |

En el conjunto de Sajalin el autor indica un empeoramiento del P95 de error de angulo respecto a la linea base. No se han publicado resultados de benchmarks estandar (COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo se ejecuta como ONNX con TensorRT 10 y requiere una GPU CUDA.
- GPU recomendadas: el autor reporta latencias en NVIDIA H100 (P95 de 9,74 ms). No se documentan mediciones en otras GPU.
- Cabe en GPU de consumo: no confirmado; al ser un detector de vision de ~0,1 GB de repositorio es plausible que quepa en GPU de consumo con CUDA, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: ONNX Runtime GPU con TensorRT 10 (configuracion probada por el autor), con `rfdetr==1.12.1`, OpenCV y PyTorch con CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: P95 de 9,74 ms por inferencia en H100 segun el autor; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en test v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR v6 para extremos de barra | Detector de keypoints | no disponible | no aplica | 1079/1158 dentro de 10 px; P95 7,18 px | Apache 2.0 | Hugging Face |
| YOLO + corrector (linea base del autor) | Detector + corrector | no disponible | no aplica | 1007/1158 dentro de 10 px; P95 31,36 px | no disponible | no disponible |
| RF-DETR Keypoint Preview 576 (modelo base) | Detector de keypoints | no disponible | no aplica | no disponible para esta tarea sin ajuste fino | no disponible | no disponible |

No se dispone de datos publicados de otros detectores de puntos clave especificos para barras de halterofilia en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento dependiente del dominio: el autor advierte que la calidad depende del fondo, de la camara y de la distinguibilidad de los extremos de la barra.
- Generalizacion limitada: el test principal cubre 199 intentos de una unica sesion de grabacion; en la muestra de otras sesiones el rendimiento baja a 199/215 y en el conjunto de Sajalin a 61/76 frente a 66/76 de la linea base, con peor P95 de angulo.
- Riesgo de prediccion vacia: si ninguna prediccion supera el umbral de confianza, el resultado puede ser vacio, lo que exige gestionar ese caso en produccion.
- Dependencia de la anotacion sintetica: el entrenamiento uso anotaciones generadas con GPT-6.2 Sol refinadas sobre recortes, lo que puede introducir sesgos o errores sistematicos heredados de ese etiquetado.
- Requisitos de entorno estrictos: `rfdetr==1.12.1`, CUDA, ONNX Runtime GPU y TensorRT 10; la primera ejecucion genera una cache de TensorRT que anade latencia inicial.
- Sin capacidades de texto ni multilingues: no procesa lenguaje natural, por lo que no puede usarse para tareas generativas o conversacionales.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las licencias de las dependencias (rfdetr, TensorRT, OpenCV, PyTorch).
- Sin datos de sesgo demografico ni de robustez ante condiciones de iluminacion adversas; no se han publicado evaluaciones al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ds-hub-sochi/barbell-endpoints-rfdetr-v6
- Repositorio de la libreria rfdetr: no disponible en la informacion proporcionada
- Paper de RF-DETR: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
