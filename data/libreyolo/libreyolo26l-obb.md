# LibreYOLO/LibreYOLO26l-obb

## Resumen

LibreYOLO26l-obb es la variante grande (l) de la familia LibreYOLO26 de deteccion de objetos orientados (OBB, *oriented bounding boxes*), desarrollada por el proyecto LibreYOLO. El modelo detecta los 15 tipos de objeto del dataset aereo DOTA-v1.0 y devuelve cajas delimitadoras rotadas, una salida necesaria cuando los objetos aparecen en angulos arbitrarios, como en imagenes de satelite, teledeteccion o escenas aereas con drones.

Se trata de un detector en tiempo real con backbone HGNetv2, 32,13 millones de parametros y 251,7 GFLOPs por inferencia a una resolucion de entrada de 1024 x 1024 pixeles. Deriva por ajuste fino de LibreYOLO26l (entrenado en COCO train2017), que a su vez procede de LibreYOLO26l-obj365 (Objects365 v2) y de un backbone inicializado con pesos D-FINE de Objects365. La relevancia actual radica en su licencia Apache 2.0, que permite uso comercial sin restricciones de tipo AGPL como las que afectan a otras implementaciones de la familia YOLO.

Con 42,0 de rotated mAP 50:95 en DOTA-v1.0 val, se situa entre las variantes medias y extra-large de su propia familia (41,2 y 43,3 respectivamente), ofreciendo un equilibrio entre precision y coste computacional (19,86 ms en una GPU T4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo YOLO con backbone HGNetv2, salida de cajas orientadas (OBB) |
| Parametros totales | 32,13 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolucion de entrada de 1024 x 1024 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; las clases son de DOTA-v1.0) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), 129,4 MB; SHA-256 `26ad7d27ad719860dfcef95c4ecc96e9456bb9ef79c49ed4720696ddd7733575` |

Datos adicionales: 251,7 GFLOPs; latency de referencia 19,86 ms en GPU T4; tamano del repositorio en Hugging Face de 0,1 GB; libreria `libreyolo` (a partir de la version 1.10.0).

## Arquitectura y entrenamiento

El modelo es un detector de objetos en tiempo real con backbone HGNetv2 y cabeza de prediccion de cajas rotadas (OBB) para las 15 clases del dataset DOTA-v1.0. La entrada es una imagen de 1024 x 1024 pixeles. FLOPs (251,7 G) y parametros (32,13 M) confirman que se trata de una arquitectura densa sin mezcla de expertos, disenada para inferencia de baja latencia en GPU.

La cadena de entrenamiento documentada por el autor tiene cuatro etapas: (1) el backbone HGNetv2 parte del checkpoint de D-FINE en Objects365 (`dfine_l_obj365.pth`), inicializado a su vez desde PaddleClas/ImageNet; (2) se entrena el detector completo sobre Objects365 v2, obteniendo LibreYOLO26l-obj365; (3) se ajusta fino sobre COCO train2017, generando LibreYOLO26l; y (4) se ajusta ese detector para deteccion orientada sobre DOTA-v1.0, produciendo este modelo. No se especifican el numero total de tokens o imagenes vistas, las tecnicas de regularizacion ni si se empleo RLHF/DPO (no aplica a modelos de vision). La metodologia completa se remite al repositorio del paper.

## Capacidades

- Deteccion de objetos orientados (cajas rotadas) en tiempo real sobre imagenes de 1024 x 1024.
- Clasificacion de 15 clases del conjunto DOTA-v1.0 (aeronaves, barcos, vehiculos, puentes, campos de tenis/futbol/baloncesto, puertos, etc., como categorias tipicas de DOTA).
- Adecuado para escenas aereas y de teledeteccion donde las cajas alineadas a ejes no representan bien la geometria del objeto.
- Salida directa con cajas, clase y puntuacion; integracion por API Python (`from libreyolo import LibreYOLO`).
- Sin capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo exclusivamente de vision.
- Modelo base LibreYOLO/LibreYOLO26l disponible para ajuste fino adicional.

## Casos de uso

