# dronefreak/co-deformable-detr-swin-b-1x-coco

## Resumen

Co-Deformable-DETR (Swin-B, 1x, COCO) es un checkpoint de deteccion de objetos basado en Co-DETR, un esquema de entrenamiento presentado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). No se trata de una arquitectura nueva, sino de una tecnica de asignacion colaborativa de etiquetas que combina el emparejamiento hungaro uno-a-uno del decodificador DETR con cabezas auxiliares uno-a-muchos (ATSS y RoI al estilo Faster R-CNN) para acelerar la convergencia y mejorar la discriminacion de las caracteristicas del codificador.

Este checkpoint concreto usa un backbone Swin-B (Transformer jerarquico con ventanas desplazadas) combinado con un decodificador Deformable-DETR, y fue entrenado durante 12 epocas (programa 1x) sobre COCO 2017. El autor del repositorio, dronefreak, no es el autor original del modelo: se trata de un espejo de los pesos publicados por SenseTime en Google Drive, con el objetivo de ofrecer descargas reproducibles, checksums y versionado en el Hub de Hugging Face.

Es relevante porque los checkpoints no-ViT de Co-DETR (ResNet-50 y Swin) no estaban disponibles en el Hub, solo los ViT-L, lo que dificultaba su uso en pipelines automatizados. Con 126,2 millones de parametros totales y unos 109,4 millones en inferencia, ofrece un equilibrio interesante entre coste computacional y precision para deteccion de objetos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deformable-DETR con backbone Swin-B y entrenamiento Co-DETR (cabezas auxiliares ATSS y RoI solo en entrenamiento) |
| Parametros totales | 126.182.103 (109,4 M en inferencia, segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; los pesos se distribuyen en FP32 dentro de un `.pth`) |
| Idiomas soportados | en (etiquetas de clase de COCO en ingles) |
| Licencia | unknown (sin determinar; los pesos originales no tienen licencia explicita) |
| Formato de pesos | `.pth` (checkpoint PyTorch de MMDetection 2.x); el repo incluye tambien `safetensors` como tag |

## Arquitectura y entrenamiento

El modelo sigue el esquema Co-DETR sobre una base Deformable-DETR. El backbone es Swin-B, un Transformer jerarquico que computa la atencion por ventanas locales desplazadas entre capas, lo que reduce el coste cuadratico de la atencion global. Sobre el se situa un codificador-decodificador deformable: el decodificador usa atencion deformable sobre un conjunto reducido de puntos de referencia por query, lo que permite manejar objetos de escalas muy distintas con menos queries que un DETR clasico.

La innovacion de Co-DETR reside en el entrenamiento: junto al decodificador uno-a-uno (Hungarian matching) se anaden cabezas auxiliares uno-a-muchos (ATSS y una cabeza RoI tipo Faster R-CNN). Las propuestas positivas generadas por estas cabezas se reinyectan en el decodificador como queries adicionales, lo que hace mas discriminativas las caracteristicas del codificador y acelera la convergencia. Las cabezas auxiliares se descartan en inferencia, por lo que el coste en produccion corresponde solo al decodificador. El entrenamiento se realizo sobre COCO 2017 con un programa de 12 epocas (1x). No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, aumentos de datos ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Deteccion de objetos en imagenes con 80 categorias de COCO (personas, vehiculos, animales, objetos cotidianos, etc.).
- Salida de cajas delimitadoras con puntuaciones de confianza por clase; no genera mascaras de segmentacion.
- Procesamiento de imagenes individuales, carpetas, video y webcam mediante el script `tools/inference.py` del fork mantenido.
- Exportacion de resultados en JSON (`--save-json`), util para evaluacion y pipelines automatizados.
- Capacidad multilingue: no aplica; las etiquetas de clase estan en ingles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No dispone de modo thinking, vision-lenguaje ni audio.

## Casos de uso

