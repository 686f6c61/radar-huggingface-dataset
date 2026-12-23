# mxk1998/WM4A

## Resumen

PILOT (Physical Inference for Latent Optimized Trajectories) es un modelo de vision-lenguaje-accion (VLA) para manipulacion robotica, publicado bajo el ID de repositorio `mxk1998/WM4A` por el autor Xiang-Kai. Se presenta como material acompanante del articulo *Motion Chain of Thought: Disentangling Motion Semantics from Visual Appearance for Robotic Manipulation*, aceptado en ICLR 2027 (arXiv:2611.32241), y esta construido sobre NVIDIA Cosmos-Predict2.5.

El modelo combina caracteristicas de contexto de Cosmos-Predict2.5 con una cabeza de accion de flow-matching de estilo Perceiver que incorpora consultas aprendidas de Motion-CoT, junto con un mecanismo de Representational Deduction en tiempo de entrenamiento basado en caracteristicas futuras de VJEPA2-AC. El checkpoint incluido corresponde al paso 340000 del entorno RoboCasa-GR1, con un horizonte de accion de 16 pasos (12 ejecutados) e integracion de 20 pasos.

Su relevancia radica en que separa la semantica del movimiento de la apariencia visual: la politica de accion no necesita imagenes RGB futuras generadas como entrada intermedia, lo que reduce el coste de inferencia frente a enfoques de world model que condicionan la accion sobre predicciones visuales. El repositorio pesa 57,3 GB e incluye el checkpoint (23,9 GB), codigo de entrenamiento y evaluacion, datos de retargeting GR1 y el archivo del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CosmoPredict25PerceiverVJEPA2AC` (Cosmos-Predict2.5 + cabeza Perceiver de flow-matching + VJEPA2-AC) |
| Parametros totales | no disponible (el checkpoint ocupa 23.913.608.021 bytes y contiene 2596 entradas de tensor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (instrucciones) |
| Licencia | other / component-specific-licenses (ver `LICENSE.md` en el repo) |
| Formato de pesos | PyTorch (`checkpoints/steps_340000_pytorch_model.pt`) |

Datos adicionales del checkpoint: paso 340000, coordenadas latentes `legacy`, horizonte de accion de la politica 16 / chunk ejecutado 12, integracion de accion en 20 pasos, visualizacion opcional de 5 fotogramas, plataforma Linux x86_64 con NVIDIA CUDA y EGL. SHA-256 del checkpoint: `34bf115c1c99a33b12c79e1dca20e596cd510f006060687c2f145fecea58e60e`.

## Arquitectura y entrenamiento

PILOT adopta un diseno hibrido de world model y politica. Por un lado, extrae caracteristicas de contexto de Cosmos-Predict2.5; por otro, una cabeza de accion de flow-matching con arquitectura de tipo Perceiver procesa la observacion actual, la instruccion en lenguaje natural y el estado del robot, apoyandose en consultas de Motion-CoT aprendidas. Durante el entrenamiento se aplica Representational Deduction con caracteristicas futuras de VJEPA2-AC, que actua como senal de supervision representacional para alinear la prediccion de movimiento sin depender de la generacion de imagenes RGB futuras.

La generacion de imagenes RGB futuras es opcional y se emplea solo como diagnostico, no como entrada intermedia obligatoria de la politica de accion. El checkpoint liberado corresponde a RoboCasa-GR1 en el paso 340000. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye codigo de entrenamiento y datos de retargeting del robot GR1, pero no las demostraciones de entrenamiento ni otros checkpoints del benchmark.

## Capacidades

- Control de manipulacion robotica en el entorno RoboCasa/RoboSuite con el robot GR1 (brazos y cintura con manos Fourier).
- Vision-lenguaje-accion: condiciona la accion en observacion visual actual, instruccion textual y estado del robot.
- Razonamiento de movimiento mediante Motion-CoT, que desacopla la semantica del movimiento de la apariencia visual.
- World modeling opcional: generacion de fotogramas RGB futuros como diagnostico (5 fotogramas), no requeridos por la politica.
- Evaluacion sobre un protocolo fijo de 24 tareas con 50 episodios por tarea y 720 pasos fisicos por episodio.
- Soporte de instrucciones en ingles con formato de prompt `Task:`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, matematicas, codigo ni audio.

## Casos de uso

- Evaluacion reproducible de politicas VLA en RoboCasa: el repositorio incluye el lanzador `release.evaluate` con contrato fijo (prompt `Task:`, coordenadas `legacy`, 20 pasos de muestreo de accion, chunk 12, 720 pasos fisicos) y semillas por peticion, lo que permite comparar resultados entre ejecuciones.
- Investigacion en desacoplamiento de movimiento y apariencia: util para estudiar si una politica puede aprender semantica de movimiento sin generar imagenes futuras, reduciendo el coste frente a world models visuales.
- Fine-tuning sobre nuevos conjuntos de demostraciones: el repositorio incluye guia de entrenamiento (`docs/TRAINING.md`) y datos de retargeting GR1 para adaptar el checkpoint a otras tareas o robots.
- Auditoria en CPU de resultados registrados: la guia `docs/LOGS.md` permite inspeccionar los logs originales sin GPU, util para revision de articulos o replicacion de metricas.
- Desarrollo de pipelines de simulacion con RoboSuite: el archivo `archives/simulation_assets.tar.gz` (4.526.090.391 bytes, 45.853 archivos) incluye fuentes de RoboCasa/RoboSuite, assets de robots y objetos, y datos de retargeting.
- Punto de partida para integrar Motion-CoT en otras arquitecturas VLA: la cabeza Perceiver de flow-matching con consultas aprendidas es un componente reutilizable para tareas de manipulacion con horizonte de accion corto (12 pasos ejecutados).

## Benchmarks y rendimiento

La model card menciona que el checkpoint original alcanzo una cifra que comienza por "71", pero el texto proporcionado esta truncado y no permite confirmar la metrica ni el valor completo. No se dispone de resultados completos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint en precision nativa ocupa 23,9 GB, por lo que se requiere al menos una GPU con mas de 24 GB para cargarlo sin cuantizar.
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion de ejemplo usa `--gpus 0,1` y `--render-gpu 1`, lo que sugiere al menos dos GPU para el protocolo completo con renderizado.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint (23,9 GB) descarta GPU consumer de 16 GB o menos en precision nativa.
- Opciones de despliegue: el repositorio proporciona su propio lanzador (`release.evaluate`) con entornos Python 3.10 separados para politica y simulador (`POLICY_PYTHON` y `SIM_PYTHON`), mas `release.prepare`, `release.doctor` y `release.verify`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento y RAM: planificar 120 GiB de disco libre y 128 GiB de RAM de host; `release.prepare` reconstruye componentes compatibles con el constructor y su cache requiere aproximadamente otro checkpoint de espacio en disco.
- Plataforma: Linux x86_64 con NVIDIA CUDA y EGL. macOS solo se soporta como ubicacion del archivo, no como plataforma nativa de simulacion o inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos VLA (por ejemplo, variantes de pi0, OpenVLA o GR00T) ni de sus especificaciones. No disponible.

## Limitaciones y advertencias

- La model card esta truncada en la seccion de resultados; no se puede confirmar la metrica final ni el protocolo completo de comparacion.
- El modelo esta especializado en el entorno RoboCasa-GR1 y en instrucciones en ingles; no se documenta generalizacion a otros robots, entornos o idiomas.
- La licencia es `other` con `component-specific-licenses`; es obligatorio revisar `LICENSE.md` antes de cualquier uso comercial, ya que los terminos pueden variar por componente (Cosmos, VJEPA2-AC, assets del simulador).
- El repositorio no incluye las demostraciones de entrenamiento ni otros checkpoints del benchmark, lo que limita la reproduccion completa del entrenamiento.
- Requiere dos entornos Python 3.10 separados y un volumen de recursos considerable (120 GiB de disco, 128 GiB de RAM), lo que dificulta su despliegue en estaciones de trabajo convencionales.
- La evaluacion depende de un contrato fijo (prompt `Task:`, coordenadas `legacy`, 20 pasos de muestreo, chunk 12, 720 pasos fisicos); cambiar estos parametros invalida la comparabilidad con los resultados publicados.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de una politica de accion en simulacion, el riesgo principal es de fallo de tarea o de generalizacion fuera de distribucion, no de alucinacion textual.
- El modelo no es un LLM de proposito general: no se documentan capacidades de generacion de texto, codigo, matematicas ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/mxk1998/WM4A
- arXiv: https://arxiv.org/abs/2611.32241
- Codigo: https://github.com/Xiang-Kai/pilot-code
- Proyecto: https://xiang-kai.github.io/pilot/
- Guia de evaluacion: https://github.com/Xiang-Kai/pilot-code/blob/main/docs/EVALUATION.md
- Guia de entrenamiento: https://github.com/Xiang-Kai/pilot-code/blob/main/docs/TRAINING.md
- Logs de evaluacion: https://github.com/Xiang-Kai/pilot-code/blob/main/docs/LOGS.md
- Estado de validacion: https://github.com/Xiang-Kai/pilot-code/blob/main/docs/VALIDATION.md
- Descarga y acceso: https://github.com/Xiang-Kai/pilot-code/blob/main/docs/DOWNLOAD.md
