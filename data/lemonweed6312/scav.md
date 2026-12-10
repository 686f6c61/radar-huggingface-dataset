# lemonweed6312/SCAV

## Resumen

SCAV (Selective Convergence Audio-Visual) es un sistema de localizacion audio-visual de fuentes sonoras desarrollado por Han Hu, Dongheng Lin, Yuqi Hou, Haotian Li, Hyung Jin Chang y Jianbo Jiao, presentado en ECCV 2026. No es un modelo de lenguaje: es un conjunto de checkpoints de vision y audio auto-supervisados cuyo objetivo es localizar en el plano visual las regiones que emiten cada fuente sonora en un video, incluyendo el caso dificil de multiples fuentes simultaneas.

El problema que aborda es la dependencia circular entre separacion de fuentes y localizacion: separar mejor el audio requiere saber donde esta cada fuente, y localizar mejor requiere audio ya separado. SCAV explota el comportamiento de convergencia selectiva de los modelos contrastivos audio-visuales en un esquema progresivo de dos etapas. La etapa 1 aprende a localizar la fuente dominante sobre audio mezclado; la etapa 2 usa ese prior espacial para desacoplar caracteristicas visuales y auditivas y revelar la fuente subdominante.

El entrenamiento es completamente auto-supervisado, sin anotaciones manuales de localizacion. El repositorio de Hugging Face contiene unicamente los pesos (`best-stage1.pth` y `best-stage2.pth`, ~0,8 GB en total) y requiere el repositorio oficial de codigo para instanciar las arquitecturas `FlowAttnHardWayModel` y `ASLNet`. El paper reporta localizacion de ambas fuentes en un solo forward pass a 43,2 FPS en una NVIDIA A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `FlowAttnHardWayModel` (etapa 1) y `ASLNet` (etapa 2); pipeline audio-visual contrastivo de dos etapas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no disponible (tarea audio-visual, no linguistica) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch, `torch.load`) |
| Tamano del repositorio | 0,8 GB |
| Framework | PyTorch 1.12 o superior, Python 3.8 o superior |
| Dataset de entrenamiento | `lemonweed6312/VGGSound-Duet-Mask` |
| Rendimiento reportado | 43,2 FPS en una NVIDIA A100 (un solo forward pass, dos fuentes) |

## Arquitectura y entrenamiento

SCAV se articula en dos etapas encadenadas. La etapa 1 (`FlowAttnHardWayModel`) aprende localizacion de la fuente dominante a partir de audio mezclado mediante aprendizaje contrastivo audio-visual, y produce mapas de calor que actuan como prior espacial. La etapa 2 (`ASLNet`) consume ese prior para decoupling de caracteristicas visuales y auditivas y para revelar la fuente subdominante. El pipeline completo es auto-supervisado: no se emplean anotaciones manuales de localizacion durante el entrenamiento, lo que elimina el cuello de botella de etiquetado tipico de las tareas de sound source localization.

El entrenamiento se apoya en el dataset `VGGSound-Duet-Mask`, una variante de VGGSound construida especificamente para el escenario de dos fuentes simultaneas con mascaras. La model card no detalla el numero de tokens, horas de audio o composicion exacta del dataset, ni si se aplicaron tecnicas de refinamiento posteriores (RLHF/DPO no aplican a esta tarea). La innovacion principal es el uso de la convergencia selectiva de los modelos contrastivos como mecanismo de separacion progresiva, en lugar de requerir un modulo explicito de separacion de fuentes.

## Capacidades

- Localizacion audio-visual de la fuente sonora dominante sobre audio mezclado (etapa 1).
- Localizacion progresiva de dos fuentes simultaneas combinando el prior espacial de la etapa 1 con el decoupling de la etapa 2.
- Generacion de mapas de calor (heatmaps) de localizacion espacial.
- Aprendizaje auto-supervisado sin anotaciones manuales de localizacion.
- Inferencia de ambas fuentes en un unico forward pass a 43,2 FPS en A100.
- Procesamiento multimodal audio + video (no se especifican capacidades de vision pura ni de audio puro).
- No dispone de tool calling, function calling, agentes, generacion de texto, codigo ni matematicas: no es un modelo generativo de lenguaje.

## Casos de uso

