# limazhiluyao/RingMatch

## Resumen

RingMatch es un sistema de localizacion visual cross-view desarrollado por Qingguo Hu y colaboradores (repositorio bajo el usuario `limazhiluyao` en Hugging Face) que localiza una panoramica captada desde el suelo, con orientacion conocida, dentro de una imagen aerea orientada al norte. El sistema combina un modelo de busqueda afinado a partir de Qwen3-VL-4B-Instruct que propone coordenadas y hace zoom en regiones prometedoras, y un verificador que compara imagenes locales y anillos de profundidad con la panoramica cuando los dos candidatos principales estan a 10 m o mas de distancia.

La propuesta se publica como articulo en ICLR 2027 (arXiv 2611.04759) y se evalua sobre VIGOR-Pro con tres escalas aproximadas de region aerea (100, 200 y 400 m). El repositorio ocupa 35,7 GB e incluye checkpoints para los protocolos `same_area` y `cross_area`, aproximadamente 17,9 GB por conjunto completo (search, predictor de anillos de profundidad y verifier).

Su relevancia reside en que ataca la localizacion de gran area sin refinamiento local previo, con errores medios publicados de 12,36 m en `same_area` y 19,81 m en `cross_area` en los splits de test a 400 m, y medianas de 1,88 m y 2,04 m respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3-VL-4B-Instruct (search y verifier) con predictor adicional de anillos de profundidad y backbones auxiliares (Depth Anything V2 Metric Outdoor Large para panoramicas y DINOv2 Base para parches aereos) |
| Parametros totales | No disponible de forma agregada; el checkpoint base Qwen3-VL-4B-Instruct tiene 4B parametros, mas componentes auxiliares no cuantificados en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | La model card indica que se incluye la licencia Apache 2.0 de Qwen3-VL en el archivo LICENSE-QWEN del repositorio; la licencia propia del sistema no se especifica en la informacion disponible |
| Formato de pesos | Safetensors para search y verifier; `.pt` para el predictor de anillos de profundidad |

## Arquitectura y entrenamiento

RingMatch se construye sobre un modelo vision-language Qwen3-VL-4B-Instruct afinado para la tarea de busqueda. El pipeline tiene dos etapas: primero el modelo de busqueda propone coordenadas y hace zoom en varias regiones prometedoras de la imagen aerea; despues, si los dos mejores candidatos estan separados al menos 10 m, un verificador compara la imagenes locales y los anillos de profundidad con la panoramica. Cada anillo codifica la distancia a las superficies circundantes en cada direccion, y se predice para las regiones aereas mediante un componente especifico (`depth_ring_same_area.pt` o `depth_ring_cross_area.pt`). El verifier se inicializa a partir del modelo de busqueda ya entrenado.

La inferencia completa requiere Depth Anything V2 Metric Outdoor Large para estimar profundidad en panoramicas y DINOv2 Base para extraer caracteristicas de los parches aereos. Se ofrecen checkpoints separados para los protocolos `same_area` (entrenamiento y test en las cuatro ciudades) y `cross_area` (entrenamiento en Nueva York y Seattle, test en San Francisco y Chicago). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Localizacion cross-view de panoramicas de suelo con orientacion conocida en imagenes aereas orientadas al norte.
- Busqueda por propuesta de coordenadas y zoom iterativo sobre regiones candidatas de la imagen aerea.
- Verificacion de candidatos mediante comparacion de imagenes locales y anillos de profundidad cuando los dos principales estan a 10 m o mas.
- Prediccion de anillos de profundidad para parches aereos (componente auxiliar `depth_ring`).
- Extraccion de caracteristicas visuales con backbones dedicados (Depth Anything V2 Metric Outdoor Large y DINOv2 Base).
- Evaluacion sobre VIGOR-Pro en escalas de aproximadamente 100, 200 y 400 m (`GRID_SIZE` 2, 5 y 10) y en los protocolos `same_area` y `cross_area`.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Localizacion de imagenes de suelo en cartografia aerea: dado un par de panorama y recorte aereo de hasta 400 m de lado, RingMatch devuelve coordenadas de camara y error estimado, util en flujos de georreferenciacion de imagenes de campo.
- Navegacion asistida en entornos sin GPS: la combinacion de busqueda con zoom y verificacion por anillos de profundidad permite resolver correspondencias cuando la posicion previa no es fiable.
- Evaluacion de modelos de geolocalizacion: los protocolos `same_area` y `cross_area` con VIGOR-Pro permiten medir la generalizacion a ciudades no vistas (entrenamiento en Nueva York y Seattle, test en San Francisco y Chicago).
- Investigacion en vision cross-view: los checkpoints separados de search, verifier y predictor de profundidad permiten ablation por componentes, por ejemplo evaluacion solo del modelo de busqueda.
- Automatizacion de inspeccion aerea con imagenes de campo: la verificacion basada en anillos de profundidad (distancia a superficies en cada direccion) sirve para descartar candidatos de busqueda que caen en zonas visualmente parecidas pero geometricamente inconsistentes.
- Integracion en pipelines de analisis con Python y CUDA: el script `scripts/infer.py` genera `predictions.jsonl` y un resumen de errores, apto para ejecucion por lotes con limite de casos (`LIMIT`) sobre manifiestos de datos preparados localmente.

