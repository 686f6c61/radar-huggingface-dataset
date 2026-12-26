# DenRakEiw/microduck-git-pull-force-v17f-169006

## Resumen

`DenRakEiw/microduck-git-pull-force-v17f-169006` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo de bajo coste microduck de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal pequeña que mapea observaciones de 61 dimensiones (sensores del robot, incluidas las fuerzas de tracción) a 14 acciones, ejecutadas a 50 Hz, para mantener una marcha o tira-y-afloja («tug of war») perpetua hasta recibir orden de parada.

El modelo es un fine-tune de `jrubiosainz/microduck-tug-r31-42efc183` publicado por el usuario DenRakEiw. Su rasgo más característico es que combina en un único `policy.onnx` dos componentes: una red de copa entrenada por self-play a partir de checkpoints propios, y cinco «tapes» de acciones fijas para combates de rating, obtenidas por búsqueda local y por remezcla de políticas de otros autores de la comunidad microduck (alinalabaz, jrubiosainz, GinDuck). El resultado declarado es una puntuación de 169,00666 cm en la prueba de tracción.

Su relevancia es comunitaria y acotada: forma parte de una saga de políticas para un robot educativo de bajo coste, útil para quienes experimentan con RL aplicado a robótica bípeda, formatos ONNX ligeros y competiciones de «tug of war» en simulación. El propio autor advierte de que está entrenado solo en simulación y no debe usarse en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para robótica (red de política + normalizador de observación integrado en el ONNX); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No aplica (política reactiva sin contexto textual); observación de 61 dimensiones, 14 acciones, 50 Hz |
| Tipos de cuantizacion | No disponible; exportado en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (la ficha de HF no declara licencia) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto microduck |
| Modelo base | `jrubiosainz/microduck-tug-r31-42efc183` |
| Relación con modelo base | Fine-tune / remezcla |
| Librería | `microduck` |
| Tarea (pipeline) | `robotics` |
| Repositorio de entrenamiento | `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` |
| Puntuación declarada | 169,00666 cm |

## Arquitectura y entrenamiento

La política está diseñada para control permanente de microduck: recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutándose de forma indefinida hasta que se le indique lo contrario. El normalizador de observaciones va embebido en `policy.onnx`, por lo que la entrada debe ser la observación cruda sin preprocesado externo.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`, con cambios sin confirmar al exportar). La política combina dos partes en un solo fichero: (1) una red de copa entrenada por self-play y promediada a partir de checkpoints propios, usada en todos los combates de copa, igual que en las versiones v16 a v17e; y (2) cinco combates de rating fijos como secuencias de acciones, obtenidos por remezcla y búsqueda local sobre políticas de la comunidad. Concretamente: seed 1 (169,05683 cm) parte de `alinalabaz/microduck-tug-rating-v28` (169,05676 cm) y se mejora por búsqueda local; seed 4 (169,46824 cm) es el combate de `jrubiosainz/microduck-tug-r31-42efc183` sin cambios, que a su vez parte del `git-pull-force-v17c-169006` de este autor; seed 5 (168,55767 cm) parte de `git-pull-force-v17e-169006` (168,55764 cm) y se mejora por búsqueda local, con antecedentes en `alinalabaz/microduck-tug-rating-v27` y `jrubiosainz/microduck-tug-r30-1c749083`; seed 2 (169,12675 cm) proviene del `git-pull-force-v17c-169006` propio; y seed 3 (168,82380 cm) es idéntico al de `alinalabaz/microduck-tug-rating-v25`. Las cadenas previas incluyen `alinalabaz` tug-rating v20–v26, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz` tug-cup8-a66-g66-centre, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`; las redes de esas entradas no se reutilizan. No se especifican el número de tokens, la composición del dataset ni si hubo RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control bípedo reactivo perpetuo de microduck: gait o patrón de marcha cargado en un slot de política y ejecutado de forma continua hasta recibir una orden de parada.
- Mapeo directo de 61 observaciones a 14 acciones a 50 Hz, con normalización integrada en el fichero ONNX.
- Combates de «tug of war» / tira-y-afloja: la red de copa juega todos los combates de copa y los cinco combates de rating fijos están incrustados como secuencias de acciones.
- Integración con el sistema de políticas del robot mediante `robotctl policy load <slot> ...` y el manifiesto `manifest.json` (esquema 2).
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling, capacidades multilingües ni razonamiento simbólico.
- Diseñado exclusivamente para simulación; no está validado para uso en robot físico.

## Casos de uso

- Evaluación de políticas RL en simulación: cargar la política en un entorno microduck simulado (por ejemplo, el simulador del repositorio `microduck_rl`) para reproducir la puntuación de 169,00666 cm y compararla con políticas base como `jrubiosainz/microduck-tug-r31-42efc183`.
- Investigación en self-play y búsqueda local: usar las secuencias de acciones fijas y la red de copa como caso de estudio de cómo se combinan checkpoints promediados con tapas de acciones optimizadas por búsqueda local.
- Experimentos de aprendizaje por refuerzo para robótica bípeda de bajo coste: la observación de 61 dimensiones y 14 acciones a 50 Hz constituyen un banco de pruebas manejable para probar algoritmos de RL y políticas permanentes.
- Despliegue en el simulador del robot mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17f-169006`, aprovechando que el normalizador va embebido en el ONNX y se puede alimentar con observaciones crudas.
- Competiciones comunitarias de tug of war microduck: la política está pensada para participar en los combates de rating de la comunidad, donde la puntuación se mide en centímetros.
- Integración en pipelines de demostración con ONNX Runtime sobre CPU, al no requerir GPU por las dimensiones reducidas de la política; útil para tests de regresión de la interfaz de manifiestos microduck.
- Formación y divulgación: ejemplo didáctico de ciclo completo RL → ONNX → manifiesto de política → despliegue en un robot o simulador.

