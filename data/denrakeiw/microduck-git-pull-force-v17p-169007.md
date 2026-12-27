# DenRakEiw/microduck-git-pull-force-v17p-169007

## Resumen

microduck-git-pull-force-v17p-169007 es una política de control para el robot bípedo microduck de Pollen Robotics, distribuida en formato ONNX y etiquetada para la tarea de robotics dentro de la librería microduck. No es un modelo de lenguaje: es un agente de refuerzo que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse de forma perpetua como una marcha cargada en un slot de política del daemon `robotctl`.

El modelo es un fine-tune (o, según la model card, un "remix") de jrubiosainz/microduck-tug-r58-2a220366 y combina dos componentes en un mismo archivo: una red de "cup" propia, entrenada por self-play y promediada a partir de checkpoints propios, y cinco "rating bouts" fijados como cintas de acciones que provienen de búsquedas sucesivas encadenadas entre DenRakEiw, jrubiosainz y alinalabaz. Los identificadores numéricos del nombre (169.00701 cm) y de las semillas (168.55789 cm a 169.46833 cm) corresponden a las distancias registradas en esos bouts.

Su relevancia es acotada pero concreta: forma parte de una serie iterativa de políticas para el benchmark interno de "tug of war" del microduck, donde cada versión mejora marginalmente la distancia de tracción respecto a la anterior mediante búsqueda local y encadenamiento de cintas. No hay información sobre arquitectura de red, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL para control robótico; red neuronal no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones, control a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del policy manifest de microduck) |

Dimensiones de interfaz: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que se alimentan observaciones en bruto.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal (capas, tamaño de hidden state, tipo de política). Lo que sí se especifica es el marco de entrenamiento: reinforcement learning con self-play sobre el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La red "Cup" fue entrenada por el autor y promediada a partir de checkpoints propios.

El resto del comportamiento se compone de cinco bouts de rating fijos, definidos como cintas de acciones (action tapes) obtenidas por búsqueda iterativa entre varios autores. El encadenamiento documentado incluye, entre otros, jrubiosainz/microduck-tug-r58-2a220366, jrubiosainz/microduck-tug-r56-c24e33d8, jrubiosainz/microduck-tug-r49-0963c7b2, alinalabaz/microduck-tug-rating-v41 y v42, alinalabaz/microduck-tug-rating-v25 y v38, y versiones previas propias (v17c, v17g, v17i, v17j, v17m, v17o). Las cintas se fueron refinando por turnos entre jrubiosainz, alinalabaz y DenRakEiw. No se especifica el algoritmo de RL (PPO, SAC, etc.), el número de pasos de entrenamiento ni la composición de los datos de simulación.

## Capacidades

- Control locomotor bípedo perpetuo del robot microduck: ejecuta una marcha continua hasta que se le indica lo contrario.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Ejecución de una tarea de "tug of war" (tracción sostenida) evaluada en centímetros, con cinco bouts de rating fijos embebidos.
- Carga como política en un slot del daemon `robotctl` mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17p-169007`.
- Observaciones en bruto: el normalizador está incluido en el ONNX, sin preprocesado externo.
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto: no es un modelo de lenguaje.
- Funcionamiento exclusivamente en simulación; la model card advierte explícitamente que no está destinado a un robot real.

## Casos de uso

- Evaluación de políticas en simulación: cargar la política en un entorno simulado del microduck para reproducir los bouts de rating y medir la distancia de tracción (169.00701 cm en el bout principal) frente a versiones anteriores de la serie.
- Benchmark interno de la serie tug: servir como referencia de comparación para nuevas políticas v18 y posteriores, dado que las cintas de acciones permiten reproducibilidad exacta de los bouts.
- Investigación en self-play robótico: estudiar cómo evoluciona una política de tracción cuando se combina una red entrenada por self-play con cintas de acciones optimizadas por búsqueda local de varios autores.
- Desarrollo de pipelines de RL para microduck: usar el repositorio `pollen-robotics/microduck_rl` (rama `denrakeiw-070`) como base reproducible para entrenar variantes de la política.
- Integración con el daemon `robotctl`: probar el flujo completo de carga de políticas en slots y el formato `manifest.json` schema 2 en un entorno de desarrollo.
- Análisis de robustez de marchas continuas: al ser una política perpetua a 50 Hz, permite medir deriva, estabilidad y consumo de acciones en episodios largos dentro del simulador.

## Benchmarks y rendimiento

La model card no publica métricas de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros), ya que no es un modelo de lenguaje. Los únicos datos cuantitativos son las distancias de tracción de los bouts de rating, presentadas como identificadores en el nombre del modelo y en la descripción:

| Componente | Distancia (cm) | Origen |
|---|---|---|
| Bout principal del modelo | 169.00701 | Red Cup propia + cintas |
| Seed 1 | 169.05827 | jrubiosainz/microduck-tug-r58-2a220366 (sin cambios) |
| Seed 2 | 169.12675 | git-pull-force-v17c-169006 |
| Seed 3 | 168.82380 | Igual que en alinalabaz/microduck-tug-rating-v25 |
| Seed 4 | 169.46833 | jrubiosainz/microduck-tug-r56-c24e33d8 (sin cambios) |
| Seed 5 | 168.55789 | alinalabaz/microduck-tug-rating-v42 + búsqueda local leve |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se distribuye como `policy.onnx` y el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto muy pequeño, pero no se confirma el tamaño exacto del archivo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible, aunque por el contexto de política de RL para un robot de 61-D de observación es plausible que sea de muy baja huella; no confirmado.
- Opciones de despliegue: runtime de microduck mediante `robotctl policy load <slot> <repo>`; ejecución ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: frecuencia de control de 50 Hz (periodo de 20 ms por paso); no se publican latencias medidas en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-git-pull-force-v17p-169007 | Política RL (ONNX), fine-tune | no disponible | 61-D obs, 14 acciones, 50 Hz | no disponible | HF, 0 descargas, 0 likes |
| jrubiosainz/microduck-tug-r58-2a220366 | Política RL (modelo base) | no disponible | misma interfaz microduck | no disponible | HF |
| alinalabaz/microduck-tug-rating-v42 | Política RL (fuente de cintas) | no disponible | misma interfaz microduck | no disponible | HF |
| git-pull-force-v17o-169007 | Política RL (versión previa de la serie) | no disponible | misma interfaz microduck | no disponible | HF |

La comparación cuantitativa entre estas variantes se limita a las distancias de tracción en los bouts (entre 168,55 cm y 169,47 cm según la semilla). No hay datos de parámetros, contexto ni licencia para ninguno de los modelos comparables.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- El modelo combina una red propia con cintas de acciones derivadas de trabajos de terceros (jrubiosainz, alinalabaz, GinDuck); el autor pide abrir una discusión si algún autor original presenta objeciones, lo que introduce un riesgo de atribución y de derechos sobre partes del artefacto.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`): la reproducibilidad exacta del entrenamiento no está garantizada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no aplica en el sentido habitual; la interfaz está fijada a observaciones de 61 dimensiones y 14 acciones.
- Sin descargas ni likes en el momento de la consulta: no existe validación comunitaria ni informes independientes de funcionamiento.
- Dependencia del daemon `robotctl` y del formato `manifest.json` schema 2: cambios de versión en el daemon pueden romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17p-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r58-2a220366
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `denrakeiw-070`, commit `6c0b5d452`): https://github.com/pollen-robotics/microduck_rl
- Fuentes de cintas citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v42, https://huggingface.co/jrubiosainz/microduck-tug-r56-c24e33d8, https://huggingface.co/jrubiosainz/microduck-tug-r49-0963c7b2