## Benchmarks y rendimiento

Resultados publicados en la Tabla 1 del articulo sobre los splits de test completos de VIGOR-Pro a 400 m con orientacion de camara conocida:

| Protocolo | Ciudades de entrenamiento | Ciudades de test | Error medio | Error mediano |
|---|---|---|---:|---:|
| Same-area | Las cuatro ciudades | Las cuatro ciudades | 12,36 m | 1,88 m |
| Cross-area | Nueva York y Seattle | San Francisco y Chicago | 19,81 m | 2,04 m |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en una tabla de benchmarks.

## Requisitos de hardware

- Inferencia solo con GPU NVIDIA con CUDA; requiere Linux y Python 3.10 o posterior.
- Tamano de los checkpoints de un protocolo completo: aproximadamente 17,9 GB (search, predictor de anillos de profundidad y verifier); el repositorio completo ocupa 35,7 GB.
- Backbones adicionales descargados en la primera ejecucion: Depth Anything V2 Metric Outdoor Large y DINOv2 Base, lo que incrementa la huella de memoria y almacenamiento.
- VRAM estimada para inferencia: no disponible; depende del protocolo y de los componentes cargados, y la model card no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Opciones de despliegue: script propio `scripts/infer.py` del repositorio RingMatch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (por ejemplo, otros sistemas de localizacion cross-view) con parametros, contexto o rendimiento medidos sobre las mismas condiciones. La referencia mas cercana es el modelo base Qwen3-VL-4B-Instruct, del que hereda la arquitectura del componente de busqueda, pero no se publican resultados de localizacion para el base.

| Modelo | Enfoque | Parametros | Contexto | Rendimiento (400 m, VIGOR-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RingMatch | Search + verifier + anillos de profundidad | No disponible (base de 4B) | No disponible | 12,36 m / 19,81 m (medio, same/cross) | Apache 2.0 (heredada de Qwen3-VL) para los checkpoints | Hugging Face y GitHub |
| Qwen3-VL-4B-Instruct | Vision-language generalista | 4B | No disponible | No aplica | Apache 2.0 | Hugging Face |
| Otros sistemas de localizacion cross-view | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere orientacion de camara conocida; la localizacion en los resultados reportados asume ese supuesto.
- Evaluacion centrada en VIGOR-Pro con regions de aproximadamente 100, 200 y 400 m; no se informa del comportamiento fuera de esas escalas.
- La verificacion solo se activa cuando los dos principales candidatos estan separados al menos 10 m, de modo que errores menores que ese umbral no se refinan.
- Depende de backbones externos (Depth Anything V2 Metric Outdoor Large y DINOv2 Base), que deben descargarse o copiarse localmente para ejecucion offline.
- Requiere entorno Linux, Python 3.10 o posterior y GPU NVIDIA con CUDA; no se documenta soporte para CPU, macOS ni aceleradores no NVIDIA.
- La licencia propia del sistema no se explicita en la informacion disponible; la unica referencia es la licencia Apache 2.0 de Qwen3-VL incluida en el repositorio. Conviene verificar los terminos antes de un uso comercial.
- Sesgos conocidos y riesgo de alucinacion geoespacial: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la tarea es fundamentalmente visual.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y se publica el mismo dia (2027-01-02), por lo que la validacion independiente de los resultados es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/limazhiluyao/RingMatch
- Repositorio GitHub: https://github.com/qghuxmu/RingMatch
- Articulo (PDF): https://arxiv.org/pdf/2611.04759
- Articulo (abstract): https://arxiv.org/abs/2611.04759
- Demo: https://qghuxmu.github.io/RingMatch/#rm-motion
- Guia de inferencia: https://github.com/qghuxmu/RingMatch/blob/main/guides/inference.md
- Guia de datos: https://github.com/qghuxmu/RingMatch/blob/main/guides/data.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Depth Anything V2 Metric Outdoor Large: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Outdoor-Large-hf
- DINOv2 Base: https://huggingface.co/facebook/dinov2-base
