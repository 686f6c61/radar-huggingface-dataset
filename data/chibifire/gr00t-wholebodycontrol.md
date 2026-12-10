# chibifire/GR00T-WholeBodyControl

## Resumen

GR00T-WholeBodyControl es un espejo del repositorio de código de NVIDIA para el control de cuerpo completo de robots humanoides. No se trata de un modelo de lenguaje, sino de un paquete de código de entrenamiento, evaluación y despliegue que contiene el controlador Decoupled WBC empleado en GR00T N1.5 y N1.6 (aprendizaje por refuerzo para la parte inferior del cuerpo e cinemática inversa para la superior), la pila de entrenamiento GEAR-SONIC y su motor de inferencia en C++, además de una vista previa de MotionBricks, un modelo generativo latente en tiempo real para control de movimiento.

El repositorio incluye también herramientas de teleoperación por realidad virtual, recogida de datos y planificación cinemática para el robot Unitree G1. Los checkpoints publicados de GEAR-SONIC no residen en este repositorio, sino en el repositorio oficial de NVIDIA en Hugging Face.

Este espejo (publicado por el usuario chibifire) resulta relevante para investigadores en robótica que necesitan acceso rápido al código sin depender de la disponibilidad del repositorio original de GitHub, aunque su valor práctico es limitado sin los pesos asociados y sin la documentación upstream. El tamaño del repositorio es de 2,0 GB y su único formato de artefacto declarado es ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal único: controlador híbrido (RL para tren inferior, IK para tren superior) más pila de entrenamiento GEAR-SONIC y modelo generativo latente MotionBricks |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 (código); los pesos upstream llevan además la NVIDIA Open Model License |
| Formato de pesos | ONNX (tag del repo); los checkpoints reales están en nvidia/GEAR-SONIC |

## Arquitectura y entrenamiento

El componente central es el controlador Decoupled WBC, una arquitectura desacoplada en la que la parte inferior del cuerpo se controla mediante aprendizaje por refuerzo y la superior mediante cinemática inversa. Esta separación permite entrenar políticas de locomoción robustas sin tener que modelar conjuntamente la manipulación, y es la base del control de cuerpo completo en GR00T N1.5 y N1.6.

La pila GEAR-SONIC aporta el entrenamiento y la inferencia en C++ de las políticas resultantes, mientras que MotionBricks es un modelo generativo latente orientado a control de movimiento en tiempo real. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO, ya que no aplica a un repositorio de código de robótica; la información sobre el entrenamiento de las políticas está en el whitepaper de GEAR-SONIC (arXiv 2511.07820).

## Capacidades

- Control de cuerpo completo de robots humanoides: locomoción (RL) y manipulación (IK) coordinadas.
- Entrenamiento de políticas con la pila GEAR-SONIC.
- Inferencia en C++ de los controladores entrenados.
- Simulación en MuJoCo para evaluación de políticas.
- Teleoperación por realidad virtual del robot Unitree G1.
- Recogida de datos y planificación cinemática para Unitree G1.
- Vista previa de MotionBricks para generación de movimiento en tiempo real.
- No incluye generación de texto, visión, tool calling ni capacidades de agente conversacional.

## Casos de uso

- Investigación en locomoción de humanoides: entrenar políticas RL para el tren inferior con GEAR-SONIC y evaluarlas en MuJoCo antes de transferirlas al robot físico.
- Manipulación con cinemática inversa: usar el controlador IK del tren superior para tareas de alcance y agarre coordinadas con la locomoción.
- Teleoperación de Unitree G1: recoger demostraciones mediante VR para alimentar pipelines de aprendizaje por imitación.
- Despliegue en robot real: compilar la pila de inferencia C++ y ejecutar el controlador Decoupled WBC en el hardware de a bordo.
- Replicación de resultados de GR00T N1.5/N1.6: reproducir el stack de control publicado por NVIDIA para comparar políticas propias.
- Prototipado de control generativo de movimiento: explorar MotionBricks para generar trayectorias en tiempo real en entornos simulados.
- Docencia y experimentación: disponer de un espejo local del código para cursos de robótica sin depender de la conectividad al repositorio upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio contiene código y artefactos ONNX, no un modelo de lenguaje con requisitos de VRAM documentados.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento de políticas RL y la simulación MuJoCo suelen requerir GPU dedicada, pero no se especifica modelo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia en C++ incluida en el repositorio, simulación MuJoCo, scripts de entorno por caso de uso (`check_environment.py`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-WholeBodyControl (este repo) | Código de control de humanoides | no disponible | no aplica | Apache 2.0 | Espejo en HF, 7 descargas |
| nvidia/GEAR-SONIC | Checkpoints de políticas | no disponible | no aplica | NVIDIA Open Model License | Repo oficial de NVIDIA en HF |
| NVlabs/GR00T-WholeBodyControl | Código upstream | no disponible | no aplica | Apache 2.0 | GitHub oficial |

La comparativa relevante es frente al repositorio upstream y al repositorio de checkpoints, ya que no existen alternativas de la misma categoría con datos públicos comparables en la información disponible.

## Limitaciones y advertencias

- Es un espejo de código, no un modelo entrenado: no contiene los pesos de GEAR-SONIC, que hay que descargar de nvidia/GEAR-SONIC.
- Sin mantenimiento garantizado: al ser un mirror de un tercero, puede quedar desincronizado respecto al repositorio upstream de NVlabs.
- Solo 7 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.
- Orientado exclusivamente al robot Unitree G1 y a la simulación MuJoCo; no es portable a otras plataformas sin adaptación.
- La licencia Apache 2.0 cubre el código, pero los pesos upstream están sujetos además a la NVIDIA Open Model License, con posibles restricciones adicionales para uso comercial.
- No dispone de model card con métricas de rendimiento, sesgos ni evaluación de robustez; cualquier uso en producción requiere validación propia.
- El pipeline no está definido en Hugging Face y los idiomas no aplican, lo que puede confundir a herramientas que esperen un modelo estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chibifire/GR00T-WholeBodyControl
- Código upstream en GitHub: https://github.com/NVlabs/GR00T-WholeBodyControl
- Documentación: https://nvlabs.github.io/GR00T-WholeBodyControl/
- Checkpoints GEAR-SONIC: https://huggingface.co/nvidia/GEAR-SONIC
- Whitepaper GEAR-SONIC: https://nvlabs.github.io/GEAR-SONIC/
- arXiv GEAR-SONIC: arXiv 2511.07820
- Página del proyecto MotionBricks: https://nvlabs.github.io/motionbricks/
- Licencia del código: https://github.com/NVlabs/GR00T-WholeBodyControl/blob/HEAD/LICENSE
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
