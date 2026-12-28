# DenRakEiw/microduck-git-pull-force-v17zv-169641

## Resumen

`microduck-git-pull-force-v17zv-169641` es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. La política está publicada por el usuario DenRakEiw y deriva por ajuste fino (finetune) del modelo `jrubiosainz/microduck-tug-r906-2803c556`, del que hereda buena parte de su comportamiento. Su nombre interno, "Git Pull --force", la identifica como una política perpetua que ejecuta una marcha continua (gait) hasta recibir instrucciones contrarias.

El modelo resuelve un problema concreto de robótica: proporcionar una política de locomoción/forcejeo (tug of war) cargable directamente en una ranura de política del demonio `robotctl` del robot microduck. Observa un vector de 61 dimensiones y emite 14 acciones a 50 Hz, y se distribuye en formato ONNX con el normalizador de observaciones ya embebido en `policy.onnx`, de modo que se alimenta con observaciones crudas.

El modelo es relevante ahora por su carácter experimental y su metodología transparente: combina una red propia entrenada por self-play ("cup network") con cinco "rating bouts" que son cintas de acciones fijas tomadas de trabajos de otros autores (jrubiosainz, alinalabaz). El repositorio tiene tamaño 0.0 GB según Hugging Face, 0 descargas y 0 likes en el momento de la consulta, y la model card advierte explícitamente: **"Simulation only, not for a real robot"** (solo simulación, no para un robot real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para RL; red neuronal con salida ONNX; detalles de capas no especificados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política reactiva de control; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | No disponible (únicamente formato ONNX) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal (número de capas, tamaño de capas ocultas ni tipo de conexiones). Lo que sí se especifica es la interfaz de la política: observación de 61 dimensiones (en crudo, el normalizador está embebido en el archivo ONNX) y 14 dimensiones de acción, con frecuencia de control de 50 Hz. La política es "perpetua": una vez cargada ejecuta la marcha de forma continua hasta que se le indica lo contrario.

El entrenamiento combina dos fuentes de comportamiento. Por un lado, una "cup network" propia entrenada mediante self-play y promediada a partir de los checkpoints del autor, que juega todos los combates de copa (cup bouts), igual que en versiones anteriores v16 y v17zu. Por otro, cinco "rating bouts" que son cintas de acciones fijas, remezcladas y en su mayoría atribuidas a otros autores (jrubiosainz y alinalabaz), con valores de "bout" entre 169.233996 cm y 170.305324 cm. La única modificación local de DenRakEiw es una mejora marginal de +0.000411 cm en la semilla 4 (de 170.304912 cm a 170.305324 cm). El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

## Capacidades

- Locomoción continua (gait) del robot microduck a 50 Hz mediante una política perpetua cargable en una ranura de política.
- Control reactivo a partir de observaciones brutas de 61 dimensiones, sin preprocesado manual (normalizador embebido en ONNX).
- Comportamiento de forcejeo ("tug of war") derivado de los bouts de evaluación compartidos con modelos de otros autores.
- Carga directa en el demonio `robotctl` mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zv-169641`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control robótico.

## Casos de uso

- **Investigación en locomoción con RL sobre microduck**: sirve como política base o checkpoint intermedio para probar el flujo de carga de políticas en el demonio `robotctl` y como punto de partida para experimentos de self-play.
- **Entornos de simulación de forcejeo (tug of war)**: la política incluye tanto la "cup network" propia como cinco rating bouts fijos con medidas de distancia en centímetros, lo que permite reproducir evaluaciones comparables a las de los modelos base de jrubiosainz y alinalabaz.
- **Evaluación comparativa de políticas microduck**: las métricas en centímetros de cada bout (169.23 a 170.30 cm) ofrecen una base para contrastar rendimiento frente a otros modelos de la familia `microduck-tug-r*`.
- **Remezcla y fine-tuning experimental**: al ser un finetune de `jrubiosainz/microduck-tug-r906-2803c556` con un ajuste local mínimo (+0.000411 cm), sirve como referencia de cuánto aporta un ajuste local frente a mezclar bouts de terceros.
- **Pruebas de carga de manifiestos de política (schema 2)**: el `manifest.json` permite validar la integración de nuevos formatos de manifiesto en el daemon de microduck.
- **Reproducción de una política perpetua de 50 Hz**: útil para estudiar el comportamiento de marchas continuas sin condición de parada en el robot microduck dentro de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente valores de "bout" en centímetros para los cinco rating bouts, que se reproducen a continuación tal como aparecen:

| Bout | Origen del bout | Valor (cm) |
|---|---|---|
| Seed 1 | `jrubiosainz/microduck-tug-r906-2803c556` (búsqueda de jrubiosainz sobre `alinalabaz/microduck-tug-rating-v123`) | 169.719315 |
| Seed 2 | `jrubiosainz/microduck-tug-r906-2803c556` (búsqueda de jrubiosainz sobre `alinalabaz/microduck-tug-rating-v66`) | 169.233996 |
| Seed 3 | `alinalabaz/microduck-tug-rating-v142` (registrado desde `jrubiosainz/microduck-tug-r914-3ee3586d`) | 169.627488 |
| Seed 4 | Búsqueda de jrubiosainz sobre `alinalabaz/microduck-tug-rating-v116`, con mejora local de +0.000411 cm | 170.305324 |
| Seed 5 | `alinalabaz/microduck-tug-rating-v142` (búsqueda de alinalabaz sobre `jrubiosainz/microduck-tug-r810-3bb613a6`) | 169.321746 |

## Requisitos de hardware

- No disponible: la model card no especifica VRAM ni requisitos de GPU. El tamaño del repositorio aparece como 0.0 GB en Hugging Face y el artefacto es un único `policy.onnx`, por lo que es presumible que los requisitos de memoria sean mínimos, pero no se ha publicado cifra alguna.
- No disponible: no se indican GPUs recomendadas (A100, H100, RTX 4090 u otras).
- No disponible: no se indica compatibilidad con GPU de consumo; dado el formato ONNX y el carácter de política embebida en robot, no se ha publicado información al respecto.
- Despliegue: carga mediante el demonio `robotctl` en microduck (`sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zv-169641`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia.
- Latencia y throughput: no disponibles; únicamente se especifica la frecuencia de control de la política a 50 Hz.

## Comparativa con modelos similares

No disponible en cuanto a parámetros, contexto y licencia, ya que ninguno de los modelos de la familia publica esos datos en la información proporcionada. Sí se dispone de la relación de derivación y de los valores de bout de los que parte:

| Modelo | Relacion | Valor de bout (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zv-169641` | Finetune/remix de `jrubiosainz/microduck-tug-r906-2803c556` | 169.233996 a 170.305324 | No disponible | Hugging Face (0 descargas) |
| `jrubiosainz/microduck-tug-r906-2803c556` | Modelo base | Upstream de seeds 1, 2 y 4 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v142` | Fuente de bouts (seeds 3 y 5) | Upstream | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r914-3ee3586d` | Origen del bout de seed 3 | Upstream | No disponible | Hugging Face |

## Limitaciones y advertencias

- **Solo simulación**: la model card indica explícitamente "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar si su uso comercial está permitido.
- El modelo es una mezcla de redes propias y cintas de acciones fijas de terceros (jrubiosainz y alinalabaz); la model card pide que abran una discusión si algún autor objeta su reutilización, lo que introduce un riesgo de reclamación por atribución.
- La única contribución técnica local declarada es una mejora de +0.000411 cm en un bout, por lo que la mayor parte del comportamiento proviene de modelos ajenos.
- Entrenamiento exportado desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad exacta del entrenamiento.
- No se publican datos de arquitectura, parámetros ni licencia; imposible auditar el tamaño y el comportamiento interno de la red.
- Nula tracción en la comunidad (0 descargas, 0 likes); se trata de un experimento, no de un modelo consolidado.
- Al ser una política reactiva perpetua, no admite condición de parada por sí misma salvo que se le indique desde el orquestador.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zv-169641
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r906-2803c556
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del demonio de microduck
- Bouts de referencia: `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v142`, `alinalabaz/microduck-tug-rating-v116`, `jrubiosainz/microduck-tug-r914-3ee3586d`, `jrubiosainz/microduck-tug-r810-3bb613a6`
