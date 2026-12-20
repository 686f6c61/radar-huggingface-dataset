# HUANGYIFEI/RobotDLSS-RT

## Resumen

RobotDLSS-RT es una familia de pesos destilados para renderizado neuronal sim-to-real en tiempo real, desarrollada por Yifei Huang (usuario HUANGYIFEI) sobre la arquitectura del modelo allenai/RobotDLSS. Su funcion es convertir observaciones sinteticas procedentes de simuladores de robotica (RGB, profundidad y pose de camara) en imagenes fotorrealistas de 512 x 512 pixeles, de forma que una politica entrenada en simulacion pueda transferirse a entornos reales con menor brecha de dominio.

El modelo se distribuye en tres niveles de rendimiento —30, 50 y 100 FPS— que intercambian calidad visual (PSNR) por velocidad y huella de memoria. Segun los datos del autor, el nivel de 50 FPS alcanza 49,5 FPS en streaming con un pico de 1,55–1,64 GB de VRAM en una RTX 4090, frente a los 2,76 FPS y ~19 GB del profesor original allenai/RobotDLSS.

Es relevante porque permite ejecutar un renderizador neuronal de alta fidelidad dentro del bucle de control de un robot o de un entrenamiento por refuerzo, algo inviable con el modelo profesor. Los pesos se publican en formato safetensors sin pickle, con licencia de investigacion derivada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador neuronal de difusion destilado, basado en el tronco de atencion por rayos multivista de allenai/RobotDLSS; refinador SimGuidedRefiner512 y modulo TextureLock adaptativo al movimiento |
| Parametros totales | no disponible (tamano de pesos: 2,18 GB en 30fps; 1,56 GB en 50fps; 1,14 GB en 100fps; ~13 GB el profesor) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de renderizado por fotograma, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos safetensors en tres niveles de destilacion (30fps, 50fps, 100fps) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | other / research-and-upstream (uso de investigacion, heredada de allenai/RobotDLSS) |
| Formato de pesos | safetensors (libre de pickle) |

## Arquitectura y entrenamiento

RobotDLSS-RT es un modelo de difusion destilado para renderizado neuronal. Hereda de allenai/RobotDLSS el tronco de atencion por rayos multivista y el profesor de ~13 GB, y anade un refinador guiado por la simulacion (SimGuidedRefiner512) junto con un mecanismo TextureLock que se adapta al movimiento de la camara para mantener la coherencia de texturas entre fotogramas consecutivos. El modelo base declarado incluye tambien black-forest-labs/FLUX.2-klein-4B, y el backbone de vision procede de un DINOv3 ViT-L ajustado.

La entrada es una tupla de imagen RGB simulada, mapa de profundidad y matriz camara-mundo (con convencion OpenGL y campo de vision configurable); la salida es un fotograma fotorrealista alineado por pixel a 512 x 512. El entrenamiento consiste en destilacion desde el profesor allenai/RobotDLSS hacia tres estudiantes de distinto compromiso calidad/velocidad. No se han publicado en la informacion disponible el numero de tokens o fotogramas de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de renderizado).

## Capacidades

- Renderizado neuronal sim-to-real de imagenes RGB de 512 x 512 pixeles alineadas por pixel con la observacion simulada.
- Consumo de geometria explicita: mapa de profundidad y pose de camara (cam_to_world) con convencion OpenGL y fovy configurable.
- Streaming fotograma a fotograma (T=1) con coherencia temporal mediante TextureLock adaptativo al movimiento.
- Tres niveles de rendimiento seleccionables en carga: 30fps, 50fps y 100fps.
- Integracion con simuladores de robotica: MuJoCo, Gymnasium y los benchmarks LIBERO, RoboTwin 2.0 y RoboDojo.
- Referencias visuales externas (parametro references) para condicionar la apariencia del render.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Entrenamiento por refuerzo con observaciones fotorrealistas: sustituir el render del simulador por la salida del nivel 50fps dentro del bucle de MuJoCo o Gymnasium, de modo que la politica vea imagenes cercanas al dominio real sin salir de la simulacion.
- Sim-to-real para manipulacion en LIBERO: usar el nivel 30fps (27,23 dB de PSNR, 34,0 FPS) para generar rollouts de alta fidelidad en tareas de manipulacion con RGB, profundidad y pose, reduciendo la brecha visual antes de desplegar en hardware.
- Teleoperacion y gemelos digitales en tiempo real: el nivel 100fps (89,1 FPS en LIBERO, ~1,0–1,1 GB de VRAM) permite renderizar la vista del robot a frecuencia de control sin penalizar el lazo de percepcion.
- Evaluacion de politicas en RoboTwin 2.0 y RoboDojo: emplear el renderizador como capa de aumento visual para comparar politicas entrenadas en distintos simuladores bajo una apariencia homogenea.
- Generacion de datasets sinteticos fotorealistas: producir pares simulacion-real para entrenar modelos de percepcion (deteccion, segmentacion, estimacion de pose) con etiquetas automaticas derivadas del simulador.
- Prototipado en estacion de trabajo con GPU de consumo: los tres niveles caben en menos de 2,3 GB de VRAM, por lo que se puede validar el pipeline completo en una unica RTX 4090 antes de escalar a servidores.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en streaming (T=1, fotograma a fotograma) sobre una RTX 4090:

