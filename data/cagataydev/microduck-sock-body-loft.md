# cagataydev/microduck-sock-body-loft

## Resumen

Loft es una política de control robótico para el robot simulado MicroDuck, publicada por el usuario cagataydev bajo el identificador `cagataydev/microduck-sock-body-loft`. Implementa una tarea de recogida de un calcetín ("full-body sock pickup") en la que un controlador de 15 articulaciones coordina ambas patas, el cuello, la cabeza y la mandíbula. El modelo se distribuye como grafo ONNX para inferencia en bucle cerrado dentro del simulador MuJoCo, con una frecuencia de control de 50 Hz.

La política recibe 65 valores de observación (lecturas de IMU, ángulos articulares, velocidades y acciones previas) y devuelve 15 desplazamientos en radianes respecto a la pose de reposo. Está adaptada de las redes Ground Pick y VelStand de Pollen Robotics. El propio autor advierte que el modelo es solo para simulación y que no debe ejecutarse en un pato físico.

Su relevancia es limitada: se trata de un artefacto de investigación y demostración con cero descargas y cero "likes" en el momento de la consulta, sin licencia declarada y con resultados de éxito parciales (0/9 ciclos completos verificados en geometría CAD detallada y 6/9 agarres verificados con almohadillas divididas). Es útil como ejemplo reproducible de un pipeline de simulación a inferencia ONNX, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (adaptación de Ground Pick y VelStand de Pollen Robotics); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 65 valores a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la model card; la geometría de Pollen Robotics adaptada se distribuye bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red: solo indica que el controlador adapta las redes Ground Pick y VelStand de Pollen Robotics y que se exporta a ONNX para su ejecución con ONNX Runtime. La interfaz es de política reactiva en bucle cerrado: 65 entradas a 50 Hz (IMU, ángulos articulares, velocidades y acciones previas) y 15 salidas en radianes como offset respecto a la pose home. Ambos tensores de estado se inicializan a cero, y el autor advierte que un arranque en frío con acciones previas a cero suprime el alcance.

No se especifican en la información disponible el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se empleó RL, imitación, RLHF o DPO. Sí se indica que el controlador ajusta la trayectoria de pitch y de cuello durante la elevación, y que la política asume un objetivo centrado, sin cámara ni localización de calcetines sueltos. El kit incluye `verify.py`, que comprueba los 270 fotogramas de acción frente a las observaciones guardadas de la simulación, y `replay.json`, que incluye los dos segundos posteriores al handover.

## Capacidades

- Control de 15 articulaciones coordinadas: ambas patas, cuello, cabeza y mandíbula.
- Ajuste de la trayectoria de pitch y de cuello durante la fase de elevación.
- Inferencia en bucle cerrado a 50 Hz con observaciones de IMU, ángulos y velocidades articulares.
- Ejecución offline mediante ONNX Runtime y NumPy, verificable con `verify.py`.
- Ejecución interactiva en el Space de Hugging Face, con cambio de pose y semilla.
- No dispone de visión ni de localización de objetos: asume el objetivo centrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de simulación: el kit permite reejecutar los 270 fotogramas de acción y compararlos con las observaciones guardadas mediante `verify.py`, lo que sirve para validar pipelines de exportación a ONNX antes de entrenar políticas propias.
- Evaluación de controladores de cuerpo completo en MuJoCo: permite medir tasas de agarre verificado y retorno estable con distintos conjuntos de geometría de contacto (CAD detallado, almohadillas divididas, dashboard) usando las nueve semillas documentadas.
- Docencia y demostración de robótica sim2sim: el Space público permite cambiar pose y semilla y observar el comportamiento de la política sin infraestructura local, útil para ilustrar conceptos de control reactivo con observaciones parciales.
- Base para transferencia a otras tareas de manipulación: al estar adaptada de Ground Pick y VelStand, la estructura de observación (65 valores) y acción (15 offsets) puede reutilizarse como plantilla para nuevas tareas de recogida con el mismo robot.
- Validación de pipelines de inferencia ONNX a 50 Hz: el modelo sirve como banco de pruebas para medir latencia y sincronización de un bucle de control en tiempo real con ONNX Runtime.
- Análisis de fallos de contacto: los resultados publicados (0/9 ciclos completos en CAD detallado, 6/9 agarres verificados en almohadillas divididas) permiten estudiar la sensibilidad de la política a la geometría de contacto y a la revisión de colisiones entre 67 mallas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (nueve arranques por mandíbula: pose fija a 65 mm con semilla 1015108 y ocho colocaciones aleatorias cerca del centro con semillas 5520000–5520007; todos con los pesos exportados; el arranque de desarrollo queda excluido):

| Geometria de contacto | Agarre verificado | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Almohadillas divididas | 6/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Definiciones declaradas por el autor: un agarre verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y una revisión de colisiones y liner sobre 67 mallas. El ciclo completo comprueba además la liberación, los contactos, la postura y el handover de dos segundos de pie. La cesta es decorado en esta prueba. El autor señala que en el alcance ilustrado el clip tocó el cuerpo y que la elevación medida falló la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB y el modelo se ejecuta como política ONNX de tamaño reducido, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; al ser una política de 65 entradas y 15 salidas a 50 Hz, no requiere GPU dedicada.
- GPU de consumo: no aplica como requisito; cualquier CPU moderna con ONNX Runtime debería ser suficiente para el bucle de control.
- Opciones de despliegue: ONNX Runtime con NumPy para inferencia offline (`python verify.py`); MuJoCo como simulador; Space de Hugging Face para ejecución interactiva.
- Latencia y throughput: no disponibles de forma explícita; la cadencia de control declarada es de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-sock-body-loft (Loft) | Política robótica ONNX para MuJoCo | no disponible | 65 valores a 50 Hz | 0/9 ciclos completos; 6/9 agarres en almohadillas divididas | no disponible (geometría adaptada CC BY-NC-SA 4.0) | Hugging Face, 0 descargas |
| Pollen Robotics MicroDuck policies (Ground Pick, VelStand) | Políticas robóticas de referencia | no disponible | no disponible | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |
| MicroDuck Objects | Objetos impresos para el robot | no aplica | no aplica | no aplica | no disponible | Repositorio del proyecto |

No se dispone de datos comparativos de rendimiento entre Loft y las políticas originales de Pollen Robotics en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no debe ejecutarse en un pato físico.
- Sin percepción visual: la política no tiene cámara ni localización de calcetines sueltos y asume el objetivo centrado.
- Arranque en frío: con acciones previas a cero la política suprime el alcance; el simulador debe partir de un controlador de pie asentado.
- Cero ciclos completos verificados en las tres geometrías de contacto probadas (0/9 en todas), pese a lograr retornos estables 9/9.
- El agarre verificado depende de la geometría de contacto: 6/9 con almohadillas divididas frente a 0/9 con CAD detallado y dashboard.
- La verificación con entradas grabadas no prueba la física ni certifica un agarre físico.
- Licencia no declarada para el modelo; la geometría adaptada de Pollen Robotics está bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de los derivados.
- Repositorio sin descargas ni "likes" y con tamaño de 0.0 GB, lo que sugiere un artefacto de demostración sin validación externa.
- Todos los registros son sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-loft
- Space de demostración: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=loft
- Kit de simulación (ZIP): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/loft.zip?download=true
- Resultados (results.json): https://huggingface.co/cagataydev/microduck-sock-body-loft/resolve/main/results.json
- Manifiesto (manifest.json): https://huggingface.co/cagataydev/microduck-sock-body-loft/resolve/main/manifest.json
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-sock-body-loft/resolve/main/pickup.mp4
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría MicroDuck RL (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
