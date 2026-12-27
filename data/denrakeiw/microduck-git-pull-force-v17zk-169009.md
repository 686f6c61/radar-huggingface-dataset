# DenRakEiw/microduck-git-pull-force-v17zk-169009

## Resumen

`DenRakEiw/microduck-git-pull-force-v17zk-169009` es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada como modelo de la librería `microduck` con pesos en formato ONNX. Se trata de un finetune (y, según la model card, un remix de cadenas de linaje) sobre `alinalabaz/microduck-tug-rating-v54`, orientado a la tarea de "tug of war" (tirar de una cuerda) simulada. El autor lo describe como una política perpetua que se ejecuta hasta que se le indica lo contrario a 50 Hz, con observaciones de 61 dimensiones y 14 acciones.

El interés práctico para un desarrollador es limitado: no es un modelo de lenguaje ni un sistema multimodal, sino un controlador de robótica de muy bajo nivel, marcado explícitamente como "simulation only, not for a real robot". El repositorio declara 0.0 GB de tamaño, 0 descargas y 0 likes, y no aporta especificaciones de parámetros ni de contexto. Su relevancia radica únicamente en el ecosistema microduck (daemon `robotctl` y repo de entrenamiento `pollen-robotics/microduck_rl`), donde este tipo de políticas se cargan en slots de política del robot.

La model card es extensa en la explicación del linaje de los "bouts" (tapes de 5 acciones) y muy escasa en métricas: no hay información de parámetros, cuantizaciones, licencia ni evaluación estandarizada. El contenido incluido más relevante es la combinación de una red "Cup" entrenada por self-play y cinco bouts de rating heredados y remezclados de otros autores, con distancias declaradas entre 168.55 y 169.47 cm.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal exportada a ONNX); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política perpetua; observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red más allá de indicar que es una política para microduck con observaciones de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz. El modelo combina dos componentes: una red "Cup" (red de Tug of War entrenada por el autor mediante self-play y promedio de checkpoints propios) y cinco "rating bouts" que son tapes de acciones fijas, obtenidas por remezcla de bouts de `alinalabaz` y `jrubiosainz` y ligeramente mejoradas mediante búsqueda local del propio autor. La sección de entrenamiento apunta al repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

No se reportan datos como número de tokens (no aplica), episodios, pasos de entrenamiento, recompensas, composición del dataset ni uso de RLHF/DPO. Tampoco se documenta ninguna innovación técnica del tipo decodificación especulativa o atención lineal; lo único técnicamente reseñable es que el normalizador de observaciones está integrado en `policy.onnx`, de modo que se alimentan observaciones en bruto.

## Capacidades

- Control locomotor de tipo "tug of war" para el robot microduck en simulación: la política ejecuta un gesto de tirar de cuerda de forma continua.
- Política perpetua: se ejecuta de forma indefinida hasta que se detiene explícitamente, lo que permite cargarla en un slot de política del robot.
- Observaciones en bruto de 61 dimensiones y salida de 14 acciones a 50 Hz, con normalizador embebido en el ONNX.
- Inferencia en ONNX, apta para el daemon `robotctl` del ecosistema microduck.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso orientado a agentes, en el sentido habitual de la expresión.

## Casos de uso

- Evaluación de políticas en el simulador microduck: cargar el modelo en un slot mediante `robotctl policy load` y comparar su comportamiento en episodios de "tug of war" frente a otras políticas del mismo ecosistema.
- Reproducción de la línea de investigación comunitaria: el modelo permite reproducir el linaje documentado de bouts entre `alinalabaz`, `jrubiosainz` y `DenRakEiw` y verificar qué aporta cada remezcla.
- Base para búsqueda local adicional: al ser un remix con distancias declaradas entre 168.55 y 169.47 cm, sirve como punto de partida para probar nuevas mejoras en el mismo simulador.
- Pruebas de integración del daemon `robotctl` y del esquema 2 de `manifest.json`: debido a que incluye el normalizador en el modelo, es útil para validar el pipeline de carga de políticas en el simulador.
- Referencia educativa sobre entrenamiento por self-play en robótica: junto al repo `pollen-robotics/microduck_rl` y la rama `denrakeiw-070`, permite estudiar cómo se exporta una política a ONNX y se documenta un linaje de bouts.
- Comparación de estrategias de control en competiciones comunitarias: el autor hace referencia a competiciones Tug Norris/GinDuck con los mismos bouts, por lo que este modelo puede emplearse para evaluar qué política rinde mejor en el simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada en la model card son las distancias (en cm) de los cinco rating bouts, que son datos del linaje y no una evaluación estandarizada:

