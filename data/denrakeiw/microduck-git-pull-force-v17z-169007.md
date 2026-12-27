# DenRakEiw/microduck-git-pull-force-v17z-169007

## Resumen

microduck-git-pull-force-v17z-169007 es una política de control para el robot microduck de Pollen Robotics, publicada por el usuario DenRakEiw como fine-tuning (o más bien remezcla) de jrubiosainz/microduck-tug-r104-f4db2341. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo orientada a robótica, empaquetada en ONNX y pensada para ejecutarse en el daemon del robot a 50 Hz con observaciones de 61 dimensiones y 14 acciones.

El modelo combina dos componentes en un único fichero: una red de "copa" (Tug of War) entrenada por auto-juego (self-play) a partir de checkpoints propios, y cinco "rating bouts" que son cintas de acciones fijas resultantes de un proceso largo de búsqueda local iterada entre varios autores (DenRakEiw, jrubiosainz, alinalabaz y GinDuck). El resultado declarado es de 169.00717 cm, lo que indica una métrica de distancia del torneo Tug of War.

Su relevancia es acotada: se trata de un artefacto experimental de simulación, explícitamente marcado como no apto para un robot real, con cero descargas y cero likes en el momento de la consulta, tamaño de repositorio de 0.0 GB y sin licencia ni idiomas declarados. Es interesante únicamente como ejemplo del ecosistema de políticas RL colaborativas para microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL en ONNX; detalles de red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; observación de 61 dimensiones, ejecución perpetua a 50 Hz) |
| Tipos de cuantizacion | No disponible (exportación ONNX; normalizador de observaciones integrado en policy.onnx) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La arquitectura concreta de la red no se detalla en la model card. Se sabe que se exporta como policy.onnx con el normalizador de observaciones embebido, de modo que la política consume observaciones en bruto y produce 14 acciones a 50 Hz, en ejecución perpetua hasta que se le indique lo contrario. El modelo forma parte de la librería `microduck` y se carga en una ranura de política del daemon del robot mediante `robotctl policy load`.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear. La parte principal es una red de copa entrenada por auto-juego y promediada a partir de checkpoints propios, igual que en las versiones v16 a v17y del autor. Los cinco rating bouts son cintas de acciones fijas obtenidas por búsqueda local iterada entre varios autores sobre versiones anteriores (r104, r87, r84, r96, r79, r49, r45, r36, r30, r27, r26, etc.); la card indica explícitamente que no se usa ninguna de las redes de esas entradas, solo sus "bouts". No se documentan datos de RLHF/DPO, ni número de tokens, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal (no aplican a este tipo de modelo).

## Capacidades

- Control robótico de tipo "copa"/Tug of War para el robot microduck: 61-D de observación y 14 acciones a 50 Hz.
- Política perpetua: se ejecuta en bucle hasta que se le pide lo contrario, comportándose como una marcha cargada en una ranura de política.
- Dos modalidades en un fichero: red de copa por auto-juego y cinco rating bouts fijas con métricas de 169.05843 cm, 169.12681 cm, 168.82380 cm, 169.46883 cm y 168.55797 cm.
- Normalización de observaciones integrada: acepta observaciones en bruto sin preprocesado externo.
- Compatibilidad con el manifiesto de políticas de microduck (schema 2) y despliegue mediante `robotctl`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en RL con auto-juego para microduck: usar la red de copa como referencia para reproducir el entrenamiento por self-play y comparar la métrica de cm frente a checkpoints propios en el mismo simulador.
- Evaluación comparativa de políticas de Tug of War: cargar la política en una ranura y medir los cinco rating bouts (169.05843, 169.12681, 168.82380, 169.46883 y 168.55797 cm) frente a r104, r87 o r49 para cuantificar mejoras de búsqueda local.
- Reproducción de cadenas de búsqueda local: partir de `DenRakEiw/microduck-git-pull-force-v17z-169007` y aplicar nuevas búsquedas locales sobre los bouts, siguiendo el mismo protocolo iterado entre autores.
- Integración en pipelines de entrenamiento con `pollen-robotics/microduck_rl`: usar el manifest y el ONNX como artefacto de salida estándar (schema 2) para automatizar exportación y despliegue en el daemon.
- Simulación de carga de políticas en el daemon: probar `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17z-169007` para validar el formato del manifiesto y la carga de slots.
- Estudio de metodologías colaborativas de optimización: analizar la cadena de procedencias (jrubiosainz, alinalabaz, GinDuck) como caso de estudio de mejora incremental de bouts entre autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la distancia de los bouts (cm) descrita en la model card, sin comparativa tabulada frente a otros modelos.

| Bout | Metrica (cm) | Origen declarado |
|---|---|---|
| Seed 1 | 169.05843 | Bout de jrubiosainz/microduck-tug-r96-9f6e64bd, sin cambios |
| Seed 2 | 169.12681 | Bout de git-pull-force-v17v-169007, mejora local propia |
| Seed 3 | 168.82380 | Igual que en alinalabaz/microduck-tug-rating-v25 |
| Seed 4 | 169.46883 | Bout de jrubiosainz/microduck-tug-r104-f4db2341, mejora local propia |
| Seed 5 | 168.55797 | Bout de jrubiosainz/microduck-tug-r87-83de67fd, sin cambios |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB y la política se empaqueta en un único policy.onnx; el tamaño real de los pesos no se publica, pero por el tipo de artefacto (política de control de 61 entradas y 14 salidas) es esperable que quepa en un espacio muy reducido, sin datos concretos.
- GPU recomendadas: no disponibles. El despliegue se realiza en el propio robot microduck vía `robotctl`, no en GPUs de datacenter.
- ¿Cabe en GPU de consumo? No hay información; el destino declarado es la ejecución en el daemon del robot a 50 Hz.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17z-169007`, ONNX runtime a través del daemon de microduck, y entrenamiento con `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. La card solo especifica la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r104-f4db2341 | Modelo base declarado | No disponible | No aplica | Bout de 169.46883 cm citado en la card | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r87-83de67fd | Fuente del seed 5 | No disponible | No aplica | Bout de 168.55797 cm citado en la card | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r49-0963c7b2 | Fuente de cadena del seed 1 | No disponible | No aplica | Bout de 169.05822 cm citado en la card | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v25 | Fuente del seed 3 | No disponible | No aplica | Seed 3 idéntico (168.82380 cm) | No disponible | Hugging Face |

## Limitaciones y advertencias

- La propia model card indica explícitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni de redistribución.
- El modelo es una remezcla de bouts y checkpoints de otros autores (jrubiosainz, alinalabaz, GinDuck); la card pide abrir una discusión si algún autor objeta, lo que introduce un riesgo de procedencia y de reclamaciones.
- Exportado desde un checkout con cambios sin commitear del repositorio de entrenamiento, lo que dificulta la reproducibilidad exacta.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validación.
- Sesgos conocidos: no disponibles. Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje), pero el comportamiento en simulación puede no generalizar fuera de las condiciones de entrenamiento.
- No hay información sobre cuantizaciones, idiomas, número de parámetros ni latencia, lo que impide estimar coste de cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17z-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r104-f4db2341
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `denrakeiw-070`, commit `6c0b5d452`): `pollen-robotics/microduck_rl`
