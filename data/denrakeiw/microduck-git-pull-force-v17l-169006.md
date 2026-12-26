# DenRakEiw/microduck-git-pull-force-v17l-169006

## Resumen

`DenRakEiw/microduck-git-pull-force-v17l-169006` es una política de control por aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics, publicada en formato ONNX y etiquetada como tarea de robótica. El autor es el usuario de Hugging Face DenRakEiw y el modelo deriva por ajuste fino de `alinalabaz/microduck-tug-rating-v41`. No es un modelo de lenguaje: una política perpetua que asigna 14 acciones continuas a partir de observaciones de 61 dimensiones a 50 Hz para ejecutar una marcha (gait) en una ranura de política del robot.

El paquete combina dos componentes en un único fichero: una red propia de "Tug of War" entrenada por self-play y promediada a partir de checkpoints del autor, más cinco "rating bouts" fijos implementados como cintas de acciones (action tapes) remezcladas a partir de trabajos previos de alinalabaz y jrubiosainz. La propia model card advierte de forma explícita que es una simulación y no está destinada a un robot real ("Simulation only, not for a real robot").

Su relevancia es acotada y de nicho: sirve como ejemplo de política exportada con normalizador de observaciones embebido y manifiesto conforme al esquema 2 de microduck, así como de registro de una cadena de colaboración abierta entre varios autores en torno a un benchmark lúdico de fuerza de tracción (los resultados se expresan en centímetros, con valores entre 168,55 cm y 169,47 cm).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para control robótico entrenada con RL; detalles concretos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible; exportación en ONNX |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 de manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red: solo indica que se trata de una política perpetua para microduck con observación de 61 dimensiones y 14 acciones a 50 Hz, ejecutada en una ranura de política del robot. El normalizador de observaciones está integrado en `policy.onnx`, de modo que la inferencia recibe observaciones en bruto. El artefacto contiene dos partes: una red de "Tug of War" entrenada por el autor mediante self-play y promediada a partir de sus propios checkpoints, y cinco bouts de rating que no son redes sino cintas de acciones fijas remezcladas de otros modelos (semillas 1 a 5, con mediciones de 169,05822 cm, 169,12675 cm, 168,82380 cm, 169,46830 cm y 168,55785 cm).

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se documenta el número de tokens ni de pasos de entrenamiento, la composición de los datos, ni el uso de RLHF o DPO (no aplicables a este tipo de política). Tampoco se detalla el algoritmo de RL empleado. El componente de rating deriva de una cadena de mejoras sucesivas por búsqueda local y remezcla entre alinalabaz, jrubiosainz y el autor, partiendo de `alinalabaz/microduck-tug-rating-v20` a `v40`, además de `jrubiosainz/microduck-tug-r26-ef18844f`, `r27-8ad6477d`, `r30-1c749083`, `r31-42efc183`, `r32-ee4ff315`, `tug-cup8-a66-g66-centre` y `microduck-tug-cup7-rocm-2c9884b2` / `5a2c67fd`.

## Capacidades

