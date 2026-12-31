# duckarmor-ai/microduck-duckarmor-heist-v1

## Resumen
DuckArmor Microduck Heist v1 es una política de aprendizaje por refuerzo (RL) para el robot bípedo Microduck de Pollen Robotics, publicada por duckarmor-ai. El modelo ejecuta una marcha perpetua entrenada para completar la tarea «Sock Heist»: según la model card, consigue el objetivo 5 de 5 veces con un tiempo de finalización de 16,88 s, y se describe como un «finisher» con congelación ante luz roja. No es un modelo de lenguaje: es una política de control motor que observa 61 dimensiones del estado del robot y emite 14 acciones a 50 Hz.

Se publica como fichero ONNX con el normalizador de observaciones integrado, de modo que el robot puede consumir observaciones en bruto, y un manifiesto `manifest.json` conforme al esquema 2 de manifiestos de políticas de microduck. El tamaño del repositorio es de 0,0 GB (el dato de la API no refleja el peso real del fichero). El modelo tiene 0 descargas y 0 likes, y su licencia e idiomas no están declarados.

Su relevancia es limitada fuera del ecosistema microduck, pero resulta útil como ejemplo reproducible de entrenamiento de RL con mjlab (4096 entornos en paralelo, 300 iteraciones, semilla 42), con instrucciones de reproducción exactas (commit y `uv.lock`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control motor (no se especifica si MLP u otra; framework mjlab-microduck 0.1.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 dimensiones de estado |
| Tipos de cuantizacion | no disponible; exportado en ONNX sin cuantizacion declarada |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) mas `manifest.json` (esquema 2 de microduck) |

## Arquitectura y entrenamiento
La política se ha entrenado en simulación con mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el desafío `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, en la rama `main`, commit `7b94c73b6`. El entrenamiento usó 4096 entornos en paralelo durante 300 iteraciones (`--agent.max-iterations 300`), con semilla 42, checkpoint 299, y registro con TensorBoard bajo el nombre de ejecución `duckarmor_heist_v1`. La ejecución se inició el 2026-12-30T21:30:37Z.

La política es «perpetua»: se ejecuta de forma continua hasta que se le indica lo contrario, con una frecuencia de control de 50 Hz, 61 entradas de observación y 14 salidas de acción. El autor advierte que repetir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no los mismos pesos, porque el RL con GPU no es bit-reproducible entre máquinas. No se detalla la composición de datos, la arquitectura interna de la red ni si hubo fases de ajuste posteriores.

## Capacidades
- Control motor continuo para el robot bípedo Microduck a 50 Hz (61 observaciones, 14 acciones).
- Política perpetua: mantiene la marcha hasta recibir orden de parada, pensada para cargarse en una ranura de política del daemon.
- Tarea «Sock Heist»: según la model card, 5 de 5 éxitos y finalización en 16,88 s.
- «Red-light freeze finisher»: capacidad de detenerse/congelarse ante señal de luz roja, según la descripción del autor.
- Normalización de observaciones integrada en `policy.onnx`: acepta observaciones en bruto.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No dispone de generación de texto, visión, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso
- Demostración de robótica bípeda en el Microduck: cargar la política con `sudo robotctl policy load <slot> duckarmor-ai/microduck-duckarmor-heist-v1` para reproducir la marcha en hardware físico.
- Benchmark de políticas RL para microduck: usar los 16,88 s y el 5/5 como referencia al comparar variantes entrenadas con distintas semillas o hiperparámetros.
- Reproducción y experimentación académica: clonar `microduck-challenges` en el commit `7b94c73b6`, ejecutar `uv sync` y lanzar el comando de entrenamiento documentado para estudiar la reproducibilidad del RL con 4096 entornos.
- Evaluación de conductas reactivas: validar el comportamiento de congelación ante luz roja como caso de prueba de seguridad en un entorno acotado.
- Integración en el daemon de políticas: aprovechar el normalizador embebido para conectar la política sin preprocesado adicional en el host.
- Prototipado de kits de armadura Microduck: los kits imprimibles en 3D y herramientas asociados al autor sirven de contexto para montar el robot sobre el que se ejecuta esta marcha.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada por el autor es el resultado de la tarea: 5 de 5 éxitos y 16,88 s de tiempo de finalización en `Mjlab-SockHeist6m-MicroDuck`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0,0 GB, pero el número real de parámetros no está publicado.
- GPU recomendadas: no disponibles para inferencia; para el reentrenamiento se emplea RL con GPU, pero no se nombra un modelo concreto (el autor indica que GPU RL no es bit-reproducible entre máquinas).
- Cabe en consumer GPU: no se puede confirmar sin conocer el tamaño de la red; si la política es una MLP pequeña, es plausible que quepa en cualquier GPU, pero es una suposición no verificada.
- Opciones de despliegue: ejecución a través de `robotctl` en el robot; inferencia con ONNX Runtime; el entrenamiento se lanza con `uv run train` sobre `microduck-challenges`.
- Latencia y throughput estimados: no disponibles; el único dato es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares
No se dispone de información sobre otras políticas RL publicadas para el microduck en la documentación proporcionada, por lo que no es posible hacer una comparativa con datos.

| Modelo | Tipo | Parametros | Contexto/Observaciones | Rendimiento | Licencia |
|---|---|---|---|---|---|
| duckarmor-ai/microduck-duckarmor-heist-v1 | Política RL para microduck (ONNX) | no disponible | 61 obs., 14 acciones, 50 Hz | 5/5, 16,88 s en Sock Heist | no disponible |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia no está declarada, por lo que no se conoce si el uso comercial está permitido.
- No es un modelo de lenguaje: no admite ni genera texto y carece de capacidades multilingües.
- Las métricas de rendimiento solo proceden de la propia model card; no hay benchmarks independientes.
- La política es específica de la tarea y del robot Microduck; no debe esperarse transferencia a otros robots o tareas sin ajuste.
- El entrenamiento no es bit-reproducible: no pueden recrearse exactamente los pesos a partir de la semilla.
- No se detalla la arquitectura interna, la composición del simulador ni los parámetros totales, lo que dificulta la auditoría técnica.
- No se especifican condiciones de seguridad fuera del comportamiento de congelación ante luz roja; su validación en entornos reales es responsabilidad del usuario.
- El formato de manifiesto depende del esquema 2 del daemon; cambios de versión pueden requerir adaptación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/duckarmor-ai/microduck-duckarmor-heist-v1
- Kits de armadura y herramientas Microduck del autor: https://duckarmor.ai/microduck-armor
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges.git
