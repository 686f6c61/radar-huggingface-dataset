# nekomario28/isaac-radeon-franka-act-demo

## Resumen

`isaac-radeon-franka-act-demo` es un checkpoint de politica visuomotora de tipo ACT (Action Chunking Transformer) desarrollado por el usuario nekomario28 para la tarea de pick-and-lift de un cubo sobre mesa con un robot Franka Panda en simulacion. El modelo recibe imagenes RGB de 128x128 y posiciones articulares de 9 grados de libertad, y produce chunks de accion de 16 pasos con 8 dimensiones, sin entrada de lenguaje ni pose privilegiada del objeto.

El checkpoint se genero integramente en una AMD Radeon RX 7800 XT bajo Linux, combinando un kitless Isaac Lab v3.1 con un path tracer Vulkan Ray-Query y PyTorch sobre ROCm, a traves del puente `isaac-radeon-bridge`. Con 749.465 parametros, 160 epocas sobre 10.240 muestras y evaluacion en bucle cerrado con 16/16 levantamientos correctos (100,0 %) y una elevacion media de +16,53 cm, es relevante como demostracion reproducible de entrenamiento y despliegue de politicas robóticas en hardware AMD, un nicho tradicionalmente dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT-style: CNN con stride 4 + SpatialSoftmax2d (48 canales) + tokens espaciales 8x8 + decoder Transformer de 2 capas (d_model=128, nhead=4) |
| Parametros totales | 749.465 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija: 128x128 RGB + 9-DoF de posiciones articulares) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16 AMP durante entrenamiento) |
| Idiomas soportados | no disponible (sin entrada ni salida de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pt` con `cfg`, `state_dict`, `stats` y `train_metrics`) |

## Arquitectura y entrenamiento

La politica combina un codificador visual CNN con stride 4 y una capa `SpatialSoftmax2d` de 48 canales, que genera tokens espaciales de 8x8 a partir de la imagen RGB. Estos tokens se concatenan con el estado articular (9-DoF) y se procesan con un decoder Transformer de 2 capas (`d_model=128`, `nhead=4`) que emite chunks de accion de 16 pasos con 8 dimensiones. Durante el entrenamiento se aplico un 35 % de dropout sobre los tokens de estado para forzar al modelo a depender de la informacion visual.

Los datos se recolectaron en simulacion con un 100,0 % de exito en levantamientos (128/128), totalizando 10.240 fotogramas y 268,26 segundos de trayectorias. El entrenamiento se ejecuto durante 160 epocas sobre esas 10.240 muestras con AMP en bfloat16, con una reduccion de la perdida de 1,1795 a 0,0181 en 280,84 segundos. No se indica el uso de RLHF, DPO ni tecnicas de refuerzo equivalentes; el entrenamiento es de imitacion supervisada mediante ACT.

## Capacidades

- Generacion de chunks de accion de 16 pasos y 8 dimensiones a partir de observaciones visuales y de estado articular.
- Control visuomotor en bucle cerrado para manipulacion de mesa (pick-and-lift de un cubo) con robot Franka Panda.
- Codificacion visual mediante `SpatialSoftmax2d`, sin necesidad de pose privilegiada del objeto.
- Robustez parcial a la ausencia de estado articular gracias al dropout del 35 % en tokens de estado durante el entrenamiento.
- Ejecucion en hardware AMD Radeon (RX 7800 XT) con ROCm y Vulkan, sin CUDA.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Demostracion reproducible de entrenamiento y evaluacion de politicas ACT en GPU AMD: el repositorio `isaac-radeon-bridge` permite clonar, aprovisionar el entorno con `--bootstrap` y ejecutar el ciclo completo de recoleccion, entrenamiento y evaluacion en una RX 7800 XT.
- Validacion de pipelines de simulacion kitless con Isaac Lab v3.1 y path tracing Vulkan: el checkpoint sirve como referencia para comprobar que el renderizado y la fisica producen datos utiles para aprendizaje por imitacion.
- Investigacion en manipulacion visual con bajo numero de parametros: con 749.465 parametros y 10.240 fotogramas se obtiene un 100 % de exito en poses no vistas, lo que lo convierte en una linea base barata frente a politicas de mayor tamano.
- Punto de partida para tareas pick-and-place ampliadas: el formato de entrada (RGB 128x128 + 9-DoF) y salida (chunks de 16x8) es reutilizable para reentrenar con nuevos objetos o variantes de tarea sin cambiar la arquitectura.
- Pruebas de integracion en pipelines de robotica con Python y PyTorch: el checkpoint `model.pt` incluye configuracion, estado y estadisticas de normalizacion, lo que facilita su carga en scripts de evaluacion.
- Evaluacion comparativa de coste de inferencia en entornos de simulacion: el modelo ejecuta 8 entornos en 2,80 ms por lote, lo que permite medir latencia de control en bucle cerrado con hardware de gama media.
- Material docente sobre politicas visuomotoras: el ejemplo cubre recoleccion, normalizacion, entrenamiento con AMP y evaluacion en bucle cerrado, con videos de despliegue (`replay.mp4`, `preview.png`).

## Benchmarks y rendimiento

Datos publicados en la model card para este checkpoint:

| Metrica | Valor |
|---|---|
| Exito en recoleccion (128/128) | 100,0 % |
| Fotogramas recolectados | 10.240 |
| Duracion de recoleccion | 268,26 s |
| Epocas de entrenamiento | 160 |
| Perdida inicial -> final | 1,1795 -> 0,0181 |
| Duracion de entrenamiento | 280,84 s |
| Exito en evaluacion en bucle cerrado (16/16) | 100,0 % |
| Elevacion media | +16,53 cm |
| Latencia por lote de 8 entornos | 2,80 ms |

No hay comparacion con MMLU, HumanEval, GSM8K u otros benchmarks de lenguaje; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 749.465 parametros en bfloat16 (aproximadamente 1,5 MB de pesos) mas las activaciones de la CNN y del Transformer, el checkpoint es muy pequeno y cabe holgadamente en cualquier GPU de consumo actual.
- GPU utilizadas para generar y evaluar el checkpoint: AMD Radeon RX 7800 XT bajo Linux con ROCm.
- Compatibilidad con GPU de consumo: si, es viable en GPUs de consumo con al menos unos pocos GB de VRAM; no se han publicado requisitos minimos exactos.
- Opciones de despliegue: el flujo documentado usa `isaac-radeon-bridge` con Isaac Lab v3.1 kitless, Vulkan Ray-Query Path Tracer y PyTorch sobre ROCm. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica.
- Latencia y throughput: 2,80 ms por lote de 8 entornos en la RX 7800 XT durante la evaluacion en bucle cerrado.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia conceptual, la arquitectura corresponde a la familia ACT de Action Chunking Transformer popularizada por LeRobot, pero no se aportan datos de rendimiento de otras politicas para comparar en este repositorio.

## Limitaciones y advertencias

- Modelo de simulacion: entrenado y evaluado en Isaac Lab; no hay evidencia de transferencia a robot fisico (sim-to-real) en la informacion proporcionada.
- Alcance muy limitado: una sola tarea (pick-and-lift de cubo), un solo robot (Franka Panda) y un unico objeto; no se documenta generalizacion a nuevas tareas u objetos.
- Sin entrada de lenguaje ni composicion de tareas: no se puede instruir al modelo mediante texto.
- Entrada visual de baja resolucion (128x128) y sin pose privilegiada del objeto, lo que limita la precision en escenarios con oclusiones o cambios de iluminacion no presentes en el dataset.
- Tamano de evaluacion reducido (16 episodios en poses no vistas), por lo que el 100 % de exito tiene un intervalo de confianza amplio.
- Dependencia de un stack concreto: Isaac Lab v3.1 kitless, path tracer Vulkan y `isaac-radeon-bridge`; no se indica compatibilidad con otros simuladores como MuJoCo o Gazebo.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y avisos de cambios; no hay restricciones adicionales documentadas.
- Numero de descargas y likes muy bajo (53 y 2), por lo que la comunidad y el mantenimiento del repositorio son practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/nekomario28/isaac-radeon-franka-act-demo
- Repositorio del puente Isaac-Radeon: https://github.com/nekomario28/isaac-radeon-bridge
- Video de evaluacion en bucle cerrado: `replay.mp4` (en el repositorio de Hugging Face)
- Imagen de vista previa: `preview.png` (en el repositorio de Hugging Face)
- Ficheros de configuracion y metricas: `config.json`, `stats.json`, `metrics.json` (en el repositorio de Hugging Face)
