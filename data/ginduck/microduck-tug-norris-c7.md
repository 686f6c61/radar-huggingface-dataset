# GinDuck/microduck-tug-norris-c7

## Resumen

Tug Norris (`GinDuck/microduck-tug-norris-c7`) es una política de control para el robot bípedo microduck de Pollen Robotics, desarrollada por el usuario GinDuck como fine-tune de liga sobre una mezcla propia de `DenRakEiw/microduck-songkran-duck-tug13` y `tug12`. El modelo se entrenó mediante aprendizaje por refuerzo contra 12 redes de copa públicas y después se buscó en la física de Arena frente al campo de la copa 7. No es un modelo de lenguaje: es un controlador que convierte observaciones de 61 dimensiones en 14 acciones a 50 Hz.

Su relevancia es acotada pero concreta: se trata de una política perpetua (se ejecuta de forma continua hasta que se le indique lo contrario) empaquetada como `policy.onnx` con el normalizador de observaciones ya integrado, de modo que el robot recibe observaciones en bruto. Se distribuye con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck, lo que permite cargarla directamente en un slot de política del daemon `robotctl`. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y exportada desde un checkout con cambios sin confirmar. La model card no especifica la arquitectura interna de la red (número de capas, tipo de capa o tamaño), solo la interfaz: 61 dimensiones de observación de entrada, 14 acciones de salida y frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que el consumidor debe alimentar observaciones sin normalizar.

El procedimiento de entrenamiento descrito combina tres fases: primero un fine-tune de liga sobre una mezcla del modelo base `DenRakEiw/microduck-songkran-duck-tug13` con `tug12`; después entrenamiento contra 12 redes de copa públicas; y finalmente una búsqueda en la física de Arena contra el campo de la copa 7. La tabla de clasificación asociada se construye sobre la tabla de la copa 7 de jrubiosainz. No se indican hiperparámetros, número de pasos de entrenamiento, presupuesto de cómputo ni detalles del algoritmo de RL.

## Capacidades

- Generación de marcha perpetua para el robot microduck: la política se ejecuta de forma continua hasta recibir una orden de parada.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el grafo ONNX, sin preprocesado externo.
- Carga directa en un slot de política del daemon mediante `robotctl policy load`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso: es exclusivamente un controlador motor.

## Casos de uso

- Marcha continua en el robot microduck: cargar la política en un slot con `robotctl policy load <slot> GinDuck/microduck-tug-norris-c7` y dejar que el robot camine de forma indefinida, ya que la política está diseñada como perpetua.
- Competiciones de Arena: la política se buscó específicamente contra el campo de la copa 7, por lo que es adecuada para participar en carreras y copas de ese entorno.
- Evaluación comparativa de políticas: sirve como referencia de liga frente a las 12 redes de copa públicas contra las que se entrenó.
- Integración en pipelines de robótica con ONNX Runtime: al ser un único `policy.onnx` con normalizador embebido, se puede desplegar en entornos embebidos sin dependencias de framework de RL.
- Seguimiento de resultados en iPhone: el autor publica las carreras y copas de Arena a través de la app QuackPack, útil para monitorizar el rendimiento de esta política en competición.
- Base para nuevos fine-tunes de liga: al derivar de `microduck-songkran-duck-tug13` y documentar rama y commit de entrenamiento, sirve como punto de partida reproducible para otras mezclas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tabla de clasificación construida sobre la tabla de la copa 7 de jrubiosainz y una búsqueda en la física de Arena, pero no incluye cifras de rendimiento, recompensas ni posiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; por el tamaño declarado del repositorio y el formato ONNX, es plausible su ejecución en CPU, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: ONNX Runtime y el daemon `robotctl` de microduck mediante `policy load`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponible, más allá de la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| GinDuck/microduck-tug-norris-c7 | Política RL ONNX para microduck | 61-D / 14 acciones a 50 Hz | no disponible | Hugging Face (0 descargas) |
| DenRakEiw/microduck-songkran-duck-tug13 | Política RL para microduck (modelo base) | no disponible | no disponible | Hugging Face |
| tug12 | Política RL para microduck (mezclada en el fine-tune) | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar la viabilidad de uso comercial.
- El modelo se entrenó y buscó contra el campo de la copa 7 y 12 redes públicas concretas; su rendimiento fuera de ese entorno de Arena no está documentado.
- Es un controlador específico del robot microduck (61-D de observación, 14 acciones, 50 Hz); no es transferible a otras plataformas sin reentrenamiento.
- El export se realizó desde un checkout con cambios sin confirmar, lo que compromete la reproducibilidad exacta del entrenamiento.
- No se especifica la arquitectura interna ni el número de parámetros, lo que dificulta estimar requisitos de cómputo y latencia.
- No hay datos de sesgos, alucinación ni comportamiento en condiciones fuera de distribución; en robótica, esto se traduce en riesgo de fallos de marcha no caracterizados.
- El repositorio no registra descargas ni likes, por lo que no existe validación comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-c7
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- App QuackPack (Arena on iPhone): https://www.imundo.ch/quackpack/
