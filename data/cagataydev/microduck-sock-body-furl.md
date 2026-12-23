# cagataydev/microduck-sock-body-furl

## Resumen

Furl es una política de control robótico de cuerpo completo para el robot simulado MicroDuck, publicada por el usuario cagataydev en Hugging Face. El modelo implementa una tarea concreta de manipulación: la recogida de una tira de calcetín articulada de 60 mm situada en una pista impresa, coordinando 15 articulaciones (ambas patas, cuello, cabeza y mandíbula) en un entorno de simulación MuJoCo.

La política se distribuye en formato ONNX dentro de un kit de simulación y se ejecuta a 50 Hz, procesando 65 valores de entrada que incluyen lecturas de IMU, ángulos articulares, velocidades y acciones previas, y devolviendo 15 desplazamientos en radianes respecto a la pose de reposo. Está adaptada de las redes Pollen Robotics Ground Pick y VelStand.

Su relevancia es acotada: no es un modelo de lenguaje ni de propósito general, sino un controlador específico de robótica simulación-solo, con resultados de verificación publicados que muestran un rendimiento limitado (0/9 ciclos completos en geometría CAD detallada y 6/9 agarres verificados solo con almohadillas divididas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal (red adaptada de Pollen Robotics Ground Pick y VelStand); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de historial de ángulos articulares, 65 valores de entrada a 50 Hz |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la ficha; la geometría Pollen Robotics adaptada se distribuye bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Furl es una política de control para robótica que procesa 65 valores de observación a 50 Hz: lecturas de IMU, ángulos articulares medidos, velocidades y acciones previas. La salida son 15 offsets en radianes respecto a la pose de reposo, correspondientes a un controlador de 15 articulaciones que mueve ambas patas, cuello, cabeza y mandíbula de forma coordinada. La política utiliza un historial de ángulos articulares medidos para reproducir el alcance tras una señal de carga simulada.

El controlador adapta las redes Pollen Robotics Ground Pick y VelStand, y la geometría de Pollen Robotics se adaptó para la película bajo licencia CC BY-NC-SA 4.0. Los objetos impresos provienen de MicroDuck Objects y todas las grabaciones son sintéticas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el entrenamiento se realiza en simulación MuJoCo. El simulador parte de un controlador de pie asentado, y un arranque en frío con acciones previas a cero suprime el alcance.

## Capacidades

- Control de cuerpo completo de 15 articulaciones (patas, cuello, cabeza y mandíbula) en simulación MuJoCo.
- Ejecución de una tarea específica: recogida de una tira de calcetín articulada de 60 mm en una pista impresa.
- Procesamiento de observaciones a 50 Hz con 65 valores de entrada (IMU, ángulos articulares, velocidades y acciones previas).
- Adaptación del alcance a partir de un historial de ángulos articulares medidos tras una señal de carga simulada.
- Verificación offline de 420 fotogramas de acción frente a observaciones de simulación guardadas mediante `verify.py`.
- No dispone de cámara ni de localización de calcetines sueltos; asume un objetivo centrado.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Investigación en control robótico simulado: Furl sirve como política de referencia para estudiar coordinación de cuerpo completo en tareas de alcance y agarre dentro de MuJoCo, con observaciones de IMU y articulaciones a 50 Hz.
- Evaluación de pipelines de simulación: el kit incluye `verify.py`, que comprueba los 420 fotogramas de acción contra observaciones guardadas, útil para validar la reproducibilidad de entornos de simulación antes de entrenar nuevas políticas.
- Benchmark de agarre en robótica: los resultados publicados (0/9, 6/9 y 0/9 agarres verificados según geometría de contacto) permiten comparar políticas de recogida bajo criterios de contacto, holgura y retorno estable.
- Desarrollo de controladores derivados: al adaptar las redes Ground Pick y VelStand, Furl puede servir de base para experimentar con variantes de control de cuerpo completo en el robot MicroDuck simulado.
- Docencia en robótica y aprendizaje por refuerzo: el modelo y su kit de simulación permiten ilustrar el ciclo observación-acción a 50 Hz, el papel del historial de estados y los requisitos de arranque asentado.
- Validación de entornos de contacto: las pruebas con geometría CAD detallada, almohadillas divididas y dashboard permiten estudiar cómo la geometría de colisión afecta al éxito de agarre en simulación.

## Benchmarks y rendimiento

Resultados de las pruebas publicadas en la model card (nueve arranques por mandíbula: pose fija a 65 mm con semilla 1015108 y ocho colocaciones aleatorizadas cerca del centro con semillas 5520000–5520007; todos con los pesos exportados; el arranque de desarrollo queda excluido):

| Geometria de contacto | Agarre verificado | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Almohadillas divididas | 6/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un agarre verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras soportando carga y una revisión de colisiones y liner en 67 mallas. El ciclo completo comprueba además la liberación, los contactos, la postura y la entrega de pie de dos segundos. La cesta es decorado para esta prueba. En la animación ilustrada, el clip tocó el cuerpo durante el alcance y la elevación medida no superó la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo se ejecuta en ONNX Runtime sobre CPU.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en cualquier equipo capaz de ejecutar MuJoCo y ONNX Runtime (CPU incluida), dado el reducido tamaño del controlador.
- Opciones de despliegue: ONNX Runtime con NumPy para inferencia offline mediante `verify.py`; simulación cerrada en el Space de Hugging Face; simulación local con MuJoCo según el comando del `manifest.json`.
- Latencia y throughput: no disponibles; la política opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Entorno | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Furl (cagataydev/microduck-sock-body-furl) | Política de control ONNX | 15 | MuJoCo (simulación) | no disponible (geometría adaptada CC BY-NC-SA 4.0) | Hugging Face |
| Pollen Robotics Ground Pick | Política de control adaptada | no disponible | MicroDuck RL | no disponible | Hugging Face (pollen-robotics/microduck-policies) |
| Pollen Robotics VelStand | Política de control adaptada | no disponible | MicroDuck RL | no disponible | Hugging Face (pollen-robotics/microduck-policies) |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Simulación solo: la model card advierte explícitamente de no ejecutar el modelo en un pato físico.
- Rendimiento limitado: 0/9 ciclos completos en las tres geometrías de contacto y 0/9 agarres verificados en CAD detallado y dashboard; solo 6/9 con almohadillas divididas.
- Sin percepción visual: no dispone de cámara ni de localización de calcetines sueltos; asume un objetivo centrado.
- Arranque en frío: con acciones previas a cero el alcance se suprime; el simulador debe partir de un controlador de pie asentado.
- La verificación con entradas grabadas no prueba la física ni certifica un agarre físico.
- Restricciones de licencia: la licencia del modelo no está disponible; la geometría Pollen Robotics adaptada es CC BY-NC-SA 4.0 (no comercial, compartir igual).
- Sesgos conocidos y riesgo de alucinación: no aplica (no es un modelo de lenguaje); no se documentan sesgos en la información disponible.
- Alcance muy restringido: tarea única (recogida de tira de calcetín de 60 mm) y sin capacidades multilingües ni de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-furl
- Space de simulación: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=furl
- Kit de simulación (ZIP): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/furl.zip?download=true
- Resultados (results.json): https://huggingface.co/cagataydev/microduck-sock-body-furl/resolve/main/results.json
- Manifiesto (manifest.json): https://huggingface.co/cagataydev/microduck-sock-body-furl/resolve/main/manifest.json
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría Pollen Robotics (GitHub): https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
