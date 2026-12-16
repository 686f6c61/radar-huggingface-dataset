# chae1346/QNX-Vision-to-Motion-SO101-GR00T-N1.7

## Resumen

QNX-Vision-to-Motion-SO101-GR00T-N1.7 es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T N1.7 3B, desarrollado por el usuario chae1346 como proyecto de investigacion independiente. El modelo adapta la cabeza de accion (action head) de GR00T N1.7 al brazo robotico SO-101 para tareas de pick and place sobre superficies de mesa, y exporta los pesos en punto flotante BF16 en el paso 50 de entrenamiento.

La arquitectura es de tipo vision-language-action (VLA): utiliza Cosmos Reason2 2B como backbone de vision-lenguaje y una cabeza de accion especifica para el cuerpo robotico SO-101. El modelo recibe una instruccion, imagenes RGB cenitales y de muneca (actuales e iniciales) y seis lecturas articulares calibradas del SO-101, y produce 16 filas de cinco objetivos de brazo mas un objetivo de pinza. Su proposito es la investigacion en simulacion, concretamente en Isaac Sim, no el despliegue en hardware real.

Es relevante como ejemplo de adaptacion de un modelo fundacional de robotica a un cuerpo concreto mediante un procesador de embodiment nuevo, y por mostrar el flujo completo de pesos, estadisticas de normalizacion y configuracion necesarios para ejecutar inferencia en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7 con backbone Cosmos Reason2 2B |
| Parametros totales | no disponible (el nombre del modelo base indica 3B, pero no se verifica en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos exportados en punto flotante BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de NVIDIA GR00T N1.7 3B, un modelo fundacional de robotica de tipo vision-language-action construido sobre NVIDIA Cosmos. La parte de percepcion y comprension del lenguaje la aporta Cosmos Reason2 2B como backbone vision-lenguaje, mientras que la cabeza de accion se entrena especificamente para el brazo SO-101. El adaptador utiliza cuatro pasos de denoising, lo que sugiere un esquema de generacion de acciones por difusion o flujo iterativo.

El entrenamiento se centro en tareas de pick and place sobre mesa, con posiciones de camara, calibracion articular y condiciones de tarea especificas. El checkpoint publicado corresponde al paso 50 de entrenamiento. La release omite datos privados de puesta en marcha, aprobaciones de despliegue, demostraciones crudas y el estado del optimizador. No se dispone de informacion sobre el numero de tokens o episodios de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de trayectorias de accion para el brazo SO-101: 16 filas de cinco objetivos de brazo mas un objetivo de pinza.
- Comprension de instrucciones en lenguaje natural combinadas con observaciones visuales (imagenes RGB cenitales y de muneca, actuales e iniciales).
- Integracion de lecturas articulares calibradas del SO-101 (seis valores) como entrada.
- Inferencia en simulacion dentro de Isaac Sim mediante el cargador de GR00T.
- Modo de prediccion en linea (`--mode groot`) a partir de camaras virtuales, con salida en `predictions.jsonl` y `result.json`.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible (el modelo esta orientado a control robotico, no a tareas de texto general).

## Casos de uso

- Investigacion en simulacion de pick and place: el modelo permite estudiar el comportamiento de una politica VLA sobre el SO-101 en Isaac Sim con escenas de formas simples, evaluando el exito de la tarea a traves de `result.json`.
- Desarrollo de procesadores de embodiment: sirve como referencia para adaptar un modelo fundacional de robotica a un cuerpo nuevo, incluyendo conversion de coordenadas y normalizacion con estadisticas suministradas.
- Evaluacion de politicas en camaras virtuales: el modo `--mode groot` genera predicciones frescas a partir de las camaras simuladas, util para comparar configuraciones de camara o condiciones de tarea.
- Estudio de robustez ante cambios de escena: al conocerse las condiciones de entrenamiento (posiciones de camara, calibracion, objetos), el modelo permite medir la degradacion al variar escena, objeto, camara o geometria del brazo.
- Prototipado de pipelines de inferencia offline: el checkpoint se puede descargar sin inicio de sesion y ejecutar con el cargador de GR00T en un entorno Linux CUDA separado, util para construir flujos de evaluacion reproducibles.
- Analisis de correccion visual: el repositorio del proyecto incluye una segunda correccion visual ajustada y una respuesta motora simulada, lo que permite estudiar como estos componentes afectan al resultado de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 6.9 GB (pesos en BF16), pero no se proporciona una estimacion de VRAM.
- GPU recomendadas: no disponible. El proyecto requiere un entorno Linux con CUDA para el cargador de GR00T N1.7 y la ejecucion en Isaac Sim.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: cargador de GR00T N1.7 en entorno Linux CUDA; inferencia en linea en Isaac Sim; inferencia offline con el proceso de politica del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El adaptador utiliza cuatro pasos de denoising.
- Dependencia adicional: se necesita una copia local de Cosmos Reason2 2B, cuyo acceso debe obtenerse de NVIDIA y cachearse antes de iniciar el proceso de politica offline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QNX-Vision-to-Motion-SO101-GR00T-N1.7 | no disponible (base 3B) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face, descarga sin inicio de sesion |
| NVIDIA GR00T N1.7 3B (modelo base) | 3B (segun nombre) | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| Cosmos Reason2 2B (backbone) | 2B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face, requiere acceso de NVIDIA |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado unicamente para estudiar la tarea en simulacion; no debe enviarse su salida directamente a hardware.
- El entrenamiento uso posiciones de camara, calibracion articular y condiciones de tarea especificas; las predicciones pueden ser poco fiables tras cambios en escena, objeto, camara o geometria del brazo.
- La escena publica utiliza formas simples, lo que limita la generalizacion a entornos reales o complejos.
- El modelo no detecta todas las colisiones, no impone limites de actuador y no ofrece garantia de seguridad.
- La release omite datos privados de puesta en marcha, aprobaciones de despliegue, demostraciones crudas y estado del optimizador, lo que dificulta reproducir el entrenamiento.
- La licencia nvidia-open-model-license impone terminos y atribucion de NVIDIA; el codigo fuente del proyecto tiene terminos separados y el modelo original y el backbone conservan sus propios avisos.
- El benchmark `recorded` usa predicciones guardadas y no mide el rendimiento del checkpoint sobre imagenes nuevas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chae1346/QNX-Vision-to-Motion-SO101-GR00T-N1.7
- Modelo base GR00T N1.7 3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone Cosmos Reason2 2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Repositorio del proyecto: https://github.com/chae1346/QNX-Vision-to-Motion
- Guia de simulacion: https://github.com/chae1346/QNX-Vision-to-Motion/tree/main/sim#online-inference
- Licencia: https://huggingface.co/chae1346/QNX-Vision-to-Motion-SO101-GR00T-N1.7/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/chae1346/QNX-Vision-to-Motion-SO101-GR00T-N1.7/blob/main/NOTICE
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
