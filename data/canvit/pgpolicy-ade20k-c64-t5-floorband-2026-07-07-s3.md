# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s3

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s3 es una politica de vision aprendida (learned viewing policy) para CanViT-B, el modelo fundacional de vision activa CanViT (Canvas Vision Transformer) desarrollado por el grupo de investigacion de Yohai-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. No es un modelo de lenguaje ni un modelo generativo: es un modulo de decision que, dado el lienzo (canvas) de un modelo CanViT congelado y la segmentacion que su sonda ADE20K lee de ese lienzo, puntua viewpoints candidatos y decide donde mirar a continuacion.

El problema que resuelve es el de la seleccion activa de informacion visual: en lugar de procesar una imagen completa de una sola pasada, CanViT observa la escena mediante una secuencia de glimpses y la reconstruye en un canvas de 64 x 64. Esta politica aprende, mediante REINFORCE, que viewpoints (combinacion de centro y escala) reducen mas la entropia cruzada de la sonda de segmentacion, es decir, que miradas aportan mas informacion util para la tarea.

Es relevante porque demuestra que una politica de vision activa de apenas 5,5 millones de parametros puede guiar a un backbone congelado de forma eficiente en tareas densas de segmentacion (ADE20K), con una licencia MIT permisiva y un coste computacional minimo. El checkpoint corresponde a la semilla 3 de un barrido de entrenamiento y al paso 7.000, seleccionado por menor entropia cruzada de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de seleccion de viewpoints sobre backbone Vision Transformer (CanViT-B) congelado; entrenada con REINFORCE |
| Parametros totales | 5.543.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (no es modelo de lenguaje); escenas de 512 px, glimpses de 128 px, canvas de 64 x 64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (CanViT preentrenado por destilacion de DINOv3, sujeto a DINOv3 License) |
| Formato de pesos | safetensors (revision `main`); formato original del codigo de entrenamiento en revision `original-format` |

## Arquitectura y entrenamiento

La politica opera sobre el modelo CanViT-B congelado (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02) y su sonda ADE20K (probe-ade20k-40k-s512-c64-in21k), tambien congelada. En cada paso, la politica recibe el estado del canvas y puntua un conjunto de candidatos: 16 x 16 centros a cada una de dos escalas (0,5 y 0,25). El candidato con mayor puntuacion se convierte en el siguiente viewpoint que observa CanViT-B. CanViT es un modelo de vision activa que percibe la escena a traves de una secuencia de glimpses y la memoriza en un canvas de dimension completa de la escena.

El entrenamiento usa REINFORCE con episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K (dataset zhoubolei/scene_parse_150), semilla 3. La recompensa esta ligada a la reduccion de la entropia cruzada de la sonda de segmentacion tras cada glimpse. El checkpoint seleccionado es el paso 7.000, el de menor entropia cruzada media de validacion. La evolucion de la entropia cruzada de validacion tras cada glimpse fue 0,7649, 0,7142, 0,6891, 0,6754 y 0,6659, lo que muestra una mejora monotona y decreciente a medida que se acumulan observaciones. El registro completo del entrenamiento se conserva en el directorio `training_run/`.

## Capacidades

- Seleccion activa de viewpoints: puntua candidatos de centro y escala y elige el siguiente punto de observacion.
- Guiado de un backbone de vision congelado (CanViT-B) en tareas de segmentacion semantica densa.
- Reduccion de la entropia cruzada de una sonda de segmentacion ADE20K mediante glimpses sucesivos.
- Rollout configurable de `num_glimpses` pasos sobre una escena preprocesada a 512 px.
- Salida de etiquetas de segmentacion ADE20K (64 x 64 clases) a partir del canvas final.
- Integracion con la libreria `canvit-pytorch` (version >= 0.3) mediante la clase `LearnedPolicy`.
- No soporta tool calling, function calling, agentes linguisticos, generacion de texto ni capacidades multilingues.

## Casos de uso

- Segmentacion semantica eficiente en escenas de alta resolucion: la politica selecciona los glimpses mas informativos, reduciendo el numero de lecturas necesarias frente a un barrido uniforme.
- Investigacion en vision activa: permite reproducir y comparar politicas de seleccion de viewpoints sobre el mismo backbone congelado y la misma sonda.
- Prototipado de pipelines de percepcion con presupuesto limitado: util cuando el coste de observar la escena completa es alto (por ejemplo, robots o camaras con ancho de banda restringido).
- Evaluacion de metodos de aprendizaje por refuerzo para seleccion de informacion: sirve como baseline reproducible (semilla 3, paso 7.000) en estudios de REINFORCE aplicado a vision.
- Analisis de estrategias de mirada: el rollout expone centros y escalas elegidos por paso, lo que permite estudiar patrones de atencion (por ejemplo, priorizacion de regiones con alta incertidumbre).
- Docencia y divulgacion: ejemplo compacto (5,5 M de parametros) de politica aprendida sobre un modelo fundacional congelado, ejecutable en CPU segun el ejemplo de la model card.
- Integracion como modulo de control en sistemas de vision embebida que ya dispongan de un canvas CanViT y una sonda de segmentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la entropia cruzada media de validacion de ADE20K tras cada glimpse:

| Glimpse | Entropia cruzada de validacion |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7142 |
| 3 | 0,6891 |
| 4 | 0,6754 |
| 5 | 0,6659 |

No se ofrecen comparaciones con otras politicas ni metricas como mIoU en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint de la politica ocupa aproximadamente 0,1 GB en el repositorio. El consumo real depende del backbone CanViT-B y de la sonda ADE20K, que se cargan junto con la politica.
- GPU recomendadas: cualquier GPU con memoria suficiente para CanViT-B y la sonda; el ejemplo de la model card funciona en CPU (`torch.device("cpu")`).
- Cabe en GPU de consumo: si, siempre que el backbone y la sonda quepan en memoria; la politica en si es de 5,5 M de parametros.
- Opciones de despliegue: libreria `canvit-pytorch` (>= 0.3) con `LearnedPolicy.from_pretrained` y `policy.rollout`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints de politica de vision activa comparables ni resultados de referencia frente a alternativas.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no responde a prompts linguisticos y no tiene capacidades multilingues.
- Dependencia estricta del backbone y la sonda con los que fue entrenado; no es un modelo autonomo.
- Entrenado exclusivamente sobre escenas de ADE20K; su generalizacion a otros dominios o datasets no esta documentada.
- El checkpoint corresponde a una unica semilla (3) y a un paso concreto (7.000); no se documenta variabilidad entre semillas.
- Riesgo de sesgo heredado de ADE20K y de DINOv3, del que CanViT se destila; no se detallan analisis de sesgo.
- Licencia MIT para el checkpoint, pero CanViT preentrenado deriva de DINOv3, sujeto a la DINOv3 License; conviene revisar esa licencia antes de un uso comercial del pipeline completo.
- No hay resultados de benchmarks publicados (mIoU, comparativas) en la informacion disponible, lo que limita la evaluacion objetiva del rendimiento.
- El repositorio mantiene dos revisiones (`main` y `original-format`); usar la revision incorrecta puede provocar incompatibilidades de carga.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s3
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Pagina del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
