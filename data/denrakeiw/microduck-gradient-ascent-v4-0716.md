# DenRakEiw/microduck-gradient-ascent-v4-0716

## Resumen

Microduck Gradient Ascent v4 (0716) es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw. A diferencia de un modelo de lenguaje, se trata de una red neuronal pequeña (dos capas ocultas de 256 unidades) entrenada con refuerzo para generar una marcha continua: observa 61 dimensiones del estado del robot (incluidas altura, velocidad y distancia) y emite 14 acciones a 50 Hz de forma perpetua.

La política parte del modelo base `dafrost22/microduck-rosscomp-hill-get-your-own-policy` (cuyo autor invita a seguir entrenando desde él) y se optimizó para velocidad mediante PPO en una copia en GPU de la física del Arena, usando como referencia de ritmo `jrubiosainz/microduck-hill-own-policy-64d902d3`. Su relevancia es limitada pero concreta: es una entrada de competición del Arena, evaluada solo en simulación sobre cinco posiciones de salida oficiales, con un tiempo declarado de 0,716 s.

Un detalle crítico: el repositorio no contiene la red entrenada, sino un archivo `policy.onnx` que reproduce las cinco carreras grabadas, reconocidas por la pose de salida. Para cualquier otra posición inicial recurre a una red anterior (`songkran-duck_6027`). El código de entrenamiento se desarrolló con agentes de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (2 capas ocultas de 256 unidades); exportada a ONNX como política de control |
| Parametros totales | No disponible (red de 2x256 ocultas; el recuento exacto no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación de 61 dimensiones, 14 acciones, frecuencia de 50 Hz, ejecución perpetua |
| Tipos de cuantizacion | No disponible (exportación ONNX, normalizador de observaciones incluido en `policy.onnx`) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible en metadatos; el autor declara uso libre como profesor sin condiciones y pide, como norma de honor, renombrar a "DenRakEiw's Unpaid Intern" si solo se editan o empalman las carreras grabadas |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política es una red de dos capas ocultas de 256 neuronas que recibe 61 entradas de observación —incluyendo altura, velocidad y distancia además de las observaciones estándar del microduck— y produce 14 salidas de acción a 50 Hz. El normalizador de observaciones está integrado en el archivo ONNX, por lo que se alimentan observaciones en bruto. La ejecución es perpetua: mantiene la marcha hasta recibir orden de parada.

El entrenamiento se organizó en dos fases: primero aprendió a caminar partiendo de la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y después se optimizó la velocidad con PPO en una réplica en GPU de la física del Arena. Para parte del entrenamiento se usó el ritmo (distancia sobre tiempo) de `jrubiosainz/microduck-hill-own-policy-64d902d3` como referencia, sin reutilizar acciones grabadas de ese modelo ni carreras de dafrost22. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (exportado desde un checkout con cambios sin confirmar).

## Capacidades

- Generación de una marcha bípeda continua (política perpetua) para el robot microduck.
- Control reactivo a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Uso de altura, velocidad y distancia como entradas adicionales de la observación.
- Reproducción fiel de cinco carreras grabadas en las cinco posiciones de salida oficiales del Arena, reconocidas por la pose inicial.
- Marcha alternativa mediante una red anterior (`songkran-duck_6027`) cuando la pose de salida no coincide con ninguna de las cinco grabadas.
- Integración con el daemon del robot mediante el comando `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v4-0716`.
- No dispone de lenguaje, visión, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en el Arena de microduck: el archivo reproduce las cinco carreras grabadas y permite comprobar la pose de salida y el tiempo de 0,716 s dentro del simulador.
- Punto de partida para entrenamiento por refuerzo: el autor permite explícitamente usar la política como profesor y entrenar una política propia sin condiciones.
- Línea base de gaitas rápidas en simulación: sirve para comparar ritmos (distancia/tiempo) frente a políticas como `jrubiosainz/microduck-hill-own-policy-64d902d3`.
- Pruebas de integración del daemon `robotctl`: validar la carga de políticas en slots y la compatibilidad con el manifiesto de esquema 2.
- Remezcla de carreras grabadas: editar o empalmar los registros para generar variantes de evaluación en el simulador.
- Docencia y demostración de PPO aplicado a robótica bípeda: el código de entrenamiento con PPO en física replicada en GPU sirve como ejemplo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado es el tiempo de 0,716 s en el Arena, en simulación y sobre las cinco posiciones de salida oficiales.

## Requisitos de hardware

- Inferencia en el robot: la política ONNX (dos capas de 256 unidades) es de tamaño reducido; el repositorio indica 0,0 GB, por lo que cabe en cualquier CPU moderna.
- GPU recomendadas: no se especifica ninguna para inferencia; para el entrenamiento se menciona una GPU para la copia de la física del Arena.
- GPU de consumo: no aplica como requisito; la inferencia debería ser viable en CPU del propio robot o en un equipo de gama baja, aunque no hay cifras publicadas.
- Despliegue: carga mediante `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v4-0716` en el daemon de microduck; formato ONNX con `manifest.json`.
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz por diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Uso en robot real | Notas |
|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v4-0716 | Política RL, ONNX | dafrost22/microduck-rosscomp-hill-get-your-own-policy | No disponible | No (solo simulación) | Reproduce 5 carreras; red alternativa para otras poses |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL | — | No disponible | No disponible | Modelo base; incluye una red entrenada |
| jrubiosainz/microduck-hill-own-policy-64d902d3 | Política RL | — | No disponible | No disponible | Usado como referencia de ritmo en el entrenamiento |

No hay datos de parámetros, contexto ni benchmarks comparativos suficientes para comparar rendimiento entre las tres políticas.

## Limitaciones y advertencias

- El repositorio no contiene la red entrenada; solo un ONNX que reproduce cinco carreras grabadas y una red antigua para otras salidas. No es un controlador general.
- Declarado explícitamente como solo simulación: no debe emplearse en un robot físico.
- Reconocimiento de la pose de salida: fuera de las cinco poses oficiales, el comportamiento cambia a la red `songkran-duck_6027`.
- Licencia sin datos en metadatos: existe una petición de atribución por honor ("DenRakEiw's Unpaid Intern") que no es una restricción legal pero sí una condición declarada en la model card.
- Entrenamiento exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que reduce la reproducibilidad exacta.
- Código escrito con agentes de IA: conviene revisar antes de reutilizarlo en producción.
- Sin idiomas ni capacidades de texto: no aplica a tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v4-0716
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-hill-own-policy-64d902d3
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