| Bout | Distancia (cm) | Origen declarado |
|---|---|---|
| Seed 1 | 169.07048 | `alinalabaz/microduck-tug-rating-v54` + búsqueda local del autor |
| Seed 2 | 169.12692 | `jrubiosainz/microduck-tug-r169-7bcb0965` + búsqueda local del autor |
| Seed 3 | 168.82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d`, sin cambios |
| Seed 4 | 169.46934 | `alinalabaz/microduck-tug-rating-v54`, sin cambios |
| Seed 5 | 168.55801 | `alinalabaz/microduck-tug-rating-v49`, sin cambios |

No se reportan MMLU, HumanEval, GSM8K ni ningún benchmark estándar, por no ser aplicables a este tipo de política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no declara parámetros; un controlador ONNX para microduck con observación de 61 dimensiones y 14 acciones es, en la práctica, ligero.
- GPU recomendadas: no disponible. Al tratarse de una política de control a 50 Hz con ONNX, no requiere GPU de datacenter como A100 o H100; lo habitual es ejecutar en la CPU del host del daemon o en hardware embarcado.
- Cabe en GPU de consumo: no disponible como dato explícito, pero por el perfil del modelo (política de control, no LLM) no se espera que requiera una RTX 4090 ni similar.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zk-169009` según la model card; `policy.onnx` y `manifest.json` (esquema 2) son los artefactos a servir. vLLM, llama.cpp, Ollama y TGI no son aplicables.
- Latencia y throughput: requisito de 50 Hz (20 ms por paso) por diseño en el ecosistema microduck; no se reportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zk-169009` | Política RL ONNX (microduck) | no disponible | no aplica | Distancias de bouts 168.55–169.47 cm | no disponible | HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v54` | Política RL (modelo base) | no disponible | no aplica | Referenciado en los bouts (169.07048 cm) | no disponible | HF |
| `jrubiosainz/microduck-tug-r134-d7d8e28d` | Política RL | no disponible | no aplica | 168.82381 cm en seed 3 | no disponible | HF |
| `GinDuck` (Tug Norris) | Referencia de bouts | no disponible | no aplica | Mismos bouts según la model card | no disponible | Comunidad |

La comparación es directa porque todos los modelos de la serie `microduck-tug` comparten observación (61-D), acciones (14) y frecuencia (50 Hz). No se dispone de parámetros, licencia ni métricas estandarizadas para ninguno, por lo que la única diferencia verificable es la procedencia y la distancia de los bouts declarados.

## Limitaciones y advertencias

- Uso restrictivo declarado por el autor: "Simulation only, not for a real robot". No debe cargarse en hardware físico.
- Licencia no disponible; sin licencia explícita no hay autorización declarada para uso comercial ni redistribución.
- No se reportan sesgos, pero la ausencia de licencia y de autorización expresa es un riesgo legal relevante.
- Riesgo de alucinación no aplicable (no es un modelo generativo de lenguaje); el comportamiento está restringido a la acción de tirar de la cuerda simulada.
- Limitaciones contextuales: no maneja texto, idioma ni tareas generales; sólo la observación de 61 dimensiones del simulador.
- Linaje complejo: los bouts provienen de numerosos modelos de `alinalabaz`, `jrubiosainz` y del propio autor; el autor pide que se abra una discusión si algún autor se opone, lo que deja abierta la posibilidad de reclamaciones.
- Reproducibilidad dudosa: la exportación se hizo "from a checkout with uncommitted changes", sin detalles de hiperparámetros, semillas ni duración del entrenamiento.
- Repositorio vacío (0.0 GB) y sin descargas ni likes: no verificable que los artefactos `policy.onnx` y `manifest.json` estén disponibles y completos.
- El autor advierte de que las mejoras propias fueron "very slightly" mediante búsqueda local, por lo que el modelo probablemente no representa una mejora sustancial respecto a `alinalabaz/microduck-tug-rating-v54`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zk-169009
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v54
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Línea de bouts referenciada: `alinalabaz/microduck-tug-rating-v45` a `v54`, `jrubiosainz/microduck-tug-r134-d7d8e28d`, `jrubiosainz/microduck-tug-r169-7bcb0965`, `jrubiosainz/microduck-tug-r176-b1013582`, entre otros.
