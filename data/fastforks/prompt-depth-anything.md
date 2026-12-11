# fastforks/prompt-depth-anything

## Resumen

Prompt Depth Anything es un modelo de estimacion de profundidad metrica desarrollado por el equipo de Depth Anything (Lin et al., CVPR 2025). Resuelve el problema de obtener mapas de profundidad en metros reales a partir de una unica imagen RGB combinada con un prompt de profundidad metrica de baja resolucion, como puede ser un mapa LiDAR disperso o una lectura de sensor de baja calidad. La innovacion clave es que el prompt se fusiona en cada etapa de refinamiento de la red, en lugar de aplicarse solo al principio o al final.

Arquitectura basada en un backbone DINOv2 ViT con una cabeza DPT. Se distribuye en dos variantes: `prompt-depth-anything-vitl` (ViT-Large) y `prompt-depth-anything-vits` (ViT-Small). El repositorio de Hugging Face analizado (`fastforks/prompt-depth-anything`) no contiene pesos: es una model card de un paquete de inferencia que descarga los pesos originales del autor y los verifica mediante SHA-256.

Es relevante porque permite obtener profundidad metrica precisa en escenarios donde los sensores de profundidad son escasos o ruidosos (robotica, conduccion autonoma, realidad aumentada), combinando la generalidad de un modelo monocular con la precision absoluta que aporta un prompt metrico de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT con cabeza DPT, fusion del prompt en cada etapa de refinamiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier H x W >= 1, parche ViT de 14) |
| Tipos de cuantizacion | no disponible (fp32, fp16 documentados en benchmarks; backend portable y kernels) |
| Idiomas soportados | no disponible |
| Licencia | mixta: variante large CC-BY-NC-4.0 (sin uso comercial), variante small Apache-2.0 (uso comercial permitido); codigo Apache-2.0 |
| Formato de pesos | `.ckpt` (checkpoints de PyTorch); no se alojan en este repositorio |

## Arquitectura y entrenamiento

El modelo emplea un transformer de vision DINOv2 (ViT-L o ViT-S) como extractor de caracteristicas, seguido de una cabeza DPT que produce el mapa de profundidad. La particularidad arquitectonica es que el prompt de profundidad metrica de baja resolucion se inyecta y fusiona en cada etapa de refinamiento del decodificador, lo que permite que la informacion metrica absoluta guie la reconstruccion densa a multiples escalas.

Segun el paper (arXiv 2412.14015, CVPR 2025), el entrenamiento utiliza datos RGB-D sinteticos y reales, incluyendo imagenes reales con pseudo-etiquetado. La informacion disponible no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables tipicamente a un modelo de vision). El paquete `fastforks` ofrece dos backends de ejecucion: `portable` y `kernels`, con aceleracion documentada de hasta 6x frente a la implementacion original en fp32.

## Capacidades

- Estimacion de profundidad metrica monocular a partir de una imagen RGB y un prompt de profundidad de baja resolucion (por ejemplo, LiDAR).
- Generacion de mapas de profundidad o profundidad inversa; el campo `kind` indica si los valores son metricos (metros) o relativos (invariantes a escala o desplazamiento).
- Entrada de cualquier resolucion H x W >= 1 (redimensionado o padding interno con parche ViT de 14); probado hasta 3000x4000.
- Soporte de dos variantes de tamano (ViT-L y ViT-S) con distinto equilibrio precision/velocidad.
- Backends de inferencia `portable` y `kernels` con aceleracion por GPU CUDA.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para despliegue optimizado.
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Robotica movil y navegacion: el modelo combina una imagen RGB de la camara con un mapa LiDAR disperso de baja resolucion para generar un mapa de profundidad denso en metros, permitiendo planificacion de trayectorias y evitacion de obstaculos con escala absoluta fiable.
- Conduccion autonoma y ADAS: fusion de lecturas de sensores de profundidad economicos con camaras para densificar la percepcion del entorno, aprovechando la fusion multi-etapa del prompt para mantener coherencia metrica en escenas complejas.
- Realidad aumentada y mixta: colocacion correcta de objetos virtuales en el mundo real requiere profundidad en metros; el modelo obtiene mapas metricos a partir de la camara del dispositivo y un prompt de profundidad de baja calidad (por ejemplo, de un sensor ToF).
- Reconstruccion 3D y fotogrametria asistida: densificacion de nubes de puntos LiDAR dispersas o de baja resolucion combinadas con imagenes de alta resolucion, reduciendo el coste de captura de datos.
- Inspeccion industrial y mantenimiento: generacion de mapas de profundidad metricos de escenas o componentes a partir de imagenes y un prompt de sensor de bajo coste, para medicion de distancias y deteccion de defectos.
- Drones y agricultura de precision: estimacion de altura y distancia a cultivos u obstaculos combinando la camara del dron con un sensor de profundidad ligero, con la variante small (Apache-2.0) para uso comercial en hardware embebido.
- Investigacion en vision por computador: modelo de referencia para experimentos de profundidad metrica con prompt, con pesos verificados por SHA-256 y backends optimizados para reproducibilidad.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de precision (no se publican resultados de MMLU, HumanEval ni metricas de error de profundidad como AbsRel o RMSE en la informacion proporcionada).

