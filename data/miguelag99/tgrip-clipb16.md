# miguelag99/TGRIP-CLIPB16

## Resumen

TGRIP-CLIPB16 es un checkpoint del modelo TGRIP (Text-Guided Approach to Vehicle Instance Prediction in Autonomous Driving), un sistema de vision por computador para conduccion autonoma desarrollado por Miguel Antunes-Garcia y colaboradores (Universidad de Alcala, segun la afiliacion habitual del grupo de investigacion en el paper). El modelo predice instancias futuras de vehiculos en representacion bird's-eye view (BEV) a partir de un barrido multicamara de nuScenes (3 fotogramas pasados, 6 camaras), resolviendo el problema de la prediccion de movimiento e instancias de vehiculos en entornos de conduccion autonoma.

La innovacion principal es el uso de supervisión semantica guiada por texto: durante el entrenamiento, una rama semantica supervisa las caracteristicas BEV con embeddings de un modelo vision-lenguaje (en esta variante, CLIP ViT-B/16). Esta rama no se utiliza en inferencia. El checkpoint tiene 150.253.284 parametros y un tamano de repositorio de 0,6 GB, con una rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200 celdas). Es relevante porque combina prediccion de instancias y movimiento vehicular con supervisión semantica de bajo coste computacional en inferencia, y se publica bajo licencia MIT con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red BEV multicamara con rama semantica de supervisión (CLIP-B/16 en entrenamiento); operadores CUDA personalizados MultiScaleDeformableAttention y spconv |
| Parametros totales | 150.253.284 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dataset | nuScenes |
| Rejilla BEV | 100 m x 100 m a 0,5 m/celda (200 x 200) |
| Entrada | 3 fotogramas pasados, 6 camaras |
| Post-procesado de instancias | NMS kernel 5, umbral de confianza 0,1 (en `config.json`, `postproc_kwargs`) |
| Libreria | tgrip (con `pytorch_model_hub_mixin` y `model_hub_mixin`) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

TGRIP es una red de prediccion de instancias y movimiento vehicular en BEV que procesa un barrido multicamara de nuScenes (3 fotogramas pasados, 6 camaras) y produce mapas BEV de segmentacion (`binimg`), centerness, offsets y flujo (`flow`), cada uno con forma (B, T, C, H, W). La red emplea operadores CUDA personalizados: MultiScaleDeformableAttention y spconv, lo que implica que la inferencia debe ejecutarse dentro del entorno TGRIP (repositorio con instalacion via Docker + uv).

Durante el entrenamiento, una rama semantica supervisa las caracteristicas BEV con semantica BEV consciente de instancias generada por un modelo vision-lenguaje. En esta variante, la supervisión se realiza con embeddings de `openai/clip-vit-base-patch16`. Los pesos de la rama semantica se incluyen en el checkpoint, pero la rama no se necesita en inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Prediccion de instancias futuras de vehiculos en representacion bird's-eye view (BEV) a partir de entrada multicamara.
- Prediccion de movimiento vehicular (mapa de flujo, `flow`).
- Segmentacion BEV (`binimg`), centerness y offsets como salidas del modelo.
- Procesamiento de barridos multicamara con contexto temporal (3 fotogramas pasados, 6 camaras).
- Supervisión semantica guiada por texto durante entrenamiento (CLIP-B/16), no requerida en inferencia.
- Post-procesado de instancias configurable (NMS kernel 5, umbral de confianza 0,1).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de trayectorias y ocupacion de vehiculos en planificacion de movimiento: el modelo genera mapas BEV de instancias y flujo a partir de 3 fotogramas y 6 camaras, adecuados para alimentar modulos de planificacion en vehiculos autonomos en entornos tipo nuScenes.
- Percepcion BEV en sistemas de conduccion autonoma: la salida `binimg` de segmentacion BEV a 0,5 m/celda permite construir mapas de ocupacion de 100 m x 100 m para fusion con otros sensores.
- Investigacion en prediccion de instancias vehiculares: el checkpoint permite reproducir los resultados del paper en nuScenes val (IoU 43,79, VPQ 36,58) mediante los scripts del repositorio.
- Evaluacion comparativa de supervisión semantica guiada por texto: al incluir la rama semantica CLIP-B/16, sirve como referencia para estudiar el efecto de la supervisión VLM en tareas BEV.
- Desarrollo de modulos de post-procesado de instancias: el checkpoint expone `postproc_kwargs` (NMS kernel 5, umbral 0,1) para experimentar con configuraciones de deteccion de instancias en BEV.
- Integracion en pipelines de investigacion con nuScenes: los scripts `tgrip/val.py` permiten evaluar el modelo descargando pesos desde el Hub, util como baseline en experimentos de conduccion autonoma.
- Prototipado de sistemas de alerta de trayectoria: el mapa de flujo predice el movimiento futuro de vehiculos, aplicable a sistemas de asistencia a la conduccion en escenarios de trafico denso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Setting | IoU | VPQ |
|---|---:|---:|
| Long range | 43,79 | 36,58 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 150.253.284 parametros y pesos en safetensors, el checkpoint ocupa 0,6 GB en disco, pero la VRAM depende de la resolucion de entrada multicamara (6 camaras, 3 fotogramas) y de los operadores CUDA personalizados.
- GPU recomendadas: no disponible; el modelo requiere CUDA y operadores personalizados (MultiScaleDeformableAttention y spconv), por lo que se necesita una GPU NVIDIA compatible.
- Cabe en consumer GPU: no disponible; no se especifica en la informacion proporcionada.
- Opciones de despliegue: entorno TGRIP (Docker + uv) con el repositorio oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El checkpoint pertenece a la categoria de prediccion de instancias y movimiento vehicular en BEV sobre nuScenes, pero no se incluyen metricas de alternativas como para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo especifico de vision para conduccion autonoma: no es un modelo de lenguaje ni un modelo multimodal generativo; no debe evaluarse con benchmarks de texto.
- Requiere el entorno TGRIP con operadores CUDA personalizados (MultiScaleDeformableAttention y spconv); no funciona con una instalacion estandar de PyTorch.
- La rama semantica CLIP-B/16 se incluye en los pesos pero no es necesaria en inferencia; su uso indebido en produccion anadiria coste innecesario.
- Entrenado y evaluado sobre nuScenes; el rendimiento fuera de la distribucion de nuScenes (otras ciudades, condiciones meteorologicas o sensores) no esta documentado.
- Los resultados publicados (IoU 43,79, VPQ 36,58 en nuScenes val) corresponden a la configuracion "Long range"; no se reportan resultados en otros settings.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de predicciones erroneas de instancias y flujo en escenarios no vistos.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el dataset nuScenes tiene sus propias condiciones de uso que deben respetarse.
- Checkpoint con 0 descargas y 0 likes en el Hub en el momento de la consulta; es un artefacto de investigacion reciente, sin validacion de la comunidad.
- El paper esta publicado en Image and Vision Computing (2027) y en arXiv (2607.04812); los identificadores son recientes y deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/TGRIP-CLIPB16
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Paper (ScienceDirect): https://www.sciencedirect.com/science/article/pii/S0262885626004075
- Codigo: https://github.com/miguelag99/TGRIP
- Diagrama de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
- Modelo CLIP utilizado en entrenamiento: https://huggingface.co/openai/clip-vit-base-patch16
