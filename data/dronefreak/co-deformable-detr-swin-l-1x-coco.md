# dronefreak/co-deformable-detr-swin-l-1x-coco

## Resumen

Co-Deformable-DETR (Swin-L, 1x, COCO) es un checkpoint de deteccion de objetos basado en Co-DETR, un esquema de entrenamiento presentado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). No se trata de una arquitectura nueva, sino de una mejora del entrenamiento de los DETR: anade cabezas auxiliares con asignacion de etiquetas uno-a-muchos (una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN) junto al emparejamiento hungaro uno-a-uno del decodificador DETR, y reinyecta las propuestas positivas generadas por esas cabezas como consultas adicionales del decodificador. Esto hace mas discriminativas las caracteristicas del codificador y acelera la convergencia.

Este repositorio concreto es un espejo no oficial publicado por el usuario `dronefreak`. Los pesos son exactamente los que los autores originales distribuyeron en Google Drive; el espejo aporta alojamiento estable, checksum explicito y acceso versionado desde el Hub. El modelo combina un backbone Swin-Large con el decodificador Deformable-DETR, tiene 235.911.317 parametros totales segun los safetensors (la model card indica 219,1 M en inferencia, tras descartar las cabezas auxiliares de entrenamiento) y alcanza 56,9 box AP en COCO val2017 con un calendario de 12 epocas (1x).

Es relevante para quienes necesitan un detector de alta precision en COCO con pesos reproducibles y descarga automatizable, sin depender de enlaces manuales a Google Drive. La contrapartida es que no es un modelo de `transformers`: requiere el codigo del proyecto Co-DETR y la pila OpenMMLab 1.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DETR (Deformable-DETR con backbone Swin-Large y cabezas auxiliares de entrenamiento) |
| Parametros totales | 235.911.317 (safetensors); 219,1 M declarados en inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas del dataset COCO) |
| Licencia | unknown (estado de licencia de los pesos sin determinar) |
| Formato de pesos | safetensors en el repo; checkpoint `.pth` para MMDetection; config `.py` incluida |
| Framework | MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11 |
| Dataset de entrenamiento | COCO (detection-datasets/coco) |
| Calendario de entrenamiento | 1x (12 epocas) |
| Tamano del repo | 1,9 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema Co-DETR sobre un decodificador Deformable-DETR. El backbone es Swin-Large, que extrae caracteristicas multiescala mediante atencion por ventanas desplazadas. Sobre el codificador se conectan, solo durante el entrenamiento, cabezas auxiliares con asignacion uno-a-muchos: una cabeza ATSS y una cabeza tipo RoI de Faster R-CNN. Las propuestas positivas que generan estas cabezas se incorporan al decodificador como consultas extra, lo que incrementa la supervision sobre el codificador y acelera la convergencia respecto a un DETR clasico. En inferencia las cabezas auxiliares se descartan, de ahi la diferencia entre los parametros del checkpoint y los efectivos en produccion.

El entrenamiento se realizo sobre COCO con un calendario de 12 epocas (1x), sin que la informacion disponible detalle el numero de tokens, la composicion exacta del dataset ni si hubo etapas de refinamiento adicionales. La innovacion tecnica destacable es precisamente el entrenamiento colaborativo con asignaciones hibridas, que combina el emparejamiento hungaro uno-a-uno del DETR con la asignacion densa de las cabezas auxiliares. No se documentan tecnicas de decodificacion especulativa ni atencion lineal, por no ser aplicables a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y etiquetas de clase sobre las 80 categorias de COCO.
- Deteccion sobre video y webcam mediante el script `tools/inference.py` del fork mantenido.
- Exportacion de resultados en JSON (`--save-json`) para pipelines automatizados.
- Procesamiento por lotes de carpetas de imagenes.
- Alta precision en objetos de escala variada gracias al backbone Swin-L multiescala.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision para deteccion.
- Capacidades multilingues no aplicables; las etiquetas de salida estan en ingles (clases COCO).
- No dispone de modo thinking, vision-lenguaje, audio ni ninguna capacidad generativa.

## Casos de uso

