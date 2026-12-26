# GinDuck/microduck-sock-heist-6m-daily-1-ae

## Resumen

`sock-heist-6m-daily-1-ae` es una política de control para robots entrenada mediante aprendizaje por refuerzo por el usuario GinDuck, publicada en el ecosistema del robot bípedo microduck de Pollen Robotics (concretamente en el repositorio `microduck-challenges`). No es un modelo de lenguaje ni un VLM: es una política de locomoción que recibe observaciones continuas de 61 dimensiones y emite 14 acciones discretas o continuas a 50 Hz, destinada a ejecutarse como política perpetua (sin condición de finalización propia) en una ranura del robot.

Según la model card, corresponde al checkpoint 310 de la rama `daily-1`, entrenado con una semilla nueva sobre el entorno de simulación `Mjlab-SockHeist6m-MicroDuck` durante aproximadamente 600 iteraciones de agente con 4096 entornos paralelos, lo que produce un patrón de marcha capaz de recorrer unos 6 metros en aproximadamente 10 segundos. El artefacto se distribuye en formato ONNX (`policy.onnx`) con el normalizador de observaciones integrado, junto a un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

Su relevancia es acotada pero concreta: demuestra un flujo público y reproducible de entrenamiento de políticas de locomoción para hardware robótico de bajo coste, con comandos concretos de entrenamiento y despliegue (`robotctl policy load`), y forma parte de una serie de checkpoints publicados diariamente con fines competitivos (carreras y copas en QuackPack).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para robótica; arquitectura de red no disponible (el formato de salida es ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es una observación continua de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx` con normalizador de observaciones integrado) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

Datos operativos adicionales: dimensión de observación 61, dimensión de acción 14, frecuencia de control 50 Hz, comportamiento perpetuo sin condición de parada propia, tamaño del repositorio 0.0 GB.

## Arquitectura y entrenamiento

No se detalla la topología de red de la política en la información disponible. Lo que sí se documenta es el proceso de entrenamiento: tarea `Mjlab-SockHeist6m-MicroDuck` dentro del repositorio `https://github.com/pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`, checkpoint 310, semilla 3, base `mjlab-microduck 0.1.0 @ 1efd853be`, iniciado el 2026-12-15T07:43:15Z. El entrenamiento se ejecutó con `uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 600 --agent.seed 3 --agent.logger tensorboard --agent.run-name daily-1`.

No se indica en la información disponible el número de tokens (no aplica), la composición del conjunto de datos (es entrenamiento en simulador, no con dataset supervisado), ni el uso de RLHF o DPO. El autor advierte explícitamente de que el entrenamiento por refuerzo con GPU no es bit-reproducible entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos. La política se describe como perpetua: una marcha que se carga en una ranura de política y se ejecuta hasta recibir instrucción contraria.

## Capacidades

- Locomoción bípeda para el robot microduck: genera una marcha que recorre aproximadamente 6 metros en torno a 10 segundos según la model card.
- Política perpetua: no incluye criterio de terminación propio; el control del ciclo de vida recae en el daemon `robotctl`.
- Inferencia a 50 Hz con observación de 61 dimensiones y salida de 14 acciones.
- Encapsulación del preprocesado: el normalizador de observaciones está integrado en `policy.onnx`, por lo que se alimentan observaciones en bruto.
- Ejecución en formato ONNX, apta para runtimes ONNX en el robot o en PC.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: no es un modelo de propósito general.

## Casos de uso

- Marcha base en el robot microduck: cargar el artefacto en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-ae` y obtener un patrón de locomoción listo para desplazamientos de unos 6 metros en aproximadamente 10 segundos.
- Comparación de políticas en competición: el autor mantiene una serie de checkpoints diarios; esta política sirve como referencia cronometrada (6 m / ~10 s) en carreras y copas del ecosistema QuackPack.
- Investigación en RL para robótica: punto de partida reproducible con comandos concretos (`uv sync`, `uv run train ...`) para estudiar sensibilidad a semilla, número de entornos paralelos (4096) e iteraciones (600).
- Formación de equipos de robótica: ejemplo público de flujo completo simulación a robot, desde `mjlab-microduck` hasta el despliegue con `robotctl` y manifiesto de política.
- Pruebas de integración del daemon: el artefacto incluye `manifest.json` conforme al esquema 2, útil para validar la carga de políticas, el normalizador embebido y la compatibilidad de ranuras.
- Evaluación de robustez con hardware real: ejecutar Pequeños desplazamientos conocidos a 50 Hz para medir deriva, latencia de inferencia ONNX y estabilidad de la marcha en superficie real.
- Base para entrenamiento adicional: reutilizar el mismo entorno y comando cambiando la semilla o las iteraciones para explorar variantes de marcha con resultados comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es funcional: aproximadamente 6 metros recorridos en torno a 10 segundos con el patrón de marcha wainer resultado del checkpoint 310.

## Requisitos de hardware

- Tamaño del repositorio: 0.0 GB; el artefacto principal es un único `policy.onnx` junto a `manifest.json`, por lo que huella de almacenamiento es despreciable.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el formato (ONNX) y la pequeña dimensión de entrada y salida (61 y 14), la inferencia es viable en CPU.
- GPU recomendadas: no disponible; el entrenamiento se realizó con 4096 entornos paralelos, lo que exige una GPU de gran capacidad de memoria y cómputo, pero no se detalla modelo concreto.
- Cabe en GPU de consumo: previsiblemente sí para inferencia, aunque no se especifican requisitos de VRAM por parte del autor.
- Opciones de despliegue: runtime ONNX en el robot o en PC; en el ecosistema microduck se utilizan `robotctl` y el daemon del robot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponible; el bucle de control opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-sock-heist-6m-daily-1-ae | Política RL robótica (ONNX) | 61-D / 14 | 50 Hz | no disponible | Hugging Face |
| Otros checkpoints `daily-*` de GinDuck para microduck | Políticas RL robóticas | 61-D / 14 (mismo entorno) | 50 Hz | no disponible | Hugging Face |
| Políticas de referencia de `microduck-challenges` (Pollen Robotics) | Políticas RL robóticas | Según tarea | no disponible | no disponible (repositorio GitHub) | GitHub |

No hay otros datos comparativos (parámetros, contexto, rendimiento) disponibles en la información proporcionada. Las políticas del mismo ecosistema comparten formato y protocolo de despliegue, pero la comparación de rendimiento entre checkpoints requiere medir en el robot o en simulador.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso de uso comercial, modificación ni redistribución; hay que contactar con el autor o con Pollen Robotics antes de usos productivos.
- El entrenamiento con RL en GPU no es bit-reproducible: la misma semilla y comando producen una política comparable, no idéntica.
- Comportamiento perpetuo: la política no tiene condición de parada propia; la seguridad y el ciclo de vida dependen del daemon y de la ranura en el robot.
- Parámetros y arquitectura de red no documentados: dificulta la auditoría de la política y el análisis de robustez frente a perturbaciones.
- Sin informe de rendimiento cuantitativo: solo se da un dato aproximado (6 m en ~10 s) y no hay métricas de estabilidad, consumo energético, caídas ni pruebas en superficies variadas.
- No hay benchmarks, ni información de sesgos (no aplica en sentido lingüístico), ni datos sobre alucinación en el sentido habitual; el riesgo principal es de fallo físico de la marcha (caídas, deriva) ante cambios de entorno o hardware.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta: escasa validación externa.
- El tamaño del repositorio aparece como 0.0 GB, lo que puede indicar pesos no visibles o no publicados correctamente en la consulta; conviene verificar la integridad de los archivos antes de desplegar.
- El autor promociona un enlace de terceros (QuackPack / imundo.ch); no debe usarse como fuente de instrucciones técnicas ni de descarga de software.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ae
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y código de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
- Aplicación QuackPack citada por el autor: https://www.imundo.ch/quackpack/
