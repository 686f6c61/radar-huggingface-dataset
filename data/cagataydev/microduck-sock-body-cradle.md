# cagataydev/microduck-sock-body-cradle

## Resumen

Cradle es un controlador de politica (policy) para el robot simulado MicroDuck, desarrollado por el usuario cagataydev. Se trata de un modelo de aprendizaje por refuerzo exportado a ONNX que controla 15 articulaciones (patas, cuello, cabeza y mandibula) para realizar una tarea de recogida de un objeto tipo calcetin ("full-body sock pickup") en simulacion MuJoCo. No es un modelo de lenguaje: es una politica de control motriz que mapea observaciones de 65 valores a 50 Hz (lecturas IMU, angulos articulares, velocidades y acciones previas) a 15 desplazamientos en radianes respecto a la pose de reposo.

El modelo adapta las redes Pollen Robotics Ground Pick y VelStand, e incorpora un mecanismo de recuperacion que cambia el controlador si detecta deslizamiento o inclinacion excesiva hacia atras durante la elevacion. Su relevancia es acotada: se trata de un artefacto de simulacion con resultados de exito muy limitados (0/9 ciclos completos en los tests publicados), pensado para experimentacion en el entorno MicroDuck y no para uso en robotica fisica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control motriz (adaptacion de Pollen Robotics Ground Pick y VelStand); topologia interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa observaciones de 65 valores a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; la geometria adaptada de Pollen Robotics esta bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (exportado; kit de simulacion en ZIP) |

## Arquitectura y entrenamiento

La politica procesa 65 valores de entrada a 50 Hz: lecturas IMU, angulos articulares, velocidades y acciones previas. Los dos tensores de estado se inicializan a cero y la salida son 15 offsets en radianes respecto a la pose de reposo. El controlador adapta las redes Pollen Robotics Ground Pick y VelStand y anade un mecanismo de recuperacion que se activa ante deslizamiento o inclinacion excesiva hacia atras durante la elevacion. El entrenamiento incluyo posiciones de tobillo fuera de la envolvente de comandos ajustada por voltaje, lo que el autor senala como motivo para mantener el modelo en simulacion.

El entrenamiento se realizo en simulacion (MuJoCo) con objetos impresos de MicroDuck Objects y todas las grabaciones son sinteticas. No se dispone de datos sobre numero de episodios, algoritmo de RL, composicion del dataset ni uso de tecnicas como RLHF o DPO (no aplicables a una politica motriz). El ejemplo de entrenamiento seleccionado (seed 5510001) mantuvo el punto mas bajo al menos 34,5 mm por encima de la cubierta durante la retencion de un segundo, pero fallo las comprobaciones de colision y bisagra en la liberacion.

## Capacidades

- Control motriz de 15 articulaciones (patas, cuello, cabeza y mandibula) en simulacion MuJoCo.
- Ejecucion de una tarea acotada: recogida de una tira bisagra de 60 mm recortada sobre una pista impresa.
- Ajuste coordinado de agachado, inclinacion de cabeza y temporizacion de mandibula.
- Mecanismo de recuperacion ante deslizamiento o inclinacion excesiva hacia atras durante la elevacion.
- Inferencia offline mediante ONNX Runtime con verificacion de 396 fotogramas de accion frente a observaciones guardadas.
- No dispone de vision ni localizacion de objetos sueltos: asume un objetivo centrado.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni tiene capacidades multilingues.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Experimentacion en simulacion robotica: ejecutar la politica en el Space de Hugging Face para cambiar pose y semilla y lanzar una simulacion en bucle cerrado nueva, util para estudiar politicas de control motriz.
- Investigacion en aprendizaje por refuerzo para manipulacion: usar el kit de simulacion y `verify.py` para comprobar los 396 fotogramas de accion frente a observaciones guardadas y validar pipelines de exportacion ONNX.
- Estudio de mecanismos de recuperacion: analizar como el controlador cambia a modo recuperacion ante deslizamiento o inclinacion excesiva, como caso de diseno de politicas robustas.
- Benchmark de entornos de simulacion: comparar el rendimiento de la politica en tres geometrias de contacto (CAD detallado, split pads y dashboard) para evaluar la sensibilidad del simulador.
- Docencia en robotica: ilustrar el ciclo completo de una politica de RL (entrenamiento, exportacion a ONNX, verificacion offline y evaluacion en simulacion) con un caso concreto y reproducible.
- Desarrollo de controladores multi-articulacion: servir de base o referencia para adaptar las redes Ground Pick y VelStand a otras tareas de recogida en el ecosistema MicroDuck.