Rendimiento en inferencia (entrada 994x1482, GPU RTX 5060 Ti 16 GB, fp16):

| Modelo | Tiempo original fp32 | Portable | Kernels | Aceleracion kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| `prompt-depth-anything-l` | 572 ms | 112 ms | 63,4 ms | 6,0x | 1091 / 1390 |
| `prompt-depth-anything-s` | 81,4 ms | 17,5 ms | 12,0 ms | 6,2x | 306 / 408 |

Rendimiento con compilacion (entrada 756x1008):

| Modelo | Portable | torch.compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| `prompt-depth-anything-l` | 125 ms | 117 ms | 75,3 ms | 69,3 ms |
| `prompt-depth-anything-s` | 18,4 ms | 16,3 ms | 10,5 ms | 11,4 ms |

Memoria pico probada a 3000x4000: variante large 1,4 GiB asignados (1,7 reservados); variante small 0,6 GiB asignados (0,8 reservados).

## Requisitos de hardware

- VRAM estimada: la variante small requiere aproximadamente 0,3-0,6 GiB en inferencia portable; la variante large aproximadamente 1,1-2,5 GiB segun resolucion y backend.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; los benchmarks se realizaron en una RTX 5060 Ti de 16 GB. Para produccion de alta concurrencia, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs de gama baja con suficiente VRAM.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), `torch.compile`, TensorRT (fp16), exportacion ONNX. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplicables a un modelo de vision).
- Latencia y throughput: 12-63 ms por imagen a 994x1482 con backend kernels; 10-75 ms con TensorRT; el arranque del modelo large tarda 1,5-4,2 s y la primera llamada 0,2-0,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de profundidad | Prompt metrico | Licencia | Uso comercial |
|---|---|---|---|---|---|
| Prompt Depth Anything (large) | ViT-L | Metrica | Si (fusion multi-etapa) | CC-BY-NC-4.0 | No |
| Prompt Depth Anything (small) | ViT-S | Metrica | Si (fusion multi-etapa) | Apache-2.0 | Si |
| Depth Anything V2 | ViT-S/B/L/G | Relativa (y metrica en variantes) | No | Apache-2.0 / CC-BY-NC-4.0 | Segun variante |
| Metric3D v2 | ViT-L/G | Metrica | No (usa intrinsicos) | BSD-2-Clause (codigo) | Si |
| UniDepth v2 | ViT-L | Metrica | No (estima camara) | CC-BY-NC-4.0 | No |

La ventaja diferencial de Prompt Depth Anything frente a Metric3D o UniDepth es la incorporacion de un prompt metrico externo, que mejora la precision absoluta cuando se dispone de un sensor de baja calidad. Frente a Depth Anything V2, anade la capacidad metrica guiada por prompt.

## Limitaciones y advertencias

- La variante large tiene licencia CC-BY-NC-4.0: prohibido el uso comercial. Solo la variante small (Apache-2.0) permite uso comercial.
- Requiere un prompt de profundidad metrica de baja resolucion para funcionar en modo metrico; sin el, la utilidad metrica se reduce.
- Es un modelo exclusivamente de vision: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de error en escenas con materiales reflectantes, transparentes o con poca textura, comun en estimacion de profundidad monocular.
- La calidad del mapa depende de la calidad y cobertura del prompt metrico; prompts muy dispersos o ruidosos degradan el resultado.
- No se han publicado en la informacion disponible metricas de error de profundidad (AbsRel, RMSE, delta) que permitan evaluar la precision cuantitativa.
- El repositorio analizado no aloja pesos: depende de la descarga desde los repositorios del autor y de la verificacion SHA-256; un fallo de red o un cambio en los pesos originales rompe la reproducibilidad.
- No se documentan sesgos especificos ni cobertura geografica o de dominios del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/prompt-depth-anything
- Pesos originales variante large: https://huggingface.co/depth-anything/prompt-depth-anything-vitl
- Pesos originales variante small: https://huggingface.co/depth-anything/prompt-depth-anything-vits
- Paper (arXiv 2412.14015): https://arxiv.org/abs/2412.14015
- Codigo original: https://github.com/DepthAnything/PromptDA
- Codigo del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks
- Evidencia de licencia: https://github.com/DepthAnything/PromptDA/blob/9161547ca7151e14fcc8f490ad3cc02fa9437483/README.md
