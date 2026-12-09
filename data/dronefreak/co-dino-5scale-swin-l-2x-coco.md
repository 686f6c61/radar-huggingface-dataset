# dronefreak/co-dino-5scale-swin-l-2x-coco

## Resumen

Co-DINO (Swin-L, 2x, COCO) es un detector de objetos basado en la familia DETR, concretamente en la arquitectura Co-DINO derivada del método Co-DETR ("DETRs with Collaborative Hybrid Assignments Training"), publicado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). El checkpoint que nos ocupa es un espejo no oficial alojado por el usuario dronefreak en Hugging Face, que replica los pesos originales distribuidos por los autores en Google Drive, acompañados de la configuración de entrenamiento y una model card propia. El modelo resuelve la tarea de detección de objetos en imágenes, devolviendo cajas delimitadoras y etiquetas de clase sobre las 80 categorías del dataset COCO.

Técnicamente se trata de un detector de dos etapas de entrenamiento pero de una sola etapa en inferencia: el backbone es un Swin Transformer Large, el cuello es un FPN de cinco escalas y la cabeza es un decodificador DINO (DETR with Improved deNoising anchOr boxes) con asignación húngara uno-a-uno. Durante el entrenamiento se emplean cabezas auxiliares con asignación uno-a-muchos (ATSS y una cabeza RoI estilo Faster R-CNN) que enriquecen las características del codificador; en inferencia solo se ejecuta la cabeza DETR, tal como indica `eval_module='detr'` en la configuración. El modelo cuenta con 235.969.427 parámetros en el fichero safetensors y reporta un box AP de 59.8 en COCO val2017 con un schedule de 24 épocas (2x).

Su relevancia actual es doble: por un lado, Co-DINO sigue siendo uno de los detectores con mejor relación precisión/complejidad del ecosistema OpenMMLab, y este checkpoint concreto ofrece acceso reproducible vía Hub a unos pesos que de otro modo solo estaban disponibles en una carpeta compartida de Google Drive sin direccionamiento por fichero ni checksums. Por otro lado, sirve como referencia para pipelines de detección en producción que necesitan un AP alto en COCO con un stack maduro (MMDetection 2.x), aunque a costa de un entorno de dependencias antiguo y una licencia no determinada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DINO (DETR con asignación colaborativa híbrida); backbone Swin Transformer Large, FPN de 5 escalas, decodificador DINO con asignación húngara uno-a-uno |
| Parametros totales | 235.969.427 (fichero safetensors); 219,2 M reportados por el autor como parámetros en inferencia |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; el checkpoint se distribuye en precisión completa) |
| Idiomas soportados | en (la model card declara inglés; las etiquetas de clase son las 80 categorías de COCO en inglés) |
| Licencia | unknown (los pesos tienen licencia no determinada según la propia model card) |
| Formato de pesos | safetensors en el Hub; el checkpoint operativo para MMDetection es `.pth` (PyTorch), junto con el fichero `.py` de configuración |
| Framework | MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11 |
| Tarea | object-detection |
| Dataset de entrenamiento | COCO (detection-datasets/coco), split de evaluación val2017 |
| Schedule de entrenamiento | 2x (24 épocas) |
| Resolución de entrada | no disponible en la información proporcionada |
| Tamaño del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

Co-DETR no introduce una arquitectura nueva, sino un esquema de entrenamiento sobre DETR. La idea central es combinar la asignación uno-a-uno del decodificador DETR (mediante matching húngaro) con cabezas auxiliares que usan asignación uno-a-muchos: una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN. Las propuestas positivas generadas por estas cabezas auxiliares se realimentan al decodificador como queries adicionales, lo que hace más discriminativas las características del codificador y acelera la convergencia, un problema clásico de los DETR. Las cabezas auxiliares se usan únicamente durante el entrenamiento; en este checkpoint, la configuración fija `eval_module='detr'`, de modo que en inferencia solo se ejecuta la cabeza de queries Co-DINO y las cabezas RPN/RoI quedan inactivas.

El backbone es un Swin Transformer Large, que aporta representaciones jerárquicas multiescala adecuadas para detección densa. Sobre él se construye un FPN de cinco escalas que alimenta al decodificador DINO. El entrenamiento se realizó sobre COCO con un schedule de 24 épocas (denominado 2x), y el resultado reportado es un box AP de 59.8 en COCO val2017. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset más allá de COCO, ni sobre el uso de técnicas de refinamiento posteriores al preentrenamiento supervisado. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y etiquetas de clase sobre las 80 categorías de COCO.
- Backbone Swin-L con FPN de cinco escalas, lo que permite detectar objetos de tamaños muy diversos, desde pequeños hasta grandes.
- Decodificador DINO con queries aprendidas, que evita la necesidad de anchors explícitos y de supresión de no-máximos (NMS) en la cabeza DETR.
- Inferencia sobre imagen individual, carpeta de imágenes, vídeo y webcam, según el script `tools/inference.py` del fork mantenido.
- Salida en JSON de detecciones (`--save-json`), lo que facilita la integración en pipelines automatizados.
- Capacidades multilingües: no aplica; el modelo no procesa texto y sus etiquetas están en inglés.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Modo thinking, visión, audio: solo visión, en el sentido de procesamiento de imagen para detección; no hay generación de texto ni comprensión visual multimodal.