- **Teledeteccion y analisis de imagenes de satelite**: deteccion de barcos, aviones y vehiculos en imagenes aereas de alta resolucion con cajas rotadas, aprovechando la resolucion de 1024 x 1024 y las 15 clases DOTA.
- **Vigilancia con drones**: seguimiento de objetos en movimiento desde plataformas aereas donde la orientacion no es fija, gracias a la latencia de 19,86 ms en T4.
- **Inspeccion de infraestructuras**: deteccion de puentes, almacenes y otras estructuras en ortofotos, con salida de caja orientada para medir dimensiones a lo largo de ejes arbitrarios.
- **Analisis de trafico aereo y portuario**: conteo de aeronaves o buques en pistas y fuera de pista, tarea tipica de DOTA donde las cajas alineadas introducen sesgo.
- **Procesado por lotes de grandes mosaicos**: integracion en pipelines de tiles a 1024 x 1024, con inferencia sobre GPU de datacenter o workstation.
- **Ajuste fino para dominio propio**: partir de los pesos Apache 2.0 y reentrenar sobre un dataset propio con anotaciones OBB, aprovechando el modelo base LibreYOLO26l.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) y tabla comparativa dentro de la familia LibreYOLO26-obb, todos sobre DOTA-v1.0 val con rotated mAP 50:95:

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 |
| **LibreYOLO26l-obb** | **42,0** (41,99 declarado) | **32,13** | **251,7** | **19,86** |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

No se han publicado en la informacion disponible resultados de benchmarks frente a modelos externos a la familia (por ejemplo, YOLOv8-OBB o RT-DETR-OBB).

## Requisitos de hardware

- Inferencia en GPU con PyTorch y la libreria `libreyolo`; la medicion oficial se ha realizado en una NVIDIA Tesla T4 con 19,86 ms por imagen a 1024 x 1024 (aproximadamente 50 FPS teoricos por imagen en T4, sin considerar preprocesado).
- VRAM estimada: no disponible en la informacion proporcionada; por tamano de pesos (129,4 MB en FP32) y entorno Python/PyTorch, cabe holgadamente en GPUs consumer de 8 GB o superiores, si bien el presupuesto real depende de la resolucion de entrada y del lote.
- GPUs recomendadas: NVIDIA T4 para referencia de baja latencia, L4/A10/RTX 4090 para mayor throughput, A100/H100 para despliegue en datacenter.
- Caben en GPU consumer actuales (RTX 3060 8 GB, RTX 4070, RTX 4090) con margen; no se ha validado en CPU ni en hardware de borde en la informacion disponible.
- Opciones de despliegue: libreria `libreyolo` (version 1.10.0 o superior); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision). Tampoco se publica exportacion a ONNX o TensorRT.
- Throughput y latencia detallados por batch o por precision (FP16/BF16/INT8): no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Entrada | Rotated mAP 50:95 (DOTA-v1.0) | Latencia T4 (ms) | Licencia |
|---|---:|---|---:|---:|---|
| LibreYOLO26l-obb | 32,13 | 1024 x 1024 | 42,0 | 19,86 | Apache 2.0 |
| LibreYOLO26m-obb | 12,74 | 1024 x 1024 | 41,2 | 11,29 | Apache 2.0 |
| LibreYOLO26xl-obb | 55,99 | 1024 x 1024 | 43,3 | 32,73 | Apache 2.0 |
| Alternativas externas (p. ej. YOLOv8-OBB, RT-DETR-OBB) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No hay datos de modelos comparables externos en la informacion proporcionada. Frente a sus hermanos de familia, LibreYOLO26l-obb supone un incremento de 0,8 puntos de rotated mAP sobre la variante m con 2,5 veces mas parametros, y queda 1,3 puntos por debajo de la xl con un 43 % menos de parametros.

## Limitaciones y advertencias

- Entrenado sobre DOTA-v1.0: las 15 clases son las del dataset; cualquier objeto fuera de esas categorias no se detectara. Requiere reentrenamiento o ajuste fino para dominios nuevos.
- Sesgos de dominio: DOTA corresponde a imagenes aereas y de satelite; el rendimiento esperado en escenas terrestres o perspectivas no aereas no esta validado.
- Riesgo de alucinacion en el sentido de falsos positivos y detecciones espurias; no existe salvaguarda semantica. Ajustar umbrales de confianza.
- El resultado de benchmark se declara como no verificado (`verified: false`) en el model-index; fiarse del mismo con cautela.
- Licencia Apache 2.0 para pesos; el repositorio incluye un fichero NOTICE con creditos a trabajos previos. No se documentan restricciones adicionales de uso comercial.
- No se publican datos de cuantizacion ni exportacion a otros runtimes; el soporte en herramientas ajenas a `libreyolo` no esta garantizado.
- Sin informacion sobre robustez ante condiciones de iluminacion, resolucion suboptima o clases desbalanceadas.
- Requiere la libreria `libreyolo >= 1.10.0`; la descarga de pesos se produce en el primer uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Licencia: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb/blob/main/LICENSE
- Creditos: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb/blob/main/NOTICE
