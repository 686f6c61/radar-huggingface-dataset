# jaippolito/microduck-roller-duck

## Resumen

roller-duck es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones de control a 50 Hz, y está diseñado específicamente para que el robot se desplace sobre ruedas (rollers) en la disciplina de Roller Sprint de la Microduck Arena, un circuito de 2 metros. El autor es jaippolito y el modelo se publica bajo el pipeline de robótica con la librería propia microduck.

Se trata de una política perpetua: una vez cargada en una ranura de política del daemon robotctl, el robot ejecuta la marcha de forma continua hasta que se le indique lo contrario. El artefacto distribuido es un fichero ONNX con el normalizador de observaciones ya integrado, de modo que el consumidor puede alimentar observaciones en bruto sin preprocesado adicional. El repositorio incluye también un manifest.json conforme al esquema 2 del manifiesto de políticas de microduck.

La relevancia de este modelo es acotada pero concreta: sirve como ejemplo reproducible de un pipeline de reinforcement learning aplicado a un robot de bajo coste, con un formato de empaquetado (ONNX más manifiesto) pensado para el despliegue directo en hardware. No es un modelo de lenguaje ni un modelo generativo de propósito general; sus capacidades están limitadas al control locomotor del microduck sobre ruedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con reinforcement learning, exportada a ONNX (detalles de la red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) más manifest.json |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Entorno de entrenamiento | pollen-robotics/microduck_rl, rama dirigo-speed, commit a66b846dc |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red neuronal (número de capas, tipo de encoder, función de activación ni parámetros). Lo que sí se documenta es el contrato de interfaz: entrada de 61 dimensiones correspondiente al vector de observación del microduck y salida de 14 dimensiones de acción, ejecutadas a 50 Hz. El normalizador de observaciones está embebido en el propio grafo ONNX, lo que elimina la necesidad de replicar la estadística de normalización en el lado del robot.

El entrenamiento se realizó en el repositorio pollen-robotics/microduck_rl, rama dirigo-speed, commit a66b846dc, y el autor advierte que la exportación se hizo desde un checkout con cambios no confirmados, lo que introduce una discrepancia potencial entre el código publicado y los pesos finales. No se especifican el número de pasos de entrenamiento, la composición del dataset (en RL se trataría de rollouts simulados), ni si se aplicaron técnicas de regularización o currículo. La política está etiquetada como perpetua, es decir, sin condición de terminación interna: depende del daemon para detener la ejecución.

## Capacidades

- Locomoción sobre ruedas del robot microduck: genera comandos de acción continuos a 50 Hz para el desplazamiento en rollers.
- Ejecución de una marcha perpetua: mantiene el patrón de control indefinidamente hasta que el operador descarga o sustituye la política.
- Integración directa con el daemon robotctl mediante carga en una ranura de política.
- Consumo de observaciones en bruto: el normalizador va incluido en el ONNX.
- Cumplimiento del esquema 2 del manifiesto de políticas de microduck.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Demostración de locomoción en la Microduck Arena: cargar la política en una ranura y ejecutar el circuito Roller Sprint de 2 metros para evaluar la marcha y comparar tiempos con otras políticas.
- Banco de pruebas de despliegue ONNX en robótica: usar policy.onnx como caso de referencia para validar el pipeline de inferencia del daemon a 50 Hz en hardware real.
- Reproducción de experimentos de RL: servir de punto de partida para replicar el entrenamiento desde la rama dirigo-speed del repositorio microduck_rl y comparar variantes.
- Docencia y divulgación: ilustrar el ciclo completo de entrenamiento, exportación y despliegue de una política de control en un cuadrúpedo de bajo coste.
- Pruebas de integración del daemon robotctl: verificar la carga de políticas, la gestión de ranuras y el cumplimiento del manifiesto esquema 2 en entornos de desarrollo.
- Evaluación comparativa de marchas: enfrentar roller-duck contra otras políticas del mismo robot en el mismo circuito para medir estabilidad y velocidad sobre ruedas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia un vídeo de repetición (replay.mp4) de la ejecución en el circuito Roller Sprint de 2 metros, sin métricas cuantitativas de tiempo, distancia recorrida ni tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la naturaleza del artefacto (ONNX de una política de control de 61 entradas y 14 salidas), la huella de memoria es presumiblemente muy reducida, pero no se confirma en la documentación.
- GPU recomendadas: no disponibles. Un modelo de este tipo puede ejecutarse en CPU; no se especifica si el daemon requiere aceleración por GPU.
- Compatibilidad con GPU de consumo: no confirmada. Dado el reducido tamaño del artefacto, es plausible que funcione en cualquier GPU de consumo o incluso en CPU, pero es una inferencia no documentada.
- Opciones de despliegue: daemon robotctl (comando `sudo robotctl policy load <slot> jaippolito/microduck-roller-duck`) y runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único dato temporal es la frecuencia de control de 50 Hz, que marca el periodo de 20 ms por ciclo de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del mismo robot ni modelos comparables de la Microduck Arena, y no se dispone de datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización extrema: la política solo controla el microduck sobre ruedas; no es reutilizable para otros robots, tareas ni modalidades.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Exportación desde un checkout con cambios no confirmados: los pesos pueden no corresponder exactamente al commit a66b846dc publicado, lo que compromete la reproducibilidad.
- Sin condición de terminación interna: al ser una política perpetua, requiere supervisión externa para detener el robot y evitar ejecuciones no deseadas.
- Ausencia de métricas: no hay benchmarks ni tasas de éxito publicadas, por lo que el rendimiento real en el circuito no está cuantificado.
- Riesgo de sobreajuste al entorno de entrenamiento: al no documentarse la variabilidad del simulador ni técnicas de domain randomization, la transferencia a condiciones distintas de las del Roller Sprint es incierta.
- Sin información sobre sesgos: no aplica en el sentido habitual de sesgos lingüísticos, pero no se documentan sesgos de comportamiento (por ejemplo, preferencia por una dirección de giro) en la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaippolito/microduck-roller-duck
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama dirigo-speed, commit a66b846dc)
- Vídeo de repetición: https://huggingface.co/jaippolito/microduck-roller-duck/resolve/main/replay.mp4
- Póster del vídeo: https://huggingface.co/jaippolito/microduck-roller-duck/resolve/main/replay-poster.png
- Documentación del manifiesto de políticas: docs/policy-manifest.md en el repositorio del daemon (referenciado en la model card)