- Analisis de escenas con multiples hablantes: en una reunion o panel grabado, SCAV permite identificar en cada fotograma que region de la imagen corresponde a cada voz activa, aprovechando su capacidad de separar fuente dominante y subdominante sin anotaciones.
- Indexacion y navegacion de video: dado un video largo, generar mapas de calor por fuente sonora permite construir indices "quien habla y donde" para busqueda y resumen automatico, beneficiandose del throughput de 43,2 FPS.
- Produccion audiovisual y postproduccion: localizar automaticamente la fuente de cada sonido en el plano facilita tareas de mezcla, doblaje o sustitucion de audio por region, con el prior espacial de la etapa 1 como referencia.
- Robotica y sistemas de percepcion: un agente embebido puede usar la localizacion de fuentes sonoras para orientar camaras o cabezales hacia quien habla, aprovechando que el pipeline es auto-supervisado y no requiere etiquetas especificas del dominio.
- Investigacion en separacion de fuentes: el prior espacial de la etapa 1 puede alimentar modulos de separacion de audio como senal auxiliar, cerrando el bucle entre localizacion y separacion que motiva el paper.
- Analisis de accesibilidad: generar subtitulos o descripciones que indiquen la posicion de cada hablante en el encuadre, util para contenido con multiples interlocutores.
- Benchmarking de modelos audio-visuales: los checkpoints sirven como referencia reproducible para comparar metodos de sound source localization sobre VGGSound-Duet-Mask.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una cifra de rendimiento de inferencia: 43,2 FPS en una NVIDIA A100 con un solo forward pass para ambas fuentes. No se proporcionan metricas de precision (cIoU, AUC, etc.) ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,8 GB, lo que sugiere que ambos checkpoints caben holgadamente en GPUs de consumo, pero no se especifica el consumo real en memoria durante la inferencia.
- GPU recomendadas: NVIDIA A100 segun la medicion reportada de 43,2 FPS. No se documentan mediciones en otras GPU.
- GPU de consumo: no se confirma compatibilidad ni rendimiento en RTX 4090, RTX 3090 u otras; el tamano de los pesos sugiere que es viable, pero no hay dato oficial.
- CPU: la model card indica que CUDA es recomendado, no obligatorio; no se especifica latencia en CPU.
- Opciones de despliegue: el codigo oficial esta pensado para PyTorch puro (`torch.load` + scripts de evaluacion en `stage1_vggss/eval.py` y `stage1_vggss/eval_seg.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias de runtime: Python 3.8+, PyTorch 1.12+, NumPy, h5py, OpenCV, scikit-learn, matplotlib, tqdm y FFmpeg.
- Latencia y throughput: 43,2 FPS en A100 (un solo forward pass, dos fuentes). No hay datos para otros hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria (localizacion audio-visual auto-supervisada).

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en la model card ni en los metadatos de Hugging Face, por lo que el uso comercial queda sin marco legal claro hasta consultar el repositorio de codigo.
- Los checkpoints no son autonomos: requieren el repositorio oficial de codigo para instanciar `FlowAttnHardWayModel` y `ASLNet`; no hay pipeline `transformers` ni API de inferencia lista.
- Dependencia entre etapas: la etapa 2 necesita los mapas de calor generados por la etapa 1, por lo que no puede ejecutarse de forma aislada.
- Ambito limitado a dos fuentes: el diseno esta orientado al escenario de fuente dominante + subdominante; no se documenta comportamiento con tres o mas fuentes simultaneas.
- Sin datos de sesgo ni de robustez: no se reportan evaluaciones de sesgo, dominios acusticos o condiciones de ruido fuera del dataset de entrenamiento.
- Riesgo de sobreajuste al dominio de VGGSound-Duet-Mask: al ser auto-supervisado sobre una variante concreta de VGGSound, el rendimiento fuera de ese dominio (audio de campo, reuniones, etc.) no esta validado.
- Sin soporte linguistico: no procesa texto ni idiomas; cualquier caso de uso que requiera comprension del habla necesita un ASR adicional.
- Fecha de creacion y actualizacion del repositorio (2026) coherente con la publicacion ECCV 2026; verificar disponibilidad de codigo y pesos antes de integrar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/lemonweed6312/SCAV
- Dataset VGGSound-Duet-Mask: https://huggingface.co/datasets/lemonweed6312/VGGSound-Duet-Mask
- arXiv: https://arxiv.org/abs/2608.05816
- Project page: https://happy-new-bears.github.io/scav-project-page/
- Paper (PDF): https://happy-new-bears.github.io/scav-project-page/Han_ECCV_2026_CAMERA_READY.pdf
- Codigo: https://github.com/happy-new-bears/SCAV
