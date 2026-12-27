# DenRakEiw/microduck-git-pull-force-v17s-169007

## Resumen

`microduck-git-pull-force-v17s-169007` es una política de control por aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es un fichero `policy.onnx` que gestiona una marcha (gait) permanente con 61 dimensiones de observación y 14 acciones a 50 Hz, cargable en un slot de política del daemon `robotctl`.

El modelo es un finetune de `jrubiosainz/microduck-tug-r74-cc2a6727` con un rating de 169.00706 cm en la tarea de Tug of War. Combina una red de copa entrenada por self-play con un conjunto de cinco bouts de rating que son "cintas de acciones" fijas (action tapes) obtenidas mediante una cadena de mejoras locales sucesivas entre varios autores (jrubiosainz, alinalabaz, GinDuck y el propio DenRakEiw).

Su relevancia es acotada: se trata de una entrada de nicho dentro de una competición colaborativa de políticas para un robot de bajo coste, con 0 descargas y 0 likes en el momento de la consulta, y con la advertencia explícita del autor de que es solo de simulación y no apta para un robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico; detalles de capas no disponibles (pesos en ONNX) |
| Parametros totales | no disponible (repositorio de 0.0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo no textual; ventana de observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del microduck policy manifest) |

## Arquitectura y entrenamiento

El autor describe el fichero como compuesto por dos partes independientes. Por un lado, la red de copa: una política de Tug of War entrenada por self-play y promediada a partir de checkpoints propios, que disputa todos los bouts de copa, con la misma misión que en las versiones v16 a v17r. Por otro lado, las cinco cintas de acciones fijas de los bouts de rating, que no son redes sino secuencias de acciones precalculadas.

Las cintas proceden de una cadena de búsqueda encadenada: cada entrada parte del bout de otra referencia y aplica una búsqueda local. Por ejemplo, el seed 1 (169.05842 cm) es el bout sin cambios de `jrubiosainz/microduck-tug-r74-cc2a6727`, que a su vez resultó de la búsqueda de su autor sobre el bout de `git-pull-force-v17m-169006` (169.05825 cm), que procede de `microduck-tug-r49-0963c7b2`, que procede de `alinalabaz/microduck-tug-rating-v41`, y así sucesivamente hasta `alinalabaz/microduck-tug-rating-v20`. Ninguna de las redes de esas entradas se reutiliza, según el autor.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear. El normalizador de observaciones está embebido en `policy.onnx`, por lo que se alimentan observaciones en bruto sin preprocesado externo. No se documentan número de tokens (no aplica), composición de dataset, ni uso de RLHF o DPO (no aplica a este dominio).

## Capacidades

- Control de locomoción continua: política perpetua que marcha hasta recibir orden contraria, con 14 acciones a 50 Hz.
- Gestión de la tarea Tug of War mediante la red de copa entrenada por self-play.
- Reproducción de cinco bouts de rating deterministas a partir de cintas de acciones fijas (semillas 1, 2, 3, 4 y 5).
- Carga directa en el daemon de microduck mediante `robotctl policy load`.
- Observaciones en bruto gracias al normalizador integrado en el fichero ONNX.
- Compatibilidad con el schema 2 de `manifest.json` del daemon.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: no es un modelo de lenguaje.

## Casos de uso

- Simulación de Tug of War en entorno controlado: usar la cinta de acciones correspondiente a cada semilla para reproducir un resultado exacto de rating (p. ej., 169.00706 cm) en un simulador, sin necesidad de ejecutar la red.
- Benchmarking comparativo de políticas microduck: el formato de cintas permite fijar combates deterministas y medir variantes de red de copa contra una referencia estable.
- Investigación en búsqueda local de políticas: la cadena documentada de mejoras (v17c, v17g, v17j, v17m, v17o, v17q, v17r) sirve de ejemplo reproducible de cómo se aplica búsqueda local sobre cintas de acciones.
- Desarrollo de pipelines de RL en `microduck_rl`: la rama `denrakeiw-070` y el commit `6c0b5d452` permiten reproducir el entrenamiento por self-play de la red de copa.
- Pruebas de integración del daemon: verificar la carga de políticas con `robotctl policy load` y la compatibilidad con el schema 2 de manifest en un entorno simulado.
- Análisis de métodos colaborativos de optimización: el modelo documenta explícitamente la contribución de varios autores a lo largo de una cadena de mutaciones sucesivas, útil como caso de estudio de optimización distribuida.
- No debe emplearse en robótica física real: el autor lo excluye expresamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es el rating del autor en la tarea de Tug of War (169.00706 cm), junto con los ratings de las cinco semillas:

