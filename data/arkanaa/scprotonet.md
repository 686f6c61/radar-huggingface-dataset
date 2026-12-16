# Arkanaa/SCProtoNet

## Resumen

SCProtoNet es un modelo de segmentacion de instancias en tiempo real publicado en IJCNN 2025 por investigadores de la Universidad de Correos y Telecomunicaciones de Pekin (Zhou Fang, Hai Huang, Hong Chen, Shan Yue y Zhenqi Tang). Combina un backbone Swin Transformer Tiny con dos modulos propios: Simplified Bi-directional Feature Fusion (Sim-BFF) y Spatial and Channel Reconstruction Prototype Generation (SCRPG), orientados a reducir redundancia espacial y de canales en la generacion de prototipos de mascara.

El modelo resuelve el problema de la segmentacion de instancias en tiempo real con una arquitectura basada en transformers jerarquicos, reportando 32,3 de mask AP en COCO y 35,2 FPS en una RTX 3090. Frente a enfoques convolucionales clasicos como YOLACT o SOLOv2, SCProtoNet apuesta por un backbone Swin-Tiny con atencion de ventana desplazada y escalado computacional lineal, manteniendo un compromiso entre precision y velocidad.

Es relevante ahora porque representa una de las primeras integraciones publicadas de Swin Transformer en un pipeline de segmentacion de instancias en tiempo real con pesos oficiales bajo licencia MIT. No obstante, en el momento de redactar esta ficha el checkpoint completo de 36 epocas sobre COCO 2017 aun estaba entrenandose en una RTX 3090 y los pesos (`scprotonet_swin_t_coco.safetensors` y `.pth`) no estaban subidos al repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer Tiny + Sim-BFF + SCRPG (prototype network) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision) |
| Licencia | MIT |
| Formato de pesos | safetensors, .pth (segun model card; aun no publicados) |
| Resolucion de entrada | 544x544 / 800x1333 |
| Tarea | Segmentacion de instancias |
| Dataset de entrenamiento | COCO 2017 |
| Metricas | mean_average_precision |

## Arquitectura y entrenamiento

SCProtoNet emplea un backbone Swin Transformer Tiny con atencion de ventana desplazada y escalado computacional lineal, sobre el que se construyen dos modulos especificos. Sim-BFF (Simplified Bi-directional Feature Fusion) fusiona caracteristicas de forma bidireccional combinando propagacion semantica top-down y preservacion de detalle espacial bottom-up mediante pesos de fusion aprendibles por nivel (lambda_i). SCRPG (Spatial and Channel Reconstruction Prototype Generation) integra una Spatial Reconstruction Unit (SRU), una Channel Reconstruction Unit (CRU) y un modulo de upsampling dinamico consciente de contenido (DySample) para eliminar redundancia espacial y de canales y afinar los bordes de las mascaras de instancia.

El entrenamiento reportado se realiza sobre COCO 2017 durante 36 epocas en una NVIDIA RTX 3090. La model card indica que el entrenamiento completo estaba en curso en el momento de la publicacion del repositorio, por lo que no se detallan hiperparametros, composicion exacta del dataset, ni si se empleo RLHF/DPO (no aplicable en vision). No se dispone de informacion sobre el numero total de tokens o imagenes vistas, ni sobre tecnicas de aumento de datos.

## Capacidades