- Análisis de video de trafico y dashcam: el checkpoint se ha validado sobre clips de salpicadero (ver banner de demo del repo) y permite detectar vehiculos, peatones y senales fotograma a fotograma con el script de inferencia incluido.
- Anotacion asistida de datasets: generar cajas preetiquetadas en JSON sobre un corpus de imagenes propio y revisarlas manualmente, reduciendo el coste de etiquetado gracias a los 56,9 box AP en COCO.
- Monitorizacion de aforo y seguridad en espacios: procesar streams de camara IP por lotes para contar personas y objetos en zonas delimitadas, usando la salida JSON como entrada de un sistema de reglas.
- Control de calidad industrial: detectar defectos u objetos fuera de posicion en lineas de produccion tras un ajuste fino sobre imagenes del dominio, partiendo de un backbone Swin-L ya entrenado en COCO.
- Investigacion en deteccion de objetos: servir como baseline fuerte y reproducible para comparar variantes de asignacion de etiquetas o de backbone, con pesos descargables de forma programatica y checksum verificable.
- Pipelines de vision en produccion con MMDetection: integrar el checkpoint en un servicio de inferencia existente basado en OpenMMLab 1.x sin reescribir la infraestructura.
- Automatizacion de inventario o logistica: detectar y localizar cajas, palets o productos en imagenes de almacen, exportando coordenadas para su integracion en un WMS.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en la model card:

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| co_deformable_detr_swin_large_1x_coco | COCO 2017 val (val2017) | box AP | 56,9 |

No se han publicado en la informacion disponible otros resultados de benchmarks (por ejemplo, AP50, AP75, AP small/medium/large) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 219,1 M de parametros en inferencia y backbone Swin-L, se espera un consumo moderado, pero la cifra exacta depende de la resolucion de entrada y del tamano de lote.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de modelo, una GPU consumer de gama media-alta deberia ser suficiente para inferencia a resoluciones estandar, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, pero sin confirmacion en la documentacion disponible.
- Opciones de despliegue: el proyecto Co-DETR con MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11; el fork `dronefreak/Co-DETR` incluye `tools/setup_codetr_env.sh` para crear el entorno conda `codetr`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-Deformable-DETR Swin-L 1x (este) | 235,9 M totales; 219,1 M en inferencia | Imagen (resolucion no especificada) | 56,9 (declarado) | unknown | Hub (espejo no oficial) |
| Co-DETR ViT-L (autores originales) | no disponible | Imagen | no disponible | no disponible | Hub oficial de los autores |
| Deformable-DETR con backbone Swin-L (sin Co-DETR) | no disponible | Imagen | no disponible | no disponible | Repositorios OpenMMLab |

La informacion proporcionada no incluye cifras de rendimiento de los modelos alternativos, por lo que la comparacion cuantitativa queda limitada al dato declarado de este checkpoint. Los checkpoints ViT-L de Co-DETR si estan publicados en el Hub por los autores; los de ResNet-50 y Swin solo se distribuian por Google Drive, motivo de este espejo.

## Limitaciones y advertencias

- Licencia de los pesos sin determinar (`unknown`): no hay autorizacion explicita para uso comercial. Conviene contactar con los autores originales antes de desplegar en produccion.
- Es un espejo no oficial: el mantenimiento, la correccion de errores y el soporte dependen de un tercero, no de SenseTime X-Lab.
- No es compatible con `transformers` ni con APIs de inferencia estandar; requiere el codigo del proyecto Co-DETR y la pila OpenMMLab 1.x (versiones antiguas de PyTorch y MMCV), lo que complica la integracion en entornos modernos.
- Entrenado exclusivamente en COCO: las 80 clases limitan su uso directo; cualquier dominio nuevo exige ajuste fino.
- Riesgo de falsos positivos y negativos en objetos pequenos, ocluidos o en condiciones de iluminacion adversas, habitual en detectores COCO.
- Etiquetas de salida en ingles; no hay soporte multilingue.
- No se han publicado curvas de calibracion, umbrales de confianza recomendados ni analisis de sesgos por clase o demografia.
- El rendimiento declarado (56,9 box AP) figura como no verificado en el model-index.
- La fecha de creacion del repositorio (2026-09-08) y la de actualizacion (2026-11-21) deben contrastarse con la version real del checkpoint antes de fijar una dependencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-deformable-detr-swin-l-1x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper COCO: https://arxiv.org/abs/1405.0312
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido con script de entorno e inferencia: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Config del checkpoint en el repo: https://huggingface.co/dronefreak/co-deformable-detr-swin-l-1x-coco/blob/main/co_deformable_detr_swin_large_1x_coco.py
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
