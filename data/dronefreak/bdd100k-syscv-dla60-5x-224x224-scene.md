# dronefreak/bdd100k-syscv-dla60-5x-224x224-scene

## Resumen

DLA-60 Scene Tagging es un clasificador de imágenes especializado en etiquetado de escenas de conducción, desarrollado originalmente por el grupo SysCV de la ETH Zurich y espejado en Hugging Face por el usuario dronefreak. El modelo asigna a cada fotograma una de siete etiquetas de escena: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. Se trata de un clasificador DLA-60 (Deep Layer Aggregation, CVPR 2018) con una cabeza de clasificación lineal, entrenado sobre el split de entrenamiento de BDD100K (70.000 imágenes).

El modelo resuelve un problema acotado pero relevante en pipelines de conducción autónoma y análisis de vídeo: la clasificación rápida del contexto de escena como señal auxiliar o de enrutamiento. Con 21,36 millones de parámetros y un peso de repositorio de unos 0,2 GB, está pensado para inferencia de bajas latencias, no para razonamiento multimodal. Su relevancia actual es principalmente práctica: el host original de SysCV (`dl.cv.ethz.ch`) está caído, y este espejo recupera los pesos desde la Wayback Machine (captura de 2025-01-29), los verifica contra los MD5 originales y los publica en safetensors con un entorno fijado y un script `infer.py` reproducible.

La entrada es una imagen RGB con el lado corto redimensionado a 256 píxeles y un recorte central de 224×224, normalizada con media y desviación estándar de ImageNet. El modelo no es generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Es un componente de visión por computador que se integra como paso de preprocesado o etiquetado dentro de sistemas mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA-60 (Deep Layer Aggregation) con ClsHead lineal; clasificador de imágenes |
| Parametros totales | 21.359.927 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 tras recorte) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión completa; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase están en inglés) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); código de config y backbone Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente tensorial al `.pth` original; `config.json` y `original_config.py` incluidos |

## Arquitectura y entrenamiento

La red es un DLA-60, una arquitectura convolucional de agregación profunda de capas presentada en CVPR 2018 (paper arXiv:1707.06484). Combina agregación jerárquica y semántica de bloques para mejorar la propagación de gradientes y la reutilización de características sin aumentar en exceso el coste computacional. Sobre el backbone se sitúa una cabeza de clasificación (`ClsHead`) con siete clases de escena. No se especifica en la información disponible ninguna inicialización de backbone desde pesos preentrenados: la config de SysCV no fija `init_cfg`, por lo que el entrenamiento parte presumiblemente de inicialización aleatoria.

El entrenamiento se realizó sobre las 70.000 imágenes del split de train de BDD100K durante 60 épocas (programa 5x), con SGD (learning rate 0,1, momentum 0,9, weight decay 0,0001), decaimiento de la tasa en las épocas 30 y 45, batch de 128 (4 GPUs × 32 imágenes) y aumento de datos consistente en recortes aleatorios redimensionados a 224×224 y volteos horizontales. No se documenta RLHF, DPO ni ajuste por preferencias, algo esperable en un clasificador supervisado. La innovación técnica destacable no está en el modelo en sí, sino en el proceso de espejado: recuperación de pesos desde la Wayback Machine, verificación por MD5 (`bc069bd4b898b2eca8df71208477630e`) contra el fichero original de SysCV, carga estricta en la config original y comprobación de que las predicciones coinciden con las de SysCV para las 10.000 imágenes de validación (diferencias de scores dentro de 3e-06 en GPU y 1e-06 en CPU).

## Capacidades

- Clasificación de escenas de conducción en siete categorías: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Procesamiento de imágenes individuales, carpetas de imágenes, ficheros de vídeo y webcam en directo mediante `infer.py`.
- Salida de la etiqueta top-1 y de todas las puntuaciones por clase, exportables a JSON con `--json`.
- Inferencia rápida: 0,005 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,03 s/imagen en CPU con 8 hilos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la clasificación de imagen.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés y el modelo no procesa lenguaje natural.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo puede procesar lotes de imágenes de BDD100K o de datasets propios para asignar etiquetas de escena de forma masiva, con 0,005 s/imagen en GPU, lo que permite anotar decenas de miles de fotogramas en minutos.
- Enrutamiento de pipelines de percepción: usar la etiqueta de escena como señal para activar módulos especializados (por ejemplo, un detector de peatones distinto en calle urbana que en autopista) o para ponderar la confianza de otros modelos según el contexto.
- Análisis de vídeo de flotas y dashcams: procesar ficheros de vídeo con `infer.py` para segmentar automáticamente un trayecto en tramos de túnel, autopista o zona residencial, útil en auditoría de rutas o análisis de siniestralidad.
- Filtrado y curaduría de datasets: descartar o agrupar imágenes por escena antes de entrenar otros modelos, reduciendo el desbalanceo de clases en tareas posteriores de detección o segmentación.
- Prototipado rápido en investigación: al ser un modelo pequeño (21,36 M de parámetros, 0,2 GB) con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), sirve como baseline reproducible para comparar arquitecturas de clasificación de escenas.
- Demostraciones y validación en tiempo real: con `python infer.py 0 --show` se puede ejecutar sobre webcam y visualizar la etiqueta de escena en directo, útil para demos de sistemas de asistencia a la conducción.
- Verificación de espejos y reproducibilidad: el repositorio incluye predicciones y scores originales de SysCV, lo que permite usarlo como referencia para validar reimplementaciones o entornos de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card), medidos sobre BDD100K. Precisión, recall y F1 son medias macro sobre las siete clases, incluida `undefined`.

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 75,14 % | 46,84 % | 35,98 % | 38,61 % |
| test | 74,80 % | 45,85 % | 36,44 % | 39,30 % |

