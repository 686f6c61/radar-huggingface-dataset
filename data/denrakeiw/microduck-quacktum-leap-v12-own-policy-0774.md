# DenRakEiw/microduck-quacktum-leap-v12-own-policy-0774

## Resumen

`DenRakEiw/microduck-quacktum-leap-v12-own-policy-0774` es una política de control para el robot bípedo de bajo coste microduck (Pollen Robotics), empaquetada como modelo ONNX y publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es un policy de locomoción que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para cargarse en un slot de política del daemon `robotctl` del robot.

La política deriva por fine-tuning de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. Según la model card, el autor entrenó una red propia más pequeña (dos capas ocultas de 256 unidades) que además observa altura, velocidad y distancia, primero imitando la marcha de la política base y después optimizando velocidad con PPO en una réplica GPU de la física de la Arena. El archivo publicado no contiene esa red entrenada, sino la reproducción de cinco carreras grabadas en los cinco puntos de salida oficiales de la Arena, reconocidas por la pose inicial; desde cualquier otra pose se activa una red anterior del autor (`songkran-duck_6027`).

Su relevancia es acotada pero clara para quien experimenta con RL aplicado a robótica: sirve como ejemplo reproducible de flujo de entrenamiento (PPO en simulación, exportación a ONNX con normalizador integrado, manifiesto de política) y como punto de partida para fine-tuning de políticas de marcha en el ecosistema microduck. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward para política de control (dos capas ocultas de 256 unidades en la red entrenada); el artefacto publicado es una reproducción de trayectorias en ONNX |
| Parametros totales | No disponible (el tamaño de la red entrenada no se indica; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política perpetua de control a 50 Hz; observación de 61 dimensiones, 14 acciones) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documenta cuantización) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado, más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política es una red de control que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, con una arquitectura de dos capas ocultas de 256 unidades que, a diferencia de la política base, incorpora altura, velocidad y distancia como entradas. El entrenamiento se realizó en dos fases: primero aprendizaje de la marcha imitando la política incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y después optimización de velocidad mediante PPO en una copia GPU de la física de la Arena. Parte del entrenamiento usó como referencia de ritmo (distancia sobre tiempo) las políticas `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` y `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89`, sin reutilizar acciones grabadas de ellas.

El artefacto publicado tiene una particularidad importante: como la Arena no proporciona a las entradas la altura, velocidad y distancia que la red necesita, el archivo no incluye la red entrenada y en su lugar reproduce cinco carreras grabadas en los cinco puntos de salida oficiales, reconocidas por la pose inicial. Desde cualquier otra pose inicial actúa una red anterior del autor (`songkran-duck_6027`). El código de entrenamiento se desarrolló con agentes de IA, según declara el autor, y se exportó desde el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con cambios sin confirmar en el checkout.

## Capacidades

- Locomoción bípeda perpetua para el robot microduck: la política se ejecuta de forma continua hasta que se le indica lo contrario, como una marcha cargada en un slot de política.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, con normalizador de observaciones integrado en `policy.onnx` (se alimentan observaciones en bruto).
- Reproducción de cinco carreras grabadas en los puntos de salida oficiales de la Arena, reconocidas por la pose inicial.
- Marcha de respaldo (`songkran-duck_6027`) desde poses iniciales distintas a las cinco oficiales.
- Integración con el daemon del robot mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v12-own-policy-0774` y manifiesto conforme al esquema 2.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de marcha en la Arena de microduck: cargar la política en un slot y comparar el tiempo de 0.774 s declarado frente a otras entradas, usando los cinco puntos de salida oficiales como banco de pruebas reproducible.
- Punto de partida para fine-tuning: la model card invita explícitamente a entrenar políticas propias a partir de esta; un investigador puede clonar el flujo de `pollen-robotics/microduck_rl` (rama `denrakeiw-070`) y continuar el entrenamiento con PPO sobre la física simulada.
- Estudio de técnicas de RL aplicado a robótica de bajo coste: el repositorio documenta un pipeline completo de imitación inicial más optimización de velocidad con PPO, exportación a ONNX y manifiesto de política, útil como referencia docente.
- Integración en el daemon `robotctl`: el comando de carga y el manifiesto de esquema 2 permiten desplegar la política en un robot microduck real sin adaptadores adicionales, siempre que se acepten las limitaciones declaradas (solo simulación en la Arena).
- Comparación de estrategias de observación: al incorporar altura, velocidad y distancia frente a la política base, sirve para analizar el impacto de esas variables en la velocidad de marcha dentro de un entorno simulado.
- Base para experimentos de destilación o compresión de políticas: la red de dos capas de 256 unidades es un objetivo pequeño y manejable para probar técnicas de destilación desde políticas más grandes del mismo ecosistema.
- Remezcla de trayectorias grabadas: el autor permite pulir, editar o empalmar las carreras grabadas, lo que habilita experimentos de reproducción de movimiento sin reentrenar la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado en la model card es un tiempo de 0.774 s en la Arena, en modo simulación y con la salvedad de que el archivo reproduce carreras grabadas en lugar de ejecutar la red entrenada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un ONNX de política de control, por lo que la huella esperada es mínima (el tamaño exacto del archivo no se detalla).
- GPU recomendadas: no se especifican; por el tipo de artefacto (ONNX de una política de control a 50 Hz) la inferencia en CPU es viable y no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque no hay datos publicados de latencia.
- Opciones de despliegue: carga mediante el daemon del robot con `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v12-own-policy-0774`; el runtime es ONNX con `manifest.json` de esquema 2. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz según la especificación de la política.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v12-own-policy-0774 | Política de locomoción microduck (ONNX) | 61-D / 14 acciones, 50 Hz | 0.774 s en la Arena (simulación, carreras grabadas) | No disponible | Hugging Face, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política de locomoción microduck (modelo base) | No disponible en la información proporcionada | No disponible | No disponible | Hugging Face (referenciado como base) |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política de locomoción microduck (referencia de ritmo) | No disponible en la información proporcionada | No disponible | No disponible | Hugging Face (referenciado) |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Política de locomoción microduck (referencia de ritmo) | No disponible en la información proporcionada | No disponible | No disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- El artefacto publicado no contiene la red entrenada: reproduce cinco carreras grabadas reconocidas por la pose inicial. Desde cualquier otra pose se ejecuta una red anterior distinta (`songkran-duck_6027`), por lo que el comportamiento fuera de esos cinco puntos de salida no corresponde al entrenamiento descrito.
- La model card declara explícitamente "simulation only, not for a real robot" para la entrada de la Arena; no hay evidencia publicada de transferencia a hardware real.
- Licencia no disponible: no se puede asumir uso comercial libre. El autor impone además una regla informal ("on your honour") de nombrar la política resultante "DenRakEiw's Unpaid Intern" si se pulen, editan o empalman las carreras grabadas.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), lo que dificulta la reproducibilidad exacta.
- El código se escribió con agentes de IA, según el autor; no se documenta auditoría del mismo.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; esas categorías no aplican.
- El repositorio no registra descargas ni likes, y el tamaño es de 0.0 GB, lo que sugiere un artefacto muy pequeño y sin validación comunitaria.
- No se documentan datos de cuantización, latencia ni throughput, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v12-own-policy-0774
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; sin URL directa en la información proporcionada)
