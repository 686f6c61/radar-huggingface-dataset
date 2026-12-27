# cagataydev/microduck-sock-pick

## Resumen

MicroDuck Sock Pick es una política de control robótico (no un modelo de lenguaje) publicada por el usuario cagataydev en Hugging Face, consistente en un ajuste fino del modelo base pollen-robotics/microduck-object-grasp-v3. El modelo controla el robot bípedo de bajo coste MicroDuck de Pollen Robotics para que se agache, muerda un calcetín y se levante con él; si el pico sube vacío, detecta el fallo y reintenta. Resuelve el problema de la manipulación de tejidos deformables (cloth manipulation) en robótica de bajo coste mediante una política entrenada en simulación y transferida a hardware real.

Técnicamente es una política de aprendizaje por refuerzo exportada a ONNX, con observación de 65 dimensiones y salida de 15 acciones (desplazamientos articulares en radianes) a 50 Hz. Se entrenó con PPO sobre 4.096 robots simulados en MuJoCo Warp y se validó en MuJoCo estándar. Es relevante porque demuestra sim-to-real para una tarea de agarre de tejidos sin percepción visual: la política no ve el calcetín y muerde siempre en el mismo punto, a unos 5,5 cm delante de los dedos.

El repositorio ocupa 0,0 GB y registra 122 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) exportada a ONNX; arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; política de control con observación de 65 dimensiones y salida de 15 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de la model card; no aplica como modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

Se trata de una política de control entrenada mediante aprendizaje por refuerzo con el algoritmo PPO sobre 4.096 instancias del robot MicroDuck simuladas en MuJoCo Warp, y evaluada posteriormente en MuJoCo estándar. La política consume un vector de observación de 65 componentes: velocidad angular del cuerpo (índices 0-2), dirección de la gravedad en el marco del cuerpo (3-5), posiciones articulares relativas a la pose de pie (6-20), velocidades articulares (21-35), la salida anterior (36-50), la posición objetivo de mordida (51-53, fijada en 0,09 m delante del centro del cuerpo), diez componentes sin uso (54-63) y un comando de boca sin uso con valor de cerrado (-0,0873) en el índice 64. La salida son 15 desplazamientos articulares en radianes respecto a la pose de pie, ejecutados a 50 Hz. La pose de pie y el orden de las articulaciones están incluidos en los metadatos del archivo ONNX.

La política se ajustó a partir de pollen-robotics/microduck-object-grasp-v3 y no depende de percepción visual: siempre muerde en el mismo punto, aproximadamente 5,5 cm delante de los dedos. Las versiones anteriores están etiquetadas de v1 a v5; esta es la v6, preparada para la próxima validación en el robot físico. El código de entrenamiento y los modelos 3D del robot son de Pollen Robotics, con los modelos 3D del vídeo bajo CC BY-NC-SA 4.0.

## Capacidades