El autor indica que la accuracy de validación está verificada contra las predicciones de SysCV para las 10.000 imágenes (misma etiqueta en todas, scores dentro de 3e-06). El valor de test se reporta tal cual desde los ficheros de score de SysCV. No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de texto, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: muy baja; con 21,36 M de parámetros en precisión completa, el peso ronda los 85 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8 (el entorno fijado usa `requirements-cu118.txt`); el autor reporta 0,005 s/imagen en una RTX 4070 SUPER. Para lotes grandes, una A100 o H100 aporta margen de throughput, aunque el cuello de botella será la decodificación de imagen, no el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, 4060, 4070, 4090, etc.) e incluso en iGPU si se usa el entorno CPU.
- Opciones de despliegue: el repositorio está pensado para mmcls 0.25.0 con mmcv-full 1.7.2 y torch 2.0.1; se puede exportar a TorchScript u ONNX para servir con TensorRT o similar, aunque no se documentan estas rutas. No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (incluye decodificación JPEG) y 0,03 s/imagen en CPU con 8 hilos, según el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros clasificadores de escena sobre BDD100K con los que comparar de forma rigurosa. Como referencia de la misma familia, el zoo de SysCV incluye variantes de tagging con distintos backbones y resoluciones (por ejemplo, configuraciones con backbone ResNet), pero no se aportan sus métricas en esta ficha.

| Modelo | Parametros | Contexto/entrada | Top-1 val (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLA-60 5x 224×224 (este modelo) | 21,36 M | 224×224 | 75,14 % | BDD100K (no comercial) | Hugging Face (espejo) |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 / BDD100K | Repo GitHub de SysCV |
| Clasificadores genéricos ImageNet | no disponible | 224×224 | no aplica (otro dominio) | variable | Hugging Face |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos heredan la licencia BDD100K, que permite uso educativo, de investigación y sin ánimo de lucro. El uso comercial requiere revisar los términos y probablemente negociar una licencia aparte con los titulares del dataset.
- Rendimiento modesto en métricas macro: precision 46,84 %, recall 35,98 % y F1 38,61 % en validación indican un desbalanceo fuerte entre clases; la clase `undefined` y las minoritarias (gasolinera, túnel) probablemente concentran muchos errores. No debe usarse como única señal en sistemas críticos.
- Dominio acotado: entrenado exclusivamente con BDD100K (escenas de conducción en entornos urbanos y de carretera); el rendimiento fuera de ese dominio (interiores, imágenes aéreas, condiciones meteorológicas extremas) no está documentado.
- Riesgo de alucinación en sentido figurado: al ser un clasificador, siempre devuelve una de las siete etiquetas, incluso ante imágenes sin relación con la conducción, sin mecanismo de abstención más allá de la clase `undefined`.
- Sesgos del dataset: BDD100K tiene una distribución geográfica y demográfica concreta (principalmente Estados Unidos), lo que puede trasladar sesgos de representación a las predicciones.
- Sin contexto textual: no procesa lenguaje, por lo que no puede explicar sus predicciones ni interactuar en conversación.
- Dependencia de un entorno antiguo: requiere torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0, versiones que pueden entrar en conflicto con stacks modernos; el repositorio mitiga esto con entornos fijados en `env/`.
- Origen de los pesos: recuperados de la Wayback Machine; aunque el MD5 coincide con el original de SysCV, la cadena de custodia depende de esa captura y de la verificación documentada por el autor del espejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-dla60-5x-224x224-scene
- Repositorio de modelos de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/dla60_5x_224x224_scene_tag_bdd100k.py
- Paper de Deep Layer Aggregation (CVPR 2018): https://arxiv.org/abs/1707.06484
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1707.06484 (referencia de backbone); dataset BDD100K citado en la model card
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-dla60-5x-224x224-scene/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
