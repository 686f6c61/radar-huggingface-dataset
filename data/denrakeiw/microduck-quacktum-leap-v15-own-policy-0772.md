# DenRakEiw/microduck-quacktum-leap-v15-own-policy-0772

## Resumen

`DenRakEiw/microduck-quacktum-leap-v15-own-policy-0772` es una política de locomoción para el robot bípedo de bajo coste microduck de Pollen Robotics, distribuida como fichero ONNX y etiquetada para el pipeline `robotics`. La entrada corresponde a una competición simulada (Arena) y declara explícitamente que no está pensada para un robot físico. El autor, DenRakEiw, parte de la política base `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y entrena una red propia más pequeña (dos capas ocultas de 256 unidades) que además observa altura, velocidad y distancia.

El modelo resuelve un problema de control: generar una marcha (gait) perpetua a 50 Hz a partir de una observación de 61 dimensiones y 14 acciones. La relevancia es acotada pero concreta: sirve como ejemplo reproducible de un flujo de entrenamiento por refuerzo (PPO en una copia GPU de la física de la Arena) y de empaquetado de una política en ONNX con normalizador de observaciones integrado.

Un detalle crítico: la model card indica que la red entrenada no se incluye en el repositorio, porque la Arena no expone altura, velocidad y distancia a las entradas. El fichero `policy.onnx` reproduce cinco carreras grabadas reconocidas por la pose de inicio; desde cualquier otra pose de arranque recurre a una red anterior del autor (`songkran-duck_6027`). Es, por tanto, más un artefacto de competición con reproducción de trayectorias que una política general de locomoción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con dos capas ocultas de 256 unidades (política de control; MLP) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |
| Espacio de observación | 61 dimensiones (incluye altura, velocidad y distancia en la red propia) |
| Espacio de acciones | 14 acciones |
| Frecuencia de control | 50 Hz |
| Comportamiento | Política perpetua (marcha continua hasta recibir orden de parada) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política es una red de dos capas ocultas de 256 neuronas que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz. El autor la describe como una red nueva y más pequeña que la de la política base de dafrost22, y añade tres entradas adicionales: altura, velocidad y distancia. El normalizador de observaciones está integrado en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto.

El entrenamiento se realizó en dos fases: primero, imitación o aprendizaje de la marcha de la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy` (cuya model card invita a continuar entrenando desde ella); después, optimización de velocidad con PPO sobre una copia en GPU de la física de la Arena. Para parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) las políticas `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` y `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89`, sin reutilizar acciones grabadas de ellas. El autor declara que no se emplea ninguna carrera grabada de dafrost22. El código se desarrolló con agentes de IA y el entrenamiento proviene del repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

La innovación técnica destacable no es arquitectónica sino de empaquetado y competición: la red entrenada no se distribuye (la Arena no le proporciona las entradas de altura, velocidad y distancia), y el ONNX exportado reproduce cinco carreras grabadas sobre los cinco arranques oficiales, reconocidas por la pose de inicio, recurriendo a una política anterior (`songkran-duck_6027`) para cualquier otro arranque.

## Capacidades

- Generación de una marcha continua (gait) perpetua para el robot microduck a 50 Hz.
- Control de locomoción bípeda a partir de observaciones de 61 dimensiones y 14 acciones.
- Reconocimiento de la pose de inicio para seleccionar una de las cinco trayectorias grabadas.
- Reproducción acelerada de las cinco carreras oficiales de la Arena, optimizadas mediante una búsqueda propia del autor.
- Ejecución de una política de respaldo (`songkran-duck_6027`) cuando la pose de arranque no coincide con ninguna de las cinco registradas.
- Carga como gait en una ranura de política del demonio microduck mediante `robotctl policy load`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Competición simulada en la Arena de microduck: la política está diseñada para puntuar en los cinco arranques oficiales, con carreras grabadas y aceleradas por búsqueda propia; es adecuada porque el artefacto reconoce esas poses de inicio y reproduce las trayectorias optimizadas.
- Banco de pruebas de pipelines de RL para robótica: sirve para validar un flujo completo de entrenamiento PPO sobre física en GPU, exportación a ONNX e integración de un normalizador de observaciones, dado que el repositorio de entrenamiento y la rama están identificados.
- Punto de partida para fine-tuning de políticas: la model card invita explícitamente a entrenar políticas propias a partir de esta entrada como profesor, lo que resulta útil para experimentar con redes pequeñas (dos capas de 256) en lugar de arquitecturas mayores.
- Integración y prueba de la herramienta `robotctl`: permite verificar la carga de políticas en ranuras, la lectura de `manifest.json` según el esquema 2 y el manejo de observaciones en bruto con normalizador embebido.
- Estudio de comportamiento de políticas de respaldo: útil para analizar cómo se degrada el control cuando la pose de inicio no está cubierta y se delega en una red anterior (`songkran-duck_6027`).
- Docencia y divulgación sobre control por refuerzo en robótica de bajo coste: un caso compacto (61 observaciones, 14 acciones, 50 Hz) para explicar observación, acción, frecuencia de control y empaquetado de políticas.
- No es adecuado para despliegue en un robot físico: la propia model card indica "simulation only, not for a real robot".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es el tiempo de 0,772 s asociado a la entrada "Quacktum Leap v15" en la Arena, sin contexto suficiente (distancia, condiciones, comparación) para construir una tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la red descrita tiene dos capas ocultas de 256 unidades, lo que sugiere un requisito mínimo, aunque no se publica cifra.
- GPU recomendadas: no disponible. El entrenamiento se realizó con PPO sobre una copia en GPU de la física de la Arena, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de la red, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga en el demonio microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v15-own-policy-0772`; ejecución del fichero `policy.onnx` con un runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la frecuencia de control declarada es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v15-own-policy-0772 | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Pública en Hugging Face |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL (modelo base) | no disponible | no disponible | no disponible | Pública en Hugging Face |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política RL (referencia de ritmo) | no disponible | no disponible | no disponible | Pública en Hugging Face |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Política RL (referencia de ritmo) | no disponible | no disponible | no disponible | Pública en Hugging Face |

La comparación se limita a los modelos citados en la propia model card; no se dispone de parámetros, contexto ni métricas de rendimiento de las alternativas.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo es solo para simulación y no para un robot real.
- La red entrenada no está incluida en el repositorio: el ONNX reproduce cinco carreras grabadas y depende de la pose de inicio para seleccionarlas.
- Desde cualquier pose de arranque distinta de las cinco oficiales, el comportamiento lo determina una red anterior del autor (`songkran-duck_6027`), no la política descrita.
- Licencia no disponible: no hay autorización explícita de uso comercial más allá de la invitación informal de la model card a reutilizar la política como profesor o a editar las carreras grabadas.
- La model card impone una "regla de la casa" no vinculante legalmente: si se pulen, editan o empalman las carreras grabadas, el autor pide que la política resultante se llame "DenRakEiw's Unpaid Intern".
- El entrenamiento se exportó desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), lo que dificulta la reproducibilidad exacta.
- El código se escribió con agentes de IA, según declara el autor.
- Sin datos de sesgos, alucinación o cobertura idiomática: no aplican a un modelo de control, pero tampoco se documenta el dominio de estados cubierto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v15-own-policy-0772
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