- Generación de una marcha (gait) perpetua para el robot bípedo microduck, cargada en una ranura de política.
- Mapeo de observaciones de 61 dimensiones a 14 acciones a 50 Hz.
- Normalización de observaciones embebida en el modelo ONNX, sin preprocesado externo.
- Inclusión de cinco cintas de acciones fijas para bouts de rating de "Tug of War".
- Despliegue mediante `robotctl policy load` en el daemon de microduck.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en control con RL: cargar la política en el simulador de microduck para reproducir la marcha y estudiar cómo el self-play y el promediado de checkpoints afectan a la locomoción.
- Evaluación comparativa de políticas de tracción: usar las cinco cintas de acciones incluidas para reproducir los bouts de rating y comparar los resultados en centímetros frente a las políticas de alinalabaz y jrubiosainz que aparecen en la cadena de procedencia.
- Docencia y laboratorio de robótica blanda: servir de ejemplo mínimo de política ONNX con normalizador embebido y manifiesto conforme al esquema 2, exportable e inspeccionable por estudiantes.
- Integración en pipelines de `robotctl`: validar el flujo de carga de políticas por ranura (`sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17l-169006`) en entornos de desarrollo del daemon.
- Reproducibilidad de experimentos en la rama `denrakeiw-070` del repo `pollen-robotics/microduck_rl` (commit `6c0b5d452`), como referencia para regenerar o auditar el paquete.
- Benchmark lúdico de fuerza de tracción en simulación: el modelo actúa como participante en la competición de Tug of War entre políticas de la comunidad microduck, con una puntuación documentada de 169,00698 cm.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Puntuación global del paquete (git-pull-force-v17l) | 169,00698 cm |
| Semilla 1 (bout de alinalabaz/microduck-tug-rating-v41, sin cambios) | 169,05822 cm |
| Semilla 2 (de git-pull-force-v17c-169006) | 169,12675 cm |
| Semilla 3 (igual que en alinalabaz/microduck-tug-rating-v25) | 168,82380 cm |
| Semilla 4 (parte de alinalabaz/microduck-tug-rating-v36, 169,46828 cm) | 169,46830 cm |
| Semilla 5 (parte de jrubiosainz/microduck-tug-r45-ae0ff665, 168,55780 cm) | 168,55785 cm |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los valores anteriores son las puntuaciones específicas del benchmark de tracción de microduck documentadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es 0,0 GB y el fichero es un ONNX de política pequeña, pero no se dan cifras de parámetros ni de memoria.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en `pollen-robotics/microduck_rl` y la inferencia se ejecuta en el robot o en el simulador a 50 Hz, por lo que la política debería caber en hardware embebido o en cualquier GPU consumer.
- ¿Cabe en GPU consumer?: presumiblemente sí, aunque no se dispone de confirmación explícita en la información proporcionada.
- Opciones de despliegue: runtime `microduck` con `robotctl policy load`; el modelo se distribuye como `policy.onnx` más `manifest.json`.
- Latencia y throughput estimados: no disponibles; la cadencia de control es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Relación | Puntuación / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17l-169006 | Este modelo | 169,00698 cm</br>14 acciones, 61-D obs, 50 Hz | no disponible | Hugging Face, repo 0,0 GB |
| alinalabaz/microduck-tug-rating-v41 | Modelo base (finetune); bout de la semilla 1 y de la semilla 4 vía v36 | 169,05822 cm (semilla 1) | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r45-ae0ff665 | Origen del bout de la semilla 5 | 168,55780 cm | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v25 | Fuente de la semilla 3 | no disponible (la semilla 3 de este paquete marca 168,82380 cm) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte explícitamente: "Simulation only, not for a real robot". No debe desplegarse en un robot físico.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- El paquete incorpora cintas de acciones fijas procedentes de varios autores (alinalabaz, jrubiosainz, GinDuck); el propio autor pide que se abra una discusión si algún autor se opone, lo que introduce incertidumbre sobre la atribución y los derechos de uso.
- El repositorio pesa 0,0 GB y registra 0 descargas y 0 likes, por lo que no hay evidencia pública de validación externa.
- El autor indica que el modelo se exportó desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), lo que dificulta la reproducción exacta del entrenamiento.
- No hay información sobre sesgos, alucinación, limitaciones de idioma ni restricciones adicionales; estos conceptos de los modelos de lenguaje no aplican a una política de control robótico.
- La puntuación de 169,00698 cm es una medición específica de un benchmark lúdico de tracción en simulación, no un indicador general de robustez de la locomoción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17l-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v41
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Modelos citados en la procedencia: https://huggingface.co/alinalabaz/microduck-tug-rating-v36, https://huggingface.co/alinalabaz/microduck-tug-rating-v38, https://huggingface.co/alinalabaz/microduck-tug-rating-v25, https://huggingface.co/jrubiosainz/microduck-tug-r45-ae0ff665, https://huggingface.co/jrubiosainz/microduck-tug-r36-3bc3b22a
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
