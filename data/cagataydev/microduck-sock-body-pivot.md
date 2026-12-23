# cagataydev/microduck-sock-body-pivot

## Resumen

Pivot es una política de control para robótica simulada, publicada por el usuario cagataydev dentro del proyecto MicroDuck. Se trata de un controlador de 15 articulaciones que coordina ambas patas, el cuello, la cabeza y la mandíbula de un robot tipo pato para realizar una tarea de recogida de un objeto (una tira articulada de 60 mm) desde el suelo. El modelo se distribuye en formato ONNX y está pensado para ejecutarse en simulaciones con MuJoCo, no en hardware físico.

La política procesa 65 valores de entrada a 50 Hz (lecturas de IMU, ángulos articulares, velocidades y acciones previas) y devuelve 15 desplazamientos en radianes respecto a la pose de reposo. Adapta las redes Pollen Robotics Ground Pick y VelStand, y su relevancia radica en que documenta de forma transparente los resultados de verificación en simulación, incluyendo los fallos de agarre en geometrías CAD detalladas.

No se trata de un modelo de lenguaje ni de un modelo fundacional: es un controlador específico para una tarea robótica concreta, con alcance limitado y sin capacidades de percepción visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (adaptación de Pollen Robotics Ground Pick y VelStand); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 valores a 50 Hz |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible en la ficha de Hugging Face; la geometría adaptada de Pollen Robotics se distribuye bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que Pivot adapta las redes Pollen Robotics Ground Pick y VelStand, implementadas como políticas de control para robótica. El controlador opera en bucle cerrado a 50 Hz con 65 entradas (IMU, ángulos articulares, velocidades y acciones previas) y produce 15 offsets en radianes desde la pose de reposo. La política incorpora retroalimentación de error de mandíbula y de velocidad del tronco, y parte de una pose base de agachado y elevación.

No se dispone de datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o episodios, ni sobre si se emplearon técnicas de RL, imitación o ajuste fino. La model card menciona que todos los registros son sintéticos y que el simulador parte de un controlador de pie estable; un arranque en frío con acciones previas a cero suprime el alcance. La geometría de Pollen Robotics fue adaptada para la grabación bajo licencia CC BY-NC-SA 4.0.

## Capacidades

- Control de 15 articulaciones que coordinan ambas patas, cuello, cabeza y mandíbula.
- Ejecución de una tarea de recogida de una tira articulada de 60 mm situada en un carril impreso.
- Procesamiento de observaciones a 50 Hz con 65 valores de entrada (IMU, ángulos, velocidades y acciones previas).
- Generación de 15 desplazamientos en radianes respecto a la pose de reposo.
- Retroalimentación de error de mandíbula y de velocidad del tronco.
- Ejecución en simulación MuJoCo mediante ONNX Runtime.
- Verificación offline de 270 fotogramas de acción frente a observaciones guardadas mediante `verify.py`.
- No dispone de cámara ni de localización de objetos; asume un objetivo centrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de manipulación en simulación: Pivot permite reproducir en MuJoCo una tarea de recogida con 15 articulaciones y medir métricas de contacto, agarre y retorno estable antes de transferir ideas a un controlador físico.
- Investigación en control de cuerpo completo: el controlador coordina patas, cuello, cabeza y mandíbula, por lo que sirve como base para estudiar el acoplamiento entre locomoción y manipulación en robots con morfología tipo pato.
- Benchmarking de geometrías de contacto: la model card compara resultados con geometría CAD detallada, almohadillas divididas y dashboard, lo que permite usar Pivot para evaluar cómo afecta la representación geométrica al éxito de agarre.
- Docencia y divulgación en robótica: el kit incluye un Space interactivo para cambiar pose y semilla y ejecutar una simulación en bucle cerrado, útil para demostrar conceptos de control reactivo y verificación.
- Validación de pipelines de inferencia ONNX: el script `verify.py` comprueba 270 fotogramas de acción frente a observaciones guardadas, lo que permite integrar Pivot en pruebas de regresión de despliegue ONNX Runtime.
- Análisis de fallos de agarre: los resultados documentados (0/9 en CAD detallado, 6/9 en almohadillas divididas, 0/9 en dashboard para ciclos completos) permiten estudiar condiciones de contacto y revisión de colisiones en 67 mallas.
- Prototipado de tareas de recogida con objetivo centrado: aunque no localiza objetos, sirve para validar la fase de alcance y elevación cuando la posición del objetivo está fijada.

## Benchmarks y rendimiento

Resultados de verificación publicados en la model card (nueve arranques por mandíbula, incluyendo una pose fija a 65 mm con semilla 1015108 y ocho colocaciones aleatorias cerca del centro con semillas 5520000–5520007; todos con los pesos exportados):

| Geometria de contacto | Soportes verificados | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Almohadillas divididas | 6/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un soporte verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y revisión de colisiones y liner en 67 mallas. El ciclo completo comprueba además liberación, contactos, postura y entrega de pie de dos segundos. La cesta es decorado en esta prueba. La model card indica que el clip tocó el cuerpo durante el alcance ilustrado y que la elevación medida falló la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo se ejecuta en ONNX Runtime sobre CPU o GPU, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible; al ser un controlador pequeño en ONNX, es probable que cualquier CPU moderna o GPU consumer sea suficiente, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado explícitamente; el formato ONNX y el tamaño del repositorio sugieren que sí, pero no se aporta evidencia.
- Opciones de despliegue: ONNX Runtime (inferencia offline con `verify.py`), simulación MuJoCo y el Space de Hugging Face para ejecución interactiva en bucle cerrado.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz en simulación, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pivot (cagataydev/microduck-sock-body-pivot) | no disponible | 65 valores a 50 Hz | 0/9 CAD, 6/9 almohadillas, 0/9 dashboard en soportes; 9/9 retornos estables | no disponible (geometría adaptada CC BY-NC-SA 4.0) | Hugging Face, ONNX, Space |
| Pollen Robotics Ground Pick | no disponible | no disponible | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |
| Pollen Robotics VelStand | no disponible | no disponible | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |

No se dispone de datos comparativos adicionales sobre parámetros, contexto o rendimiento de las políticas de referencia.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no debe ejecutarse en un pato físico.
- Sin percepción visual: no tiene cámara ni localización de calcetines sueltos; asume un objetivo centrado.
- Resultados de agarre limitados: 0/9 soportes verificados en CAD detallado y dashboard, y 0/9 ciclos completos en las tres geometrías.
- El clip ilustrado tocó el cuerpo durante el alcance y la elevación medida falló la comprobación de contacto.
- La verificación con entradas grabadas no prueba la física ni certifica un agarre físico.
- Un arranque en frío con acciones previas a cero suprime el alcance; el simulador debe partir de un controlador de pie estable.
- Licencia no disponible en la ficha de Hugging Face; la geometría adaptada de Pollen Robotics está bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de la geometría.
- Todos los registros son sintéticos.
- No hay datos de sesgos, alucinación ni multilingüismo porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-pivot
- Space de ejecución: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=pivot
- Kit de simulación (descarga): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/pivot.zip?download=true
- Resultados: https://huggingface.co/cagataydev/microduck-sock-body-pivot/resolve/main/results.json
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-body-pivot/resolve/main/manifest.json
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-sock-body-pivot/resolve/main/pickup.mp4
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