## Casos de uso

- Detección de objetos en imágenes de vigilancia: el modelo puede procesar lotes de imágenes fijas y devolver cajas y clases con un AP alto en COCO, lo que resulta adecuado para tareas de conteo de personas, vehículos u objetos en escenas urbanas.
- Análisis de vídeo en dashcam o tráfico: la model card incluye una demo con clips de dashcam, y el script de inferencia acepta vídeo; el modelo puede detectar vehículos, peatones y señales fotograma a fotograma para sistemas de asistencia a la conducción o análisis de flotas.
- Anotación asistida de datasets: al ser un detector con 59.8 de box AP en COCO, puede generar preanotaciones de alta calidad que luego revisan anotadores humanos, reduciendo el coste de etiquetado en proyectos de visión artificial.
- Automatización de inventario y logística: detección de productos, cajas o palés en imágenes de almacén, integrándose en pipelines que consumen las detecciones en JSON para actualizar sistemas de inventario.
- Control de calidad industrial: detección de defectos o componentes en imágenes de línea de producción, usando el modelo como base y ajustándolo finamente sobre un dataset propio si se necesita una categoría específica.
- Investigación en detección de objetos: el checkpoint sirve como baseline reproducible para comparar nuevas propuestas de asignación, aumentos de datos o arquitecturas de backbone, gracias a su integración con MMDetection 2.x y a la disponibilidad de la configuración exacta.
- Moderación de contenido visual: detección de objetos o elementos no deseados en imágenes subidas por usuarios, con la salida JSON integrada en un servicio de revisión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente, `verified: false`):

| Benchmark | Metrica | Valor | Split |
|---|---|---|---|
| COCO 2017 | box AP | 59.8 | val2017 |

No se han publicado en la información disponible otros resultados de benchmarks (por ejemplo, AP50, AP75, AP pequeño/mediano/grande, ni comparativas con otros detectores). No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 219,2 M parámetros en inferencia y backbone Swin-L, es razonable esperar un consumo moderado-alto en precisión completa, pero no se dispone de una medición oficial.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo (Swin-L con FPN de cinco escalas) se sitúa en la gama de GPUs de datacenter o consumer de gama alta, pero no se confirma con datos del autor.
- ¿Cabe en GPU consumer?: no confirmado en la información disponible.
- Opciones de despliegue: el modelo no es compatible con `transformers` ni con llama.cpp/Ollama (no es un modelo de lenguaje). Requiere el código del proyecto Co-DETR y el stack OpenMMLab 1.x: MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11. El fork mantenido `dronefreak/Co-DETR` incluye un script `tools/setup_codetr_env.sh` que construye el entorno conda `codetr`. No se documenta soporte para vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos comparables, por lo que no se puede elaborar una tabla comparativa con datos verificables. Como referencia cualitativa, la familia Co-DETR incluye variantes con backbone ResNet-50 y con ViT-L, y los autores publicaron los checkpoints ViT-L en el Hub pero no los de ResNet-50 ni Swin; este espejo cubre precisamente la variante Swin-L. Para una comparación numérica con otros detectores (por ejemplo, DINO, Deformable DETR o Faster R-CNN con distintos backbones) sería necesario consultar el paper original y los resultados publicados por los autores, que no forman parte de la información disponible.

## Limitaciones y advertencias

- Licencia no determinada: la model card indica explícitamente "Weights license: undetermined" y el campo `license: unknown`. No se garantiza el uso comercial sin consultar a los autores originales.
- Es un espejo no oficial: el usuario dronefreak declara no tener contribución en la investigación ni en el entrenamiento, y se compromete a transferir o retirar el espejo a petición de los autores. La fuente de verdad es el repositorio oficial `Sense-X/Co-DETR`.
- Entorno de dependencias antiguo: requiere MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11, lo que puede entrar en conflicto con stacks modernos y complica el despliegue en producción.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; cualquier expectativa en ese sentido es incorrecta.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse solo con COCO, hereda los sesgos de composición y anotación de ese dataset (clases sobrerrepresentadas, contextos urbanos occidentales, etc.).
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos y cajas mal localizadas; no se documentan métricas de calibración ni umbrales recomendados.
- Limitaciones de idioma: las etiquetas de clase están en inglés y el modelo no procesa texto; no hay soporte multilingüe.
- Contexto: al ser un modelo de visión, no aplica la noción de ventana de contexto; la limitación relevante es la resolución de entrada, que no se documenta en la información disponible.
- Resultados no verificados: el box AP de 59.8 está marcado como `verified: false` en la model card y corresponde a los autores originales, no a una evaluación independiente del espejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-swin-l-2x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper COCO (arXiv:1405.0312): https://arxiv.org/abs/1405.0312
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Página de la tarea de detección de objetos en Hugging Face: https://huggingface.co/tasks/object-detection
- Dataset COCO en Hugging Face: https://huggingface.co/datasets/detection-datasets/coco
