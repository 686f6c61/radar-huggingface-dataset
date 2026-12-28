# DenRakEiw/microduck-gradient-ascent-v15-own-policy-0702

## Resumen

`DenRakEiw/microduck-gradient-ascent-v15-own-policy-0702` es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada en Hugging Face dentro de la categoría `microduck` con pipeline `robotics`. El autor, DenRakEiw, la presenta como una entrada de Arena (competición de locomoción en simulación): no es un modelo de lenguaje, sino una política de refuerzo que consume una observación de 61 dimensiones y emite 14 acciones a 50 Hz.

Técnicamente, el autor indica haber entrenado una red propia y más pequeña (dos capas ocultas de 256 unidades) que además observa altura, velocidad y distancia, inicializada desde la política de `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y optimizada para velocidad con PPO en una copia GPU del motor físico de la Arena. Sin embargo, el artefacto publicado con ese nombre no contiene esa red: contiene únicamente la reproducción de cinco ejecuciones grabadas en los cinco puntos de inicio oficiales, reconocidos por la pose inicial, y las delega en una red anterior (`songkran-duck_6027`) para cualquier otro punto de partida.

Su relevancia es acotada pero ilustrativa: documenta de forma explícita un caso de política híbrida (replay de trayectorias registradas más política de respaldo), un patrón de competición habitual en la Arena de microduck, y muestra el formato de empaquetado de políticas de microduck con normalizador de observaciones incrustado en `policy.onnx`. Para un desarrollador que evalúe el modelo como pieza reutilizable, el punto crítico es que no se distribuyen los pesos de la red ganadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos capas ocultas de 256 unidades (según el autor); el artefacto publicado contiene un mecanismo de reconocimiento de pose inicial con replay de cinco trayectorias y una política anterior de respaldo (`songkran-duck_6027`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones y 14 acciones a 50 Hz, política de ejecución continua |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no de texto) |
| Licencia | no disponible (la model card no la declara; incluye una "regla de honor" no vinculante de atribución si se reutilizan sus ejecuciones) |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones incrustado) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card describe una política de control continuo para microduck con un espacio de observación de 61 dimensiones y 14 acciones, ejecutada a 50 Hz. El autor afirma haber entrenado una red nueva y más pequeña (dos capas ocultas de 256 neuronas) que añade altura, velocidad y distancia a la observación; primero aprendería a caminar a partir de la política distribuida por `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y después se optimizaría para velocidad con PPO en una copia GPU de la física de la Arena. Como señal de referencia de ritmo (distancia sobre tiempo) se citan `jrubiosainz/microduck-hill-d36-own-policy-64d902d3`, `jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` y `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae`, sin reutilizar acciones grabadas de ellas. El autor declara además que no se usa ninguna carrera registrada de dafrost22, y que el código se escribió con agentes de IA.

El detalle decisivo es que la red entrenada no se incluye en el repositorio: según el autor, la Arena no proporciona a las entradas las variables de altura, velocidad y distancia que esa red necesita. El archivo publicado reproduce cinco carreras grabadas en los cinco puntos de inicio oficiales, identificados por la pose de partida, y recurre a una red propia anterior (`songkran-duck_6027`) desde cualquier otro inicio. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

## Capacidades