- Segmentacion de instancias en tiempo real (mask AP 32,3 en COCO a 35,2 FPS en RTX 3090).
- Deteccion implicita de objetos a traves de las mascaras de instancia generadas.
- Generacion de prototipos de mascara reutilizables (opcion `--save-prototypes` en el CLI).
- Procesamiento de imagenes a resoluciones 544x544 y 800x1333.
- Backbone Swin Transformer Tiny con atencion jerarquica de ventana desplazada.
- Soporte de inferencia en GPU CUDA o CPU via PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Vision por computador en produccion embebida: el modelo reporta 35,2 FPS en RTX 3090 con Swin-Tiny, lo que permite integrarlo en pipelines de analisis de video en tiempo real (por ejemplo, conteo de personas o vehiculos) siempre que se disponga de GPU de gama media-alta.
- Segmentacion de objetos en imagenes medicas o industriales: la generacion de prototipos mediante SCRPG con DySample mejora los bordes de las mascaras, algo util en tareas de inspeccion donde la precision del contorno es critica.
- Automatizacion de anotacion de datasets: el CLI `predict.py` con `--save-prototypes` permite generar mascaras preliminares que luego se revisan manualmente, acelerando la creacion de datasets de segmentacion.
- Analisis de escenas para robotica y conduccion autonoma: la combinacion de Sim-BFF (fusion semantica y espacial) y Swin-Tiny ofrece un equilibrio entre detalle espacial y velocidad adecuado para percepcion a bordo en plataformas con GPU.
- Segmentacion interactiva o asistida: los prototipos generados por SCRPG pueden reutilizarse como base para seleccionar instancias concretas en aplicaciones de edicion de imagen o retoque.
- Investigacion en segmentacion de instancias: al estar publicada en IJCNN 2025 con codigo en GitHub (Panda-F/SCProtoNet) y licencia MIT, sirve como linea base reproducible para comparar arquitecturas basadas en Swin frente a enfoques convolucionales.
- Deteccion de defectos en lineas de fabricacion: la resolucion 800x1333 y la atencion de ventana desplazada permiten localizar defectos pequenos con mascaras precisas en imagenes de alta resolucion.

## Benchmarks y rendimiento

| Modelo | Backbone | Resolucion | COCO Mask AP | AP50 | AP75 | FPS (RTX 3090) |
|---|---|---|---|---|---|---|
| SCProtoNet | Swin-Tiny | 544x544 / 800x1333 | 32,3 | 53,4 | 34,7 | 35,2 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con YOLACT, SOLOv2 o Mask R-CNN) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, un Swin-Tiny a 800x1333 suele requerir del orden de 4-6 GB en FP16, pero este dato no esta confirmado por el autor.
- GPU recomendadas: NVIDIA RTX 3090 (la empleada por los autores para entrenamiento y medida de FPS). No se reportan medidas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, la RTX 3090 es una GPU consumer de gama alta y el modelo se ha medido en ella a 35,2 FPS. No hay datos para GPUs de gama media (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: inferencia via PyTorch con el paquete `scprotonet` (repositorio Panda-F/SCProtoNet) y carga de pesos con `SCProtoNet.from_pretrained`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: 35,2 FPS en RTX 3090 a 544x544 / 800x1333 (equivalente a ~28,4 ms por imagen). No se reportan latencias para otras resoluciones ni para CPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia cualitativa, la model card cita como componentes previos los enfoques de prototype network (estilo YOLACT/SOLO) y el backbone Swin Transformer, pero no ofrece cifras comparativas con ellos.

| Modelo | Parametros | Contexto/Resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCProtoNet | no disponible | 544x544 / 800x1333 | Mask AP 32,3; 35,2 FPS (RTX 3090) | MIT | Pesos aun no publicados |
| Alternativas (YOLACT, SOLOv2, Mask R-CNN) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pesos no disponibles: la model card indica que el entrenamiento completo de 36 epocas sobre COCO 2017 estaba en curso y que `scprotonet_swin_t_coco.safetensors` y `.pth` se subirian al finalizar. En el momento de la ficha el repositorio ocupa 0,0 GB y no contiene checkpoints.
- Sin datos de sesgo: no se documentan sesgos conocidos del modelo, aunque al entrenarse sobre COCO 2017 hereda los sesgos de ese dataset (predominio de categorias cotidianas, posibles sesgos demograficos en personas).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y mascaras imprecisas en objetos pequenos u ocluidos, habitual en segmentacion de instancias.
- Limitaciones de resolucion: el modelo se evalua a 544x544 y 800x1333; no se reporta comportamiento en resoluciones muy superiores ni en imagenes de dominios muy distintos a COCO (medico, satelite, microscopia).
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Caveat de produccion: al no haber pesos publicados ni benchmarks independientes, no es recomendable desplegarlo en produccion hasta que el checkpoint este disponible y se validen metricas en el dominio objetivo.
- Dependencia del repositorio de codigo: la inferencia requiere clonar Panda-F/SCProtoNet e instalar el paquete `scprotonet`, que no se distribuye como wheel en PyPI segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Arkanaa/SCProtoNet
- Paper (DOI IEEE / IJCNN 2025): https://doi.org/10.1109/IJCNN64981.2025.11228872
- Repositorio de codigo: https://github.com/Panda-F/SCProtoNet