- Manipulación de tejidos deformables: agacharse, morder un calcetín y levantarse sosteniéndolo.
- Detección implícita de fallo: si el pico sube vacío, la política reintenta la maniobra.
- Generalización en simulación: 92% de éxito sobre 5.120 intentos con un calcetín no visto durante el entrenamiento.
- Control en bucle cerrado a 50 Hz con observaciones de estado propio (velocidades, gravedad, articulaciones) sin visión.
- Exportación a ONNX para inferencia con onnxruntime.
- Integración con el ecosistema Quack (Find moves → Hub search → cargar la política → ejecutar sock-pick).
- Capacidades de lenguaje, tool calling, agentes, visión o audio: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Demostración de sim-to-real en robótica de bajo coste: validar en hardware MicroDuck real una política entrenada íntegramente en MuJoCo Warp, comparando el 92% simulado con el resultado físico (2 de 9 en versiones anteriores).
- Investigación en manipulación de tejidos deformables: usar sock-pick como política base o de referencia para experimentos de agarre de tela sin percepción visual.
- Aprendizaje por refuerzo y currículum de entrenamiento: reutilizar el código de entrenamiento y el entorno de simulación de Pollen Robotics para entrenar políticas con PPO sobre 4.096 robots paralelos.
- Pipeline de evaluación automática: insertar policy.onnx en un banco de pruebas en MuJoCo para medir tasas de éxito y caídas de forma reproducible (5.120 intentos en simulación).
- Educación y divulgación en robótica: el flujo en Quack (cargar la política desde el Hub y ejecutar sock-pick en 8 segundos) permite mostrar refuerzo y sim-to-real con un robot de escritorio.
- Prototipado de tareas domésticas concretas: recogida de calcetines u otras prendas pequeñas como paso inicial hacia tareas de orden en el hogar con robots asequibles.
- Integración como política de referencia en pipelines de onnxruntime: la API de una sola llamada (observación de 65 valores float32 → 15 acciones) facilita su uso en bucle de control a 50 Hz.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Simulacion (MuJoCo) | Calcetin sostenido en el 92% de 5.120 intentos, sin caidas |
| Robot real | Versiones anteriores: 2 de 9 intentos; la v6 esta pendiente de evaluacion |
| Generalizacion | Calcetin no visto en entrenamiento, evaluado en simulacion |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a una politica de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 0,0 GB y la política se exporta a ONNX de pequeño tamaño, pero no se publican el número de parámetros ni el tamaño del archivo.
- GPU recomendadas: no se especifican; al ser una política de control de baja dimensión (observación 65, salida 15) puede ejecutarse en CPU con onnxruntime, según el ejemplo de la model card.
- GPU de consumo: no disponible de forma explícita; por el tamaño del repositorio y la arquitectura de la tarea, es compatible con hardware modesto, incluido el propio robot MicroDuck.
- Opciones de despliegue: onnxruntime (ejemplo oficial con huggingface_hub), flujo de Quack (Find moves → Hub search → learn → run sock-pick) y simulación en MuJoCo o MuJoCo Warp.
- Latencia y throughput: inferencia a 50 Hz (50 veces por segundo), ejecución de sock-pick en 8 segundos según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Relacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagataydev/microduck-sock-pick | Politica RL para MicroDuck, ONNX | Finetune de microduck-object-grasp-v3 | 92% en 5.120 intentos en simulacion | no disponible | Hugging Face |
| pollen-robotics/microduck-object-grasp-v3 | Politica RL para MicroDuck | Modelo base | no disponible | no disponible | Hugging Face |
| Versiones v1 a v5 de sock-pick | Versiones anteriores | Predecesoras | Robot real: 2 de 9 intentos (en versiones anteriores) | no disponible | Tags v1-v5 en el repo |

No se han identificado en la información disponible otros modelos comparables de manipulación de tejidos para robots bípedos de bajo coste.

## Limitaciones y advertencias

- La política no ve el calcetín: muerde siempre en el mismo punto (0,09 m delante del centro del cuerpo, unos 5,5 cm delante de los dedos). Cualquier variación de posición fuera de la ventana prevista (2 a 5 cm delante de los dedos, con 10 cm de espacio libre alrededor) puede hacer fallar la tarea.
- Riesgo de caída en el robot real: la model card advierte explícitamente de que puede caerse y recomienda cargar la batería y permanecer junto al robot durante la ejecución.
- Desfase sim-to-real: el 92% en simulación no se ha confirmado aún en hardware; las versiones previas consiguieron el calcetín en 2 de 9 intentos en el robot físico y la v6 está pendiente de evaluar.
- Licencia del modelo no disponible: la model card no indica la licencia, por lo que no se puede confirmar el uso comercial. Los modelos 3D del vídeo son CC BY-NC-SA 4.0 (no comercial).
- Idioma: la etiqueta del repositorio es en; no aplica como modelo multilingüe.
- Alto riesgo de alucinación, sesgos de lenguaje y contexto: no aplican, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-pick
- Modelo base: https://huggingface.co/pollen-robotics/microduck-object-grasp-v3
- Repositorio MicroDuck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Quack (cliente del ecosistema): https://github.com/cagataycali/quack-the-microduck
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-sock-pick/resolve/main/media/sock-pick.mp4
