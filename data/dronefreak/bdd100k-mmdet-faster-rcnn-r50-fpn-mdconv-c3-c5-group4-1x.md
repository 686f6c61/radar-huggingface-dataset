# dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-mdconv-c3-c5-group4-1x

## Resumen

El modelo `dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-mdconv-c3-c5-group4-1x` es un detector de objetos de dos etapas basado en Faster R-CNN con backbone ResNet-50, FPN y convoluciones deformables moduladas (MDCN, grupo 4) en las etapas c3-c5. Lo publica el usuario `dronefreak` en Hugging Face como espejo (mirror) de un baseline oficial de deteccion de BDD100K del ano 2020, originalmente alojado sin documentacion en el servidor de Berkeley. El checkpoint se ha reempaquetado con un entorno fijado y un script `infer.py` para que sea reproducible en hardware actual.

El modelo resuelve deteccion de objetos en escenas de conduccion autonoma sobre las 10 clases de BDD100K (person, rider, car, bus, truck, bike, motor, traffic light, traffic sign, train). Es relevante porque recupera y documenta un baseline historico que ya no era accesible ni ejecutable con las versiones modernas de PyTorch y mmdetection, y porque ofrece una referencia de rendimiento para comparar detectores mas recientes sobre el mismo benchmark.

Arquitectonicamente es un detector clasico de dos etapas (no un modelo de lenguaje): 44.932.478 parametros totales, entrada ajustada a 1333 x 800 manteniendo proporcion, y pesos en formato safetensors. El checkpoint se guardo tras la epoca 7 de las 12 configuradas, entrenado sobre las 70.000 imagenes de entrenamiento de BDD100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con ResNet-50 (MDCN grupo 4 en c3-c5) + FPN |
| Parametros totales | 44.932.478 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos; no procesa texto) |
| Licencia | BDD100K (uso educativo, de investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

Faster R-CNN de dos etapas con backbone ResNet-50 inicializado desde pesos ImageNet de torchvision. El backbone incorpora convoluciones deformables moduladas (MDCN) con `group=4` en las etapas c3, c4 y c5, y una FPN que combina las caracteristicas multiescala. La entrada se redimensiona ajustandose a 1333 x 800 manteniendo la proporcion (una imagen de 1280 x 720 pasa a 1333 x 750). En test se aplica un umbral de puntuacion de 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen.

El entrenamiento uso el split de entrenamiento de BDD100K (70.000 imagenes), con SGD y learning rate 0,02, pasos de decaimiento en las epocas 8 y 11, batch de 8 (4 GPUs x 2 imagenes) y 61.131 iteraciones totales. El checkpoint se guardo tras la epoca 7 de las 12 configuradas, el 13 de octubre de 2020, sobre GPUs TITAN Xp. No se documenta RLHF, DPO ni tecnicas de alineacion (no aplican a este tipo de modelo). El entorno original (PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.3, mmdetection 2.4.0) no dispone de kernels para GPUs actuales, por lo que el espejo fija torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2 y Python 3.10. Los pesos cargan con `torch.load(weights_only=True)`.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases de BDD100K.
- Procesamiento de imagen suelta, carpeta de imagenes, archivo de video o webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3 en el script de inferencia).
- Verificacion de reproducibilidad: mismas 822 cajas y puntuaciones que las predicciones de test de los autores en 20 imagenes aleatorias.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking) ni de vision-lenguaje; es puramente vision.

## Casos de uso

