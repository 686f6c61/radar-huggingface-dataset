# dronefreak/co-dino-5scale-vit-l-coco

## Resumen
Co-DINO es un detector de objetos basado en la familia DETR, presentado en el articulo "DETRs with Collaborative Hybrid Assignments Training" (Co-DETR) en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). Este checkpoint concreto, alojado por el usuario dronefreak, es un espejo no oficial del modelo Co-DINO con backbone ViT-Large (EVA-02), preentrenado en Objects365 y afinado en COCO, que alcanza 65,9 box AP en COCO val2017.

La relevancia del modelo radica en su estrategia de entrenamiento: Co-DETR no propone una arquitectura nueva, sino que combina asignaciones de etiquetas uno-a-muchos (cabezas auxiliares ATSS y RoI al estilo Faster R-CNN) con la asignacion uno-a-uno húngara del decodificador DETR, realimentando las propuestas positivas al decodificador. Esto mejora la eficiencia de entrenamiento y el rendimiento final de los detectores DETR.

El checkpoint tiene 733,5 millones de parametros en el fichero safetensors (348,1 millones reportados en inferencia por el autor del espejo), un tamano de repositorio de 5,9 GB y esta pensado para usarse con MMDetection 2.x y el codigo del proyecto Co-DETR, no con `transformers`. Su licencia esta sin determinar y el preentrenamiento en Objects365 es solo para investigacion, lo que limita su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DETR (DINO) con backbone ViT-Large EVA-02, 5 escalas |
| Parametros totales | 733.536.966 (safetensors); 348,1 M reportados en inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clases COCO en ingles) |
| Licencia | unknown (sin determinar); preentrenamiento Objects365 solo para investigacion |
| Formato de pesos | safetensors y .pth (checkpoint MMDetection), config .py incluida |

## Arquitectura y entrenamiento
La arquitectura es un detector DETR de la variante DINO con backbone Vision Transformer Large (EVA-02) y extraccion de caracteristicas en cinco escalas. El esquema Co-DETR anade cabezas auxiliares con asignacion uno-a-muchos (una cabeza ATSS y una cabeza RoI tipo Faster R-CNN) junto al decodificador DETR con matching húngaro uno-a-uno; las propuestas positivas generadas por esas cabezas se realimentan al decodificador como consultas extra durante el entrenamiento, lo que acelera la convergencia y mejora la calidad de las representaciones.

El entrenamiento sigue un esquema en dos fases: preentrenamiento en Objects365 y posterior afinado en COCO. El autor del espejo no aporta detalles sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO (no aplicable en deteccion). La innovacion tecnica destacable es el propio esquema de asignacion colaborativa de Co-DETR, publicado en ICCV 2023, que es agnostico a la arquitectura del detector y se aplica aqui sobre DINO.

## Capacidades
- Deteccion de objetos en imagenes con las 80 clases de COCO.
- Deteccion en video y webcam mediante el script `tools/inference.py` del repositorio.
- Salida en formato JSON de detecciones (`--save-json`), apta para pipelines automatizados.
- Deteccion multi-escala gracias a la extraccion en cinco escalas del backbone ViT-L.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de vision.
- Capacidades multilingues: no aplica; las etiquetas de clase estan en ingles.
- No dispone de modo thinking, vision-lenguaje, audio ni generacion de texto.

## Casos de uso
- Analisis de trafico y dashcams: el modelo detecta vehiculos, peatones y senalizacion en clips de video, como demuestra el banner de demo del repositorio con dos clips de salpicadero; su backbone ViT-L ofrece buena precision en escenas con objetos pequenos.
- Anotacion asistida de datasets: generar preanotaciones COCO en formato JSON con `--save-json` para revisar y corregir manualmente, reduciendo el coste de etiquetado en proyectos de vision.
- Vigilancia y control de aforo: procesar flujos de camara IP y contar personas u objetos por clase, aprovechando la deteccion multi-escala para figuras lejanas.
- Inspeccion industrial: detectar defectos u objetos en lineas de produccion con imagenes de alta resolucion, donde el backbone ViT-L captura detalles finos mejor que backbones CNN mas pequenos.
- Investigacion en deteccion: servir de baseline reproducible para comparar variantes de asignacion de etiquetas o backbones, ya que el checkpoint y la config estan empaquetados juntos.
- Robotica y navegacion: integrar las detecciones en un bucle de percepcion para evitar obstaculos, aunque la latencia debe validarse en el hardware objetivo antes de desplegar.
- Preetiquetado en dominios con clases COCO: filtrar imagenes de un dominio nuevo y reentrenar o afinar el modelo con las detecciones iniciales como semilla.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| co_dino_5scale_vit_large_coco | COCO 2017 val (val2017) | box AP | 65,9 |

Los datos proceden del model-index de la model card y estan marcados como no verificados (`verified: false`). No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, AP50, AP75 o AP por tamano de objeto).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint pesa 5,9 GB y el modelo reporta 348,1 M parametros en inferencia, por lo que en FP32 se puede estimar un consumo en torno a 1,5-2 GB de pesos mas activaciones, aunque no hay medicion publicada.
- GPU recomendadas: no disponible; por tamano, una GPU con 8-16 GB de VRAM (RTX 3080/4080/4090, A100, H100) deberia ser suficiente, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si en modelos con 8 GB o mas, sin confirmacion oficial.
- Opciones de despliegue: MMDetection 2.25.3 con MMCV-full 1.5.0 y PyTorch 1.11; el fork `dronefreak/Co-DETR` incluye `tools/setup_codetr_env.sh` para crear el entorno conda `codetr`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | box AP (COCO val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DINO ViT-L (este checkpoint) | 733,5 M (348,1 M en inferencia) | no aplica | 65,9 | unknown; Objects365 solo investigacion | Hugging Face (espejo) |
| Co-DETR ViT-L oficial (`zongzhuofan/co-detr-vit-large-coco`) | no disponible | no aplica | no disponible en la informacion | no disponible | Hugging Face (oficial) |
| Alternativas DETR/DINO de menor tamano | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de forma rigurosa.

## Limitaciones y advertencias
- Licencia sin determinar: no hay licencia clara para los pesos, lo que impide asumir uso comercial.
- El preentrenamiento en Objects365 es solo para investigacion, lo que restringe el uso en produccion comercial.
- Es un espejo no oficial: el autor del repositorio no reclama contribucion alguna y transferira o retirara el espejo a peticion de los autores originales.
- Requiere el codigo del proyecto Co-DETR y la pila OpenMMLab 1.x; no funciona con `transformers` ni con herramientas de inferencia estandar.
- Solo detecta las 80 clases de COCO; no generaliza a clases nuevas sin reentrenamiento.
- Riesgo de falsos positivos y negativos en dominios alejados de COCO (imagenes medicas, satelitales, etc.).
- El rendimiento declarado (65,9 AP) esta marcado como no verificado en el model-index.
- No hay informacion sobre sesgos demograficos o de otro tipo; como todo detector entrenado en COCO, puede heredar sesgos del dataset.
- No se redistribuyen datos de entrenamiento ni de evaluacion, solo los pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-vit-l-coco
- Checkpoint oficial de los autores: https://huggingface.co/zongzhuofan/co-detr-vit-large-coco
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper COCO: https://arxiv.org/abs/1405.0312
- Paper EVA-02: https://arxiv.org/abs/2303.11331
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset COCO en Hugging Face: https://huggingface.co/datasets/detection-datasets/coco