- Locomoción cuadrúpeda simulada para microduck a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Replay determinista de cinco trayectorias registradas, seleccionadas por reconocimiento de la pose de inicio.
- Política de respaldo continua para puntos de partida distintos de los cinco oficiales.
- Normalización de observaciones integrada en `policy.onnx`, de modo que la entrada es la observación en bruto.
- Carga como slot de política mediante `robotctl` y `manifest.json` compatible con el esquema 2.
- Pensamiento multimodal, tool calling, generación de texto, código, matemáticas, visión o audio: no aplica; no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción con PPO: usar la política de respaldo como punto de partida y como referencia de ritmo en una réplica GPU del motor físico de la Arena, gracias a que la red base está pensada para seguir entrenando.
- Reproducción de resultados de competición: reejecutar exactamente las cinco carreras de arena registradas sobre los cinco puntos de inicio oficiales para comparar métricas de distancia y tiempo frente a otras entradas.
- Línea base en una Arena propia: emplearla como suelo de referencia (0,702 s según el autor) al evaluar políticas nuevas sobre los mismos cinco inicios.
- Docencia y demostración de RL robótico: mostrar el ciclo completo de importación, entrenamiento con PPO y carga de una política en microduck a través de `robotctl policy load`, sin necesidad de entrenamiento propio.
- Estudio del formato de manifiesto de políticas: `manifest.json` y `policy.onnx` sirven de plantilla verificable para empaquetar políticas según el esquema 2 del demonio de microduck.
- Análisis de políticas híbridas replay-más-red-de-respaldo: caso documentado para evaluar riesgos de generalización cuando la red entrenada no se distribuye junto con las trayectorias.
- Simulación educativa: no es apta para control de un robot físico; su uso queda limitado a entornos simulados y a tareas de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara un resultado de competición de 0,702 s denominado "Gradient Ascent v15", sin especificar la métrica completa ni el conjunto de comparación, y advierte de que el artefacto publicado no contiene la red que lo consiguió.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se publican pesos de la red entrenada, por lo que la huella efectiva es la del replay y la política de respaldo, sin cifras confirmadas.
- GPU recomendadas: el entrenamiento con PPO se realizó, según el autor, en una copia GPU de la física de la Arena; no se especifica modelo concreto.
- Consumer GPU: no disponible; al tratarse de una política de 61 entradas y 14 salidas con dos capas de 256 unidades, la inferencia debería caber en CPU, aunque no hay estimaciones publicadas que lo confirmen.
- Opciones de despliegue: `policy.onnx` mediante el runtime de microduck, carga con `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v15-own-policy-0702`; el entrenamiento se realiza en `pollen-robotics/microduck_rl`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; la tasa de control declarada es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Contexto | Licencia | Autor declara uso de |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-gradient-ascent-v15-own-policy-0702` | Replay de 5 ejecuciones + red de respaldo | 61-D / 14 acciones a 50 Hz | No aplica | no disponible | Red propia anterior (`songkran-duck_6027`) como respaldo |
| `dafrost22/microduck-rosscomp-hill-get-your-own-policy` | Política de referencia base | 61-D / 14 acciones a 50 Hz | No aplica | no disponible | Es el modelo base del finetune |
| `jrubiosainz/microduck-hill-d36-own-policy-64d902d3` | Política propia | 61-D / 14 acciones a 50 Hz | No aplica | no disponible | Referencia de ritmo, sin reutilizar acciones |
| `jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` | Política propia | 61-D / 14 acciones a 50 Hz | No aplica | no disponible | Referencia de ritmo, sin reutilizar acciones |
| `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` | Política propia | 61-D / 14 acciones a 50 Hz | No aplica | no disponible | Referencia de ritmo, sin reutilizar acciones |

No hay resultados de rendimiento comparativos publicados en la información disponible, por lo que no es posible establecer un orden entre estas entradas más allá de lo que declara la propia model card.

## Limitaciones y advertencias

- El archivo publicado no contiene la red entrenada que logra el resultado declarado: solo reproduce cinco carreras registradas y usa una red anterior para el resto de inicios. Cualquier evaluación fuera de esos cinco puntos de partida mide otra política.
- Simulación únicamente: el autor indica explícitamente que no debe usarse en un robot real.
- Licencia no declarada: no hay término legal explícito de uso comercial ni de redistribución; la "regla de honor" sobre nombrar el pato `DenRakEiw's Unpaid Intern` si se reutilizan las ejecuciones no es una condición contractual.
- Trazabilidad de entrenamiento parcial: el export se hizo desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), lo que dificulta reproducir el entrenamiento exacto.
- Código escrito con agentes de IA según el propio autor, sin auditoría publicada.
- Dependencia de la física de la Arena: el ajuste fino con PPO se hizo contra una copia GPU de ese motor, de modo que el comportamiento puede degradarse en un simulador con parámetros distintos.
- Normalizador incrustado: cambiar a otra distribución de observaciones sin recalibrar el normalizador invalida la política.
- Sin información sobre sesgos, idioma o capacidades de lenguaje, porque no es un modelo de ese tipo.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v15-own-policy-0702
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Referencia de ritmo 3: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Esquema del manifiesto: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