- Deteccion de vehiculos y peatones en video de trafico: el modelo procesa fotogramas de video (0,08 s/imagen en una RTX 4070 SUPER) y devuelve cajas para coches, autobuses, camiones, motos, bicicletas y personas, util para analitica de trafico urbano.
- Baseline de investigacion en conduccion autonoma: sirve como referencia reproducible sobre BDD100K val para comparar nuevos detectores con la misma metrica AP y el mismo protocolo de evaluacion.
- Preetiquetado de datasets de conduccion: generar cajas candidatas sobre imagenes nuevas y revisarlas manualmente, aprovechando la salida en formato BDD100K para integrarla en pipelines de anotacion.
- Analisis de escenas nocturnas y diurnas: la model card documenta pruebas sobre clips de validacion de dia y de noche, lo que permite evaluar el comportamiento en condiciones de iluminacion variables.
- Deteccion de senales y semaforos para sistemas de asistencia: las clases traffic light y traffic sign permiten alimentar modulos de alerta o de inventario de infraestructura viaria.
- Prototipado en CPU: con 3,2 s/imagen en 8 hilos de CPU, se puede desplegar en entornos sin GPU para pruebas funcionales o demostraciones.
- Auditoria y trazabilidad de modelos historicos: al conservar `original/` con las metricas y predicciones de los autores, permite reproducir y auditar resultados de 2020 sin depender de servidores externos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BDD100K val (Box AP, %). No verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 26,2 |
| AP50 (mAP@50) | 51,1 |
| AP75 (mAP@75) | 22,8 |
| APs (objetos pequenos) | 11,7 |
| APm (objetos medianos) | 31,5 |
| APl (objetos grandes) | 43,7 |

AP por clase (BDD100K val, %):

| Clase | AP |
|---|---|
| person | 29,6 |
| rider | 20,3 |
| car | 44,6 |
| bus | 39,5 |
| truck | 39,5 |
| bike | 19,0 |
| motor | 17,2 |
| traffic light | 19,9 |
| traffic sign | 32,2 |
| train | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 44,9 M de parametros y entrada 1333 x 800, el consumo es moderado y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: cualquier GPU NVIDIA con soporte para CUDA 11.8; se ha verificado en una RTX 4070 SUPER.
- Cabe en GPU de consumo: si, segun la verificacion del autor en RTX 4070 SUPER.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` o `env/requirements-cpu.txt`); script `infer.py` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER; 3,2 s/imagen en 8 hilos de CPU.
- Entrenamiento original: 4 GPUs TITAN Xp, batch 8, 61.131 iteraciones.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K val con el mismo protocolo para establecer una comparativa rigurosa. Como referencia cualitativa de la categoria:

| Modelo | Arquitectura | Parametros | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | Faster R-CNN R50-FPN MDCN | 44,9 M | BDD100K | BDD100K (investigacion) | Hugging Face (espejo) |
| Alternativas Faster R-CNN R50-FPN en mmdetection | Faster R-CNN R50-FPN | no disponible | COCO / BDD100K | Apache 2.0 (mmdetection) | Repositorio oficial mmdetection |
| Detectores de una etapa (p. ej. YOLO) | CNN de una etapa | no disponible | COCO / BDD100K | variable | Multiples repositorios |

Los datos de rendimiento de las alternativas no estan disponibles en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con BDD100K, por lo que su rendimiento fuera de escenas de conduccion (interiores, drones, imagenes aereas) sera degradado.
- Riesgo de falsos positivos y negativos: AP bajo para clases poco frecuentes o pequenas (motor 17,2, bike 19,0, traffic light 19,9, APs 11,7); la clase train tiene AP 0,0 en validacion.
- El checkpoint corresponde a la epoca 7 de 12, no al modelo completamente entrenado; el rendimiento puede ser inferior al de la configuracion final.
- Limitaciones de contexto o idioma: no aplica a texto; el modelo no procesa lenguaje natural ni admite instrucciones.
- Restricciones de licencia: licencia BDD100K, limitada a uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere revisar los terminos de BDD100K y no esta cubierto por esta licencia.
- Entorno: las versiones originales (mmdetection 2.4.0, PyTorch 1.6.0) no funcionan en GPUs actuales; es necesario usar el entorno fijado del espejo.
- Verificacion: las metricas estan declaradas por el autor y marcadas como no verificadas (`verified: false`); la reproducibilidad se comprobo en 20 imagenes de test con coincidencia exacta de cajas y puntuaciones.
- Privacidad: la model card indica que los clips de demostracion se revisaron fotograma a fotograma para evitar matriculas legibles y rostros identificables; en produccion debe aplicarse un control equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-mdconv-c3-c5-group4-1x
- Licencia BDD100K del modelo: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r50-fpn-mdconv-c3-c5-group4-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): no disponible como enlace en la informacion proporcionada
- Repositorio mmdetection: no disponible como enlace en la informacion proporcionada
- Servidor original de Berkeley (checkpoint deprecado): http://128.32.162.150/bdd100k/models/deprecated/detection/
