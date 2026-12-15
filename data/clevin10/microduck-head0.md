# Clevin10/microduck-head0

## Resumen

`Clevin10/microduck-head0` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo educativo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un agente de control continuo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, diseñado para ejecutar una marcha perpetua hasta que se le indique lo contrario.

El modelo se entrenó con el entorno de simulación `mjlab` (tarea `Mjlab-Sprint2m-MicroDuck`) dentro del repositorio `microduck-challenges` de Pollen Robotics, y se distribuye en formato ONNX junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon `robotctl`. El normalizador de observaciones está embebido en el propio ONNX, de modo que el robot puede alimentar observaciones en bruto.

Su relevancia es acotada pero clara dentro del ecosistema microduck: permite cargar una marcha lista para producción en una ranura de política del robot con un único comando, y ofrece un punto de partida reproducible (commit, semilla y checkpoint documentados) para quien quiera entrenar o comparar políticas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de control para RL (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control continuo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

Datos operativos adicionales: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, política de tipo perpetuo (se ejecuta hasta recibir orden de parada).

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red (número de capas, tipo de MLP o red recurrente, tamaño de activaciones). Lo que sí se documenta es el pipeline de entrenamiento: aprendizaje por refuerzo en el simulador `mjlab` con la tarea `Mjlab-Sprint2m-MicroDuck`, sobre la base `mjlab-microduck 0.1.0` (commit `1efd853be`), ejecutando 3072 entornos paralelos durante un máximo de 3000 iteraciones del agente, con semilla 1 y checkpoint 500.

El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no pesos idénticos. El repositorio de entrenamiento es `https://github.com/pollen-robotics/microduck-challenges`, rama `main`, commit `0d7673cfa`.

## Capacidades

- Generación de una marcha perpetua para el robot microduck (política de locomoción continua a 50 Hz).
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones de control.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en bruto sin preprocesado externo.
- Carga directa en una ranura de política del daemon `robotctl` mediante `sudo robotctl policy load <slot> Clevin10/microduck-head0`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Marcha por defecto en un microduck físico: cargar la política en una ranura con `robotctl policy load` y dejar que el robot camine de forma continua hasta que se le envíe una orden de parada. Es el uso previsto por el autor.
- Demostración educativa de RL en robótica: sirve para ilustrar cómo una política entrenada en simulación (`mjlab`) se despliega en hardware real mediante un formato estándar (ONNX + manifiesto).
- Punto de partida para comparativas de políticas: al documentar commit, semilla y checkpoint, permite contrastar políticas propias entrenadas con la misma tarea `Mjlab-Sprint2m-MicroDuck` frente a esta línea base.
- Integración en pipelines de control con `robotctl`: el manifiesto conforme al esquema 2 facilita la carga y gestión de la política desde el daemon del robot sin código adicional.
- Reproducción de experimentos de entrenamiento: el comando documentado (`uv run train Mjlab-Sprint2m-MicroDuck --env.scene.num-envs 3072 --agent.max-iterations 3000 --agent.seed 1 ...`) permite regenerar una política comparable para estudiar sensibilidad a hiperparámetros y semillas.
- Pruebas de locomoción en simulación antes de despliegue físico: el ONNX puede ejecutarse en un bucle de control a 50 Hz alimentando observaciones sintéticas de 61 dimensiones para validar la política antes de cargarla en el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política es un ONNX pequeño, pero no se publican cifras de parámetros ni de memoria.
- GPU recomendadas: no disponible. Para entrenamiento, la model card indica 3072 entornos paralelos en `mjlab`, lo que en la práctica requiere una GPU con capacidad de simulación masiva (el autor no especifica modelo).
- GPU de consumo: no disponible; por el tipo de política (observación 61-D, 14 acciones, 50 Hz) es plausible ejecutarla en CPU o en GPU de gama baja, pero no hay datos confirmados.
- Opciones de despliegue: runtime de ONNX y el daemon `robotctl` de microduck (carga en ranura de política). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la única referencia temporal es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas para microduck ni modelos comparables de la misma tarea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar al autor antes de integrarlo en productos.
- No es un modelo de lenguaje: no admite prompts, texto, visión ni tool calling; cualquier expectativa en ese sentido es incorrecta.
- Reproducibilidad limitada: el propio autor advierte de que el entrenamiento con RL en GPU no es bit-reproducible; mismos comandos y semilla producen pesos distintos.
- Alcance funcional restringido: la política ejecuta una única marcha perpetua; no se documentan comportamientos adicionales (giros, parada, recuperación de caídas) ni su robustez ante perturbaciones.
- Sin datos de evaluación: no hay benchmarks, métricas de recompensa ni tasas de éxito publicadas, por lo que no se puede valorar su rendimiento frente a otras políticas.
- Dependencia del ecosistema microduck: el despliegue requiere el daemon `robotctl` y el esquema 2 de manifiestos; fuera de ese entorno no hay instrucciones de uso.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos generativos, pero sí existe el riesgo de comportamiento degradado fuera de la distribución de observaciones vista en entrenamiento (sim-to-real).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues que permitan evaluar soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-head0
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon (URL no disponible)
