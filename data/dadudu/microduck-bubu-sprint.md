# dadudu/microduck-bubu-sprint

## Resumen

microduck-bubu-sprint es una política de control robótico para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario dadudu en Hugging Face. No es un modelo de lenguaje: es una red neuronal entrenada con aprendizaje por refuerzo que genera comandos de articulación a 50 Hz a partir de observaciones de 61 dimensiones, con 14 acciones de salida. El problema que resuelve es la locomoción autónoma del microduck, es decir, convertir observaciones de sensores en una marcha estable y perpetua.

El modelo se entrenó íntegramente en simulación mediante PPO desde cero, seguido de estrategias de evolución sobre los pesos y, finalmente, un ajuste por CMA-ES de un contador de pasos embebido en la acción `head_roll` que añade offsets de consigna articular y de comando de avance. Según la model card, el checkpoint final alcanza 0,940 s en el scorer de sprint de la Arena sobre las semillas oficiales del evento. Es relevante ahora porque demuestra un flujo completo de entrenamiento por refuerzo reproducible para un robot de bajo coste, empaquetado como política ONNX lista para cargar en un slot del daemon.

La relevancia práctica es doble: por un lado, ofrece una referencia de pipeline (PPO, ES, CMA-ES) para quien quiera entrenar políticas de locomoción; por otro, su formato ONNX con normalizador integrado simplifica el despliegue en el robot. No obstante, la información pública es muy escasa: no hay licencia declarada, no hay idiomas (no aplica), no hay benchmarks estándar de ML y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones integrado; `manifest.json` schema 2 |

## Arquitectura y entrenamiento

La model card describe el linaje de entrenamiento con precisión: PPO desde cero (linaje nb1, commit 46c48b1), continuado como nb2 y nb4 (commit fac88cc), con checkpoint 850 a 1,328 s. Después se aplicaron estrategias de evolución sobre los pesos contra el scorer de sprint de la Arena, alcanzando 0,952 s. Finalmente, la red se congeló y se envolvió en un contador de pasos transportado en la acción `head_roll`, que añade offsets de consigna articular y de comando de avance desde aproximadamente 0,5 m hasta la línea, ajustados por CMA-ES sobre las semillas oficiales del evento, con resultado de 0,940 s.

La interfaz es explícita: 61 dimensiones de observación, 14 acciones y frecuencia de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que se alimentan observaciones en bruto. El manifiesto sigue el esquema 2 del manifiesto de políticas de microduck (documentado en `docs/policy-manifest.md` del repositorio del daemon). El entrenamiento se realizó exclusivamente en simulación y el autor declara no haber usado pesos de otras entradas. No se especifican el número de parámetros de la red, la composición del dataset (generado por simulación) ni detalles de la arquitectura de capas.

## Capacidades

- Locomoción perpetua del microduck: genera una marcha continua hasta recibir orden de parada.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones de salida.
- Ajuste de trayectoria mediante un contador de pasos embebido en `head_roll` que añade offsets de consigna articular y comando de avance.
- Despliegue directo en robot mediante el comando `sudo robotctl policy load <slot> dadudu/microduck-bubu-sprint`.
- Inferencia ONNX con normalizador integrado, sin preprocesado externo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Locomoción de referencia en el microduck: cargar la política en un slot y ejecutar una marcha perpetua para pruebas de hardware y calibración de articulaciones.
- Evaluación de pipelines de RL: usar el linaje PPO, ES y CMA-ES documentado como plantilla para entrenar nuevas políticas de locomoción en simulación.
- Benchmark interno de sprint: comparar tiempos de recorrido sobre las semillas oficiales del evento frente a otras políticas del mismo robot.
- Docencia e investigación en robótica de bajo coste: el formato ONNX y el comando `robotctl` permiten demostrar el ciclo completo simulación a robot en laboratorio.
- Pruebas de integración del daemon: validar la carga de manifiestos schema 2 y el comportamiento del contador de pasos en `head_roll`.
- Base para ajuste fino: servir como punto de partida congelado sobre el que aplicar nuevas estrategias de evolución o ajuste de offsets para otras tareas de marcha.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Checkpoint 850 (PPO, nb4) | 1,328 s |
| Estrategias de evolución sobre pesos (scorer de sprint de la Arena) | 0,952 s |
| CMA-ES con contador de pasos (semillas oficiales) | 0,940 s |

No se han publicado resultados de benchmarks estándar de ML (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es de tamaño reducido, por lo que la inferencia ONNX debería caber en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; para un modelo de política a 50 Hz, una GPU integrada o una RTX de gama baja sería suficiente en la mayoría de casos.
- Cabe en GPU consumer: previsiblemente sí, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: ONNX Runtime y el daemon `robotctl` del microduck; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas comparables del mismo robot con parámetros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Entrenamiento exclusivamente en simulación: el rendimiento en el robot físico puede diferir por dinámica, fricción y ruido de sensores no modelados.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de integrarlo en producción.
- Sin datos de sesgos, alucinación o idioma: no aplican como modelo de lenguaje, pero tampoco hay evaluación de robustez ante perturbaciones.
- Dependencia del scorer y de las semillas oficiales del evento: el ajuste por CMA-ES está optimizado para esa métrica concreta y podría no generalizar a otras condiciones.
- El contador de pasos va embebido en `head_roll`, lo que acopla la política a esa convención de acciones; cambios en el manifiesto o en el daemon pueden romper la compatibilidad.
- Sin benchmarks estándar ni métricas de éxito fuera del sprint; el tamaño del repositorio (0,0 GB) sugiere un artefacto mínimo sin documentación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/dadudu/microduck-bubu-sprint
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `HEAD`, commit `fac88cc3d`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