| Nivel | Tamano de pesos | LIBERO (RGB+Depth+Pose) | RoboTwin 2.0 (RGB+Pose) | RoboDojo (RGB puro) | VRAM pico | PSNR 512 px (14 benchmarks) | sTD estatico |
|---|---|---|---|---|---|---|---|
| Profesor allenai/RobotDLSS | ~13 GB | 2,76 FPS (batch) | 2,78 FPS (batch) | 2,78 FPS (batch) | 19,03–19,05 GB | referencia (GT) | 0,70–1,30 |
| 30fps | 2,18 GB | 34,0 FPS | 36,1 FPS | 36,0 FPS | 2,09–2,23 GB | 27,23 dB | 0,31–0,41 |
| 50fps | 1,56 GB | 49,5 FPS | 54,0 FPS | 53,9 FPS | 1,55–1,64 GB | 26,39 dB | 0,35–0,41 |
| 100fps | 1,14 GB | 89,1 FPS | 100,1 FPS | 99,8 FPS | 1,00–1,10 GB | 23,57 dB | 0,41–0,47 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de texto. No hay comparativas con otros renderizadores neuronales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 2,09–2,23 GB para 30fps; 1,55–1,64 GB para 50fps; 1,00–1,10 GB para 100fps. El profesor requiere 19,03–19,05 GB.
- GPU recomendadas: RTX 4090 es la referencia medida por el autor; cualquier GPU con al menos 4 GB de VRAM deberia poder cargar los niveles destilados, aunque las cifras de FPS solo estan verificadas en RTX 4090.
- Cabe en GPU de consumo: si, todos los niveles destilados (menos de 2,3 GB de VRAM pico).
- Opciones de despliegue: paquetes Python `robotdlss` y `robotdlss-rt` instalados desde GitHub, con API `RobotDLSS.from_pretrained(...)` y `model.stream(...)`; envoltorios de una linea para MuJoCo y Gymnasium y CLI en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 34,0–36,1 FPS en 30fps, 49,5–54,0 FPS en 50fps y 89,1–100,1 FPS en 100fps segun benchmark, medidos en streaming con una RTX 4090.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Resolucion | Throughput (RTX 4090) | VRAM pico | Licencia |
|---|---|---|---|---|---|---|
| allenai/RobotDLSS (profesor) | Renderizador neuronal sim-to-real | ~13 GB | 512 x 512 | 2,76–2,78 FPS (batch) | 19,03–19,05 GB | investigacion |
| RobotDLSS-RT 30fps | Destilado | 2,18 GB | 512 x 512 | 34,0–36,1 FPS | 2,09–2,23 GB | research-and-upstream |
| RobotDLSS-RT 50fps | Destilado | 1,56 GB | 512 x 512 | 49,5–54,0 FPS | 1,55–1,64 GB | research-and-upstream |
| RobotDLSS-RT 100fps | Destilado | 1,14 GB | 512 x 512 | 89,1–100,1 FPS | 1,00–1,10 GB | research-and-upstream |

No se dispone de datos de otros renderizadores neuronales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos derivan de allenai/RobotDLSS (uso de investigacion), de un backbone DINOv3 ViT-L sujeto a la DINOv3 License y de FLUX.2 [klein] 4B (Apache-2.0). El uso comercial requiere revisar y cumplir las condiciones de todos los modelos base.
- El modelo es un renderizador, no un generador de lenguaje ni un planificador: no debe esperarse razonamiento, tool calling ni comprension de instrucciones en texto.
- La calidad visual depende del nivel elegido: 100fps baja a 23,57 dB de PSNR frente a 27,23 dB en 30fps, lo que puede afectar a tareas de percepcion sensible a texturas finas.
- Resolucion fija de 512 x 512 y alineacion por pixel con la entrada simulada; no se documentan modos de mayor resolucion.
- Requiere disponer de mapa de profundidad y pose de camara precisos; errores en la calibracion o en la convencion de ejes degradan el resultado.
- Las cifras de FPS y VRAM solo estan verificadas en una RTX 4090; el rendimiento en otras GPU no esta publicado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- DLSS es una marca de NVIDIA; el proyecto no esta afiliado ni respaldado por NVIDIA.
- Riesgo de artefactos temporales en streaming si el movimiento de camara es muy rapido, aunque TextureLock esta disenado para mitigarlo; no se publican metricas especificas de coherencia temporal bajo movimiento extremo.

## Enlaces

- Hugging Face: https://huggingface.co/HUANGYIFEI/RobotDLSS-RT
- Repositorio GitHub de RobotDLSS-RT: https://github.com/hyf3513OneGO/RobotDLSS-RT
- Repositorio GitHub de allenai/RobotDLSS: https://github.com/allenai/RobotDLSS
- Modelo base allenai/RobotDLSS en Hugging Face: https://huggingface.co/allenai/RobotDLSS
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Paper de referencia: https://arxiv.org/abs/2612.14021
