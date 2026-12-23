# cagataydev/microduck-sock-body-range

## Resumen

Range es una política de control para robótica simulada, publicada por el usuario cagataydev dentro del ecosistema MicroDuck, que resuelve la tarea de recogida de un calcetín ("full-body sock pickup") con un robot tipo pato de 15 articulaciones. El modelo se distribuye en formato ONNX y se ejecuta en el simulador MuJoCo mediante la librería microduck; procesa observaciones de 65 valores a 50 Hz (lecturas de IMU, ángulos y velocidades articulares y acciones previas) y devuelve 15 offsets en radianes respecto a la pose de reposo.

Su relevancia es acotada: se trata de un artefacto de investigación y demostración, no de un modelo de propósito general. La model card advierte explícitamente que es solo para simulación y que no debe ejecutarse en un pato físico. El controlador adapta las redes Pollen Robotics Ground Pick y VelStand, y asume un objetivo centrado sin cámara ni localización de calcetines sueltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (adaptación de las redes Pollen Robotics Ground Pick y VelStand); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado a ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en los metadatos; los componentes adaptados de Pollen Robotics se publican bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |

Datos adicionales relevantes: entrada de 65 valores a 50 Hz, salida de 15 offsets articulares en radianes, 15 articulaciones controladas (patas, cuello, cabeza y mandíbula), simulador MuJoCo, librería microduck, pipeline robotics.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, número de parámetros ni función de activación). Sí se indica que el controlador adapta las redes Pollen Robotics Ground Pick y VelStand, y que la geometría de Pollen Robotics (repositorio microduck_rl) fue adaptada para la grabación bajo licencia CC BY-NC-SA 4.0. Los objetos impresos proceden de MicroDuck Objects y todas las grabaciones son sintéticas.

El bucle de control opera a 50 Hz: el modelo recibe lecturas de IMU, ángulos articulares, velocidades y acciones previas, y emite 15 offsets respecto a la pose de reposo. Ambos tensores de estado se inicializan a cero, y el simulador parte de un controlador de bipedestación ya estabilizado; un arranque en frío con acciones previas a cero suprime el alcance. La estimación de pose es fija y centrada en las correcciones lateral y de alcance, y el objetivo es una tira articulada de 60 mm recortada sobre la pista impresa. No se especifican datos de entrenamiento, número de tokens ni uso de RLHF o DPO (no aplica a una política de control).

## Capacidades

- Control de 15 articulaciones de forma coordinada: ambas patas, cuello, cabeza y mandíbula.
- Ejecución de una secuencia de recogida de un objeto (tira de 60 mm) con alcance, agarre y retorno a postura estable.
- Procesamiento de observaciones multisensoriales simuladas: IMU, ángulos y velocidades articulares y acciones previas.
- Control en bucle cerrado a 50 Hz con salida de offsets articulares en radianes.
- Retorno estable verificado en 9/9 inicios en las tres geometrías de contacto probadas.
- No dispone de visión, cámara ni localización de objetos sueltos; asume un objetivo centrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Evaluación de políticas de manipulación en simulación: usar el Space de Hugging Face para cambiar la pose y la semilla y lanzar una simulación en bucle cerrado nueva, comparando el comportamiento del controlador frente a otras políticas del reto MicroDuck.
- Reproducción offline de resultados: descomprimir el kit, instalar NumPy y ONNX Runtime y ejecutar `python verify.py` para comprobar los 270 fotogramas de acción frente a las observaciones guardadas de la simulación.
- Investigación en control de cuerpo completo: servir como referencia para estudiar la coordinación de patas, cuello y mandíbula en tareas de alcance y agarre con un robot de 15 articulaciones.
- Desarrollo de controladores derivados: partir de la adaptación de las redes Ground Pick y VelStand como base para experimentar con nuevas políticas de recogida en el simulador MuJoCo.
- Docencia y demostración de robótica simulada: ilustrar el ciclo completo de una política (observación, acción, verificación de contacto y retorno estable) con un caso reproducible y grabaciones sintéticas.
- Validación de pipelines de exportación ONNX: comprobar la integridad de los pesos exportados y de la interfaz de entrada/salida (65 valores de entrada, 15 offsets de salida) antes de integrarlos en un entorno de simulación propio.

## Benchmarks y rendimiento

Resultados de los tests publicados en la model card. Cada conjunto de nueve inicios por mandíbula incluye una pose fija a 65 mm (semilla 1015108) y ocho colocaciones aleatorias cercanas al centro (semillas 5520000–5520007). Todos los tests usan los pesos exportados; el inicio de desarrollo queda excluido.

| Geometria de contacto | Sostenes verificados | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Split pads | 7/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un sostén verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y una revisión de colisiones y liner sobre 67 mallas. El ciclo completo comprueba además la liberación, los contactos, la postura y la entrega en bipedestación de dos segundos. La cesta es decorado en esta prueba. La model card señala que el clip tocó el cuerpo durante el alcance ilustrado y que el levantamiento medido no superó la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo se ejecuta como política ONNX de entrada pequeña (65 valores), por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponibles; no se especifican requisitos de aceleración.
- Ejecución en GPU de consumo: no se indica; por el tamaño del artefacto y la frecuencia de control (50 Hz) es previsible que pueda ejecutarse en CPU, aunque no está confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime con NumPy para inferencia offline (`verify.py`), y el Space de Hugging Face para simulación en bucle cerrado con MuJoCo.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz, es decir, 20 ms por paso de control.

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Range (este modelo) | Política de control ONNX para MuJoCo | 15 | 65 valores a 50 Hz | no disponible (componentes CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| Pollen Robotics Ground Pick | Política de control adaptada como base | no disponible | no disponible | CC BY-NC-SA 4.0 (geometría) | Repositorio microduck_rl |
| Pollen Robotics VelStand | Política de control adaptada como base | no disponible | no disponible | CC BY-NC-SA 4.0 (geometría) | Repositorio microduck_rl |

No se dispone de datos de rendimiento de las políticas base para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no debe ejecutarse en un pato físico.
- Sin visión ni localización: asume un objetivo centrado y no dispone de cámara ni de localización de calcetines sueltos.
- Estimación de pose fija y centrada en las correcciones lateral y de alcance, lo que limita la generalización a colocaciones descentradas.
- Rendimiento de agarre bajo: 0/9 sostenes verificados con CAD detallado y con Dashboard, y 0/9 ciclos completos en las tres geometrías; solo Split pads alcanza 7/9 sostenes.
- La verificación con entradas grabadas no prueba la física ni certifica un agarre físico.
- Arranque en frío con acciones previas a cero suprime el alcance; requiere partir de un controlador de bipedestación estabilizado.
- Licencia no disponible en los metadatos; los componentes adaptados de Pollen Robotics están bajo CC BY-NC-SA 4.0, que restringe el uso comercial.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no aplican o no disponibles (no es un modelo de lenguaje).
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB; ecosistema muy específico (librería microduck) con soporte limitado fuera de ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-range
- Space de simulación: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=range
- Kit de simulación (range.zip): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/range.zip?download=true
- Resultados (results.json): https://huggingface.co/cagataydev/microduck-sock-body-range/resolve/main/results.json
- Manifiesto (manifest.json): https://huggingface.co/cagataydev/microduck-sock-body-range/resolve/main/manifest.json
- Vídeo de demostración (pickup.mp4): https://huggingface.co/cagataydev/microduck-sock-body-range/resolve/main/pickup.mp4
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría Pollen Robotics (microduck_rl): https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
