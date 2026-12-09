# dronefreak/co-dino-5scale-r50-1x-coco

## Resumen

Co-DINO (ResNet-50, 1x, COCO) es un checkpoint de deteccion de objetos basado en Co-DETR ("DETRs with Collaborative Hybrid Assignments Training"), un esquema de entrenamiento publicado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). Este repositorio concreto es un espejo no oficial mantenido por el usuario dronefreak, que aloja los mismos pesos que los autores distribuyeron originalmente por Google Drive, junto con su fichero de configuracion y una model card propia.

El modelo resuelve deteccion de objetos en imagenes mediante un transformer DETR con asignacion hungara uno-a-uno, complementado durante el entrenamiento con cabezas auxiliares de asignacion uno-a-muchos (ATSS y una cabeza RoI estilo Faster R-CNN). En inferencia solo se ejecuta la cabeza de consultas DETR, por lo que el coste computacional corresponde a un detector DETR estandar con backbone ResNet-50.

Es relevante porque ofrece un punto de partida solido y reproducible (52,1 box AP en COCO val2017) para tareas de deteccion, con pesos accesibles via Hugging Face frente a la distribucion original en Google Drive, y porque el fork mantenido incluye un script de configuracion de entorno validado para el stack OpenMMLab 1.x que el modelo requiere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DINO (Co-DETR con cabeza DINO), backbone ResNet-50, cuello FPN de 5 escalas, transformer encoder-decoder |
| Parametros totales | 65.257.119 (safetensors); 48,9 M reportados como parametros de inferencia |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (etiquetas y documentacion en ingles; el modelo no procesa lenguaje) |
| Licencia | unknown (los pesos no tienen licencia determinada) |
| Formato de pesos | .pth (checkpoint PyTorch de MMDetection); el repo incluye tambien safetensors y fichero .py de configuracion |

## Arquitectura y entrenamiento

Co-DETR no propone una arquitectura nueva, sino un esquema de entrenamiento sobre DETR. El modelo combina la asignacion uno-a-uno del decodificador DETR (matching hungaro) con cabezas auxiliares de asignacion uno-a-muchos: una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN. Las propuestas positivas generadas por estas cabezas auxiliares se inyectan en el decodificador como consultas adicionales, lo que hace mas discriminativas las caracteristicas del encoder y acelera la convergencia. Las cabezas auxiliares solo se usan durante el entrenamiento: la configuracion de este checkpoint fija `eval_module='detr'`, de modo que en inferencia unicamente opera la cabeza de consultas Co-DINO y las cabezas RPN, RoI y ATSS no anaden computo.

Este checkpoint concreto usa backbone ResNet-50 con FPN de 5 escalas y un schedule de 12 epocas (1x) sobre COCO. El autor del espejo no aporta detalles adicionales sobre el dataset de preentrenamiento del backbone, la composicion exacta de los datos ni si hubo tecnicas de refinamiento posteriores; esa informacion debe consultarse en el paper original (arXiv:2211.12860). No se documenta en la informacion disponible el numero de tokens ni el pipeline de RLHF/DPO, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y etiquetas de clase sobre las 80 categorias de COCO.
- Procesamiento de imagenes individuales, carpetas de imagenes, video y webcam mediante el script `tools/inference.py` del fork mantenido.
- Salida en formato JSON de detecciones (`--save-json`), apta para pipelines automatizados.
- Backbone ResNet-50 con FPN de 5 escalas, lo que permite detectar objetos de distintos tamanos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; el modelo no procesa texto.
- No dispone de modo thinking, vision-lenguaje, audio ni capacidades generativas.

## Casos de uso