## Benchmarks y rendimiento

Resultados de los tests publicados por el autor (nueve inicios por mandibula, incluyendo una pose fija a 65 mm, seed 1015108, y ocho colocaciones aleatorias cerca del centro, seeds 5520000-5520007; todos con los pesos exportados):

| Geometria de contacto | Retenciones verificadas | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Split pads | 0/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Una retencion verificada exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y revision de colision y forro en 67 mallas. El ciclo completo comprueba ademas liberacion, contactos, postura y entrega en pie de dos segundos. En 128 ensayos CAD adicionales cerca del centro, el controlador con guarda volvio a estar de pie 128 veces y logro cero retenciones verificadas o ciclos completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una politica ONNX pequena y se ejecuta en CPU con NumPy y ONNX Runtime.
- GPU recomendadas: no disponible; no se requiere GPU para la inferencia offline descrita.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario; la inferencia puede hacerse en CPU.
- Opciones de despliegue: ONNX Runtime (con NumPy) para inferencia offline mediante `verify.py`; simulacion en el Space de Hugging Face; simulacion MuJoCo con el kit descargable.
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz en simulacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cradle (cagataydev/microduck-sock-body-cradle) | Politica motriz ONNX para MicroDuck | no disponible | no aplica (65 valores a 50 Hz) | 0/9 ciclos completos, 9/9 retornos estables | no disponible (geometria base CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| Pollen Robotics Ground Pick | Politica motriz base adaptada | no disponible | no disponible | no disponible | no disponible | pollen-robotics/microduck-policies |
| Pollen Robotics VelStand | Politica motriz base adaptada | no disponible | no disponible | no disponible | no disponible | pollen-robotics/microduck-policies |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo simulacion: el autor advierte explicitamente de que no se ejecute en un pato fisico.
- Rendimiento nulo en la tarea objetivo: 0/9 retenciones verificadas y 0/9 ciclos completos en las tres geometrias de contacto probadas.
- Sin vision ni localizacion: asume un objetivo centrado y no detecta calcetines sueltos.
- Entrenamiento con posiciones de tobillo fuera de la envolvente de comandos ajustada por voltaje, lo que refuerza la recomendacion de no usar en hardware.
- Arranque en frio con acciones previas a cero suprime el alcance; el simulador parte de un controlador de pie asentado.
- La verificacion con entradas grabadas no prueba la fisica ni certifica un agarre fisico.
- Licencia no disponible en la ficha de Hugging Face; la geometria adaptada de Pollen Robotics esta bajo CC BY-NC-SA 4.0, con restriccion de uso comercial y obligacion de compartir igual.
- Sesgos conocidos y riesgo de alucinacion: no aplica (no es un modelo de lenguaje); no se han documentado sesgos.
- Repositorio de 0.0 GB segun la ficha; descargas y likes a cero en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-cradle
- Space de simulacion: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=cradle
- Kit de simulacion (ZIP): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/cradle.zip?download=true
- Resultados: https://huggingface.co/cagataydev/microduck-sock-body-cradle/resolve/main/results.json
- Ensayos adicionales: https://huggingface.co/cagataydev/microduck-sock-body-cradle/resolve/main/fresh.json
- Manifest: https://huggingface.co/cagataydev/microduck-sock-body-cradle/resolve/main/manifest.json
- Video de ejemplo: https://huggingface.co/cagataydev/microduck-sock-body-cradle/resolve/main/pickup.mp4
- Politicas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio de geometria Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
