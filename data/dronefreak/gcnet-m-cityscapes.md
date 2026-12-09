# dronefreak/gcnet-m-cityscapes

## Resumen

GCNet-M (Cityscapes) es un espejo de redistribucion del checkpoint oficial del modelo GCNet-M, una red neuronal convolucional para segmentacion semantica en tiempo real presentada en CVPR 2025 bajo el nombre Golden Cudgel Network. El modelo original lo desarrollan Guoyu Yang, Yuan Wang, Daming Shi y Yanzhong Wang, y este repositorio de Hugging Face lo vuelve a alojar para permitir acceso programatico estable mediante `huggingface_hub`. No se trata de un modelo nuevo ni de un reentrenamiento: los tensores son identicos byte a byte a los del archivo original.

El modelo resuelve la segmentacion semantica de escenas de calle en 19 clases (vehiculos, peatones, carretera, acera, vegetacion, cielo, etc.) sobre el dataset Cityscapes, con una resolucion de entrenamiento de 1024x1024. Su relevancia radica en la combinacion de precision y coste computacional: declara 78,9 mIoU a escala unica en el split de validacion con aproximadamente 34,2 millones de parametros y 178 GFLOPs, lo que lo situa en la categoria de segmentacion en tiempo real para sistemas embebidos y conduccion autonoma.

La ficha tecnica de este repositorio es particularmente util porque elimina el estado del optimizador y los buffers de logging del checkpoint original de mmengine, reduciendo el archivo de 657 MB a unos 321 MB sin alterar los pesos. El modelo se distribuye con licencia MIT, aunque los pesos derivados heredan las restricciones del dataset Cityscapes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Golden Cudgel Network (GCNet), red convolucional para segmentacion semantica (CVPR 2025) |
| Parametros totales | 80.181.734 segun safetensors del repositorio; la model card declara ~34,2 M para el modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1024x1024) |
| Tipos de cuantizacion | no disponible; pesos en fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint mmengine con `state_dict` en fp32); safetensors declarado en los tags del repositorio |

## Arquitectura y entrenamiento

GCNet (Golden Cudgel Network) es una arquitectura convolucional disenada especificamente para segmentacion semantica en tiempo real, presentada en el paper arXiv:2503.03325 (CVPR 2025). La variante M es la version de tamano medio de la familia y se distribuye como checkpoint completamente ajustado (full fine-tuned) sobre Cityscapes con 19 clases. La model card declara aproximadamente 34,2 millones de parametros y 178,0 GFLOPs para esta variante, aunque el recuento de tensores del archivo safetensors del repositorio asciende a 80.181.734 parametros; la discrepancia probablemente se debe a la inclusion de cabeceras auxiliares o buffers en el checkpoint redistribuido y no se aclara en la informacion disponible.

El checkpoint original es un archivo de entrenamiento de mmengine que incluye pesos, estado del optimizador (momentum SGD), `message_hub` y `param_schedulers`. El espejo conserva unicamente el `state_dict` en fp32 y la metadata de procedencia (`meta` con entorno mmengine, configuracion y `dataset_meta`), y elimina el resto, pasando de 657 MB a unos 321 MB. Los tensores son byte-identicos al original y el repositorio incluye un `checksums.txt` con los SHA-256 del archivo espejo y del original. No se detalla en la informacion proporcionada el numero de tokens ni la composicion exacta del dataset de entrenamiento mas alla de Cityscapes; tampoco se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Segmentacion semantica densa de escenas de calle en 19 clases de Cityscapes (carretera, acera, edificio, muro, valla, poste, semaforo, senal de trafico, vegetacion, terreno, cielo, persona, rider, coche, camion, autobus, tren, motocicleta y bicicleta).
- Prediccion a resolucion de entrada de 1024x1024, adecuada para imagenes de camara de alta definicion en vehiculos.
- Salida en formato de mapa de etiquetas `trainId` 0..18 con paleta de colores incluida en la metadata del checkpoint.
- Inferencia en CPU o GPU mediante la API `init_model` e `inference_model` de mmsegmentation.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo de razonamiento (thinking mode), vision-language, audio ni generacion de texto.

## Casos de uso