- Deteccion en video de trafico o dashcam: el checkpoint se ha validado sobre clips de dashcam (segun el banner de demo del repositorio) y puede procesar video con `tools/inference.py`, lo que lo hace adecuado para conteo de vehiculos, peatones y senalizacion en grabaciones.
- Anotacion asistida de datasets: generar detecciones JSON sobre un lote de imagenes para preetiquetar y acelerar el etiquetado manual en proyectos de vision por computador.
- Vigilancia y analitica de recintos: deteccion de personas y objetos en flujos de camara IP o webcam, con la ventaja de un backbone ResNet-50 de coste moderado frente a alternativas ViT.
- Control de calidad industrial: inspeccion de piezas o productos en lineas de montaje mediante deteccion de defectos u objetos fuera de posicion, usando imagenes capturadas por camaras fijas.
- Investigacion y reproduccion de resultados: servir como baseline reproducible para comparar variantes de DETR, ya que el checkpoint y la configuracion estan versionados en el Hub con checksum explicito.
- Prototipado rapido en robotica o sistemas autonomos: integracion de las detecciones JSON en un bucle de percepcion, aprovechando el bajo numero de parametros de inferencia (48,9 M) para despliegue en hardware modesto.
- Fine-tuning sobre dominios especificos: partir de estos pesos COCO y reentrenar con el stack MMDetection 2.x para clases propias (por ejemplo, tipos de cultivo, componentes electronicos o especies animales).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO 2017 val (val2017) | box AP | 52,1 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (por ejemplo, AP50, AP75, AP small/medium/large) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 48,9 M parametros de inferencia y backbone ResNet-50, la huella es moderada y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano del modelo, una RTX 3090 o RTX 4090 deberia ser suficiente para inferencia y para fine-tuning con lotes pequenos; A100/H100 quedarian sobredimensionadas para inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint (1,0 GB de repo) y los 48,9 M parametros de inferencia, aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: MMDetection 2.25.3 con MMCV-full 1.5.0 y PyTorch 1.11, a traves del fork `dronefreak/Co-DETR` y su script `tools/setup_codetr_env.sh`. No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DINO ResNet-50 1x (este) | 65,3 M totales / 48,9 M inferencia | no aplica | 52,1 (reportado) | unknown | Hugging Face (espejo no oficial) |
| Co-DETR ViT-L (autores) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible | Hugging Face (publicacion oficial de los autores) |
| Co-DETR Swin (autores) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible | Google Drive (distribucion original) |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de los modelos alternativos, por lo que la comparativa cuantitativa queda limitada al box AP de este checkpoint.

## Limitaciones y advertencias

- Licencia sin determinar: los pesos no tienen licencia declarada, lo que impide asumir permisos de uso comercial. Es imprescindible contactar con los autores originales antes de cualquier despliegue en produccion.
- Es un espejo no oficial: el mantenimiento depende de un tercero (dronefreak), que se compromete a retirar el repositorio a peticion de los autores; no hay garantia de permanencia.
- No es un modelo de `transformers`: requiere el codigo del proyecto Co-DETR y el stack OpenMMLab 1.x (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11), lo que complica la integracion en entornos modernos.
- Entrenado solo en COCO (80 clases): el vocabulario de clases es limitado y el rendimiento en dominios alejados de COCO puede degradarse sin fine-tuning.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; no se documentan curvas de calibracion ni umbrales recomendados.
- Sesgos: no se documenta ningun analisis de sesgo demografico, geografico o de iluminacion; COCO tiene una distribucion de imagenes concreta que puede no representar el dominio objetivo.
- El valor de 52,1 box AP esta marcado como no verificado en la model card.
- El modelo solo procesa imagenes; no admite texto, audio ni interaccion conversacional.
- No se documentan requisitos de VRAM, latencia ni throughput, por lo que el dimensionamiento de produccion debe medirse empiricamente.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-r50-1x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper original de COCO (arXiv:1405.0312): https://arxiv.org/abs/1405.0312
- Repositorio oficial de los autores: https://github.com/Sense-X/Co-DETR
- Fork mantenido con script de entorno: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset COCO en Hugging Face: https://huggingface.co/datasets/detection-datasets/coco
- Configuracion del checkpoint: https://huggingface.co/dronefreak/co-dino-5scale-r50-1x-coco/blob/main/co_dino_5scale_r50_1x_coco.py