| Semilla | Rating (cm) | Origen del bout |
|---|---|---|
| 1 | 169.05842 | `jrubiosainz/microduck-tug-r74-cc2a6727` (sin cambios) |
| 2 | 169.12675 | `git-pull-force-v17c-169006` |
| 3 | 168.82380 | `alinalabaz/microduck-tug-rating-v25` (sin cambios) |
| 4 | 169.46834 | `jrubiosainz/microduck-tug-r74-cc2a6727` (sin cambios) |
| 5 | 168.55797 | `git-pull-force-v17r-169007` |

No se dispone de MMLU, HumanEval, GSM8K ni de ninguna métrica de benchmarks de ML estándar, por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y el fichero es un `policy.onnx` de tamaño no publicado; por el dominio (61 observaciones, 14 acciones), no se espera un requisito de memoria alto, pero no hay cifra confirmada.
- GPU recomendadas: no disponible. No se especifican GPU en la información proporcionada; por el contexto del autor (rama `denrakeiw-070`) y las referencias a ROCm en las entradas enlazadas, no se puede confirmar si el entrenamiento se ejecutó en GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el daemon de microduck con `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17s-169007`; el fichero está en formato ONNX y el normalizador va embebido en `policy.onnx`.
- Latencia y throughput: no disponibles. Se conoce la frecuencia de control del entorno (50 Hz) pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Relación | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (`DenRakEiw/microduck-git-pull-force-v17s-169007`) | — | 169.00706 | no disponible | 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-r74-cc2a6727` | Modelo base del finetune | no disponible en la información | no disponible | publicado en Hugging Face |
| `git-pull-force-v17r-169007` | Versión anterior del mismo autor | 168.55797 (semilla 5) | no disponible | publicado en Hugging Face |
| `alinalabaz/microduck-tug-rating-v43` | Origen del bout de la semilla 5 | 168.55795 | no disponible | publicado en Hugging Face |

No se dispone de comparativas frente a políticas de locomoción de otros robots ni de licencias de las alternativas.

## Limitaciones y advertencias

- El autor indica expresamente que el modelo es "simulation only, not for a real robot": no debe cargarse en un robot físico.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido. Antes de reutilizarlo, debe consultarse al autor.
- Repositorio vacío (0.0 GB), 0 descargas y 0 likes; no hay indicios de validación por parte de terceros.
- El autor pide en la model card que cualquier autor afectado por el remix abra una discusión si tiene objeciones; existen varias contribuciones previas de alinalabaz, jrubiosainz y GinDuck que no están formalmente documentadas en una licencia conjunta.
- Exportado desde un checkout con cambios sin commitear, lo que dificulta la reproducibilidad exacta del entrenamiento.
- La mayor parte de los bouts de rating no procede de redes entrenadas por este autor, sino de cintas de acciones heredadas: el rendimiento reportado no es atribuible íntegramente a la red de copa.
- Riesgo de sobreajuste al simulador y a las condiciones específicas de los bouts documentados; no hay datos de generalización a otras tareas de locomoción.
- No es un modelo de lenguaje: no aplica razonamiento, generación de texto, multilingüismo ni detección de alucinaciones en el sentido habitual.
- No se documentan sesgos del modelo, pero la cadena de mutaciones y la colaboración cerrada entre unos pocos autores limitan la diversidad de comportamientos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17s-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r74-cc2a6727
- Repositorio del microduck: https://github.com/pollen-robotics/microduck
- Repositorio de RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (no se proporciona URL directa)
- Entradas referenciadas: `jrubiosainz/microduck-tug-r74-cc2a6727`, `jrubiosainz/microduck-tug-r49-0963c7b2`, `jrubiosainz/microduck-tug-r36-3bc3b22a`, `jrubiosainz/microduck-tug-r45-ae0ff665`, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-r30-1c749083`, `jrubiosainz/microduck-tug-r31-42efc183`, `jrubiosainz/microduck-tug-r32-ee4ff315`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `alinalabaz/microduck-tug-rating-v20` a `v43`, `DenRakEiw/microduck-git-pull-force-v17c-169006`, `v17g`, `v17i`, `v17j`, `v17m`, `v17o`, `v17q`, `v17r`