- Conduccion autonoma y ADAS: el modelo segmenta la escena frontal de la camara para delimitar carretera, carriles, peatones y vehiculos, con un coste de 178 GFLOPs que permite integrarlo en bucles de percepcion en tiempo real sobre GPU embebidas.
- Vigilancia urbana y analitica de trafico: procesamiento de flujos de camaras de calle para contar vehiculos y peatones por clase semantica, aprovechando la resolucion 1024x1024 para distinguir objetos pequenos en primer y segundo plano.
- Mapeo y cartografia automatica: extraccion de mascaras de carretera, acera y edificios a partir de imagenes de vehiculos de flota para generar capas vectoriales de mapas urbanos.
- Robotica movil en exteriores: percepcion semantica para robots de reparto o limpieza urbana que necesitan distinguir zonas transitables (acera, carretera) de obstaculos (vegetacion, mobiliario).
- Preprocesado para modelos generativos: uso de las mascaras de segmentacion como condicionamiento o mascara de inpainting en pipelines de edicion de imagen de escenas urbanas.
- Investigacion en segmentacion eficiente: el checkpoint sirve como linea base reproducible para comparar tecnicas de destilacion, poda o cuantizacion sobre arquitecturas convolucionales en tiempo real, gracias a la licencia MIT y a la disponibilidad del codigo upstream.
- Analisis de accesibilidad urbana: cuantificacion de superficie de acera frente a calzada en imagenes de ciudad para estudios de movilidad peatonal.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Cityscapes val | mIoU (single-scale) | 78,9 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo de segmentacion semantica. Tampoco se proporcionan cifras de latencia o throughput (FPS) medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 34,2 M de parametros en fp32 (unos 137 MB de pesos) y activaciones para 1024x1024, es esperable un consumo moderado, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo esta pensado para despliegue en tiempo real, por lo que se beneficia de GPUs de datacenter (A100, H100) y de consumo (RTX 4090, RTX 3090, RTX 4060 Ti) sin que se detallen configuraciones minimas.
- Cabe en GPU de consumo: si, por el reducido numero de parametros, aunque no se especifica la VRAM exacta necesaria.
- Opciones de despliegue: mmsegmentation con mmengine y mmcv (entorno upstream: Python 3.8, PyTorch 1.12.1, mmcv 2.0.0, mmengine 0.10.2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU Cityscapes val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCNet-M (este modelo) | ~34,2 M (model card) | Imagen 1024x1024 | 78,9 (single-scale) | MIT | Hugging Face (espejo) y GitHub upstream |
| Modelos comparables de segmentacion en tiempo real | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables de modelos alternativos de la misma categoria (por ejemplo, variantes de la familia SegFormer, DDRNet o PIDNet) que permitan una comparativa rigurosa de parametros, contexto, rendimiento y licencia. Se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: cualquier problema de los pesos originales se hereda sin cambios; el mantenedor del espejo no tiene afiliacion con los autores originales.
- Entrenado exclusivamente en Cityscapes (escenas urbanas alemanas y europeas), por lo que el rendimiento puede degradarse en entornos rurales, interiores, climas extremos o ciudades con morfologia muy distinta.
- Solo 19 clases: objetos fuera de esa taxonomia (por ejemplo, animales, senalizacion especifica o mobiliario urbano no contemplado) se asignan a clases genericas o se ignoran.
- Riesgo de confusion en clases minoritarias y objetos pequenos o parcialmente ocluidos, habitual en segmentacion semantica densa.
- Restriccion de licencia: aunque los pesos se distribuyen bajo MIT, Cityscapes tiene sus propios terminos (uso academico y de investigacion); los pesos derivados se redistribuyen sobre esa misma base, lo que puede limitar el uso comercial directo y requiere revisar las condiciones del dataset.
- Requiere el entorno vendored de mmsegmentation del repositorio upstream: una instalacion estandar de `pip install mmsegmentation` no registra las capas GCNet ni GCNetHead, lo que complica el despliegue en pipelines ya existentes.
- El recuento de parametros del archivo safetensors (80,2 M) no coincide con el declarado en la model card (~34,2 M); conviene verificar la estructura real antes de planificar presupuestos de memoria.
- No se documentan sesgos demograficos ni geograficos mas alla de la composicion del dataset Cityscapes, pero al tratarse de un dataset de ciudades europeas es esperable un sesgo hacia ese tipo de escena.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/gcnet-m-cityscapes
- Repositorio upstream en GitHub: https://github.com/gyyang23/GCNet
- Pesos originales (Google Drive): https://drive.google.com/file/d/1sRaoMBirNeOlzV7DSJrML37k6Ypm4E7n/view
- Paper (arXiv:2503.03325): https://arxiv.org/abs/2503.03325
- Dataset Cityscapes: https://www.cityscapes-dataset.com/
- Terminos de licencia de Cityscapes: https://www.cityscapes-dataset.com/license/