## Benchmarks y rendimiento

La información disponible no contiene resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares), pues no aplican a una política de control. El único dato cuantitativo declarado es la puntuación de tracción en simulación:

| Prueba | Resultado |
|---|---|
| Puntuación global declarada | 169,00666 cm |
| Seed 1 (rating) | 169,05683 cm |
| Seed 2 (rating) | 169,12675 cm |
| Seed 3 (rating) | 168,82380 cm |
| Seed 4 (rating) | 169,46824 cm |
| Seed 5 (rating) | 168,55767 cm |
| Política base `jrubiosainz/microduck-tug-r31-42efc183` (seed 4, sin cambios) | 169,46824 cm |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo está exportado en ONNX y el repositorio ocupa 0,0 GB, por lo que su huella en memoria es muy pequeña y probablemente se ejecuta en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; por el tamaño del repositorio no parece requerir ninguna GPU específica.
- Cabida en GPU de consumo: no disponible como dato verificado, pero por el tamaño declarado (0,0 GB) y el formato ONNX es razonable suponer que funciona en cualquier equipo, incluidos equipos sin GPU; esta inferencia no se confirma en la ficha del autor.
- Opciones de despliegue: `robotctl policy load <slot> ...` en el daemon de microduck; ONNX Runtime para inferencia genérica; el repositorio de entrenamiento `pollen-robotics/microduck_rl` incluye el entorno de simulación. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; la política está diseñada para ejecutarse a 50 Hz, pero no se publican mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Puntuación declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17f-169006 | Política RL ONNX (fine-tune) | 61-D / 14 acciones, 50 Hz | 169,00666 cm | No disponible | Hugging Face, 0 descargas, 0 likes |
| jrubiosainz/microduck-tug-r31-42efc183 | Política RL (modelo base) | No disponible | 169,46824 cm en seed 4 | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v28 | Política RL (combate de rating) | No disponible | 169,05676 cm | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v25 | Política RL (combate de rating) | No disponible | 168,82380 cm en seed 3 | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r30-1c749083 | Política RL | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks comparables para estos modelos, por lo que la comparación se limita a la puntuación declarada en combates de rating y a la procedencia de las secuencias de acciones.

## Limitaciones y advertencias

- Entrenado solo en simulación: el autor indica explícitamente que no es para un robot real. Usarlo en hardware físico puede provocar daños o comportamientos no seguros.
- Demostración de la interfaz de manifiestos: los cinco combates de rating son secuencias de acciones fijas incrustadas, no comportamiento generado; su puntuación depende del entorno de simulación concreto y puede no generalizar a otras condiciones.
- Origen comunitario y remezclado: el modelo reutiliza combates de terceros (alinalabaz, jrubiosainz, GinDuck) sin sus redes, y el autor pide en la ficha que cualquier autor afectado abra una discusión si objeta; esto deja el estado de derechos poco claro.
- Licencia no declarada: no se indica licencia en la ficha de Hugging Face, por lo que el uso comercial o la redistribución no tienen marco explícito.
- Valoración comunitaria nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validación independiente.
- Sin resultados de benchmarks estándar ni mediciones de latencia; los datos de rendimiento proceden únicamente de la puntuación declarada por el autor.
- Idiomas, cuantización y número de parámetros no disponibles; no debe tratarse como un modelo de lenguaje ni usarse para tareas de texto.
- Reproducibilidad parcial: el export se realizó desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), lo que dificulta reproducir exactamente el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17f-169006
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r31-42efc183
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; sin URL directa en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa en la información disponible)
- Referencias citadas en la model card: https://huggingface.co/alinalabaz/microduck-tug-rating-v28, https://huggingface.co/alinalabaz/microduck-tug-rating-v27, https://huggingface.co/alinalabaz/microduck-tug-rating-v25, https://huggingface.co/jrubiosainz/microduck-tug-r30-1c749083, https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d, https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
