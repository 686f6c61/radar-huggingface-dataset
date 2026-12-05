# EFFGRP/yolov11s-warehouse-pallets-1280

## Resumen

El modelo `EFFGRP/yolov11s-warehouse-pallets-1280` es un detector de objetos basado en YOLO11s, afinado por el usuario EFFGRP para la deteccion de palets en imagenes de camaras de almacen. Se trata de un fine-tuning de los pesos COCO de Ultralytics/YOLO11 con una unica clase de salida (`pallet`), orientado a entornos de logistica y vision industrial. El modelo devuelve una caja por cada nivel de palet apilado, de modo que una pila de dos palets produce dos detecciones.

Con 9,4 millones de parametros, es un modelo compacto pensado para inferencia en tiempo real sobre fotogramas de camara en resolucion 1280x1280. El repositorio incluye pesos en formato PyTorch (`.pt`) y ONNX, con un total de 0,2 GB. La model card advierte de que esta version ha sido reemplazada por `EFFGRP/yolo11s-warehouse-pallets-v3-960`, que mejora el enfoque de deteccion de pilas completas.

Es relevante como ejemplo de fine-tuning vertical de un detector ligero para una tarea industrial concreta, pero sus metricas declaradas proceden de una particion de validacion aleatoria reutilizada para seleccionar el checkpoint, por lo que deben interpretarse como optimistas y no como un benchmark independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (CNN de deteccion de objetos, Ultralytics) |
| Parametros totales | 9,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x1280x1280 en ONNX) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | no aplica (deteccion de objetos; una unica clase `pallet`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura YOLO11s de Ultralytics, una red convolucional de deteccion de objetos en una sola etapa. Se inicializa desde los pesos preentrenados en COCO y se afina sobre un conjunto de imagenes etiquetadas de un unico almacen, con una sola clase (`pallet`). La resolucion de entrada declarada es `imgsz=1280` y el umbral de confianza recomendado es `conf=0.25`.

No se detallan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos mas alla del pipeline estandar de Ultralytics. La model card indica que todos los datos provienen de un unico almacen y que la particion de validacion es aleatoria, con fotogramas tomados con segundos de diferencia que pueden caer a ambos lados del split, lo que introduce fuga de informacion entre entrenamiento y validacion. El checkpoint se selecciono sobre esa misma particion, reforzando el caracter optimista de las metricas.

## Capacidades

- Deteccion de objetos de una sola clase (`pallet`) en fotogramas de camara en orientacion vertical.
- Devuelve una caja por cada nivel de palet apilado (un palet y su carga), no una caja por pila completa.
- Detecta unicamente palets en primer plano completamente dentro del encuadre; no detecta palets lejanos ni parcialmente cortados.
- Salida con coordenadas de caja y puntuacion de confianza; el archivo ONNX entrega salida cruda sin NMS.
- Entrada fija de 1x3x1280x1280 en la version ONNX.
- No soporta fotogramas invertidos (orientacion no vertical).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente perceptivo.
- No dispone de capacidades multilingues ni de generacion de texto.

## Casos de uso

- Monitorizacion de muelles de carga: el modelo puede procesar fotogramas de camara fija para contar palets presentes en la zona de carga, con la salvedad de que solo detecta palets completos en primer plano.
- Control de inventario visual en estanterias: integrado en un pipeline que capture imagenes periodicas, permite estimar la ocupacion de palets por nivel de estiba, ya que devuelve una caja por nivel.
- Deteccion de apilamientos en zonas de transito: util para alertar cuando se acumulan palets en areas restringidas, siempre que los palets esten completamente dentro del encuadre.
- Automatizacion de inspeccion en cintas o carretillas: el modelo puede ejecutarse en tiempo real sobre fotogramas de camara montada en vehiculo, dado su tamano reducido (9,4 M de parametros) y su salida ONNX.
- Etiquetado asistido (pre-anotacion): puede usarse para generar cajas candidatas que un operario revise, acelerando el etiquetado de nuevos conjuntos en el mismo almacen.
- Prototipado de sistemas de vision industrial: como punto de partida para fine-tuning adicional sobre nuevas clases o condiciones de iluminacion, gracias a su licencia AGPL-3.0 y a los formatos estandar publicados.
- Despliegue en dispositivos de borde: la version ONNX de 38,4 MB y la version PyTorch de 19,3 MB permiten ejecucion en hardware modesto, aunque la resolucion 1280 incrementa el coste computacional respecto a entradas de 640.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion de validacion del dataset privado "Warehouse pallets v1" (split aleatorio, no separado por dia; no verificado de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,6801 |
| mAP@0.5:0.95 | 0,5802 |
| Precision | 0,6465 |
| Recall | 0,6281 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (9,4 M de parametros, 19,3 MB en `.pt`), la huella es reducida y cabe holgadamente en GPUs de consumo, aunque la entrada a 1280x1280 incrementa el uso de memoria de activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, es adecuado para RTX 3060/4060 en adelante, asi como para GPUs de datacenter (A100, H100) si se requiere alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para entrada 1280, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime u otros runtimes compatibles con ONNX. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clase(s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EFFGRP/yolov11s-warehouse-pallets-1280` | 9,4 M | 1280x1280 | `pallet` | AGPL-3.0 | Hugging Face |
| `EFFGRP/yolo11s-warehouse-pallets-v3-960` (sucesor declarado) | no disponible | 960 | palets y pilas completas | no disponible en la informacion | Hugging Face |
| Ultralytics/YOLO11s (base COCO) | 9,4 M | configurable | 80 clases COCO | AGPL-3.0 | Ultralytics / Hugging Face |

La informacion disponible no permite comparar metricas entre estos modelos sobre el mismo dataset; solo se indica que el sucesor v3-960 mejora el enfoque de deteccion de pilas completas y de cada palet en una fila.

## Limitaciones y advertencias

- Modelo declarado como reemplazado (superseded) por `EFFGRP/yolo11s-warehouse-pallets-v3-960`; no se recomienda su uso en nuevos despliegues.
- Metricas de validacion optimistas: la particion es aleatoria, no separada por dia, y se reutilizo para seleccionar el checkpoint, con posible fuga de fotogramas casi identicos entre train y validacion.
- Todos los datos provienen de un unico almacen; la generalizacion a otras instalaciones, condiciones de iluminacion o tipos de palet no esta demostrada.
- No detecta palets lejanos, parcialmente cortados ni pilas completas como una sola caja; solo niveles individuales en primer plano.
- No soporta fotogramas invertidos.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el codigo y los pesos derivados; el uso comercial en productos propietarios requiere evaluacion legal. La model card corrige una atribucion previa erronea a Apache-2.0.
- Riesgo de falsos positivos y negativos en condiciones de oclusion o baja calidad de imagen; no se documentan sesgos especificos mas alla de la limitacion de dominio.
- El archivo ONNX entrega salida cruda sin NMS, por lo que el pipeline de despliegue debe aplicar post-procesado.
- No se documentan cuantizaciones oficiales ni pruebas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolov11s-warehouse-pallets-1280
- Sucesor declarado: https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