- Videoanalitica en tiempo real: el modelo puede procesar flujos de camara (el autor incluye una demo con clips de dashcam) y detectar peatones, vehiculos y senales, aprovechando el bajo coste de inferencia de las 109,4 M de parametros activas.
- Moderacion de contenido visual: deteccion de objetos y personas en imagenes subidas por usuarios para filtrar contenido no deseado antes de su publicacion.
- Conteo y seguimiento en retail: identificar productos, carros y clientes en imagenes de estanterias o camaras de tienda para analitica de afluencia.
- Automatizacion de anotacion de datasets: usar el modelo como preetiquetador sobre imagenes nuevas y revisar manualmente solo las detecciones de baja confianza, reduciendo el coste de etiquetado.
- Inspeccion industrial: deteccion de defectos o piezas en lineas de montaje con imagenes fijas, donde la precision de cajas es suficiente y no se requiere segmentacion.
- Investigacion en vision por computador: servir como baseline reproducible de Co-DETR con backbone Swin-B para comparar tecnicas de asignacion de etiquetas o aumentos de datos.
- Sistemas de asistencia a la conduccion: deteccion de obstaculos y vehiculos en imagenes de camara frontal, integrada en prototipos de ADAS.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO 2017 val2017 | box AP | 55,5 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, AP50, AP75, AP small/medium/large) ni comparaciones directas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 109,4 M de parametros en FP32, los pesos ocupan aproximadamente 0,44 GB; sumando activaciones y el backbone Swin-B, es razonable esperar un consumo en el rango de 2-4 GB en FP32, aunque el autor no lo documenta.
- GPU recomendadas: no especificadas. Por tamano, una GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia ser suficiente para inferencia; para entrenamiento o evaluacion a gran escala se recomendarian A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay medicion oficial.
- Opciones de despliegue: MMDetection 2.25.3 con MMCV-full 1.5.0 y PyTorch 1.11 (entorno `codetr` del fork `dronefreak/Co-DETR`). No es compatible con `transformers` ni con llama.cpp/Ollama (no es un modelo de lenguaje). vLLM y TGI no aplican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-Deformable-DETR Swin-B 1x (este) | 126,2 M (109,4 M inferencia) | no aplica | 55,5 (declarado) | unknown | Hub (espejo) |
| Co-DETR ViT-L | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible | Hub (oficial) |
| Deformable-DETR con backbone ResNet-50 | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible | Repositorios oficiales |
| DETR clasico | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible | Repositorios oficiales |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa con alternativas; los valores de los modelos comparables no estan documentados en la ficha.

## Limitaciones y advertencias

- Licencia sin determinar: los pesos originales no tienen licencia explicita, lo que impide garantizar su uso comercial. Es imprescindible contactar con los autores originales antes de desplegarlo en produccion.
- Es un espejo no oficial: el autor del repositorio no participa en la investigacion ni en el entrenamiento; cualquier problema de calidad de los pesos debe atribuirse a los autores originales.
- Dependencia de un stack antiguo: requiere MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11, lo que complica la integracion con entornos modernos y con `transformers`.
- Solo 80 clases de COCO: no detecta categorias fuera de ese vocabulario sin reentrenamiento.
- Sin segmentacion: solo produce cajas, no mascaras.
- Riesgo de falsos positivos y negativos en objetos pequenos, ocluidos o en condiciones de iluminacion adversas, comportamiento habitual en detectores de esta familia.
- Sesgos heredados de COCO: el dataset tiene una distribucion de clases y contextos sesgada hacia escenas cotidianas de paises occidentales, lo que puede degradar el rendimiento en dominios muy distintos.
- No es un modelo generativo: no hay riesgo de alucinacion textual, pero si de detecciones espurias con alta confianza.
- El tag `safetensors` aparece en el repositorio, pero el formato principal documentado es `.pth`; conviene verificar la integridad del archivo mediante el checksum de procedencia antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-deformable-detr-swin-b-1x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper DETR (COCO, referencia del dataset): https://arxiv.org/abs/1405.0312
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
- Pagina de la tarea de deteccion de objetos en Hugging Face: https://huggingface.co/tasks/object-detection
